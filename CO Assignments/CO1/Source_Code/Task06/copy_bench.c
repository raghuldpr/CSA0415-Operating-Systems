#define _POSIX_C_SOURCE 200809L
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <string.h>
#include <time.h>
#include <unistd.h>

static double elapsed_ms(struct timespec a, struct timespec b) {
    return (b.tv_sec - a.tv_sec) * 1000.0 + (b.tv_nsec - a.tv_nsec) / 1e6;
}

int main(int argc, char **argv) {
    if (argc < 4) {
        fprintf(stderr, "Usage: %s <raw|stdio|mmap> <src> <buf_size>\n", argv[0]);
        return 1;
    }
    const char *mode = argv[1];
    const char *src = argv[2];
    const char *dst = "/tmp/task06_bench_dst.bin";
    size_t buf_sz = (size_t)atol(argv[3]);

    struct timespec t0, t1;
    clock_gettime(CLOCK_MONOTONIC, &t0);

    if (strcmp(mode, "raw") == 0) {
        char *buf = malloc(buf_sz);
        int in_fd = open(src, O_RDONLY);
        int out_fd = open(dst, O_CREAT | O_WRONLY | O_TRUNC, 0644);
        ssize_t n;
        while ((n = read(in_fd, buf, buf_sz)) > 0) {
            ssize_t off = 0;
            while (off < n) {
                off += write(out_fd, buf + off, (size_t)(n - off));
            }
        }
        close(in_fd);
        close(out_fd);
        free(buf);
    } else if (strcmp(mode, "stdio") == 0) {
        char *buf = malloc(buf_sz);
        FILE *fin = fopen(src, "rb");
        FILE *fout = fopen(dst, "wb");
        size_t n;
        while ((n = fread(buf, 1, buf_sz, fin)) > 0) {
            fwrite(buf, 1, n, fout);
        }
        fclose(fin);
        fclose(fout);
        free(buf);
    } else if (strcmp(mode, "mmap") == 0) {
        int in_fd = open(src, O_RDONLY);
        struct stat st;
        fstat(in_fd, &st);
        int out_fd = open(dst, O_CREAT | O_RDWR | O_TRUNC, 0644);
        if (ftruncate(out_fd, st.st_size) != 0) {
            perror("ftruncate");
            return 1;
        }
        void *src_map = mmap(NULL, (size_t)st.st_size, PROT_READ, MAP_PRIVATE, in_fd, 0);
        void *dst_map = mmap(NULL, (size_t)st.st_size, PROT_READ | PROT_WRITE, MAP_SHARED, out_fd, 0);
        memcpy(dst_map, src_map, (size_t)st.st_size);
        munmap(src_map, (size_t)st.st_size);
        munmap(dst_map, (size_t)st.st_size);
        close(in_fd);
        close(out_fd);
    }

    clock_gettime(CLOCK_MONOTONIC, &t1);
    printf("mode=%-5s buf=%6zu wall_ms=%.3f\n", mode, buf_sz, elapsed_ms(t0, t1));
    return 0;
}
