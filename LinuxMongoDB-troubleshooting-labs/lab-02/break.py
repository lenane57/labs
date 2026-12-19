#!/usr/bin/env python3
import subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import SERVICE_NAME, is_port_open, require_root, run  # type: ignore

PID_FILE = Path("/var/lib/lab-backups/lab-02/rogue.pid")

def main() -> None:
    require_root()
    run(["systemctl", "stop", SERVICE_NAME], check=False)
    PID_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not PID_FILE.exists() and not is_port_open(port=27017):
        proc = subprocess.Popen(
            ["python3", "-c", "import socket, time; s=socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1); s.bind(('127.0.0.1', 27017)); s.listen(5); time.sleep(3600)"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True,
        )
        PID_FILE.write_text(str(proc.pid))
    run(["systemctl", "start", SERVICE_NAME], check=False)
    print("Lab environment initialized. Read prompt.md and begin troubleshooting.")

if __name__ == "__main__":
    main()
