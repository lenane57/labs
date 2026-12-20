# Solution: lab-11 (cgroup MemoryMax / OOM Kill)

A systemd drop-in set `MemoryMax=128M` and `MemorySwapMax=0`, triggering OOM kills under memory pressure. Check `journalctl -k` / `dmesg -T`, remove `/etc/systemd/system/mongod.service.d/99-lab11-oom.conf`, run `systemctl daemon-reload`, and restart `mongod`.
