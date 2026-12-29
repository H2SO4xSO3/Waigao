"""Protocol and lifetime regression checks. Tests open only their own loopback sockets."""
import asyncio
import contextlib
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from websockets.asyncio.client import connect
from websockets.exceptions import ConnectionClosed, InvalidStatus

from room import HELLO, PATH, POSE, Room, clean, valid_pose
from service import Host, request_stop, snapshot


class Tests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.room = Room(capacity=2)
        self.server = await self.room.listen(0)
        self.uri = f"ws://127.0.0.1:{self.server.sockets[0].getsockname()[1]}"
        self.tick = asyncio.create_task(self.room.tick())

    async def asyncTearDown(self):
        self.tick.cancel()
        with contextlib.suppress(asyncio.CancelledError):
            await self.tick
        self.server.close()
        await self.server.wait_closed()

    def client(self, path=PATH, origin=None):
        return connect(self.uri + path, origin=origin, proxy=None, compression=None, close_timeout=1)

    def hello(self, name="广场", skin=0):
        return HELLO + self.room.key + bytes([skin]) + name.encode()

    async def recv(self, s):
        return await asyncio.wait_for(s.recv(), 3)

    async def test_only_game_endpoint(self):
        for path, origin in [("/", None), (PATH, "https://example.invalid")]:
            with self.assertRaises(InvalidStatus):
                async with self.client(path=path, origin=origin):
                    pass

    async def test_decline_invalid_joins(self):
        rejected = [
            ("hello", b"EV"), (b"hello", b"EV"),
            (HELLO + b"?"*24 + b"\0A", b"EK"),
            (self.hello(skin=5), b"EN"), (self.hello("  "), b"EN"),
            (self.hello("第"*13), b"EN"), (self.hello("😀"*7), b"EN"),
            (self.hello("名字\u202e乙"), b"EN"), (self.hello("系统"), b"ED"),
        ]
        for msg, expected in rejected:
            async with self.client() as s:
                await s.send(msg)
                self.assertEqual(await self.recv(s), expected)
                with self.assertRaises(ConnectionClosed):
                    await self.recv(s)
        self.assertFalse(self.room.players)
        self.assertEqual(self.room.pending, 0)

    async def test_capacity_cleanup_snapshot(self):
        async with self.client() as a:
            await a.send(self.hello("A", 4))
            self.assertEqual(await self.recv(a), b"W\1\2")
            self.assertEqual(await self.recv(a), b"J\1\4A")
            async with self.client() as dup:
                await dup.send(self.hello("ａ"))
                self.assertEqual(await self.recv(dup), b"ED")
            frame = POSE.pack(9, 0, .5, 0, 0, 0, 0, *([0]*7))
            await a.send(b"P" + frame)
            await a.send(b"Kabcd")
            self.assertEqual(await self.recv(a), b"Kabcd")
            async with self.client() as b:
                await b.send(self.hello("B", 1))
                self.assertEqual(await self.recv(b), b"W\2\2")
                self.assertEqual(await self.recv(b), b"J\1\4A")
                self.assertEqual(await self.recv(b), b"S\1" + frame)
                self.assertEqual(await self.recv(b), b"J\2\1B")
                self.assertEqual(await self.recv(a), b"J\2\1B")
                async with self.client() as full:
                    await full.send(self.hello("C"))
                    self.assertEqual(await self.recv(full), b"EF")
                await b.send(b"P" + frame[:-1] + b"\x40")
                # A tick carrying A's last valid pose may already be in flight.
                await asyncio.wait_for(b.wait_closed(), 3)
                with self.assertRaises(ConnectionClosed):
                    while True:
                        self.assertEqual(await self.recv(b), b"S\1" + frame)
            self.assertEqual(await self.recv(a), b"L\2")
            async with self.client() as c:
                await c.send(self.hello("B", 2))
                self.assertEqual(await self.recv(c), b"W\2\2")
                self.assertEqual(await self.recv(a), b"J\2\2B")
                await c.send(b"Q")
                self.assertEqual(await self.recv(a), b"L\2")

    async def test_text_limits_and_cooldown(self):
        async with self.client() as s:
            await s.send(self.hello())
            await self.recv(s)
            await self.recv(s)
            for payload in [b"", b"\xff", b"x"*97, b"a\nb", b"test\x00", ("😀"*49).encode()]:
                await s.send(b"T"+payload)
                self.assertEqual(await self.recv(s), b"EN")
            for _ in range(5):
                await s.send(b"Thi")
            for _ in range(4):
                self.assertEqual(await self.recv(s), b"T\1hi")
            self.assertEqual(await self.recv(s), b"ER")

    def test_boundary_values(self):
        self.assertTrue(valid_pose(POSE.pack(-154, -67, -2, *([0]*11))))
        for x in [float("nan"), float("inf"), 155, -155]:
            self.assertFalse(valid_pose(POSE.pack(x, 1, .5, *([0]*11))))
        self.assertFalse(valid_pose(bytes(28)))
        self.assertEqual(clean(b" A\xcc\x81 ", 1), "Á")
        self.assertFalse(clean(b"\xff", 12))

    async def test_host_lifecycle(self):
        with tempfile.TemporaryDirectory() as path:
            folder = Path(path)
            previous = None
            for _ in range(2):
                server = Host(folder)
                task = asyncio.create_task(server.run())
                try:
                    for _ in range(100):
                        if snapshot(folder):
                            break
                        await asyncio.sleep(.02)
                    s = snapshot(folder)
                    self.assertIsNotNone(s)
                    self.assertTrue(s["local"] != previous and not s["invite"])
                    self.assertEqual(s["status"], "local")
                    self.assertFalse(request_stop(folder, "old"))
                    self.assertTrue(request_stop(folder, s["session"]))
                    self.assertEqual(await asyncio.wait_for(task, 4), 0)
                    self.assertFalse(snapshot(folder))
                    previous = s["local"]
                finally:
                    if not task.done():
                        task.cancel()
                        with contextlib.suppress(asyncio.CancelledError):
                            await task


if __name__ == "__main__":
    unittest.main()
