# Solution: lab-06 (Low LimitNOFILE)

Remove `/etc/systemd/system/mongod.service.d/99-lab06-limits.conf`, run `systemctl daemon-reload`, and restart `mongod` so `LimitNOFILE` returns to recommended levels.
