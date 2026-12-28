# Task 3 — Evaluate Operating-System Structures (4 Marks)
Evaluated monolithic, layered, microkernel, modular (LKM), and hybrid structures across Linux (modular monolithic), Windows (hybrid), Android (layered/modular on Linux kernel), and QNX/FreeRTOS (microkernel/RTOS).
- Defended for Bedside Monitors: Microkernel (QNX) — minimal TCB, driver fault isolation, deterministic preemption.
- Defended for DB Server: Modular Monolithic (Linux) — single-call low syscall overhead, mature page cache/VFS, live-patchable LKMs.
Alternative (monolithic kernel on monitors): faster single-call path, but larger kernel RAM and any faulty driver crashes the entire monitor.
See `../diagrams/fig_os_structures.png`.
