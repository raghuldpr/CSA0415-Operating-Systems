# Task 1 — Evaluate the Requirements of Each Computing Environment (4 Marks)
Ranked priorities (1 = highest) across response time, reliability, throughput, battery, and security:
- Bedside Monitors: Response time (≤10 ms) > Reliability > Security > Throughput > Battery
- Nurses' Tablets: Battery > Security > Response time > Reliability > Throughput
- Doctors' Workstations: Security > Response time > Reliability > Throughput > Battery
- Central DB Server: Reliability (HA/zero-stop) > Security > Throughput > Response time > Battery
- MRI Imaging Server: Throughput > Reliability > Security > Response time > Battery
- Partner Hospital Link: Security > Reliability > Throughput > Response time > Battery
Alternative (single general-purpose OS everywhere): introduces unbounded scheduling delay vs deterministic deadline, inflated memory footprint, and poor battery/maintenance fit.
