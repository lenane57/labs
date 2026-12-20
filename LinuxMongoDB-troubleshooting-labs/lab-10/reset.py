#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import require_root, run

def main() -> None:
    require_root()
    while run(["iptables", "-D", "INPUT", "-p", "tcp", "--dport", "27018", "-j", "DROP"], check=False).returncode == 0:
        pass
    print("Reset complete.")

if __name__ == "__main__":
    main()
