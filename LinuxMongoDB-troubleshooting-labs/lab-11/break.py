#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import SERVICE_NAME, require_root, run

DROPIN = Path("/etc/systemd/system/mongod.service.d/99-lab11-oom.conf")

def main() -> None:
    require_root()
    DROPIN.parent.mkdir(parents=True, exist_ok=True)
    # Tight cgroup v2 cap so a modest allocation triggers a genuine kernel OOM kill
    DROPIN.write_text("[Service]\nMemoryMax=128M\nMemorySwapMax=0\n")
    run(["systemctl", "daemon-reload"], check=False)
    run(["systemctl", "restart", SERVICE_NAME], check=False)

    # Allocate anonymous memory inside mongod's cgroup to force OOM termination
    cgroup_procs = Path(f"/sys/fs/cgroup/system.slice/{SERVICE_NAME}.service/cgroup.procs")
    if cgroup_procs.exists():
        run([
            "systemd-run", "--scope", "--slice=system.slice",
            "python3", "-c",
            "import time; buf = [bytearray(16*1024*1024) for _ in range(32)]; time.sleep(5)"
        ], check=False)
    print("Lab environment initialized. Read prompt.md and begin troubleshooting.")

if __name__ == "__main__":
    main()
