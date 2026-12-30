#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <pthread.h>

#define N 1000
#define THREADS 4

int data[N];
long total = 0;
pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;

/* Each thread adds up its own slice of data[]; arg is the thread number. */
void *worker(void *arg)
{
    long id = (long)arg;
    long partial = 0;
    long start = id * N / THREADS;
    long end = (id + 1) * N / THREADS;
    for (long i = start; i < end; i++) {
        partial += data[i];
    }
    pthread_mutex_lock(&lock);
    total += partial;
    pthread_mutex_unlock(&lock);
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
    printf("total = %ld (expected %d)\n", total, N * (N + 1) / 2);
    return 0;
}
