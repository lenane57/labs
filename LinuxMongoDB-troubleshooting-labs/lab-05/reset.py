#!/usr/bin/env python3
import shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import require_root

SPILL_DIR = Path("/var/lib/mongodb/_lab05_spill")

def main() -> None:
    require_root()
    if SPILL_DIR.exists():
        shutil.rmtree(SPILL_DIR)
    print("Reset complete.")

if __name__ == "__main__":
    main()
