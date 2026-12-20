# Ticket: Loopback Connections Failing

**Severity:** Medium  
**Environment:** Ubuntu Linux — `mongod`

## Reported Symptom
`mongod` appears running, yet local clients connecting to `127.0.0.1:27017` time out or get refused.

## Your Task
1. Check listening sockets and `/etc/mongod.conf` (`net.bindIp`).
2. Restore local connectivity on `127.0.0.1:27017`.
3. Verify with `sudo python3 check.py`.
