"""Run with the Windows build environment. The tunnel tool stays on the host."""
import hashlib
import importlib.metadata
from pathlib import Path
import shutil
import subprocess
import sys

import PyInstaller.__main__

root = Path(__file__).resolve().parents[1]
work = root / "work/host"
output = root / "outputs/外高"
work.mkdir(exist_ok=True, parents=True)
output.mkdir(exist_ok=True, parents=True)
icon = root / "work/play/campus.ico"
if not icon.exists():
    icon.parent.mkdir(exist_ok=True)
    subprocess.run([sys.executable, str(root / "game/icon.py")], check=True)

dist = importlib.metadata.distribution("websockets")
ws_license = next(f for f in dist.files if f.name == "LICENSE" and f.parent.name == "licenses")
options = [
    str(root / "server/main.py"), "--name", "WaigaoServer", "--onefile", "--windowed",
    "--noconfirm", "--noupx", "--log-level", "WARN", "--icon", str(icon),
    "--version-file", str(root / "server/version.txt"), "--paths", str(root / "server"),
    "--distpath", str(work / "bin"), "--workpath", str(work / "temp"), "--specpath", str(work),
    "--add-data", f"{icon};.", "--add-data", f"{ws_license.locate()};licenses/websockets",
    "--add-data", f"{Path(sys.base_prefix)/'LICENSE.txt'};licenses/python",
]
PyInstaller.__main__.run(options)
exe = work / "bin/WaigaoServer.exe"
target = output / "外高服务器.exe"
shutil.copyfile(exe, target)
assert exe.read_bytes() == target.read_bytes()
print("Windows standalone server", target.stat().st_size, hashlib.sha256(target.read_bytes()).hexdigest())
