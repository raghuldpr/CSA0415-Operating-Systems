#define _POSIX_C_SOURCE 200809L
#include <spawn.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <time.h>
#include <unistd.h>

extern char **environ;

static double elapsed_ms(struct timespec a, struct timespec b) {
    return (b.tv_sec - a.tv_sec) * 1000.0 + (b.tv_nsec - a.tv_nsec) / 1e6;
}

int main(void) {
    const int N = 1000;
    struct timespec t0, t1;
    int status;

    clock_gettime(CLOCK_MONOTONIC, &t0);
    for (int i = 0; i < N; i++) {
        pid_t pid = fork();
        if (pid == 0) {
            execl("/bin/true", "true", (char *)NULL);
            _exit(127);
        }
        waitpid(pid, &status, 0);
    }
    clock_gettime(CLOCK_MONOTONIC, &t1);
    double fork_exec_ms = elapsed_ms(t0, t1);

    char *argv[] = {"true", NULL};
    clock_gettime(CLOCK_MONOTONIC, &t0);
    for (int i = 0; i < N; i++) {
        pid_t pid;
        if (posix_spawn(&pid, "/bin/true", NULL, NULL, argv, environ) == 0) {
            waitpid(pid, &status, 0);
        }
    }
    clock_gettime(CLOCK_MONOTONIC, &t1);
    double spawn_ms = elapsed_ms(t0, t1);

    printf("1000 commands fork+exec:   %8.2f ms (%.3f ms/cmd)\n", fork_exec_ms, fork_exec_ms / N);
    printf("1000 commands posix_spawn: %8.2f ms (%.3f ms/cmd)\n", spawn_ms, spawn_ms / N);
    return 0;
}
