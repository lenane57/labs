# Ticket: Unclean Termination & Recovery Check

**Severity:** High  
**Environment:** Ubuntu Linux — `mongod`

## Reported Symptom
The database process was abruptly terminated and needs clean recovery verification before returning to traffic.

## Your Task
1. Inspect `journalctl -u mongod`, `/var/log/mongodb/mongod.log`, and `dmesg`.
2. Ensure `mongod` is running cleanly and accepting connections.
3. Verify with `sudo python3 check.py`.
