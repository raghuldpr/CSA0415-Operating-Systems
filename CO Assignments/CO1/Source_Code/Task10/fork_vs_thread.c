#define _POSIX_C_SOURCE 200809L
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/resource.h>
#include <sys/wait.h>
#include <time.h>
#include <unistd.h>

static double elapsed_ms(struct timespec a, struct timespec b) {
    return (b.tv_sec - a.tv_sec) * 1000.0 + (b.tv_nsec - a.tv_nsec) / 1e6;
}

static void *thread_worker(void *arg) {
    (void)arg;
    return NULL;
}

int main(void) {
    const int N = 1000;
    struct timespec t0, t1;
    struct rusage ru_before, ru_after, ru_child_before, ru_child_after;

    /* 1. 1,000 processes with fork() */
    getrusage(RUSAGE_SELF, &ru_before);
    getrusage(RUSAGE_CHILDREN, &ru_child_before);
    clock_gettime(CLOCK_MONOTONIC, &t0);

    for (int i = 0; i < N; i++) {
        pid_t pid = fork();
        if (pid < 0) {
            perror("fork");
            return 1;
        }
        if (pid == 0) {
            _exit(0);
        }
        waitpid(pid, NULL, 0);
    }

    clock_gettime(CLOCK_MONOTONIC, &t1);
    getrusage(RUSAGE_SELF, &ru_after);
    getrusage(RUSAGE_CHILDREN, &ru_child_after);

    double fork_wall = elapsed_ms(t0, t1);
    double fork_user = ((ru_after.ru_utime.tv_sec - ru_before.ru_utime.tv_sec) +
                        (ru_child_after.ru_utime.tv_sec - ru_child_before.ru_utime.tv_sec)) * 1000.0 +
                       ((ru_after.ru_utime.tv_usec - ru_before.ru_utime.tv_usec) +
                        (ru_child_after.ru_utime.tv_usec - ru_child_before.ru_utime.tv_usec)) / 1000.0;
    double fork_sys = ((ru_after.ru_stime.tv_sec - ru_before.ru_stime.tv_sec) +
                       (ru_child_after.ru_stime.tv_sec - ru_child_before.ru_stime.tv_sec)) * 1000.0 +
                      ((ru_after.ru_stime.tv_usec - ru_before.ru_stime.tv_usec) +
                       (ru_child_after.ru_stime.tv_usec - ru_child_before.ru_stime.tv_usec)) / 1000.0;

    /* 2. 1,000 threads with pthread_create() */
    pthread_t th;
    getrusage(RUSAGE_SELF, &ru_before);
    clock_gettime(CLOCK_MONOTONIC, &t0);

    for (int i = 0; i < N; i++) {
        if (pthread_create(&th, NULL, thread_worker, NULL) != 0) {
            perror("pthread_create");
            return 1;
        }
        pthread_join(th, NULL);
    }

    clock_gettime(CLOCK_MONOTONIC, &t1);
    getrusage(RUSAGE_SELF, &ru_after);

    double thread_wall = elapsed_ms(t0, t1);
    double thread_user = (ru_after.ru_utime.tv_sec - ru_before.ru_utime.tv_sec) * 1000.0 +
                         (ru_after.ru_utime.tv_usec - ru_before.ru_utime.tv_usec) / 1000.0;
    double thread_sys = (ru_after.ru_stime.tv_sec - ru_before.ru_stime.tv_sec) * 1000.0 +
                        (ru_after.ru_stime.tv_usec - ru_before.ru_stime.tv_usec) / 1000.0;

    printf("1000 fork()   processes: wall=%7.2f ms | user=%6.2f ms | sys=%6.2f ms | per_op=%.3f ms\n",
           fork_wall, fork_user, fork_sys, fork_wall / N);
    printf("1000 pthreads threads:   wall=%7.2f ms | user=%6.2f ms | sys=%6.2f ms | per_op=%.3f ms\n",
           thread_wall, thread_user, thread_sys, thread_wall / N);
    printf("Speedup (fork / pthread wall): %.2fx\n", fork_wall / thread_wall);
    return 0;
}
