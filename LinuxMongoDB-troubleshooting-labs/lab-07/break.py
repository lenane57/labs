#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import SERVICE_NAME, require_root, run

def main() -> None:
    require_root()
    pid = run(["systemctl", "show", "-p", "MainPID", "--value", SERVICE_NAME], check=False).stdout.strip()
    if pid and pid != "0":
        run(["kill", "-9", pid], check=False)
    print("Lab environment initialized. Read prompt.md and begin troubleshooting.")

if __name__ == "__main__":
    main()
