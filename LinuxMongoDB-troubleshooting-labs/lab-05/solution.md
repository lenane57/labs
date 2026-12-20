# Solution: lab-05 (Inode Pressure)
`break.py` created 25,000 tiny files in `/var/lib/mongodb/_lab05_spill`. Spot with `df -i` and `find /var/lib/mongodb -xdev -printf '%h\n' | sort | uniq -c | sort -nr | head`, then remove the spill directory.
