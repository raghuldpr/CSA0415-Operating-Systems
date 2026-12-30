#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <pthread.h>

#define N 4000000
#define THREADS 4

int data[N];
volatile long total = 0;

void *worker(void *arg)
{
    long id = (long)arg;
    long start = id * (long)N / THREADS;
    long end = (id + 1) * (long)N / THREADS;
    for (long i = start; i < end; i++) {
        total += data[i]; /* unprotected read-modify-write -> race condition */
    }
    return NULL;
}

int main(void)
{
    for (int i = 0; i < N; i++) data[i] = i + 1;
    pthread_t tid[THREADS];
    for (long i = 0; i < THREADS; i++) {
        pthread_create(&tid[i], NULL, worker, (void *)i);
    }
    for (int i = 0; i < THREADS; i++) {
        pthread_join(tid[i], NULL);
    }
    long expected = (long)N * ((long)N + 1) / 2;
    printf("total = %ld (expected %ld, lost = %ld)\n",
           total, expected, expected - total);
    return 0;
}
