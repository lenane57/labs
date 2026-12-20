#!/usr/bin/env python3
import sys
from pathlib import Path

SPILL_DIR = Path("/var/lib/mongodb/_lab05_spill")

def main() -> None:
    exists = SPILL_DIR.exists()
    print(f"[{'PASS' if not exists else 'FAIL'}] Spill directory removed.")
    sys.exit(0 if not exists else 1)

if __name__ == "__main__":
    main()
