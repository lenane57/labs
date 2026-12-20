================================================================================

BLIND LINUX & MONGODB TROUBLESHOOTING LABS

================================================================================

A self-hosted, spoiler-free fault-injection lab repository designed to build

real-world Linux OS and MongoDB diagnostic muscle memory—mirroring the day-to-day

triage workflow of Technical Services Engineers (TSEs), DBREs, and SREs.

Instead of guided tutorials or happy-path exercises, every scenario starts with

a generic symptom ticket. Root causes are deliberately hidden from folder names,

CLI arguments, and prompt files so you have to diagnose the problem the same

way you would on a live incident.

---

WARNING: TEST ENVIRONMENTS ONLY

---

These scripts intentionally break services, alter file ownership, modify

/etc/mongod.conf, add systemd drop-ins, drop firewall traffic (iptables), and

consume inodes/memory.

- NEVER run these labs on a production or shared host.

- Run OS-level labs inside a dedicated Ubuntu VM (or disposable lab box).

- Run replica set / query labs inside the isolated Docker Compose stack.

---

WHY TWO ENVIRONMENTS? (VM vs. DOCKER COMPOSE)

---

Containers share the host Linux kernel, which makes them great for networking

and database internals—but poor substitutes for bare-metal OS failures.

1. Dedicated Ubuntu VM (OS-Level Fidelity)

   Used for scenarios where systemd, kernel limits, storage, and real process

   isolation matter: ownership/permissions, inode exhaustion, LimitNOFILE

   overrides, unclean shutdowns, and cgroup v2 OOM killer events.

2. Docker Compose 3-Node Replica Set (Database & Replication Isolation)

   Used for multi-node MongoDB mechanics without heavy hardware overhead:

   replica set initialization, elections, stepdowns, network isolation,

   connection exhaustion, and slow query / index triage.

---

REPOSITORY STRUCTURE (BLIND BY DESIGN)

---

Folder names on disk never reveal the fault. Hints, root causes, and fix

walkthroughs live strictly in the separate solutions/ directory.

.

.

```text
.
├── labs/
│   ├── _common.py          # Shared root, service, backup, and mongosh helpers
│   ├── lab-01/
│   │   ├── prompt.md       # Customer ticket / symptom only (no spoilers)
│   │   ├── break.py        # Idempotent fault injection
│   │   ├── check.py        # Verifies the root cause is actually resolved
│   │   ├── reset.py        # Clean rollback to baseline
│   │   └── solution.md     # Root cause & walkthrough (spoilers!)
│   └── lab-02/ ... lab-11/
├── docker-compose.yml      # 3-node MongoDB / PSMDB replica set (rs0)
└── README.md
```

---

HOW TO RUN A LAB

---

1. Pick a blind folder (for example, lab-01) and read the ticket:

   cat labs/lab-01/prompt.md

2. Inject the fault (idempotent; safe to re-run):

   sudo python3 labs/lab-01/break.py

3. Investigate and fix the issue using standard Linux & MongoDB tooling

   (systemctl, journalctl, dmesg, ss, df -i, mongosh, explain(), rs.status()).

4. Verify your fix:

   sudo python3 labs/lab-01/check.py

5. Return the environment to its clean baseline when finished (or if stuck):

   sudo python3 labs/lab-01/reset.py

Only open solution.md after you have attempted triage.

---

Docker Replica Set Setup (Labs 08–10)

These labs run against a 3-node MongoDB replica set (rs0) exposed on host ports 27018–27020 so it won't conflict with the native mongod service on 27017 used by the Ubuntu VM labs.

Start the cluster:

docker compose up -d

Verify rs0 is healthy (1 PRIMARY, 2 SECONDARY):

docker exec mongo-lab-rs1 mongosh --quiet --eval "rs.status().members.map(m => ({name: m.name, state: m.stateStr}))"

Reset to a clean baseline anytime:

docker compose down -v && docker compose up -d

---

SCENARIO INDEX (SPOILERS BELOW — DO NOT READ BEFORE PRACTICING)

---

[VM] lab-01 : Service startup failure (directory & log ownership)

[VM] lab-02 : Port 27017 conflict (rogue listener process)

[VM] lab-03 : Invalid YAML syntax in /etc/mongod.conf

[VM] lab-04 : Connectivity failure (net.bindIp mismatch)

[VM] lab-05 : Inode exhaustion on /var/lib/mongodb

[VM] lab-06 : Low file descriptor limit (systemd LimitNOFILE override)

[VM] lab-07 : Unclean SIGKILL termination & WiredTiger recovery check

[Docker] lab-08 : Runaway COLLSCAN & missing compound index

[Docker] lab-09 : Connection limit starvation (maxIncomingConnections)

[Docker] lab-10 : Replica set member isolated / unreachable

[VM] lab-11 : cgroup v2 MemoryMax cap & Linux OOM killer event

---

REQUIREMENTS

---

- Ubuntu Linux VM (for lab-01 through lab-07, and lab-11)

- Python 3 (standard library only—no extra pip packages required)

- MongoDB (mongod) & mongosh

- Docker & Docker Compose (for the 3-node replica set stack)

---

CONTRIBUTING / FEEDBACK

---

This project is actively evolving. If you spot a bug in a break/check/reset

script or have a realistic production failure pattern you think belongs in the

queue, feel free to open an issue or PR.
