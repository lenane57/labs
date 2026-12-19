#!/usr/bin/env python3
import os, signal, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import SERVICE_NAME, require_root, run  # pyright: ignore[reportMissingImports]

PID_FILE = Path("/var/lib/lab-backups/lab-02/rogue.pid")

def main() -> None:
    require_root()
    if PID_FILE.exists():
        try:
            pid = int(PID_FILE.read_text().strip())
            os.kill(pid, signal.SIGTERM)
        except (ProcessLookupError, ValueError):
            pass
        PID_FILE.unlink(missing_ok=True)
    run(["systemctl", "restart", SERVICE_NAME], check=False)
    print("Reset complete.")

if __name__ == "__main__":
    main()
