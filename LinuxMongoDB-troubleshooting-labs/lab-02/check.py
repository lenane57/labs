#!/usr/bin/env python3
import subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import SERVICE_NAME, is_port_open, is_service_active, run  # type: ignore

def main() -> None:
    ok = True
    if is_service_active(SERVICE_NAME):
        print("[PASS] mongod is active.")
    else:
        print("[FAIL] mongod is not active.")
        ok = False
    if is_port_open(port=27017):
        print("[PASS] TCP 27017 is accepting connections.")
    else:
        print("[FAIL] TCP 27017 is not reachable.")
        ok = False
    out = run(["ss", "-tulpn"], check=False).stdout
    if "27017" in out and "mongod" in out:
        print("[PASS] mongod owns port 27017.")
    else:
        print("[FAIL] mongod is not the listener on 27017.")
        ok = False
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
