# Ticket: Service Fails After Config Edit

**Severity:** High  
**Environment:** Ubuntu Linux — `mongod` using `/etc/mongod.conf`

## Reported Symptom

After a config change, `systemctl restart mongod` exits with a failure status.

## Your Task

1. Diagnose the configuration failure from systemd/MongoDB logs.
2. Fix `/etc/mongod.conf` and start `mongod`.
3. Verify with `sudo python3 check.py`.
