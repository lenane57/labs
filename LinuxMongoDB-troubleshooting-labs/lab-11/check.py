#!/usr/bin/env python3
import subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import SERVICE_NAME, is_port_open, is_service_active

DROPIN = Path("/etc/systemd/system/mongod.service.d/99-lab11-oom.conf")

def main() -> None:
    no_cap = not DROPIN.exists()
    svc_ok = is_service_active(SERVICE_NAME) and is_port_open(port=27017)
    kmsg = subprocess.run(["journalctl", "-k", "-n", "50", "--no-pager"], capture_output=True, text=True, check=False).stdout
    oom_seen = "oom-kill" in kmsg.lower() or "out of memory" in kmsg.lower()
    print(f"[{'PASS' if no_cap else 'FAIL'}] Artificial MemoryMax override removed.")
    print(f"[{'PASS' if svc_ok else 'FAIL'}] mongod active and listening on 27017.")
    print(f"[INFO] Kernel OOM record present in recent logs: {oom_seen}")
    sys.exit(0 if (no_cap and svc_ok) else 1)

if __name__ == "__main__":
    main()
