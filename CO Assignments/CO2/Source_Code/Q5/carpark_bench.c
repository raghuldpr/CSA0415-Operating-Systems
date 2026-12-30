#define _POSIX_C_SOURCE 200809L
#include <pthread.h>
#include <semaphore.h>
#include <stdatomic.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

#define OPS_PER_THREAD 200000
#define LEVELS 4

static double now_ns(void)
{
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (double)ts.tv_sec * 1e9 + (double)ts.tv_nsec;
}

/* 1. Single global lock */
static pthread_mutex_t global_lock = PTHREAD_MUTEX_INITIALIZER;
static long global_free = 10000000L;

static void *worker_global(void *arg)
{
    (void)arg;
    for (int i = 0; i < OPS_PER_THREAD; i++) {
        pthread_mutex_lock(&global_lock);
        global_free--;
        global_free++;
        pthread_mutex_unlock(&global_lock);
    }
    return NULL;
}

/* 2. Per-level lock (4 levels) */
static pthread_mutex_t level_locks[LEVELS] = {
    PTHREAD_MUTEX_INITIALIZER, PTHREAD_MUTEX_INITIALIZER,
    PTHREAD_MUTEX_INITIALIZER, PTHREAD_MUTEX_INITIALIZER
};
static long level_free[LEVELS] = {2500000L, 2500000L, 2500000L, 2500000L};

static void *worker_level(void *arg)
{
    long id = (long)arg;
    int lvl = (int)(id % LEVELS);
    for (int i = 0; i < OPS_PER_THREAD; i++) {
        pthread_mutex_lock(&level_locks[lvl]);
        level_free[lvl]--;
        level_free[lvl]++;
        pthread_mutex_unlock(&level_locks[lvl]);
    }
    return NULL;
}

/* 3. C11 atomic_fetch_add */
static atomic_long atomic_free = 10000000L;

static void *worker_atomic(void *arg)
{
    (void)arg;
    for (int i = 0; i < OPS_PER_THREAD; i++) {
        atomic_fetch_sub(&atomic_free, 1);
        atomic_fetch_add(&atomic_free, 1);
    }
    return NULL;
}

/* 4. Semaphore vs Monitor entry/exit latency */
static sem_t bench_sem;
static pthread_mutex_t mon_lock = PTHREAD_MUTEX_INITIALIZER;
static pthread_cond_t mon_cond = PTHREAD_COND_INITIALIZER;
static int mon_free = 1000;

static void *worker_sem_entry(void *arg)
{
    (void)arg;
    for (int i = 0; i < OPS_PER_THREAD / 4; i++) {
        sem_wait(&bench_sem);
        sem_post(&bench_sem);
    }
    return NULL;
}

static void *worker_mon_entry(void *arg)
{
    (void)arg;
    for (int i = 0; i < OPS_PER_THREAD / 4; i++) {
        pthread_mutex_lock(&mon_lock);
        while (mon_free == 0) pthread_cond_wait(&mon_cond, &mon_lock);
        mon_free--;
        pthread_mutex_unlock(&mon_lock);

        pthread_mutex_lock(&mon_lock);
        mon_free++;
        pthread_cond_signal(&mon_cond);
        pthread_mutex_unlock(&mon_lock);
    }
    return NULL;
}

static double run_threads(int n, void *(*fn)(void *), int ops_each)
{
    pthread_t *t = malloc((size_t)n * sizeof(pthread_t));
    double t0 = now_ns();
    for (long i = 0; i < n; i++) pthread_create(&t[i], NULL, fn, (void *)i);
    for (int i = 0; i < n; i++) pthread_join(t[i], NULL);
    double dt = now_ns() - t0;
    free(t);
    (void)ops_each;
    return dt;
}

int main(void)
{
    int counts[] = {1, 4, 16};
    printf("=== Deployment Throughput: Global Lock vs Per-Level Lock vs Atomic ===\n");
    printf("%-8s %14s %14s %14s\n", "Threads", "Global (Mop/s)", "Level (Mop/s)", "Atomic (Mop/s)");
    for (int i = 0; i < 3; i++) {
        int n = counts[i];
        double total_ops = (double)n * OPS_PER_THREAD;
        double tg = run_threads(n, worker_global, OPS_PER_THREAD) / 1e9;
        double tl = run_threads(n, worker_level, OPS_PER_THREAD) / 1e9;
        double ta = run_threads(n, worker_atomic, OPS_PER_THREAD) / 1e9;
        printf("%-8d %14.2f %14.2f %14.2f\n",
               n, (total_ops / tg) / 1e6, (total_ops / tl) / 1e6, (total_ops / ta) / 1e6);
    }

    printf("\n=== Entry+Exit Latency: Counting Semaphore vs Monitor (Condvar) ===\n");
    printf("%-8s %18s %18s\n", "Threads", "Semaphore (ns/op)", "Monitor (ns/op)");
    sem_init(&bench_sem, 0, 1000);
    for (int i = 0; i < 3; i++) {
        int n = counts[i];
        double total_ops = (double)n * (OPS_PER_THREAD / 4);
        double ts = run_threads(n, worker_sem_entry, OPS_PER_THREAD / 4);
        double tm = run_threads(n, worker_mon_entry, OPS_PER_THREAD / 4);
        printf("%-8d %18.1f %18.1f\n", n, ts / total_ops, tm / total_ops);
    }
    sem_destroy(&bench_sem);
    return 0;
}
