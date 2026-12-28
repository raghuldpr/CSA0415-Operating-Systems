#!/usr/bin/env python3
"""Verify MRI 500 MB transfer: Interrupt-Driven I/O vs DMA calculations (Task 9)."""

SIZE_MIB = 500
BYTES_BIN = SIZE_MIB * 1024 * 1024      # 524,288,000 bytes (500 MiB)
BYTES_DEC = SIZE_MIB * 1000 * 1000      # 500,000,000 bytes (500 MB decimal)

ISR_US = 2.0        # Typical lightweight interrupt handler cost (2 microseconds)
DMA_BLOCK_BYTES = 4096

print("=== Task 9: 500 MB MRI Scan I/O Analysis ===")
for label, total_bytes in [("500 MiB (524,288,000 B)", BYTES_BIN), ("500 MB decimal (500,000,000 B)", BYTES_DEC)]:
    irq_4b = total_bytes // 4
    irq_8b = total_bytes // 8
    cpu_4b_sec = (irq_4b * ISR_US) / 1e6
    cpu_8b_sec = (irq_8b * ISR_US) / 1e6
    dma_single = 1
    dma_sg_blocks = total_bytes // DMA_BLOCK_BYTES
    print(f"\n[{label}]")
    print(f"  Interrupt-driven (1 IRQ / 4B word): {irq_4b:,} interrupts | CPU time @ {ISR_US} us/IRQ = {cpu_4b_sec:.2f} s")
    print(f"  Interrupt-driven (1 IRQ / 8B word): {irq_8b:,} interrupts | CPU time @ {ISR_US} us/IRQ = {cpu_8b_sec:.2f} s")
    print(f"  DMA (contiguous ring transfer):     {dma_single} completion interrupt | CPU time @ {ISR_US} us = {ISR_US:.2f} us")
    print(f"  DMA (4 KB page scatter-gather):     {dma_sg_blocks:,} descriptors (still 1 completion IRQ at end)")
