#define _POSIX_C_SOURCE 200809L
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

int main(void) {
    const char *path = "/tmp/hospital_vital.dat";
    const char *msg = "BED-104|HR=78bpm|SpO2=98%|BP=118/76\n";
    char buf[128];

    int fd = open(path, O_CREAT | O_WRONLY | O_TRUNC, 0644);
    if (fd < 0) {
        perror("open for write");
        return 1;
    }

    ssize_t written = write(fd, msg, strlen(msg));
    if (written < 0) {
        perror("write");
        close(fd);
        return 1;
    }
    close(fd);

    fd = open(path, O_RDONLY);
    if (fd < 0) {
        perror("open for read");
        return 1;
    }

    ssize_t nread = read(fd, buf, sizeof(buf) - 1);
    if (nread < 0) {
        perror("read");
        close(fd);
        return 1;
    }
    buf[nread] = '\0';
    close(fd);

    printf("PID=%d wrote=%zd read=%zd payload=%s", (int)getpid(), written, nread, buf);
    return 0;
}
