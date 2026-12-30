#define _POSIX_C_SOURCE 200809L
#include <math.h>
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

#define TILES 256
#define COUNTER_THREADS 4
#define COUNTER_ITERS 1000000

static long work_iters = 0;
static pthread_mutex_t q_lock = PTHREAD_MUTEX_INITIALIZER;
static int next_tile = 0;
static double tile_checksums[TILES];

static volatile long unprotected_tiles = 0;

static double now_ms(void)
{
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (double)ts.tv_sec * 1000.0 + (double)ts.tv_nsec / 1e6;
}

static void process_tile(int tile_id)
{
    volatile double acc = (double)(tile_id + 1) * 0.001;
    for (long i = 0; i < work_iters; i++) {
        acc = acc * 1.0000001 + 0.0000003;
        if (acc > 1e6) acc -= 1e6;
    }
    tile_checksums[tile_id] = acc;
}

static void calibrate_20ms(void)
{
    long probe = 2000000L;
    work_iters = probe;
    double t0 = now_ms();
    process_tile(0);
    double dt = now_ms() - t0;
    if (dt < 0.5) dt = 0.5;
    work_iters = (long)((double)probe * (20.0 / dt));
    t0 = now_ms();
    process_tile(0);
    dt = now_ms() - t0;
    printf("Calibrated tile workload: %ld iterations -> %.2f ms per tile\n", work_iters, dt);
}

static void *pool_worker(void *arg)
{
    (void)arg;
    while (1) {
        pthread_mutex_lock(&q_lock);
        int t = next_tile++;
        pthread_mutex_unlock(&q_lock);
        if (t >= TILES) break;
        process_tile(t);
    }
    return NULL;
}

static void *one_per_tile_worker(void *arg)
{
    int t = (int)(long)arg;
    process_tile(t);
    return NULL;
}

static double run_pool(int nthreads)
{
    next_tile = 0;
    pthread_t *tid = malloc((size_t)nthreads * sizeof(pthread_t));
    double t0 = now_ms();
    for (int i = 0; i < nthreads; i++) {
        pthread_create(&tid[i], NULL, pool_worker, NULL);
    }
    for (int i = 0; i < nthreads; i++) {
        pthread_join(tid[i], NULL);
    }
    double dt = now_ms() - t0;
    free(tid);
    return dt;
}

static double run_256_threads(void)
{
    pthread_t tid[TILES];
    double t0 = now_ms();
    for (long i = 0; i < TILES; i++) {
        pthread_create(&tid[i], NULL, one_per_tile_worker, (void *)i);
    }
    for (int i = 0; i < TILES; i++) {
        pthread_join(tid[i], NULL);
    }
    return now_ms() - t0;
}

static void *counter_race_worker(void *arg)
{
    (void)arg;
    for (int i = 0; i < COUNTER_ITERS; i++) {
        unprotected_tiles++;
    }
    return NULL;
}

int main(void)
{
    calibrate_20ms();

    int configs[] = {1, 2, 4, 8, 16};
    double t1 = 0.0;
    printf("\n=== Weather-Radar 256-Tile Thread Pool Benchmark ===\n");
    printf("%-18s %12s %10s\n", "Configuration", "Time (ms)", "Speed-up");
    for (int i = 0; i < 5; i++) {
        int n = configs[i];
        double dt = run_pool(n);
        if (n == 1) t1 = dt;
        char lbl[32];
        snprintf(lbl, sizeof lbl, "Pool (%d thread%s)", n, n == 1 ? "" : "s");
        printf("%-18s %12.2f %9.2fx\n", lbl, dt, t1 / dt);
    }
    double dt256 = run_256_threads();
    printf("%-18s %12.2f %9.2fx\n", "256 threads (1/tile)", dt256, t1 / dt256);

    printf("\n=== Unprotected Shared Counter Race (4 threads x 1,000,000) ===\n");
    for (int run = 1; run <= 5; run++) {
        unprotected_tiles = 0;
        pthread_t ctid[COUNTER_THREADS];
        for (int i = 0; i < COUNTER_THREADS; i++) {
            pthread_create(&ctid[i], NULL, counter_race_worker, NULL);
        }
        for (int i = 0; i < COUNTER_THREADS; i++) {
            pthread_join(ctid[i], NULL);
        }
        long exp = (long)COUNTER_THREADS * COUNTER_ITERS;
        printf("Run %d: observed = %ld, expected = %ld, lost = %ld\n",
               run, unprotected_tiles, exp, exp - unprotected_tiles);
    }
    return 0;
}
