#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import run_mongosh

def main() -> None:
    res = run_mongosh("const m = rs.status().members.find(x => x.name.endsWith(':27018')); print(m ? m.stateStr : 'MISSING');")
    state = res.stdout.strip().splitlines()[-1] if res.stdout.strip() else "UNKNOWN"
    ok = state in ("PRIMARY", "SECONDARY")
    print(f"[{'PASS' if ok else 'FAIL'}] Member :27018 state is {state}.")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
