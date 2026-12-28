#define _POSIX_C_SOURCE 200809L
#include <spawn.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <time.h>
#include <unistd.h>

extern char **environ;

static double elapsed_ms(struct timespec a, struct timespec b) {
    return (double)(b.tv_sec - a.tv_sec) * 1000.0 +
           (double)(b.tv_nsec - a.tv_nsec) / 1e6;
}

int main(void) {
    const int N = 1000;
    char *argv[] = {"/bin/true", NULL};
    struct timespec t0, t1;

    /* 1. fork() + execve() */
    clock_gettime(CLOCK_MONOTONIC, &t0);
    for (int i = 0; i < N; i++) {
        pid_t pid = fork();
        if (pid < 0) { perror("fork"); return 1; }
        if (pid == 0) {
            execve("/bin/true", argv, environ);
            _exit(127);
        }
        int status = 0;
        waitpid(pid, &status, 0);
    }
    clock_gettime(CLOCK_MONOTONIC, &t1);
    double fork_exec_ms = elapsed_ms(t0, t1);

    /* 2. posix_spawn() */
    clock_gettime(CLOCK_MONOTONIC, &t0);
    for (int i = 0; i < N; i++) {
        pid_t pid;
        if (posix_spawn(&pid, "/bin/true", NULL, NULL, argv, environ) != 0) {
            perror("posix_spawn");
            return 1;
        }
        int status = 0;
        waitpid(pid, &status, 0);
    }
    clock_gettime(CLOCK_MONOTONIC, &t1);
    double spawn_ms = elapsed_ms(t0, t1);

    printf("N=%d /bin/true launches:\n", N);
    printf("  fork()+execve(): %.3f ms (%.3f ms/cmd)\n", fork_exec_ms, fork_exec_ms / N);
    printf("  posix_spawn():   %.3f ms (%.3f ms/cmd)\n", spawn_ms, spawn_ms / N);
    return 0;
}
