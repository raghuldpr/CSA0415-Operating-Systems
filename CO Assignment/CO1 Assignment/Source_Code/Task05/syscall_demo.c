#include <errno.h>
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

int main(void) {
    const char *path = "patient_note.txt";
    const char *msg = "Bed-104: HR=78 bpm, SpO2=98%, Status=NORMAL\n";
    char buf[128];

    int fd = open(path, O_CREAT | O_WRONLY | O_TRUNC, 0644);
    if (fd < 0) {
        perror("open write");
        return 1;
    }
    ssize_t nw = write(fd, msg, strlen(msg));
    if (nw < 0) {
        perror("write");
        close(fd);
        return 1;
    }
    if (close(fd) < 0) {
        perror("close write");
        return 1;
    }

    fd = open(path, O_RDONLY);
    if (fd < 0) {
        perror("open read");
        return 1;
    }
    ssize_t nr = read(fd, buf, sizeof(buf) - 1);
    if (nr < 0) {
        perror("read");
        close(fd);
        return 1;
    }
    buf[nr] = '\0';
    if (close(fd) < 0) {
        perror("close read");
        return 1;
    }

    printf("Read %zd bytes: %s", nr, buf);
    return 0;
}
