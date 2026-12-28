#define _POSIX_C_SOURCE 200809L
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <time.h>
#include <unistd.h>

static double elapsed_ms(struct timespec a, struct timespec b) {
    return (double)(b.tv_sec - a.tv_sec) * 1000.0 +
           (double)(b.tv_nsec - a.tv_nsec) / 1e6;
}

int main(int argc, char *argv[]) {
    if (argc != 5) {
        fprintf(stderr, "Usage: %s <rw|mmap> <bufsize> <src> <dst>\n", argv[0]);
        return 1;
    }
    const char *mode = argv[1];
    size_t buf_size = (size_t)strtoul(argv[2], NULL, 10);
    const char *src = argv[3];
    const char *dst = argv[4];

    struct timespec t0, t1;
    clock_gettime(CLOCK_MONOTONIC, &t0);

    if (strcmp(mode, "rw") == 0) {
        int in_fd = open(src, O_RDONLY);
        int out_fd = open(dst, O_CREAT | O_WRONLY | O_TRUNC, 0644);
        if (in_fd < 0 || out_fd < 0) { perror("open"); return 1; }
        char *buf = malloc(buf_size);
        if (!buf) { perror("malloc"); return 1; }
        long rcalls = 0, wcalls = 0;
        for (;;) {
            ssize_t n = read(in_fd, buf, buf_size);
            rcalls++;
            if (n < 0) { perror("read"); return 1; }
            if (n == 0) break;
            ssize_t off = 0;
            while (off < n) {
                ssize_t w = write(out_fd, buf + off, (size_t)(n - off));
                wcalls++;
                if (w < 0) { perror("write"); return 1; }
                off += w;
            }
        }
        free(buf);
        close(in_fd);
        close(out_fd);
        clock_gettime(CLOCK_MONOTONIC, &t1);
        printf("mode=rw buf=%zu read_calls=%ld write_calls=%ld elapsed_ms=%.3f\n",
               buf_size, rcalls, wcalls, elapsed_ms(t0, t1));
    } else if (strcmp(mode, "mmap") == 0) {
        int in_fd = open(src, O_RDONLY);
        int out_fd = open(dst, O_CREAT | O_RDWR | O_TRUNC, 0644);
        if (in_fd < 0 || out_fd < 0) { perror("open"); return 1; }
        struct stat st;
        if (fstat(in_fd, &st) < 0) { perror("fstat"); return 1; }
        size_t sz = (size_t)st.st_size;
        if (ftruncate(out_fd, (off_t)sz) < 0) { perror("ftruncate"); return 1; }
        void *in_map = mmap(NULL, sz, PROT_READ, MAP_PRIVATE, in_fd, 0);
        void *out_map = mmap(NULL, sz, PROT_READ | PROT_WRITE, MAP_SHARED, out_fd, 0);
        if (in_map == MAP_FAILED || out_map == MAP_FAILED) { perror("mmap"); return 1; }
        memcpy(out_map, in_map, sz);
        munmap(in_map, sz);
        munmap(out_map, sz);
        close(in_fd);
        close(out_fd);
        clock_gettime(CLOCK_MONOTONIC, &t1);
        printf("mode=mmap bytes=%zu elapsed_ms=%.3f\n", sz, elapsed_ms(t0, t1));
    } else {
        fprintf(stderr, "Unknown mode: %s\n", mode);
        return 1;
    }
    return 0;
}
