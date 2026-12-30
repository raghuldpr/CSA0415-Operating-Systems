#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <time.h>
#include <unistd.h>
#include <sys/wait.h>

#define ITERS 50000

static double elapsed_ns(struct timespec a, struct timespec b)
{
    return (double)(b.tv_sec - a.tv_sec) * 1e9 + (double)(b.tv_nsec - a.tv_nsec);
}

int main(void)
{
    int p2c[2], c2p[2];
    if (pipe(p2c) < 0 || pipe(c2p) < 0) {
        perror("pipe");
        return 1;
    }
    pid_t pid = fork();
    if (pid == 0) {
        close(p2c[1]);
        close(c2p[0]);
        char b;
        for (int i = 0; i < ITERS; i++) {
            if (read(p2c[0], &b, 1) != 1) break;
            if (write(c2p[1], &b, 1) != 1) break;
        }
        close(p2c[0]);
        close(c2p[1]);
        _exit(0);
    }
    close(p2c[0]);
    close(c2p[1]);

    char b = 'x';
    struct timespec t0, t1;
    clock_gettime(CLOCK_MONOTONIC, &t0);
    for (int i = 0; i < ITERS; i++) {
        if (write(p2c[1], &b, 1) != 1) break;
        if (read(c2p[0], &b, 1) != 1) break;
    }
    clock_gettime(CLOCK_MONOTONIC, &t1);
    close(p2c[1]);
    close(c2p[0]);
    waitpid(pid, NULL, 0);

    double total_ns = elapsed_ns(t0, t1);
    double rtt_us = (total_ns / ITERS) / 1000.0;
    double one_way_us = rtt_us / 2.0;
    printf("Ping-pong iterations: %d\n", ITERS);
    printf("Average round-trip (2 context switches + 2 pipe syscalls): %.2f us\n", rtt_us);
    printf("Estimated single process context switch + pipe overhead: %.2f us\n", one_way_us);
    return 0;
}
