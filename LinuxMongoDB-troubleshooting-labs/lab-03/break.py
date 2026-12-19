#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from _common import MONGOD_CONF, SERVICE_NAME, backup_file, require_root, run  # pyright: ignore[reportMissingImports]

MARKER = "# LAB03_BROKEN_YAML"

def main() -> None:
    require_root()
    backup_file("lab-03", MONGOD_CONF)
    content = MONGOD_CONF.read_text()
    if MARKER not in content:
        MONGOD_CONF.write_text(content + f"\n{MARKER}\n  badIndentKey: [unclosed\n")
    run(["systemctl", "restart", SERVICE_NAME], check=False)
    print("Lab environment initialized. Read prompt.md and begin troubleshooting.")

if __name__ == "__main__":
    main()
