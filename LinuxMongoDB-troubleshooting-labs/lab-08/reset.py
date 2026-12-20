#!/usr/bin/env python3
import os, signal, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import require_root, run_mongosh

PID_FILE = Path("/var/lib/lab-backups/lab-08/scan.pid")

def main() -> None:
    require_root()
    if PID_FILE.exists():
        try:
            os.kill(int(PID_FILE.read_text().strip()), signal.SIGTERM)
        except (ProcessLookupError, ValueError):
            pass
        PID_FILE.unlink(missing_ok=True)
    run_mongosh("db.getSiblingDB('labdb').orders.drop();")
    print("Reset complete.")

if __name__ == "__main__":
    main()
