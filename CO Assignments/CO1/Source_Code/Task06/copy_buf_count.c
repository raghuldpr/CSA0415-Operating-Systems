#define _POSIX_C_SOURCE 200809L
/* Reconstructed C11 starter + completed TODO 1 for Task 6 (PDF box was blank). */
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

static int copy_with_buf(const char *src, const char *dst, int buf_size) {
    char *buf = malloc((size_t)buf_size);
    int in_fd = open(src, O_RDONLY);
    int out_fd = open(dst, O_CREAT | O_WRONLY | O_TRUNC, 0644);
    if (!buf || in_fd < 0 || out_fd < 0) {
        perror("open/malloc");
        if (in_fd >= 0) close(in_fd);
        if (out_fd >= 0) close(out_fd);
        free(buf);
        return -1;
    }

    int read_calls = 0;
    ssize_t n;
    /* TODO 1: Copy using read() and write() system calls and count every read() */
    while ((n = read(in_fd, buf, (size_t)buf_size)) > 0) {
        read_calls++;
        ssize_t written = 0;
        while (written < n) {
            ssize_t w = write(out_fd, buf + written, (size_t)(n - written));
            if (w <= 0) { perror("write"); close(in_fd); close(out_fd); free(buf); return -1; }
            written += w;
        }
    }
    read_calls++; /* Final read() returning 0 on EOF */

    close(in_fd);
    close(out_fd);
    free(buf);
    return read_calls;
}

int main(int argc, char **argv) {
    const char *src = (argc > 1) ? argv[1] : "sample_10000.txt";
    const char *dst = "/tmp/task06_copy_out.tmp";
    int sizes[3] = {1, 512, 4096};
    int start = 0, end = 3;
    if (argc > 2) {
        int only = atoi(argv[2]);
        for (int i = 0; i < 3; i++)
            if (sizes[i] == only) { start = i; end = i + 1; }
    }
    for (int i = start; i < end; i++) {
        int calls = copy_with_buf(src, dst, sizes[i]);
        if (calls < 0) return 1;
        printf("buffer %4d bytes: %5d read() calls\n", sizes[i], calls);
    }
    return 0;
}
