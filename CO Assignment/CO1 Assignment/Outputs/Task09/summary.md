# Task 9 — Evaluate the Memory Hierarchy and I/O Systems (4 Marks)
See `mri_io_calc.py`, `mri_io_calc_out.txt`, and `../diagrams/fig_memory_hierarchy.png`.
Verified 500 MB (SI) MRI transfer: 4-byte word interrupt-driven I/O = 125,000,000 interrupts (~250 s CPU at 2 µs/IRQ) vs 64 KiB DMA = 7,630 interrupts (~0.015 s CPU) vs scatter-gather DMA = 1 completion interrupt.
