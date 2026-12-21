#!/usr/bin/env python3
import os
import shutil
import socket
import subprocess
import sys
from pathlib import Path

BACKUP_ROOT = Path("/var/lib/lab-backups")
SERVICE_NAME = "mongod"
MONGOD_CONF = Path("/etc/mongod.conf")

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
