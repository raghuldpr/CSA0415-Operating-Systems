#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <string.h>
#include <ctype.h>
#include <unistd.h>
#include <sys/wait.h>

/* Demonstrates deadlock when parent omits close(down[1]). */
int main(void)
{
    int down[2], up[2];
    if (pipe(down) == -1 || pipe(up) == -1) { perror("pipe"); return 1; }
    pid_t pid = fork();
    if (pid == 0) {
        close(down[1]);
        close(up[0]);
        char buf[64];
        ssize_t n;
        while ((n = read(down[0], buf, sizeof buf)) > 0) {
            for (ssize_t i = 0; i < n; i++) {
                buf[i] = (char)toupper((unsigned char)buf[i]);
            }
            if (write(up[1], buf, (size_t)n) < 0) break;
        }
        close(down[0]);
        close(up[1]);
        _exit(0);
    }
    close(down[0]);
    close(up[1]);
    const char *order = "order 101: 2 pizza, 1 salad";
    if (write(down[1], order, strlen(order)) < 0) perror("write");
    /* Intentionally omitted: close(down[1]); */
    printf("Parent waiting for EOF on up[0] without closing down[1]...\n");
    fflush(stdout);
    char reply[64];
    size_t len = 0;
    while (len < sizeof reply - 1) {
        ssize_t n = read(up[0], reply + len, sizeof reply - 1 - len);
        if (n <= 0) break;
        len += (size_t)n;
    }
    reply[len] = '\0';
    printf("kitchen display: %s\n", reply);
    close(up[0]);
    waitpid(pid, NULL, 0);
    return 0;
}
