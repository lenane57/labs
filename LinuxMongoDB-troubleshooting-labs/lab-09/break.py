#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import require_root, run_mongosh

def main() -> None:
    require_root()
    run_mongosh("db.adminCommand({ setParameter: 1, netMaxIncomingConnectionsOverride: 15 });")
    print("Lab environment initialized. Read prompt.md and begin troubleshooting.")

if __name__ == "__main__":
    main()
