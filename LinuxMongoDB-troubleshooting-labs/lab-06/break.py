#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import SERVICE_NAME, require_root, run

DROPIN = Path("/etc/systemd/system/mongod.service.d/99-lab06-limits.conf")

def main() -> None:
    require_root()
    DROPIN.parent.mkdir(parents=True, exist_ok=True)
    DROPIN.write_text("[Service]\nLimitNOFILE=256\n")
    run(["systemctl", "daemon-reload"], check=False)
    run(["systemctl", "restart", SERVICE_NAME], check=False)
    print("Lab environment initialized. Read prompt.md and begin troubleshooting.")

if __name__ == "__main__":
    main()
