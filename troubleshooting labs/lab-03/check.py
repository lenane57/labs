#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import MONGOD_CONF, SERVICE_NAME, is_port_open, is_service_active, run  # pyright: ignore[reportMissingImports]

def main() -> None:
    test = run(["mongod", "--config", str(MONGOD_CONF), "--test"], check=False)
    cfg_ok = test.returncode == 0
    svc_ok = is_service_active(SERVICE_NAME) and is_port_open(port=27017)
    print(f"[{'PASS' if cfg_ok else 'FAIL'}] mongod config test.")
    print(f"[{'PASS' if svc_ok else 'FAIL'}] mongod active and listening on 27017.")
    sys.exit(0 if (cfg_ok and svc_ok) else 1)

if __name__ == "__main__":
    main()
