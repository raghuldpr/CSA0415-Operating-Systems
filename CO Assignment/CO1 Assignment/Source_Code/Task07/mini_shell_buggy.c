#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>

/* Variant of Task 7 to demonstrate stdio buffer duplication when stdout is
 * redirected to a file (fully buffered), fflush(stdout) is removed before the
 * second fork(), and _exit(3) is changed to exit(3).
 */
int main(void) {
    printf("shell: running job 1\n");
    fflush(stdout);

    pid_t p1 = fork();
    if (p1 < 0) { perror("fork job 1"); return 1; }
    if (p1 == 0) {
        execlp("echo", "echo", "42", (char *)NULL);
        perror("execlp");
        _exit(127);
    }
    int status1 = 0;
    waitpid(p1, &status1, 0);
    if (WIFEXITED(status1)) {
        printf("job 1 exit status %d\n", WEXITSTATUS(status1));
    }

    /* BUG: no fflush(stdout) here */
    printf("shell: running job 2\n");

    pid_t p2 = fork();
    if (p2 < 0) { perror("fork job 2"); return 1; }
    if (p2 == 0) {
        /* BUG: exit(3) flushes the inherited stdio buffer! */
        exit(3);
    }
    int status2 = 0;
    waitpid(p2, &status2, 0);
    if (WIFEXITED(status2)) {
        printf("job 2 exit status %d\n", WEXITSTATUS(status2));
    }
    return 0;
}
