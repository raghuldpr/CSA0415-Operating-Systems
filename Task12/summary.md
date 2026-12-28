# Task 12 — Day-4 Design Challenge: Re-evaluate and Adapt the Design (8 Marks)
Decision: **MODIFY & HYBRIDISE** (not wholesale redesign).
- Retain hospital hard-RTOS bedside monitors, SMP MRI server, tablets, and workstations.
- Add embedded RTOS home monitors (FreeRTOS/Zephyr) with local alarms + store-and-forward flash ring buffer.
- Replace point-to-point partner link with a multi-AZ distributed cloud records platform protected by mTLS, RBAC/IAM, encryption at rest/transit, and immutable audit logs.
See `../diagrams/fig_hospital_redesign.png`.
