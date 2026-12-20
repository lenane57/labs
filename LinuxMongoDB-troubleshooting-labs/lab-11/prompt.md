# Ticket: Database Process Terminated Under Memory Pressure

**Severity:** High  
**Environment:** Ubuntu Linux — `mongod` under systemd / cgroup v2

## Reported Symptom
The `mongod` process disappeared unexpectedly during a heavy workload, and clients are getting connection refused errors.

## Your Task
1. Check kernel and journal logs for OOM killer activity (`dmesg -T`, `journalctl -k`).
2. Verify memory limits / cgroup constraints affecting `mongod` and restore clean service health.
3. Verify with `sudo python3 check.py`.
