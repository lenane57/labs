#!/usr/bin/env python3
import subprocess, sys

def main() -> None:
    pid = subprocess.run(["systemctl", "show", "-p", "MainPID", "--value", "mongod"], capture_output=True, text=True, check=False).stdout.strip()
    if not pid or pid == "0":
        print("[FAIL] mongod is not running.")
        sys.exit(1)
    limits = Path(f"/proc/{pid}/limits").read_text() if (Path := __import__("pathlib").Path) else ""
    nofile_line = next((l for l in limits.splitlines() if l.startswith("Max open files")), "")
    parts = nofile_line.split()
    soft = int(parts[3]) if len(parts) >= 4 and parts[3].isdigit() else 0
    ok = soft >= 64000
    print(f"[{'PASS' if ok else 'FAIL'}] Max open files soft limit: {soft} (expected >= 64000).")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
