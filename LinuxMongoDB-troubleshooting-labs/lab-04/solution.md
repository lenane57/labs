# Solution: lab-04 (bindIp Mismatch)
`net.bindIp` was changed to a non-local address (`192.0.2.10`). Restore `127.0.0.1` in `/etc/mongod.conf` and restart `mongod`.
