#!/usr/bin/env python3
import os
import pwd
import grp
import socket
import subprocess
import sys
from pathlib import Path

SERVICE_NAME = "mongod"
MONGO_PORT = 27017
TARGET_PATHS = [
    Path("/var/lib/mongodb"),
    Path("/var/log/mongodb/mongod.log"),
]

def is_service_active() -> bool:
    result = subprocess.run(
        ["systemctl", "is-active", "--quiet", SERVICE_NAME],
        check=False,
    )
    return result.returncode == 0

def is_port_open(host: str = "127.0.0.1", port: int = MONGO_PORT) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(2.0)
        return sock.connect_ex((host, port)) == 0

def check_ownership() -> list[str]:
    issues: list[str] = []
    try:
        mongo_uid = pwd.getpwnam("mongodb").pw_uid
        mongo_gid = grp.getgrnam("mongodb").gr_gid
    except KeyError:
        return ["'mongodb' user or group is missing on this system."]

    for path in TARGET_PATHS:
        if not path.exists():
            continue
        stat = path.stat()
        if stat.st_uid != mongo_uid or stat.st_gid != mongo_gid:
            issues.append(f"{path} is not owned by mongodb:mongodb.")

        if path.is_dir():
            for dirpath, _, filenames in os.walk(path):
                for name in filenames:
                    fpath = Path(dirpath) / name
                    fstat = fpath.stat()
                    if fstat.st_uid != mongo_uid or fstat.st_gid != mongo_gid:
                        issues.append(f"{fpath} is not owned by mongodb:mongodb.")
                        break  # Keep output concise
    return issues

def main() -> None:
    passed = True

    if is_service_active():
        print("[PASS] mongod service is active and running.")
    else:
        print("[FAIL] mongod service is not active.")
        passed = False

    if is_port_open():
        print(f"[PASS] TCP port {MONGO_PORT} is accepting connections.")
    else:
        print(f"[FAIL] TCP port {MONGO_PORT} is not accepting connections.")
        passed = False

    ownership_issues = check_ownership()
    if not ownership_issues:
        print("[PASS] Data and log ownership look clean.")
    else:
        for issue in ownership_issues:
            print(f"[FAIL] {issue}")
        passed = False

    sys.exit(0 if passed else 1)

if __name__ == "__main__":
    main()
