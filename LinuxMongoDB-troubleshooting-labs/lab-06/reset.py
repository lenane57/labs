#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import SERVICE_NAME, require_root, run

DROPIN = Path("/etc/systemd/system/mongod.service.d/99-lab06-limits.conf")

def main() -> None:
    require_root()
    DROPIN.unlink(missing_ok=True)
    run(["systemctl", "daemon-reload"], check=False)
    run(["systemctl", "restart", SERVICE_NAME], check=False)
    print("Reset complete.")

if __name__ == "__main__":
    main()
