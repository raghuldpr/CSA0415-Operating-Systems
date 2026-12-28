#define _POSIX_C_SOURCE 200809L
/* Reconstructed C11 starter + completed TODO 1 for Task 7 (PDF box was blank). */
#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void) {
    int status;
    pid_t pid;

    /* Job 1: run echo 42 via fork() + execlp() + waitpid() */
    printf("shell: running job 1\n");
    fflush(stdout);
    /* TODO 1 (Job 1): fork, execlp("echo", ...), and waitpid */
    pid = fork();
    if (pid == 0) {
        execlp("echo", "echo", "42", (char *)NULL);
        _exit(127);
    }
    waitpid(pid, &status, 0);
    if (WIFEXITED(status)) {
        printf("job 1 exit status %d\n", WEXITSTATUS(status));
    }

    /* Job 2: child exits with status 3 */
    printf("shell: running job 2\n");
    fflush(stdout);
    /* TODO 1 (Job 2): fork, _exit(3), and waitpid */
    pid = fork();
    if (pid == 0) {
        _exit(3);
    }
    waitpid(pid, &status, 0);
    if (WIFEXITED(status)) {
        printf("job 2 exit status %d\n", WEXITSTATUS(status));
    }

    return 0;
}
