# Task 8 — Evaluate CPU States and Protection (3 Marks)
Evaluated user mode (CPL=3, mode bit=1) vs kernel mode (CPL=0, mode bit=0), privileged instructions (`cli`, `sti`, `hlt`, `in/out`, `cr3`), traps/interrupts/timer preemption, and MMU/page-table memory isolation.
Alternative (polling vs interrupts on monitors): polling wastes CPU cycles/power and adds up to a full polling-interval delay, whereas hardware interrupts bound alert latency to microseconds.
