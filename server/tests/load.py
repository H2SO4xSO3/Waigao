"""Measure the dedicated game process (not the client GPU) over a loopback socket."""
import argparse
import asyncio
import math
import sys
import time
from pathlib import Path
import psutil

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from room import HELLO, POSE
from roundtrip import open_peer, receive
from service import snapshot


async def sample(folder, count, seconds):
    st = snapshot(folder)
    assert st and not st["count"], "requires an empty test server"
    proc = psutil.Process(st["pid"])
    clients = []
    tasks = []
    received = [0] * count
    tx = 0
    async def listen(ws, n):
        async for msg in ws:
            if msg[:1] == b"S":
                received[n] += len(msg)
    try:
        for i in range(count):
            conn, key = open_peer(st, False)
            ws = await conn
            clients.append(ws)
            await ws.send(HELLO + key + bytes([i%5]) + ("测试%02d"%i).encode())
            await receive(ws, b"W")
            tasks.append(asyncio.create_task(listen(ws,i)))
        start = time.perf_counter()
        before = proc.cpu_times()
        peak = proc.memory_info().rss
        for frame in range(seconds*20):
            for i, ws in enumerate(clients):
                t = frame * .05
                message = b"P" + POSE.pack(i*2 + math.cos(t),20+t,.038,0,0,0,frame%30000,255,0,0,128,0,0,1)
                await ws.send(message)
                tx += len(message)
            if frame%20==0:
                peak=max(peak, proc.memory_info().rss)
            await asyncio.sleep(max(0, start+(frame+1)*.05-time.perf_counter()))
        delta = time.perf_counter()-start
        after = proc.cpu_times()
        cpu = 100*((after.user-before.user)+(after.system-before.system))/delta
        print(f"{count} concurrent clients, {delta:.2f}s, 20 Hz movement")
        print("server CPU %.2f%% one logical processor, %.3f%% whole computer (%d logical); peak RSS %.2f MiB" %
              (cpu,cpu/psutil.cpu_count(),psutil.cpu_count(),peak/1048576))
        print("game payload only: upload %.3f Mbit/s, download %.3f Mbit/s" % (sum(received)*8/delta/1e6, tx*8/delta/1e6))
        assert all(x>10*seconds*(count-1)*POSE.size for x in received)
        assert not any(t.done() for t in tasks)
    finally:
        await asyncio.gather(*(ws.close() for ws in clients))
        await asyncio.gather(*tasks,return_exceptions=True)

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--state-dir",type=Path,required=True)
    p.add_argument("--count",type=int,default=12)
    p.add_argument("--seconds",type=int,default=20)
    opts=p.parse_args()
    asyncio.run(sample(opts.state_dir,opts.count,opts.seconds))
