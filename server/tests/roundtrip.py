"""Two real WebSocket clients. Read a local host status file. Never print its invitation."""
import argparse
import asyncio
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from websockets.asyncio.client import connect
from room import PATH, HELLO, POSE
from service import snapshot, DEFAULT_DIR


async def receive(sock, prefix):
    async with asyncio.timeout(10):
        while True:
            data = await sock.recv()
            if data.startswith(prefix):
                return data


def open_peer(state, public):
    _, host, key = state["invite" if public else "local"].split()
    uri = ("wss://" if public else "ws://") + host + PATH
    return connect(uri, proxy=None, compression=None, open_timeout=12, close_timeout=2), key.encode()


async def verify(folder, public):
    state = snapshot(folder)
    assert state and (not public or state["status"] == "online"), "no active endpoint"
    a, key = open_peer(state, False)
    b, remote_key = open_peer(state, public)
    assert key == remote_key
    async with a as local:
        await local.send(HELLO + key + b"\x01" + "校门测试".encode())
        me = (await receive(local, b"W"))[1]
        await receive(local, b"J" + bytes([me]))
        start = time.perf_counter()
        async with b as remote:
            await remote.send(HELLO + key + b"\x03" + "广场测试".encode())
            who = (await receive(remote, b"W"))[1]
            assert who != me
            assert (await receive(local, b"J" + bytes([who])))[2:] == b"\x03" + "广场测试".encode()
            assert (await receive(remote, b"J" + bytes([me])))[2:] == b"\x01" + "校门测试".encode()
            elapsed = (time.perf_counter() - start) * 1000
            pose = POSE.pack(12.5, 0.25, .125, 0, 819, -215, 200, 140, 0, 0, 0, 0, 120, 1)
            await remote.send(b"P" + pose)
            assert bytes([who]) + pose in await receive(local, b"S")
            await local.send(b"P" + pose)
            assert bytes([me]) + pose in await receive(remote, b"S")
            t = time.perf_counter()
            for frm, to, slot, msg in [(remote, local, who, "我到广场了"), (local, remote, me, "在国旗下见")]:
                await frm.send(b"T" + msg.encode())
                assert await receive(to, b"T" + bytes([slot])) == b"T" + bytes([slot]) + msg.encode()
            print("verified", "WSS via public tunnel" if public else "loopback", "connect ms", round(elapsed),
                  "message round trip ms", round((time.perf_counter()-t)*1000))
        await receive(local, b"L" + bytes([who]))
        print("verified disconnect")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--state-dir", type=Path, default=DEFAULT_DIR)
    p.add_argument("--public", action="store_true")
    args = p.parse_args()
    try:
        asyncio.run(verify(args.state_dir, args.public))
    except Exception as e:
        print("verify failed", type(e).__name__, getattr(e, "errno", ""),
              getattr(getattr(e, "response", None), "status_code", ""))
        sys.exit(1)
