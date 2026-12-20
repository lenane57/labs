#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import run_mongosh

def main() -> None:
    res = run_mongosh("const p = db.adminCommand({ getParameter: 1, netMaxIncomingConnectionsOverride: 1 }); print(p.netMaxIncomingConnectionsOverride ?? 0);")
    val = res.stdout.strip().splitlines()[-1] if res.stdout.strip() else "0"
    ok = val in ("0", "") or int(val) >= 1000
    print(f"[{'PASS' if ok else 'FAIL'}] Connection limit override looks healthy (value={val or 'default'}).")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
