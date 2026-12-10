"""后台启动入口：关闭调试和自动重载，日志写入 server.log。"""

from __future__ import annotations

import socket
import sys
from datetime import datetime
from pathlib import Path

HOST = "127.0.0.1"
PORT = 5000
BASE_DIR = Path(__file__).resolve().parent
LOG_PATH = BASE_DIR / "server.log"


def port_is_open() -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(0.3)
        return sock.connect_ex((HOST, PORT)) == 0


def main() -> None:
    log = LOG_PATH.open("a", encoding="utf-8", buffering=1)
    sys.stdout = log
    sys.stderr = log

    print(f"\n[{datetime.now():%Y-%m-%d %H:%M:%S}] starting PyRef")

    if port_is_open():
        print(f"{HOST}:{PORT} is already in use; exiting.")
        return

    from app import app

    app.run(host=HOST, port=PORT, debug=False, use_reloader=False)


if __name__ == "__main__":
    main()
