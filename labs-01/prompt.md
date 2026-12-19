# Ticket: Database Unavailable After Maintenance

**Severity:** High  
**Environment:** Ubuntu Linux — Single-node MongoDB (`mongod` managed by `systemd`)

## Reported Symptom
Following a brief maintenance window, the application can no longer connect to MongoDB on the default port (`27017`). Attempts to restart the database service fail immediately.

## Your Task
1. Investigate why the `mongod` service will not start.
2. Resolve the root cause so the service starts cleanly and stays running.
3. Verify your fix by running `sudo python3 check.py`.

If you get stuck or need to return the environment to its original baseline, run `sudo python3 reset.py`.
