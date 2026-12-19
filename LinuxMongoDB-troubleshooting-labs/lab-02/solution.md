# Solution: lab-02 (Port Conflict)

A background Python listener bound `127.0.0.1:27017`, blocking `mongod`. Inspect with `ss -tulpn`, stop the rogue PID, and `systemctl restart mongod`.
