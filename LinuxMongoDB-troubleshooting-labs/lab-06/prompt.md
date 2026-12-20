# Ticket: Connection / File Descriptor Starvation

**Severity:** High  
**Environment:** Ubuntu Linux — `mongod` systemd unit

## Reported Symptom
Warnings/errors around open file limits appear and `mongod` runs with artificially constrained descriptors.

## Your Task
1. Inspect `mongod`'s systemd drop-in overrides and `/proc/<pid>/limits`.
2. Restore an appropriate `LimitNOFILE` (>= 64000) and reload/restart `mongod`.
3. Verify with `sudo python3 check.py`.
