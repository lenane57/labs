# Ticket: CPU Spike & Slow Queries on `labdb.orders`

**Severity:** High  
**Environment:** MongoDB (`127.0.0.1:27017`)

## Reported Symptom
Query latency has spiked and a background reader is saturating CPU scanning `labdb.orders`.

## Your Task
1. Inspect active operations (`db.currentOp()`) and query plans (`.explain("executionStats")`).
2. Add the appropriate index to eliminate the collection scan.
3. Verify with `sudo python3 check.py`.
