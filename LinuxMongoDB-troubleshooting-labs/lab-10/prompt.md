# Ticket: Replica Set Member Unreachable

**Severity:** High  
**Environment:** Local MongoDB Replica Set (member on port `27018`)

## Reported Symptom
`rs.status()` shows a secondary member unreachable or lagging.

## Your Task
1. Inspect `rs.status()` and `rs.conf()`.
2. Restore connectivity to port `27018` so the member returns to `SECONDARY`.
3. Verify with `sudo python3 check.py`.
