#!/usr/bin/env python3
"""Verify std:net against a local ephemeral TCP loopback server."""
from __future__ import annotations

import json
import os
import socket
import subprocess
import sys
import threading
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


def main() -> int:
    binary = os.environ["MARQDO_BIN"]
    bundle = os.environ["MARQDO_STDLIB_DIR"]
    if not (Path(bundle) / "net.mq.md").is_file():
        print(f"FAIL net-loopback: Bundle {bundle} does not install net.mq.md", file=sys.stderr)
        return 1

    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.bind(("127.0.0.1", 0))
    srv.listen(8)
    srv.settimeout(0.2)
    port = srv.getsockname()[1]
    stop = threading.Event()
    conn_count = 0

    def serve() -> None:
        nonlocal conn_count
        while not stop.is_set():
            try:
                conn, _ = srv.accept()
            except socket.timeout:
                continue
            except OSError:
                break
            conn_count += 1
            with conn:
                conn.settimeout(2.0)
                data = conn.recv(1024)
                if data == b"PING":
                    conn.sendall(b"PONG")
                elif data == b"BIG":
                    conn.sendall(b"0123456789")
                else:
                    conn.sendall(data)

    thread = threading.Thread(target=serve, daemon=True)
    thread.start()
    try:
        env = os.environ.copy()
        env["MARQDO_STDLIB_DIR"] = bundle
        env["NET_TEST_PORT"] = str(port)
        source = str(REPO / "tests" / "net-loopback.mq.md")

        # 1. Unauthorized call must fail and produce zero connections.
        denied = subprocess.run(
            [binary, "run", source, "--allow-env", "NET_TEST_PORT", "--output", "json"],
            cwd=REPO,
            env=env,
            capture_output=True,
            text=True,
        )
        if denied.returncode == 0:
            print("FAIL net-loopback-denied: expected unauthorized net call to fail", file=sys.stderr)
            return 1
        if conn_count != 0:
            print(f"FAIL net-loopback-denied: expected 0 connections, got {conn_count}", file=sys.stderr)
            return 1
        print("PASS net-loopback-denied")

        # 2. Authorized loopback roundtrip + response_too_large check.
        ok = subprocess.run(
            [
                binary,
                "run",
                source,
                "--allow-env",
                "NET_TEST_PORT",
                "--allow-net",
                "127.0.0.1",
                "--output",
                "json",
            ],
            cwd=REPO,
            env=env,
            capture_output=True,
            text=True,
        )
        if ok.returncode != 0:
            print(f"FAIL net-loopback: CLI exited {ok.returncode}\n{ok.stderr}", file=sys.stderr)
            return 1
        report = json.loads(ok.stdout)
        terminal = report["events"][-1]["payload"]
        if terminal.get("status") != "ok":
            print(f"FAIL net-loopback: terminal not ok: {terminal}", file=sys.stderr)
            return 1
        entries = terminal["value"]["entries"]
        got_bytes = [int(item["decimal"]) for item in entries["正常字节"]["items"]]
        got_count = int(entries["正常数"]["decimal"])
        got_code = entries["超限码"]["value"]
        if got_bytes != [80, 79, 78, 71] or got_count != 4 or got_code != "net.response_too_large":
            print(
                f"FAIL net-loopback: unexpected result bytes={got_bytes} count={got_count} code={got_code}",
                file=sys.stderr,
            )
            return 1
        if conn_count != 2:
            print(f"FAIL net-loopback: expected 2 connections, got {conn_count}", file=sys.stderr)
            return 1
        print("PASS net-loopback")
        return 0
    finally:
        stop.set()
        srv.close()
        thread.join(timeout=2)


if __name__ == "__main__":
    raise SystemExit(main())
