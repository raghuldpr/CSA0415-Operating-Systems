# Verify Task 9 calculations for transferring a 500 MB MRI scan
size_mb = 500
size_bytes_dec = 500 * 10**6
size_bytes_bin = 500 * 1024 * 1024

for label, total_bytes in [("500 MB (SI, 5e8 B)", size_bytes_dec), ("500 MiB (524,288,000 B)", size_bytes_bin)]:
    print(f"=== {label} ===")
    for word_bytes in [4, 8]:
        interrupts = total_bytes // word_bytes
        # Assume typical 2 us interrupt entry+ISR+return overhead (illustrative analytical estimate)
        cpu_sec = interrupts * 2e-6
        print(f"  Interrupt-driven ({word_bytes}-byte word): {interrupts:,} interrupts (~{cpu_sec:.1f} s CPU at 2 us/IRQ)")
    for dma_block in [4096, 65536, 1024*1024]:
        dma_irqs = (total_bytes + dma_block - 1) // dma_block
        print(f"  DMA ({dma_block//1024} KiB block): {dma_irqs:,} interrupts (~{dma_irqs*2e-6:.4f} s CPU at 2 us/IRQ)")
    print(f"  Single-transfer DMA (scatter-gather): 1 completion interrupt (~0.000002 s CPU)")
