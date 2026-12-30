# CSA04 / CSA0415 — Operating Systems (Assignment 2 – CO2)

- **Student Name:** D Raghul
- **Register / Roll Number:** `192511115`
- **Department / Year:** Computer Science and Engineering (CSE) — Second Year
- **OS & Kernel:** Ubuntu 24.04.5 LTS (`x86_64`)
- **Compiler:** `gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0`
- **Compile Command:** `gcc -std=c11 -Wall -Wextra -O2 -pthread <source.c> -o <binary>`

## Deliverables

| File / Folder | Description |
|---|---|
| `OS_CO2_Assignment.pdf` | Completed assignment report preserving all original questions verbatim |
| `Source_Code/Q1..Q6/` | Executed C11 programs and benchmarks for Q1–Q6 |
| `Outputs/Q1..Q6/` | Verbatim captured program, `ps`, `/proc`, and benchmark outputs |

## Compilation & Execution Steps

```bash
# Q1: 50 forked children, zombie state, ulimit & context-switch latency
gcc -std=c11 -Wall -Wextra -O2 Source_Code/Q1/fork_50_wait.c -o /tmp/fork_50_wait && /tmp/fork_50_wait
gcc -std=c11 -Wall -Wextra -O2 Source_Code/Q1/fork_50_zombie.c -o /tmp/fork_50_zombie && /tmp/fork_50_zombie
gcc -std=c11 -Wall -Wextra -O2 Source_Code/Q1/ctx_switch_bench.c -o /tmp/ctx_switch_bench && /tmp/ctx_switch_bench

# Q2: SRTF TODO + Smartphone 5-job scheduler evaluator
gcc -std=c11 -Wall -Wextra -O2 Source_Code/Q2/srtf_todo.c -o /tmp/srtf_todo && /tmp/srtf_todo
gcc -std=c11 -Wall -Wextra -O2 Source_Code/Q2/srtf_smartphone.c -o /tmp/srtf_smartphone && /tmp/srtf_smartphone
gcc -std=c11 -Wall -Wextra -O2 Source_Code/Q2/scheduler_eval.c -o /tmp/scheduler_eval && /tmp/scheduler_eval

# Q3: 4-thread array sum TODO, 20-run race demo, 256-tile radar benchmark
gcc -std=c11 -Wall -Wextra -O2 -pthread Source_Code/Q3/array_sum_todo.c -o /tmp/array_sum_todo && /tmp/array_sum_todo
gcc -std=c11 -Wall -Wextra -O2 -pthread Source_Code/Q3/array_sum_race.c -o /tmp/array_sum_race && /tmp/array_sum_race
gcc -std=c11 -Wall -Wextra -O2 -pthread Source_Code/Q3/radar_tiles.c -o /tmp/radar_tiles -lm && /tmp/radar_tiles

# Q4: Two-pipe uppercase TODO, deadlock demo, Pipe vs POSIX SHM benchmark
gcc -std=c11 -Wall -Wextra -O2 Source_Code/Q4/pipe_order_todo.c -o /tmp/pipe_order_todo && /tmp/pipe_order_todo
gcc -std=c11 -Wall -Wextra -O2 Source_Code/Q4/pipe_order_hang.c -o /tmp/pipe_order_hang && timeout 2s /tmp/pipe_order_hang
gcc -std=c11 -Wall -Wextra -O2 -pthread Source_Code/Q4/ipc_benchmark.c -o /tmp/ipc_benchmark -lrt && /tmp/ipc_benchmark

# Q5: Car-park semaphore+mutex TODO, fault injection, lock/monitor benchmarks
gcc -std=c11 -Wall -Wextra -O2 -pthread Source_Code/Q5/carpark_todo.c -o /tmp/carpark_todo && /tmp/carpark_todo
gcc -std=c11 -Wall -Wextra -O2 -pthread Source_Code/Q5/carpark_variants.c -o /tmp/carpark_variants && /tmp/carpark_variants 40 1 1
gcc -std=c11 -Wall -Wextra -O2 -pthread Source_Code/Q5/carpark_bench.c -o /tmp/carpark_bench && /tmp/carpark_bench

# Q6: Deadlock detection TODO + O(m*n^2) scaling benchmark
gcc -std=c11 -Wall -Wextra -O2 Source_Code/Q6/deadlock_detect_todo.c -o /tmp/deadlock_detect_todo && /tmp/deadlock_detect_todo
gcc -std=c11 -Wall -Wextra -O2 Source_Code/Q6/deadlock_scale_bench.c -o /tmp/deadlock_scale_bench && /tmp/deadlock_scale_bench
```

## Summary of Results

- **Q1:** Observed 50 children in `S` state (`VmSize 2692 kB`, `VmRSS 128 kB`) and `Z (<defunct>)` when `wait()` was delayed; measured `ulimit -u = 63992` and `13.44 us` pipe context-switch overhead.
- **Q2:** `srtf_todo` matched expected output (`Avg TAT = 7.00, WT = 3.00`); SRTF achieved best smartphone averages (`TAT = 11.20 ms`, `WT = 5.80 ms`, `RT = 2.40 ms`).
- **Q3:** `array_sum_todo` output `500500`; 256-tile pool scaled to `4.08x` at 4 threads (`nproc = 4`) and plateaued; unprotected counter lost ~72% of updates.
- **Q4:** `pipe_order_todo` output `ORDER 101: 2 PIZZA, 1 SALAD`; omitting `close(down[1])` deadlocked; SHM beat pipe at 1 MB (`0.95 ms` vs `1.28 ms`).
- **Q5:** `carpark_todo` passed 100/100 runs (`cars served: 8, limit respected: yes`); removing semaphore pushed `peak` to `40`; per-level locking scaled best at 16 threads (`47.84 Mop/s`).
- **Q6:** `deadlock_detect_todo` matched both states; worst-case detection scaled quadratically (`0.16 us -> 7.31 us -> 434.53 us` for `n = 10, 100, 1000`).
