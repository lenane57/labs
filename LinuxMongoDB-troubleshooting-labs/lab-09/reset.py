#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import require_root, run_mongosh

def main() -> None:
    require_root()
    run_mongosh("db.adminCommand({ setParameter: 1, netMaxIncomingConnectionsOverride: 0 });")
    print("Reset complete.")

if __name__ == "__main__":
    main()
