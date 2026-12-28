# Task 2 — Judge the Type of Operating System for Each Environment (3 Marks)
- Bedside Monitors: Hard Real-Time OS (e.g., QNX Neutrino / FreeRTOS)
- Nurses' Tablets: Handheld / Mobile OS (Android Enterprise / iPadOS)
- Doctors' Workstations: Desktop OS (Linux / Windows 11)
- Central DB Server: Clustered OS with automatic fail-over (Linux + Pacemaker/Corosync/Patroni)
- MRI Imaging Server: Symmetric Multiprocessing (SMP) OS (Linux x86_64)
- Partner Hospital Link: Distributed OS / federated middleware layer (Linux + HL7 FHIR over mTLS)
Alternative (single large SMP DB server vs failover cluster): single point of failure, higher hardware cost, Amdahl scaling ceiling, and non-zero maintenance downtime.
