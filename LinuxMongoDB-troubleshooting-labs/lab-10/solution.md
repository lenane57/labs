# Solution: lab-10 (Firewall Drop on Secondary)

An `iptables` `DROP` rule blocked TCP `27018`. Delete the rule (`iptables -D INPUT -p tcp --dport 27018 -j DROP`) and confirm `rs.status()` reports `SECONDARY`.
