# Ticket: Port Binding Failure After Deployment

**Severity:** High  
**Environment:** Ubuntu Linux — Single-node MongoDB (`mongod` on `127.0.0.1:27017`)

## Reported Symptom

The `mongod` service fails to stay up and clients report connection errors on port `27017`.

## Your Task

1. Identify what is blocking port `27017` or preventing `mongod` from listening.
2. Restore `mongod` so it owns port `27017` cleanly.
3. Verify with `sudo python3 check.py` (or reset via `sudo python3 reset.py`).
