# Ticket: File Creation Errors Despite Free Space

**Severity:** High  
**Environment:** Ubuntu Linux — `/var/lib/mongodb`

## Reported Symptom
Disk usage looks reasonable at a glance, yet new files cannot be created in `/var/lib/mongodb` and write/log operations fail.

## Your Task
1. Inspect both block usage and inode usage (`df -h`, `df -i`).
2. Clean up the offending file buildup without harming MongoDB data files.
3. Verify with `sudo python3 check.py`.
