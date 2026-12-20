#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import run_mongosh

def main() -> None:
    res = run_mongosh("""
        const db = db.getSiblingDB('labdb');
        const exp = db.orders.find({customerId:'C123', status:'OPEN'}).sort({n:-1}).explain('executionStats');
        const stage = JSON.stringify(exp.queryPlanner.winningPlan);
        print(stage.includes('IXSCAN') && !stage.includes('COLLSCAN') ? 'OK' : 'BAD');
    """)
    ok = "OK" in res.stdout
    print(f"[{'PASS' if ok else 'FAIL'}] Query uses IXSCAN without COLLSCAN.")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
