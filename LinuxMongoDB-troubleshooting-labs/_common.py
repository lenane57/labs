#!/usr/bin/env python3
from __future__ import annotations

import os
import shutil
import socket
import subprocess
import sys
from pathlib import Path
from typing import Any

from pymongo import MongoClient
from pymongo.errors import PyMongoError

BACKUP_ROOT = Path("/var/lib/lab-backups")
SERVICE_NAME = "mongod"
MONGOD_CONF = Path("/etc/mongod.conf")

DEFAULT_PORTS = (27018, 27019, 27020)
HOST = os.getenv("MONGO_LAB_HOST", "localhost")


def require_root() -> None:
    if os.geteuid() != 0:
        sys.exit("Error: Please run this script with sudo.")


def run(cmd: list[str], check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, check=check)


def backup_file(lab_id: str, src: Path) -> None:
    if not src.exists():
        return
    dest = BACKUP_ROOT / lab_id / src.name
    if dest.exists():
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dest)


def restore_file(lab_id: str, dest: Path) -> bool:
    src = BACKUP_ROOT / lab_id / dest.name
    if not src.exists():
        return False
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dest)
    return True


def is_service_active(service: str = SERVICE_NAME) -> bool:
    return subprocess.run(["systemctl", "is-active", "--quiet", service], check=False).returncode == 0


def is_port_open(host: str = "127.0.0.1", port: int = 27017, timeout: float = 2.0) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        return s.connect_ex((host, port)) == 0


def run_mongosh(js: str, port: int = 27017) -> subprocess.CompletedProcess:
    return run(["mongosh", "--quiet", "--host", f"127.0.0.1:{port}", "--eval", js], check=False)


def get_direct_client(port: int, timeout_ms: int = 3000) -> MongoClient:
    uri = f"mongodb://{HOST}:{port}/?directConnection=true"
    return MongoClient(
        uri,
        serverSelectionTimeoutMS=timeout_ms,
        connectTimeoutMS=timeout_ms,
    )


def get_repl_status(
    ports: tuple[int, ...] = DEFAULT_PORTS,
    timeout_ms: int = 3000,
) -> tuple[int, dict[str, Any]]:
    last_error: Exception | None = None
    for port in ports:
        client = get_direct_client(port, timeout_ms=timeout_ms)
        try:
            status = client.admin.command("replSetGetStatus")
            return port, status
        except PyMongoError as exc:
            last_error = exc
        finally:
            client.close()
    raise RuntimeError(f"Unable to read replSetGetStatus from ports {ports}: {last_error}")


def get_member_states(ports: tuple[int, ...] = DEFAULT_PORTS) -> list[tuple[str, str]]:
    _, status = get_repl_status(ports=ports)
    return [(m["name"], m["stateStr"]) for m in status.get("members", [])]


def find_primary_port(ports: tuple[int, ...] = DEFAULT_PORTS) -> int | None:
    for port in ports:
        client = get_direct_client(port, timeout_ms=2000)
        try:
            hello = client.admin.command("hello")
            if hello.get("isWritablePrimary"):
                return port
        except PyMongoError:
            continue
        finally:
            client.close()
    return None


if __name__ == "__main__":
    active_port, status = get_repl_status()
    states = [(m["name"], m["stateStr"]) for m in status.get("members", [])]
    print(f"Queried via port {active_port}: {states}")
