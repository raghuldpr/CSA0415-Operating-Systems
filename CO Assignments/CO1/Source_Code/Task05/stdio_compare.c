#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int main(int argc, char **argv) {
    if (argc != 3) {
        fprintf(stderr, "Usage: %s <stdio|raw> <file>\n", argv[0]);
        return 1;
    }
    const char *mode = argv[1];
    const char *path = argv[2];
    char buf[64];
    size_t total = 0;

    if (mode[0] == 's') {
        FILE *fp = fopen(path, "rb");
        if (!fp) {
            perror("fopen");
            return 1;
        }
        size_t n;
        while ((n = fread(buf, 1, sizeof(buf), fp)) > 0) {
            total += n;
        }
        fclose(fp);
        printf("stdio fread (64B user requests, 4096B library buffer): %zu bytes\n", total);
    } else {
        int fd = open(path, O_RDONLY);
        if (fd < 0) {
            perror("open");
            return 1;
        }
        ssize_t n;
        while ((n = read(fd, buf, sizeof(buf))) > 0) {
            total += (size_t)n;
        }
        close(fd);
        printf("raw read (64B direct syscalls): %zu bytes\n", total);
    }
    return 0;
}
