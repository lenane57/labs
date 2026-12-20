# Ticket: New Client Connections Rejected

**Severity:** High  
**Environment:** MongoDB (`127.0.0.1:27017`)

## Reported Symptom
Existing queries are slow or new connections are being refused/dropped under modest concurrency.

## Your Task
1. Inspect `db.serverStatus().connections` and `net.maxIncomingConnections`.
2. Restore a healthy connection ceiling and verify with `sudo python3 check.py`.
