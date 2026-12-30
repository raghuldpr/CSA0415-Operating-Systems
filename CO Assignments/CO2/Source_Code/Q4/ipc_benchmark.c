#define _POSIX_C_SOURCE 200809L
#include <errno.h>
#include <fcntl.h>
#include <semaphore.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/wait.h>
#include <time.h>
#include <unistd.h>

#define CHUNK (64 * 1024)

static double now_ms(void)
{
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (double)ts.tv_sec * 1000.0 + (double)ts.tv_nsec / 1e6;
}

static double bench_pipe(size_t total_bytes)
{
    int pfd[2];
    if (pipe(pfd) < 0) { perror("pipe"); exit(1); }
    char *buf = malloc(CHUNK);
    memset(buf, 'A', CHUNK);

    double t0 = now_ms();
    pid_t pid = fork();
    if (pid == 0) {
        close(pfd[1]);
        volatile unsigned long sum = 0;
        ssize_t n;
        while ((n = read(pfd[0], buf, CHUNK)) > 0) {
            sum += (unsigned long)(unsigned char)buf[0] + (unsigned long)n;
        }
        (void)sum;
        close(pfd[0]);
        free(buf);
        _exit(0);
    }
    close(pfd[0]);
    size_t sent = 0;
    while (sent < total_bytes) {
        size_t to_send = total_bytes - sent;
        if (to_send > CHUNK) to_send = CHUNK;
        ssize_t w = write(pfd[1], buf, to_send);
        if (w <= 0) break;
        sent += (size_t)w;
    }
    close(pfd[1]);
    waitpid(pid, NULL, 0);
    double dt = now_ms() - t0;
    free(buf);
    return dt;
}

struct ShmCtrl {
    sem_t ready;
    sem_t done;
    size_t size;
    unsigned char data[];
};

static double bench_shm(size_t total_bytes)
{
    const char *shm_name = "/os_co2_ipc_bench";
    shm_unlink(shm_name);
    int fd = shm_open(shm_name, O_CREAT | O_RDWR, 0600);
    if (fd < 0) { perror("shm_open"); exit(1); }
    size_t map_size = sizeof(struct ShmCtrl) + total_bytes;
    if (ftruncate(fd, (off_t)map_size) < 0) { perror("ftruncate"); exit(1); }

    struct ShmCtrl *shm = mmap(NULL, map_size, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
    if (shm == MAP_FAILED) { perror("mmap"); exit(1); }
    sem_init(&shm->ready, 1, 0);
    sem_init(&shm->done, 1, 0);
    shm->size = total_bytes;

    double t0 = now_ms();
    pid_t pid = fork();
    if (pid == 0) {
        sem_wait(&shm->ready);
        volatile unsigned long sum = 0;
        for (size_t i = 0; i < shm->size; i += 4096) {
            sum += shm->data[i];
        }
        (void)sum;
        sem_post(&shm->done);
        munmap(shm, map_size);
        close(fd);
        _exit(0);
    }

    memset(shm->data, 'B', total_bytes);
    sem_post(&shm->ready);
    sem_wait(&shm->done);
    double dt = now_ms() - t0;

    waitpid(pid, NULL, 0);
    sem_destroy(&shm->ready);
    sem_destroy(&shm->done);
    munmap(shm, map_size);
    close(fd);
    shm_unlink(shm_name);
    return dt;
}

static void demo_sigpipe(void)
{
    int pfd[2];
    if (pipe(pfd) < 0) return;
    signal(SIGPIPE, SIG_IGN);
    close(pfd[0]); /* reader gone */
    ssize_t w = write(pfd[1], "order", 5);
    printf("SIGPIPE demo (reader closed, SIGPIPE ignored): write() = %zd, errno = %d (%s)\n",
           w, errno, strerror(errno));
    close(pfd[1]);
}

int main(void)
{
    size_t sizes_mb[] = {1, 10, 100};
    printf("=== IPC Transfer Benchmark: Pipe vs POSIX Shared Memory ===\n");
    printf("%-10s %14s %14s %12s\n", "Size", "Pipe (ms)", "SHM (ms)", "Ratio");
    for (int i = 0; i < 3; i++) {
        size_t bytes = sizes_mb[i] * 1024UL * 1024UL;
        double tp = bench_pipe(bytes);
        double ts = bench_shm(bytes);
        printf("%3zu MB     %14.2f %14.2f %11.2fx\n", sizes_mb[i], tp, ts, tp / ts);
    }
    printf("\n");
    demo_sigpipe();
    return 0;
}
