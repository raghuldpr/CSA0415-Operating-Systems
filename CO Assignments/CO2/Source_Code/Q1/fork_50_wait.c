#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <stdlib.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <unistd.h>

#define NUM_CHILDREN 50

int main(void)
{
    pid_t pids[NUM_CHILDREN];
    printf("Parent PID: %d — forking %d children (each sleeps 30 s)\n",
           (int)getpid(), NUM_CHILDREN);
    fflush(stdout);

    for (int i = 0; i < NUM_CHILDREN; i++) {
        pid_t pid = fork();
        if (pid < 0) {
            perror("fork");
            return 1;
        }
        if (pid == 0) {
            sleep(30);
            _exit(i + 1);
        }
        pids[i] = pid;
    }

    printf("First 3 child PIDs: %d, %d, %d\n",
           (int)pids[0], (int)pids[1], (int)pids[2]);
    fflush(stdout);

    int reaped = 0;
    for (int i = 0; i < NUM_CHILDREN; i++) {
        int status = 0;
        pid_t w = waitpid(pids[i], &status, 0);
        if (w > 0 && WIFEXITED(status)) {
            reaped++;
            if (i < 5 || i >= NUM_CHILDREN - 2) {
                printf("Reaped child #%d (PID %d) -> exit status %d\n",
                       i + 1, (int)w, WEXITSTATUS(status));
            } else if (i == 5) {
                printf("... (middle children reaped) ...\n");
            }
        }
    }
    printf("Total children reaped: %d/%d\n", reaped, NUM_CHILDREN);
    return 0;
}
