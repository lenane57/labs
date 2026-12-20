#!/usr/bin/env python3
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import MONGOD_CONF, SERVICE_NAME, backup_file, require_root, run

def main() -> None:
    require_root()
    backup_file("lab-04", MONGOD_CONF)
    text = MONGOD_CONF.read_text()
    updated = re.sub(r"(bindIp:\s*).*", r"\g<1>192.0.2.10", text)
    if updated == text:
        updated += "\nnet:\n  bindIp: 192.0.2.10\n"
    MONGOD_CONF.write_text(updated)
    run(["systemctl", "restart", SERVICE_NAME], check=False)
    print("Lab environment initialized. Read prompt.md and begin troubleshooting.")

if __name__ == "__main__":
    main()
