#include <stdio.h>
#include <stdlib.h>
#include <fcntl.h>
#include <unistd.h>

int main(int argc, char *argv[]) {
    if (argc != 4) {
        fprintf(stderr, "Usage: %s <raw|stdio> <bufsize> <input_file>\n", argv[0]);
        return 1;
    }
    const char *mode = argv[1];
    size_t b = (size_t)strtoul(argv[2], NULL, 10);
    const char *path = argv[3];
    if (b == 0) {
        fprintf(stderr, "Buffer size must be > 0\n");
        return 1;
    }
    char *buf = malloc(b);
    if (!buf) {
        perror("malloc");
        return 1;
    }
    size_t total = 0, calls = 0;

    if (mode[0] == 'r') {
        int fd = open(path, O_RDONLY);
        if (fd < 0) { perror("open"); free(buf); return 1; }
        ssize_t n;
        do {
            n = read(fd, buf, b);
            if (n < 0) { perror("read"); close(fd); free(buf); return 1; }
            calls++;
            total += (size_t)n;
        } while (n > 0);
        close(fd);
        printf("raw   (b=%zu): %zu bytes, %zu read() calls\n", b, total, calls);
    } else {
        FILE *fp = fopen(path, "rb");
        if (!fp) { perror("fopen"); free(buf); return 1; }
        size_t n;
        while ((n = fread(buf, 1, b, fp)) > 0) {
            calls++;
            total += n;
        }
        fclose(fp);
        printf("stdio (b=%zu): %zu bytes, %zu fread() calls\n", b, total, calls);
    }

    free(buf);
    return 0;
}
