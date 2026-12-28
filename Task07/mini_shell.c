#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>

/* Reconstructed starter program for Task 7 (PDF code box was blank).
 * Simulates a minimal command shell running two jobs with fork(), execlp(),
 * and waitpid().
 */
int main(void) {
    /* Job 1: run /bin/echo 42 */
    printf("shell: running job 1\n");
    fflush(stdout);

    /* TODO 1 (Job 1): fork, execlp("echo", "echo", "42", NULL), waitpid */
    pid_t p1 = fork();
    if (p1 < 0) {
        perror("fork job 1");
        return 1;
    } else if (p1 == 0) {
        execlp("echo", "echo", "42", (char *)NULL);
        perror("execlp");
        _exit(127);
    }
    int status1 = 0;
    if (waitpid(p1, &status1, 0) < 0) {
        perror("waitpid job 1");
        return 1;
    }
    if (WIFEXITED(status1)) {
        printf("job 1 exit status %d\n", WEXITSTATUS(status1));
    }

    /* Job 2: child exits with status 3 */
    printf("shell: running job 2\n");
    fflush(stdout);

    /* TODO 1 (Job 2): fork, exit with 3, waitpid */
    pid_t p2 = fork();
    if (p2 < 0) {
        perror("fork job 2");
        return 1;
    } else if (p2 == 0) {
        _exit(3);
    }
    int status2 = 0;
    if (waitpid(p2, &status2, 0) < 0) {
        perror("waitpid job 2");
        return 1;
    }
    if (WIFEXITED(status2)) {
        printf("job 2 exit status %d\n", WEXITSTATUS(status2));
    }

    return 0;
}
