#!/usr/bin/env python3
import os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import require_root

SPILL_DIR = Path("/var/lib/mongodb/_lab05_spill")
COUNT = 25000

def main() -> None:
    require_root()
    SPILL_DIR.mkdir(parents=True, exist_ok=True)
    for i in range(COUNT):
        p = SPILL_DIR / f"f_{i}"
        if not p.exists():
            os.close(os.open(p, os.O_CREAT | os.O_WRONLY, 0o600))
    print("Lab environment initialized. Read prompt.md and begin troubleshooting.")

if __name__ == "__main__":
    main()
