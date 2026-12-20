#!/usr/bin/env python3
import os, signal, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import require_root, run_mongosh

PID_FILE = Path("/var/lib/lab-backups/lab-08/scan.pid")

def main() -> None:
    require_root()
    run_mongosh("""
        const db = db.getSiblingDB('labdb');
        db.orders.dropIndexes();
        db.orders.deleteMany({});
        const docs = [];
        for (let i = 0; i < 50000; i++) docs.push({ customerId: 'C' + (i % 500), status: i % 2 ? 'OPEN' : 'PAID', n: i });
        db.orders.insertMany(docs);
    """)
    PID_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not PID_FILE.exists():
        proc = subprocess.Popen(
            ["mongosh", "--quiet", "127.0.0.1:27017/labdb", "--eval", "while(true){ db.orders.find({customerId:'C123', status:'OPEN'}).sort({n:-1}).toArray(); }"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True,
        )
        PID_FILE.write_text(str(proc.pid))
    print("Lab environment initialized. Read prompt.md and begin troubleshooting.")

if __name__ == "__main__":
    main()
