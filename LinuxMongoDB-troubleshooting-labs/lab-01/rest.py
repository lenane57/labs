#!/usr/bin/env python3
import os
import pwd
import grp
import subprocess
import sys
from pathlib import Path

SERVICE_NAME = "mongod"
TARGET_PATHS = [
    Path("/var/lib/mongodb"),
    Path("/var/log/mongodb/mongod.log"),
]

def require_root() -> None:
    if os.geteuid() != 0:
        sys.exit("Error: Please run this script with sudo.")

def run(cmd: list[str], check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, check=check)

def main() -> None:
    require_root()

    try:
        mongo_uid = pwd.getpwnam("mongodb").pw_uid
        mongo_gid = grp.getgrnam("mongodb").gr_gid
    except KeyError:
        sys.exit("Error: 'mongodb' user or group not found on this system.")

    run(["systemctl", "stop", SERVICE_NAME], check=False)

    for path in TARGET_PATHS:
        if not path.exists():
            continue

        if path.is_dir():
            for dirpath, _, filenames in os.walk(path):
                os.chown(dirpath, mongo_uid, mongo_gid)
                for name in filenames:
                    os.chown(os.path.join(dirpath, name), mongo_uid, mongo_gid)
        else:
            os.chown(path, mongo_uid, mongo_gid)

    run(["systemctl", "start", SERVICE_NAME], check=False)
    status = run(["systemctl", "is-active", SERVICE_NAME], check=False).stdout.strip()

    if status == "active":
        print("Reset complete: mongod ownership restored and service is active.")
    else:
        print(f"Reset finished, but mongod status is '{status}'. Check journalctl -u {SERVICE_NAME}.")
        sys.exit(1)

if __name__ == "__main__":
    main()
