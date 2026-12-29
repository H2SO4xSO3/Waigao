"""Single-room host. The invitation only exists in a per-user local status file."""
import asyncio
import contextlib
import ctypes
import os
from pathlib import Path
import re
import secrets
import shutil
import subprocess
import sys
import time

from room import Room

DEFAULT_DIR = Path(os.environ.get("LOCALAPPDATA", Path.home() / ".local/share")) / "Waigao"
STATE = "room-v1.txt"
TUNNEL = re.compile(rb"https://([a-z0-9-]{1,63}\.trycloudflare\.com)\b", re.I)
QUIET = getattr(subprocess, "CREATE_NO_WINDOW", 0)


def snapshot(folder=DEFAULT_DIR):
    f = folder / STATE
    try:
        lines = f.read_text(encoding="ascii").splitlines()
        if len(lines) != 4 or time.time() - f.stat().st_mtime > 10:
            return None
        session, status, count, cap, rx, tx, pid, uptime = lines[2].split()
        if not re.fullmatch("[0-9a-f]{16}", session):
            return None
        return dict(local=lines[0], invite=lines[1], session=session, status=status,
                    count=int(count), cap=int(cap), rx=int(rx), tx=int(tx), pid=int(pid),
                    uptime=int(uptime), tunnel_pid=int(lines[3]))
    except (OSError, UnicodeError, ValueError):
        return None


def request_stop(folder=DEFAULT_DIR, expected=None):
    state = snapshot(folder)
    if not state or (expected and expected != state["session"]):
        return False
    if state:
        (folder / ("stop-" + state["session"])).touch()
    return bool(state)


def find_tunnel():
    # Never search the current directory or a downloaded game's directory for a helper.
    if os.name == "nt":
        root = Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft/WinGet/Packages"
        choices = sorted(root.glob("Cloudflare.cloudflared_*/cloudflared.exe"))
        choices += [Path(os.environ.get("ProgramFiles", "")) / "cloudflared/cloudflared.exe"]
        for path in choices:
            if path.is_file():
                return str(path)
    paths = [p for p in os.get_exec_path() if os.path.isabs(p) and Path(p) != Path.cwd()]
    return shutil.which("cloudflared", path=os.pathsep.join(paths))


class TunnelJob:
    """Close the tunnel with this process, including an unexpected Windows exit."""
    handle = None

    def attach(self, pid):
        if os.name != "nt":
            return
        from ctypes import wintypes as wt

        kernel = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel.CreateJobObjectW.restype = wt.HANDLE
        kernel.OpenProcess.restype = wt.HANDLE
        job = kernel.CreateJobObjectW(None, None)
        proc = kernel.OpenProcess(0x101, False, int(pid))  # SET_QUOTA | TERMINATE
        if not job or not proc:
            if job:
                kernel.CloseHandle(wt.HANDLE(job))
            if proc:
                kernel.CloseHandle(wt.HANDLE(proc))
            return
        try:
            # JOBOBJECT_EXTENDED_LIMIT_INFORMATION, LimitFlags at offset 16.
            info = ctypes.create_string_buffer(144 if ctypes.sizeof(ctypes.c_void_p) == 8 else 112)
            ctypes.c_uint32.from_buffer(info, 16).value = 0x2000
            if kernel.SetInformationJobObject(wt.HANDLE(job), 9, info, len(info)) and \
                    kernel.AssignProcessToJobObject(wt.HANDLE(job), wt.HANDLE(proc)):
                self.handle = job
            else:
                kernel.CloseHandle(wt.HANDLE(job))
        finally:
            kernel.CloseHandle(wt.HANDLE(proc))

    def close(self):
        if self.handle:
            ctypes.windll.kernel32.CloseHandle(ctypes.c_void_p(self.handle))
            self.handle = None


class Host:
    def __init__(self, folder, public=False, port=0):
        self.folder = Path(folder)
        self.public = public
        self.port = port
        self.room = Room()
        self.session = secrets.token_hex(8)
        self.stop = self.folder / ("stop-" + self.session)
        self.status = "connecting" if public else "local"
        self.hostname = ""
        self.proc = None
        self.job = TunnelJob()
        self.start = time.monotonic()
        self.closed = False

    def save(self):
        key = self.room.key.decode("ascii")
        local = f"WG1 127.0.0.1:{self.port} {key}"
        invite = f"WG1 {self.hostname} {key}" if self.status == "online" and self.hostname else ""
        info = [self.session, self.status, len(self.room.players), self.room.capacity, self.room.received,
                self.room.sent, os.getpid(), int(time.monotonic() - self.start)]
        pid = self.proc.pid if self.proc and self.proc.returncode is None else 0
        tmp = self.folder / ("state-" + self.session)
        try:
            with tmp.open("w", encoding="ascii", newline="\n") as out:
                if os.name != "nt":
                    os.chmod(tmp, 0o600)
                out.write(f"{local}\n{invite}\n{' '.join(map(str,info))}\n{pid}\n")
            tmp.replace(self.folder / STATE)
        except PermissionError:
            # A Windows reader may hold the old file briefly. Retry on next heartbeat.
            pass

    async def tunnel(self):
        helper = find_tunnel()
        if not helper:
            self.status = "missing"
            return
        for attempt in range(3):
            if self.closed:
                return
            self.status = "connecting"
            self.hostname = ""
            try:
                self.proc = await asyncio.create_subprocess_exec(
                    helper, "tunnel", "--no-autoupdate", "--metrics", "127.0.0.1:0",
                    "--protocol", "http2", "--url", f"http://127.0.0.1:{self.port}",
                    stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                    creationflags=QUIET, cwd=str(self.folder))
                self.job.attach(self.proc.pid)
                registered = False
                while True:
                    # Never persist tunnel output. It includes the user's temporary host name.
                    line = await self.proc.stdout.readline()
                    if not line:
                        break
                    found = TUNNEL.search(line)
                    if found:
                        self.hostname = found[1].decode("ascii").lower()
                    if b"Registered tunnel connection" in line:
                        registered = True
                    if b"Retrying connection" in line or b"connection terminated" in line.lower():
                        registered = False
                    if self.hostname:
                        self.status = "online" if registered else "connecting"
                await self.proc.wait()
            except (OSError, ValueError):
                self.status = "unavailable"
            finally:
                if self.proc and self.proc.returncode is None:
                    with contextlib.suppress(ProcessLookupError):
                        self.proc.terminate()
                    try:
                        await asyncio.wait_for(self.proc.wait(), 3)
                    except asyncio.TimeoutError:
                        self.proc.kill()
                        await self.proc.wait()
                self.job.close()
            if self.closed:
                return
            self.status = "connecting"
            if attempt < 2:
                await asyncio.sleep(3 + 3 * attempt)
        self.status = "unavailable"

    async def run(self):
        self.folder.mkdir(mode=0o700, parents=True, exist_ok=True)
        # A file lock is released by the OS if the server crashes.
        with (self.folder / "server.lock").open("a+b") as lock:
            try:
                if os.name == "nt":
                    import msvcrt
                    lock.seek(0)
                    msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
                else:
                    import fcntl
                    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except OSError:
                return 2
            async with self.room.listen(self.port) as listener:
                self.port = listener.sockets[0].getsockname()[1]
                tasks = [asyncio.create_task(self.room.tick())]
                if self.public:
                    tasks.append(asyncio.create_task(self.tunnel()))
                try:
                    while not self.stop.exists():
                        self.save()
                        await asyncio.sleep(0.6)
                finally:
                    self.closed = True
                    for t in tasks:
                        t.cancel()
                    await asyncio.gather(*tasks, return_exceptions=True)
                    self.job.close()
                    for f in (self.stop, self.folder / STATE, self.folder / ("state-" + self.session)):
                        with contextlib.suppress(OSError):
                            f.unlink(missing_ok=True)
        return 0


def start_host(folder, public):
    cmd = [sys.executable]
    if not getattr(sys, "frozen", False):
        cmd.append(str(Path(__file__).with_name("main.py")))
    cmd.extend(["--serve", "--state-dir", str(folder)])
    if public:
        cmd.append("--public")
    env = dict(os.environ, PYINSTALLER_RESET_ENVIRONMENT="1")
    return subprocess.Popen(cmd, env=env, creationflags=QUIET, stdin=subprocess.DEVNULL,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
