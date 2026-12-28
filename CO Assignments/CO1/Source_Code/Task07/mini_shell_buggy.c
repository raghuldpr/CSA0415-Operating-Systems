#define _POSIX_C_SOURCE 200809L
/* Task 7 experiment: second fflush(stdout) removed and _exit(3) changed to exit(3). */
#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void) {
    int status;
    pid_t pid;

    printf("shell: running job 1\n");
    fflush(stdout);
    pid = fork();
    if (pid == 0) {
        execlp("echo", "echo", "42", (char *)NULL);
        _exit(127);
    }
    waitpid(pid, &status, 0);
    if (WIFEXITED(status)) {
        printf("job 1 exit status %d\n", WEXITSTATUS(status));
    }

    printf("shell: running job 2\n");
    /* Second fflush(stdout) intentionally removed here */
    pid = fork();
    if (pid == 0) {
        exit(3); /* exit(3) flushes inherited stdio buffers when redirected to a file */
    }
    waitpid(pid, &status, 0);
    if (WIFEXITED(status)) {
        printf("job 2 exit status %d\n", WEXITSTATUS(status));
    }

    return 0;
}
