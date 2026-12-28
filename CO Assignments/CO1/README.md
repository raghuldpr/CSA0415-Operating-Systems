# CSA04 / CSA0415 — Operating Systems (CO1 Assignment)

- **Student Name:** D Raghul
- **Register / Roll Number:** `192511115`
- **Department / Year:** Computer Science and Engineering (CSE) — Second Year
- **Assignment Title:** Evaluate and Justify the Operating-System Design of a Smart Hospital (Total Marks: 50, Bloom's Level: K5 – Evaluate)
- **OS & Kernel:** Ubuntu 24.04.5 LTS (`x86_64`)
- **Compiler:** `gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0`
- **Tracing / Timing Tools:** `strace 6.8`, `bash` `time` / `clock_gettime(CLOCK_MONOTONIC)` / `getrusage()`

## Deliverables

| File | Description |
|---|---|
| `OS_CO1_Assignment.pdf` | Completed assignment report (Colourful Academic digital edition) |
| `OS_CO1_Assignment_Monochrome.pdf` | Completed assignment report (Print-ready strict monochrome edition) |
| `Source_Code/` | Executed C11 and Python programs for Tasks 5, 6, 7, 9, and 10 |
| `Outputs/` | Verbatim captured program, `strace`, `time`, and calculation outputs |

## Compilation & Execution Instructions

```bash
# Task 5: System calls & stdio vs raw read() strace comparison
gcc -std=c11 -Wall -Wextra -O2 Source_Code/Task05/syscall_demo.c -o /tmp/syscall_demo
strace -e trace=openat,read,write,close,getpid /tmp/syscall_demo
strace -c /tmp/syscall_demo

gcc -std=c11 -Wall -Wextra -O2 Source_Code/Task05/stdio_compare.c -o /tmp/stdio_compare
strace -c /tmp/stdio_compare stdio /tmp/sample_64k.bin
strace -c /tmp/stdio_compare raw /tmp/sample_64k.bin

# Task 6: Reconstructed TODO 1 read()/write() buffer counter & 1 MB backup benchmark
gcc -std=c11 -Wall -Wextra -O2 Source_Code/Task06/copy_buf_count.c -o /tmp/copy_buf_count
/tmp/copy_buf_count Source_Code/Task06/sample_10000.txt
strace -c /tmp/copy_buf_count Source_Code/Task06/sample_10000.txt 1

gcc -std=c11 -Wall -Wextra -O2 Source_Code/Task06/copy_bench.c -o /tmp/copy_bench
/tmp/copy_bench raw /tmp/backup_1mb.bin 65536

# Task 7: Reconstructed TODO 1 mini-shell & fflush/exit redirect experiment + posix_spawn
gcc -std=c11 -Wall -Wextra -O2 Source_Code/Task07/mini_shell.c -o /tmp/mini_shell
/tmp/mini_shell
gcc -std=c11 -Wall -Wextra -O2 Source_Code/Task07/mini_shell_buggy.c -o /tmp/mini_shell_buggy
/tmp/mini_shell_buggy > /tmp/redirected.txt

gcc -std=c11 -Wall -Wextra -O2 Source_Code/Task07/spawn_vs_fork.c -o /tmp/spawn_vs_fork
/tmp/spawn_vs_fork

# Task 9: 500 MB MRI Interrupt-Driven I/O vs DMA verification
python3 Source_Code/Task09/mri_io_calc.py

# Task 10: 1,000 fork() processes vs 1,000 pthread threads benchmark
gcc -std=c11 -Wall -Wextra -pthread -O2 Source_Code/Task10/fork_vs_thread.c -o /tmp/fork_vs_thread
/tmp/fork_vs_thread
```

## Task Results Summary

- **Tasks 1–4:** Ranked hospital environment requirements, justified OS types (Hard RTOS, Handheld, Desktop, Clustered HA, SMP, Distributed), evaluated OS structures (Microkernel QNX vs Modular Monolithic Linux vs Hybrid), and defined service/protection tables.
- **Task 5:** Verified `openat/write/read/close/getpid` syscalls via `strace`; `stdio` reduced 64 KB read syscalls from `1,026` (`raw`) to `18` (`stdio`).
- **Task 6:** Matched expected counts (`10001`, `21`, `4` app `read()` calls; `+1` dynamic linker ELF read in `strace -c`); 64 KB buffer cut 1 MB backup time from `2,741.23 ms` (`1 B`) to `1.47 ms`.
- **Task 7:** Verified `fork()/execlp()/waitpid()` shell output (`0` and `3` exit statuses), reproduced duplicate `stdout` flush when omitting `fflush(stdout)` and using `exit(3)` on file redirection, and benchmarked `posix_spawn()` vs `fork+exec`.
- **Tasks 8–9:** Evaluated CPU privilege modes, interrupts vs polling, memory hierarchy, and quantified 500 MiB MRI interrupt-driven I/O (`131,072,000` IRQs) vs scatter-gather DMA (`1` completion IRQ).
- **Tasks 10–12:** Measured `1,000 fork()` (`400.55 ms`) vs `1,000 pthread` (`105.42 ms`, `3.80x` faster), defended the hospital OS plan, and adapted it (MODIFY) for Day-4 home RTOS monitors + cloud EHR with local hospital failover.
