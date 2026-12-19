# Solution: lab-01 (Ownership / Permissions Failure)

## Root Cause

`/var/lib/mongodb` (and its contents) and `/var/log/mongodb/mongod.log` were owned by `root:root` instead of `mongodb:mongodb`, preventing the `mongod` service user from opening the data directory or writing to its log file on startup.

## Diagnostic Steps

1. Check service status:
   `systemctl status mongod`
2. Inspect recent service logs:
   `journalctl -u mongod -n 50 --no-pager`
3. Verify ownership of the data directory and log file:
   `ls -ld /var/lib/mongodb /var/log/mongodb/mongod.log`

## Fix

```bash
sudo chown -R mongodb:mongodb /var/lib/mongodb
sudo chown mongodb:mongodb /var/log/mongodb/mongod.log
sudo systemctl start mongod
```
