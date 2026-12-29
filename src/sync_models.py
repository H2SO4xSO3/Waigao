"""Verify the tracked Blender projects, prepare portable copies, or restore missing originals."""
from pathlib import Path
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
MODELS = ROOT / "models"
MANIFEST = MODELS / "manifest.json"
SOURCES = ("outputs/三门峡市外国语高级中学.blend", "outputs/外高/奶蛙.blend")


def export_from_blender(destination):
    import bpy

    if any(bpy.utils.blend_paths(absolute=True, packed=False)):
        raise RuntimeError("Review and pack external assets before sharing this project.")
    for screen in bpy.data.screens:
        for area in screen.areas:
            for space in area.spaces:
                if space.type == "FILE_BROWSER" and space.params:
                    # A shorter directory leaves the tail of the previous path after NUL.
                    space.params.directory = b" " * 1023
                    space.params.directory = b"//"
    bpy.context.preferences.filepaths.save_version = 0
    result = bpy.ops.wm.save_as_mainfile(
        filepath=str(destination), copy=True, relative_remap=False,
        compress=True, check_existing=False)
    if "FINISHED" not in result:
        raise RuntimeError("Blender did not save a copy.")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_portable(path):
    from compression import zstd

    data = zstd.decompress(path.read_bytes()).lower()
    if not data.startswith(b"blender"):
        raise SystemExit(f"Unexpected Blender format: {path.name}")
    markers = ["users\\", "users/", "/home/", "appdata\\", "wxid_", "xwechat_files",
               "微信聊天储存", ".trycloudflare.com", "github_pat_", "-----begin private key",
               str(Path.home()), str(ROOT)]
    for marker in markers:
        for encoding in ("utf-8", "utf-16-le"):
            if marker.encode(encoding).lower() in data:
                raise SystemExit(f"Review private metadata before sharing {path.name}.")


def export(source, target, blender):
    cmd = [blender, "--factory-startup", "--disable-autoexec", "--background", str(source),
           "--python-exit-code", "1", "--python", str(Path(__file__).resolve()),
           "--", "--portable-copy", str(target)]
    subprocess.run(cmd, check=True, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    check_portable(target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--update", action="store_true", help="Export changed working projects.")
    mode.add_argument("--restore", action="store_true", help="Copy only missing projects into outputs.")
    parser.add_argument("--blender", default="blender")
    args = parser.parse_args()
    records = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else {}
    for path in (ROOT / "outputs").rglob("*.blend"):
        rel = path.relative_to(ROOT).as_posix()
        if rel not in SOURCES:
            print(f"Review unlisted project before publishing: {rel}", file=sys.stderr)
    pending, missing = [], []
    for rel in SOURCES:
        source = ROOT / rel
        target = MODELS / source.name
        record = records.get(rel)
        if target.exists():
            if not record or digest(target) != record["portable_sha256"]:
                raise SystemExit(f"Local edits in models/{target.name}. Reconcile before syncing.")
            check_portable(target)
        if not source.exists():
            if not target.is_file():
                raise SystemExit(f"No project found for {rel}")
            missing.append((target, source))
            continue
        original = digest(source)
        if not target.exists() or original not in (record["source_sha256"], record["portable_sha256"]):
            pending.append((source, target, original, rel))
    if pending and not args.update:
        message = "Run --update for: " + ", ".join(p[0].name for p in pending)
        if not args.restore:
            raise SystemExit(message)
        print(message, file=sys.stderr)
    if pending and args.update:
        MODELS.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=MODELS) as temp:
            for source, target, original, rel in pending:
                candidate = Path(temp) / target.name
                export(source, candidate, args.blender)
                if digest(source) != original:
                    raise SystemExit(f"Source changed during export: {rel}")
                records[rel] = dict(source_sha256=original, portable_sha256=digest(candidate))
            manifest = Path(temp) / MANIFEST.name
            manifest.write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n",
                                encoding="utf-8", newline="\n")
            for _, target, _, _ in pending:
                (Path(temp) / target.name).replace(target)
            manifest.replace(MANIFEST)
    if args.restore:
        for target, source in missing:
            source.parent.mkdir(parents=True, exist_ok=True)
            with source.open("xb") as dest, target.open("rb") as src:
                shutil.copyfileobj(src, dest)
            if digest(source) != digest(target):
                raise SystemExit(f"Restore verification failed: {target.name}")
    print(f"Models: {len(SOURCES)}, updated: {len(pending) if args.update else 0}, "
          f"restored: {len(missing) if args.restore else 0}")


if __name__ == "__main__":
    if "--portable-copy" in sys.argv and "--" in sys.argv:
        export_from_blender(Path(sys.argv[-1]))
    else:
        main()
