#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import MONGOD_CONF, SERVICE_NAME, require_root, restore_file, run  # pyright: ignore[reportMissingImports]

def main() -> None:
    require_root()
    if not restore_file("lab-03", MONGOD_CONF):
        sys.exit("No backup found for /etc/mongod.conf.")
    run(["systemctl", "restart", SERVICE_NAME], check=False)
    print("Reset complete.")

if __name__ == "__main__":
    main()
