#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import require_root, run

def main() -> None:
    require_root()
    check = run(["iptables", "-C", "INPUT", "-p", "tcp", "--dport", "27018", "-j", "DROP"], check=False)
    if check.returncode != 0:
        run(["iptables", "-A", "INPUT", "-p", "tcp", "--dport", "27018", "-j", "DROP"], check=False)
    print("Lab environment initialized. Read prompt.md and begin troubleshooting.")

if __name__ == "__main__":
    main()
