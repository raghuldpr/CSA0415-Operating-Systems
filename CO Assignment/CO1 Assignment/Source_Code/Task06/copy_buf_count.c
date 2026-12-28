#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

/* Reconstructed starter program for Task 6 (PDF code box was blank).
 * Measures read() system call counts when copying a 10,000-byte file
 * with buffer sizes of 1, 512, and 4096 bytes.
 */
static long copy_with_buffer(const char *src, const char *dst, size_t buf_size) {
    int in_fd = open(src, O_RDONLY);
    if (in_fd < 0) { perror("open src"); return -1; }

    int out_fd = open(dst, O_CREAT | O_WRONLY | O_TRUNC, 0644);
    if (out_fd < 0) { perror("open dst"); close(in_fd); return -1; }

    char *buf = malloc(buf_size);
    if (!buf) { perror("malloc"); close(in_fd); close(out_fd); return -1; }

    long read_calls = 0;
    /* TODO 1: Copy src to dst using read() and write(), counting read() calls */
    for (;;) {
        ssize_t n = read(in_fd, buf, buf_size);
        read_calls++;
        if (n < 0) {
            perror("read");
            read_calls = -1;
            break;
        }
        if (n == 0) {
            break; /* EOF */
        }
        ssize_t written = 0;
        while (written < n) {
            ssize_t w = write(out_fd, buf + written, (size_t)(n - written));
            if (w < 0) {
                perror("write");
                read_calls = -1;
                break;
            }
            written += w;
        }
        if (read_calls < 0) break;
    }

    free(buf);
    close(in_fd);
    close(out_fd);
    return read_calls;
}

int main(void) {
    const char *src = "sample_10000.txt";
    const char *dst = "backup_copy.txt";
    const size_t sizes[] = {1, 512, 4096};
    const int n_sizes = (int)(sizeof(sizes) / sizeof(sizes[0]));

    for (int i = 0; i < n_sizes; i++) {
        long calls = copy_with_buffer(src, dst, sizes[i]);
        if (calls < 0) return 1;
        printf("buffer %zu bytes: %5ld read() calls\n", sizes[i], calls);
    }
    return 0;
}
