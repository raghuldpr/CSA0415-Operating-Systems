#define _POSIX_C_SOURCE 200809L
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/resource.h>
#include <sys/wait.h>
#include <time.h>
#include <unistd.h>

static void *worker(void *arg) {
    (void)arg;
    return NULL;
}

static double elapsed_ms(struct timespec a, struct timespec b) {
    return (double)(b.tv_sec - a.tv_sec) * 1000.0 +
           (double)(b.tv_nsec - a.tv_nsec) / 1e6;
}

static double timeval_ms(struct timeval tv) {
    return (double)tv.tv_sec * 1000.0 + (double)tv.tv_usec / 1000.0;
}

int main(int argc, char *argv[]) {
    const int N = 1000;
    if (argc != 2) {
        fprintf(stderr, "Usage: %s <fork|thread>\n", argv[0]);
        return 1;
    }

    struct rusage ru_before, ru_after;
    struct timespec t0, t1;

    getrusage(RUSAGE_SELF, &ru_before);
    clock_gettime(CLOCK_MONOTONIC, &t0);

    if (argv[1][0] == 'f') {
        for (int i = 0; i < N; i++) {
            pid_t pid = fork();
            if (pid < 0) { perror("fork"); return 1; }
            if (pid == 0) {
                _exit(0);
            }
            int st = 0;
            if (waitpid(pid, &st, 0) < 0) { perror("waitpid"); return 1; }
        }
        clock_gettime(CLOCK_MONOTONIC, &t1);
        getrusage(RUSAGE_SELF, &ru_after);
        printf("mode=fork N=%d wall_ms=%.3f self_user_ms=%.3f self_sys_ms=%.3f maxrss_kb=%ld\n",
               N, elapsed_ms(t0, t1),
               timeval_ms(ru_after.ru_utime) - timeval_ms(ru_before.ru_utime),
               timeval_ms(ru_after.ru_stime) - timeval_ms(ru_before.ru_stime),
               ru_after.ru_maxrss);
    } else if (argv[1][0] == 't') {
        pthread_t th;
        for (int i = 0; i < N; i++) {
            int rc = pthread_create(&th, NULL, worker, NULL);
            if (rc != 0) { fprintf(stderr, "pthread_create failed: %d\n", rc); return 1; }
            pthread_join(th, NULL);
        }
        clock_gettime(CLOCK_MONOTONIC, &t1);
        getrusage(RUSAGE_SELF, &ru_after);
        printf("mode=thread_seq N=%d wall_ms=%.3f self_user_ms=%.3f self_sys_ms=%.3f maxrss_kb=%ld\n",
               N, elapsed_ms(t0, t1),
               timeval_ms(ru_after.ru_utime) - timeval_ms(ru_before.ru_utime),
               timeval_ms(ru_after.ru_stime) - timeval_ms(ru_before.ru_stime),
               ru_after.ru_maxrss);
    } else if (argv[1][0] == 'p') {
        /* Concurrent 1000 threads to measure concurrent RSS memory footprint */
        pthread_t *ths = malloc(sizeof(pthread_t) * (size_t)N);
        for (int i = 0; i < N; i++) {
            if (pthread_create(&ths[i], NULL, worker, NULL) != 0) {
                perror("pthread_create"); return 1;
            }
        }
        for (int i = 0; i < N; i++) {
            pthread_join(ths[i], NULL);
        }
        free(ths);
        clock_gettime(CLOCK_MONOTONIC, &t1);
        getrusage(RUSAGE_SELF, &ru_after);
        printf("mode=thread_batch N=%d wall_ms=%.3f self_user_ms=%.3f self_sys_ms=%.3f maxrss_kb=%ld\n",
               N, elapsed_ms(t0, t1),
               timeval_ms(ru_after.ru_utime) - timeval_ms(ru_before.ru_utime),
               timeval_ms(ru_after.ru_stime) - timeval_ms(ru_before.ru_stime),
               ru_after.ru_maxrss);
    } else {
        fprintf(stderr, "Use fork, thread, or parallel\n");
        return 1;
    }
    return 0;
}
