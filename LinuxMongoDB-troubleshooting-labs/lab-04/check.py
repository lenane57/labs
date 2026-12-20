#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import SERVICE_NAME, is_port_open, is_service_active

def main() -> None:
    ok = is_service_active(SERVICE_NAME) and is_port_open("127.0.0.1", 27017)
    print(f"[{'PASS' if ok else 'FAIL'}] mongod active and reachable on 127.0.0.1:27017.")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
