# Operating Systems — CO1 Assignment

**Assignment Title:** Evaluate and Justify the Operating-System Design of a Smart Hospital  
**Course / Subject:** CSA04 – Operating Systems  
**Student Name:** D Raghul  
**Register Number:** 192511115  
**GitHub Repository:** https://github.com/raghuldpr/CSA0415-Operating-Systems  
**Submission Date:** 28 December 2026  

## Execution Environment
- **Linux Distribution:** Ubuntu 24.04.5 LTS (`x86_64`, kernel `6.18.65`)
- **Compiler:** `gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0`
- **Tracing & Timing Tools:** `strace 6.8`, GNU `/usr/bin/time 1.9`, Python `3.12.16`
- **Standard Compile Command:**
  ```bash
  gcc -std=c11 -Wall -Wextra -pthread <source.c> -o <binary>
  # For benchmark programs:
  gcc -std=c11 -Wall -Wextra -pthread -O2 <source.c> -o <binary>
  ```

## Folder Structure & Task Summary
| Folder | Topic | Key Files & Measured Result |
|---|---|---|
| `Task01/` | Requirements of Each Environment | Ranked requirement analysis, conflicts, safety & OS history lessons (`summary.md`) |
| `Task02/` | Types of Operating Systems | OS type selection, SMP vs AMP, failover cluster vs single SMP (`summary.md`) |
| `Task03/` | Operating-System Structures | Monolithic, layered, microkernel, modular, hybrid + diagram (`summary.md`) |
| `Task04/` | Operating-System Services | Inclusion/exclusion table per environment & tablet desktop vs handheld (`summary.md`) |
| `Task05/` | Examine System Calls | `syscall_demo.c`, `stdio_compare.c`, real `strace` logs (`openat`/`read`/`write`/`close`) |
| `Task06/` | Cost of System Calls | `copy_buf_count.c` (10,000 B: **10001 / 21 / 4** `read()` calls), `copy_bench.c` (`rw` vs `mmap`) |
| `Task07/` | Process Control System Calls | `mini_shell.c` (exit 0 & 3), `mini_shell_buggy.c` (duplicate stdout proof), `spawn_vs_fork.c` (1274.1 ms vs 983.3 ms) |
| `Task08/` | CPU States and Protection | Modes, privileged instructions, interrupts vs polling analysis (`summary.md`) |
| `Task09/` | Memory Hierarchy & I/O | `mri_io_calc.py` + verified output (500 MB: 125M IRQs vs 1 scatter-gather DMA IRQ) |
| `Task10/` | Measure and Compare | `fork_vs_thread.c` (1,000 `fork()` **132.1 ms** vs `pthread` **40.8 ms**; `strace -c` on 1 MiB copy) |
| `Task11/` | Final OS Plan | Integrated plan, risks, 3-hospital scale, VM vs physical analysis (`summary.md`) |
| `Task12/` | Day-4 Design Challenge | Home remote monitoring + cloud records: **MODIFY & HYBRIDISE** (`summary.md`) |
| `diagrams/` | Architecture & Benchmark Figures | High-resolution PNG diagrams and measured benchmark charts |

## How to Build and Run Programs
```bash
# Task 05
gcc -std=c11 -Wall -Wextra -pthread Task05/syscall_demo.c -o Task05/syscall_demo
(cd Task05 && strace -e trace=openat,read,write,close ./syscall_demo)

# Task 06 (PDF starter code box was blank; reconstructed C11 implementation)
gcc -std=c11 -Wall -Wextra -pthread Task06/copy_buf_count.c -o Task06/copy_buf_count
python3 -c "open('Task06/sample_10000.txt','wb').write(b'H'*10000)"
(cd Task06 && ./copy_buf_count && strace -c ./copy_buf_count)

# Task 07 (PDF starter code box was blank; reconstructed C11 implementation)
gcc -std=c11 -Wall -Wextra -pthread Task07/mini_shell.c -o Task07/mini_shell
gcc -std=c11 -Wall -Wextra -pthread Task07/mini_shell_buggy.c -o Task07/mini_shell_buggy
(cd Task07 && ./mini_shell && ./mini_shell_buggy > redirected_buggy.txt && cat redirected_buggy.txt)

# Task 09
python3 Task09/mri_io_calc.py

# Task 10
gcc -std=c11 -Wall -Wextra -pthread -O2 Task10/fork_vs_thread.c -o Task10/fork_vs_thread
./Task10/fork_vs_thread fork
./Task10/fork_vs_thread thread
./Task10/fork_vs_thread parallel
```
