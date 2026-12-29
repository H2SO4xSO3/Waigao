"""Waigao binary room protocol. No player account, chat log or campus assets on the server."""
import asyncio
import contextlib
import hmac
import logging
import math
import secrets
import struct
import time
import unicodedata
from dataclasses import dataclass, field
from http import HTTPStatus

from websockets.asyncio.server import serve
from websockets.exceptions import ConnectionClosed

PATH = "/waigao/v1"
HELLO = b"WG01"
POSE = struct.Struct("<3f4h7B")
CAPACITY = 12
SKINS = 5
NAME_LIMIT = 12
CHAT_LIMIT = 96
TICK = 1 / 20
# Deliberately independent of the game. See protocol.md for client/server frames.


def clean(raw, limit):
    try:
        s = unicodedata.normalize("NFC", raw.decode("utf-8")).strip()
    except UnicodeError:
        return ""
    if not s or len(s) > limit or any(unicodedata.category(c)[0] == "C" or
                                      c in "\u2028\u2029" for c in s):
        return ""
    return s


def valid_pose(raw):
    if len(raw) != POSE.size:
        return False
    x, y, z, _, _, _, _, *flags = POSE.unpack(raw)
    return (all(map(math.isfinite, (x, y, z))) and -154 <= x <= 154 and
            -67 <= y <= 377 and -2 <= z <= 48 and flags[-1] <= 3)


@dataclass
class Bucket:
    rate: float
    burst: float
    tokens: float = field(init=False)
    last: float = field(default_factory=time.monotonic)

    def __post_init__(self):
        self.tokens = self.burst

    def take(self):
        now = time.monotonic()
        self.tokens = min(self.burst, self.tokens + (now - self.last) * self.rate)
        self.last = now
        if self.tokens < 1:
            return False
        self.tokens -= 1
        return True


@dataclass
class Peer:
    slot: int
    skin: int
    name: str
    socket: object
    pose: bytes = b""
    dirty: bool = False
    closing: bool = False
    inbox: asyncio.Queue = field(default_factory=lambda: asyncio.Queue(64))

    def join(self):
        return b"J" + bytes((self.slot, self.skin)) + self.name.encode()

    def enqueue(self, data):
        if self.closing:
            return
        try:
            self.inbox.put_nowait(data)
        except asyncio.QueueFull:
            # Slow receivers cannot build an unbounded trail of stale snapshots.
            self.closing = True
            asyncio.create_task(self.socket.close(1013, "slow client"))


async def reject(ws, reason):
    with contextlib.suppress(ConnectionClosed):
        await ws.send(b"E" + reason)
        await ws.close(1008, "request declined")


class Room:
    def __init__(self, capacity=CAPACITY):
        if not 1 <= capacity <= CAPACITY:
            raise ValueError("invalid capacity")
        self.capacity = capacity
        self.key = secrets.token_urlsafe(18).encode("ascii")
        self.players = {}
        self.pending = 0
        self.sent = self.received = 0
        self.admissions = Bucket(8, 48)

    def check_request(self, connection, request):
        if request.path != PATH:
            return connection.respond(HTTPStatus.NOT_FOUND, "Not found\n")
        if self.pending >= 24 or not self.admissions.take():
            return connection.respond(HTTPStatus.SERVICE_UNAVAILABLE, "Busy\n")
        return None

    def broadcast(self, message, exclude=None):
        for p in self.players.values():
            if p is not exclude:
                p.enqueue(message)

    async def tick(self):
        while True:
            await asyncio.sleep(TICK)
            changed = []
            for p in self.players.values():
                if p.dirty:
                    changed.append((p.slot, bytes([p.slot]) + p.pose))
                    p.dirty = False
            if not changed:
                continue
            for peer in self.players.values():
                poses = b"".join(raw for slot, raw in changed if slot != peer.slot)
                if poses:
                    peer.enqueue(b"S" + poses)

    async def send_loop(self, peer):
        try:
            while True:
                buf = await peer.inbox.get()
                await peer.socket.send(buf)
                self.sent += len(buf)
        except ConnectionClosed:
            pass

    async def enter(self, ws):
        self.pending += 1
        try:
            first = await asyncio.wait_for(ws.recv(), 6)
        except (asyncio.TimeoutError, ConnectionClosed):
            return
        finally:
            self.pending -= 1
        if not isinstance(first, bytes) or first[:4] != HELLO or len(first) < 30:
            await reject(ws, b"V")
            return
        if not hmac.compare_digest(first[4:28], self.key):
            await reject(ws, b"K")
            return
        skin, name = first[28], clean(first[29:], NAME_LIMIT)
        if skin >= SKINS or not name or len(name.encode("utf-16le")) > 2 * NAME_LIMIT:
            await reject(ws, b"N")
            return
        canonical = unicodedata.normalize("NFKC", name).casefold()
        if canonical in {"系统", "服务器", "server", "system"} or any(
                unicodedata.normalize("NFKC", p.name).casefold() == canonical
                for p in self.players.values()):
            await reject(ws, b"D")
            return
        if len(self.players) >= self.capacity:
            await reject(ws, b"F")
            return
        # Reserve the slot without yielding. A join is always seen before chat or poses.
        slot = next(i for i in range(1, self.capacity + 1) if i not in self.players)
        peer = Peer(slot, skin, name, ws)
        peer.enqueue(b"W" + bytes([slot, self.capacity]))
        snapshot = bytearray(b"S")
        for other in self.players.values():
            peer.enqueue(other.join())
            if other.pose:
                snapshot.extend(bytes([other.slot]) + other.pose)
        if len(snapshot) > 1:
            peer.enqueue(bytes(snapshot))
        self.players[slot] = peer
        self.broadcast(peer.join())
        writer = asyncio.create_task(self.send_loop(peer))
        chat = Bucket(1.4, 4)
        frames = Bucket(42, 64)
        try:
            while True:
                packet = await asyncio.wait_for(ws.recv(), 18)
                if not isinstance(packet, bytes) or not frames.take():
                    break
                self.received += len(packet)
                cmd, data = packet[:1], packet[1:]
                if cmd == b"P" and valid_pose(data):
                    peer.pose = data
                    peer.dirty = True
                elif cmd == b"T":
                    text = clean(data, CHAT_LIMIT)
                    if not text or len(text.encode("utf-16le")) > 2 * CHAT_LIMIT:
                        peer.enqueue(b"EN")
                    elif chat.take():
                        self.broadcast(b"T" + bytes([slot]) + text.encode())
                    else:
                        peer.enqueue(b"ER")
                elif cmd == b"K" and len(data) == 4:
                    peer.enqueue(packet)
                elif cmd == b"Q" and not data:
                    break
                else:
                    break
        except (ConnectionClosed, asyncio.TimeoutError):
            pass
        finally:
            self.players.pop(slot, None)
            peer.closing = True
            self.broadcast(b"L" + bytes([slot]))
            writer.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await writer

    def listen(self, port):
        # Only this loopback socket is forwarded. There are no HTTP files or admin routes.
        logger = logging.getLogger("waigao.protocol")
        logger.propagate = False
        if not logger.handlers:
            logger.addHandler(logging.NullHandler())
        return serve(self.enter, "127.0.0.1", port, origins=[None], compression=None,
                     process_request=self.check_request, server_header=None,
                     open_timeout=5, ping_interval=10, ping_timeout=12, close_timeout=2,
                     max_size=512, max_queue=8, write_limit=8192, logger=logger)
