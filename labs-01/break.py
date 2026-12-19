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

    # Stop the service first if it is running
    run(["systemctl", "stop", SERVICE_NAME], check=False)

    # Confirm the expected mongo user exists before modifying ownership
    try:
        pwd.getpwnam("mongodb")
        grp.getgrnam("mongodb")
    except KeyError:
        sys.exit("Error: 'mongodb' user or group not found on this system.")

    root_uid = 0
    root_gid = 0

    for path in TARGET_PATHS:
        if not path.exists():
            print(f"Warning: {path} does not exist, skipping.")
            continue

        if path.is_dir():
            for dirpath, dirnames, filenames in os.walk(path):
                os.chown(dirpath, root_uid, root_gid)
                for name in filenames:
                    os.chown(os.path.join(dirpath, name), root_uid, root_gid)
        else:
            os.chown(path, root_uid, root_gid)

    # Trigger a failed start attempt so the logs/journal reflect the real symptom
    run(["systemctl", "start", SERVICE_NAME], check=False)

    print("Lab environment initialized. Read prompt.md and begin troubleshooting.")

if __name__ == "__main__":
    main()
