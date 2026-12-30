#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define M_RES 5

static double now_us(void)
{
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (double)ts.tv_sec * 1e6 + (double)ts.tv_nsec / 1e3;
}

static int detect_dynamic(int n, int m, const int *avail, const int *alloc, const int *req)
{
    int work[M_RES];
    int *finish = calloc((size_t)n, sizeof(int));
    memcpy(work, avail, (size_t)m * sizeof(int));
    for (int p = 0; p < n; p++) {
        finish[p] = 1;
        for (int r = 0; r < m; r++) {
            if (alloc[p * m + r] != 0) { finish[p] = 0; break; }
        }
    }
    int found = 1;
    while (found) {
        found = 0;
        for (int p = 0; p < n; p++) {
            if (finish[p]) continue;
            int ok = 1;
            for (int r = 0; r < m; r++) {
                if (req[p * m + r] > work[r]) { ok = 0; break; }
            }
            if (ok) {
                for (int r = 0; r < m; r++) work[r] += alloc[p * m + r];
                finish[p] = 1;
                found = 1;
            }
        }
    }
    int nd = 0;
    for (int p = 0; p < n; p++) if (!finish[p]) nd++;
    free(finish);
    return nd;
}

static void bench_n(int n, int trials)
{
    int avail[M_RES];
    int *alloc = malloc((size_t)(n * M_RES) * sizeof(int));
    int *req   = malloc((size_t)(n * M_RES) * sizeof(int));

    srand(42 + (unsigned)n);
    for (int r = 0; r < M_RES; r++) avail[r] = 5;
    for (int p = 0; p < n; p++) {
        for (int r = 0; r < M_RES; r++) {
            alloc[p * M_RES + r] = rand() % 4;
            /* Small requests so many rounds of the while-loop execute (near worst-case) */
            req[p * M_RES + r]   = (p == n - 1) ? 0 : (rand() % 4);
        }
    }

    double t0 = now_us();
    volatile int sink = 0;
    for (int t = 0; t < trials; t++) {
        sink += detect_dynamic(n, M_RES, avail, alloc, req);
    }
    double dt_rand = (now_us() - t0) / trials;

    /* Worst-case O(m * n^2) chain: only 1 process finishes per outer pass */
    memset(avail, 0, sizeof avail);
    for (int p = 0; p < n; p++) {
        for (int r = 0; r < M_RES; r++) {
            alloc[p * M_RES + r] = 1;
            req[p * M_RES + r] = (p == n - 1) ? 0 : (n - 1 - p);
        }
    }
    t0 = now_us();
    int wc_trials = trials > 10 ? trials / 5 : trials;
    for (int t = 0; t < wc_trials; t++) {
        sink += detect_dynamic(n, M_RES, avail, alloc, req);
    }
    double dt_wc = (now_us() - t0) / wc_trials;
    (void)sink;

    /* Frequency comparison (using worst-case): 1,000 requests/min vs 1/min */
    double per_req_ms_min = (dt_wc * 1000.0) / 1000.0; /* 1000 requests/min */
    double per_min_ms_min = dt_wc / 1000.0;            /* 1 run/min */
    printf("n=%4d, m=%d | rand=%7.2f us | worst-case=%9.2f us | 1000 req/min=%8.2f ms/min | 1/min=%7.4f ms/min\n",
           n, M_RES, dt_rand, dt_wc, per_req_ms_min, per_min_ms_min);

    free(alloc);
    free(req);
}

int main(void)
{
    printf("=== Deadlock Detection Scaling Benchmark (m = 5 resource types) ===\n");
    bench_n(10, 5000);
    bench_n(100, 500);
    bench_n(1000, 20);
    return 0;
}
