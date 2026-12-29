"""外高联机服务端。默认入口只打开本地管理窗口。"""
import argparse
import asyncio
from pathlib import Path

from service import DEFAULT_DIR, Host, request_stop


def main():
    parser = argparse.ArgumentParser(description="外高 · 独立服务器")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--serve", action="store_true")
    action.add_argument("--stop", action="store_true")
    parser.add_argument("--public", action="store_true")
    parser.add_argument("--port", type=int, default=0)
    parser.add_argument("--state-dir", type=Path, default=DEFAULT_DIR)
    args = parser.parse_args()
    if args.stop:
        return 0 if request_stop(args.state_dir) else 1
    if args.serve:
        return asyncio.run(Host(args.state_dir, args.public, args.port).run())
    from control import dashboard
    return dashboard(args.state_dir)


if __name__ == "__main__":
    raise SystemExit(main())
