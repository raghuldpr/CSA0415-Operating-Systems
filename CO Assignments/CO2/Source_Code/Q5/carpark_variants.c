#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <stdlib.h>
#include <pthread.h>
#include <semaphore.h>
#include <time.h>

#define SLOTS 3

static sem_t slots;
static pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
static int inside = 0, peak = 0, served = 0;
static int use_sem = 1, use_mutex = 1, stay_ms = 20;

static void pause_ms(long ms)
{
    if (ms <= 0) return;
    struct timespec t = {0, ms * 1000000L};
    nanosleep(&t, NULL);
}

static void *car(void *arg)
{
    (void)arg;
    if (use_sem) sem_wait(&slots);

    if (use_mutex) pthread_mutex_lock(&lock);
    int cur = inside + 1;
    inside = cur;
    if (cur > peak) peak = cur;
    served++;
    if (use_mutex) pthread_mutex_unlock(&lock);

    pause_ms(stay_ms);

    if (use_mutex) pthread_mutex_lock(&lock);
    inside--;
    if (use_mutex) pthread_mutex_unlock(&lock);

    if (use_sem) sem_post(&slots);
    return NULL;
}

int main(int argc, char **argv)
{
    int cars = argc > 1 ? atoi(argv[1]) : 40;
    use_sem = argc > 2 ? atoi(argv[2]) : 1;
    use_mutex = argc > 3 ? atoi(argv[3]) : 1;
    stay_ms = argc > 4 ? atoi(argv[4]) : 20;

    inside = peak = served = 0;
    sem_init(&slots, 0, SLOTS);
    pthread_t *tid = malloc((size_t)cars * sizeof(pthread_t));
    for (int i = 0; i < cars; i++) pthread_create(&tid[i], NULL, car, NULL);
    for (int i = 0; i < cars; i++) pthread_join(tid[i], NULL);
    printf("cars=%d use_sem=%d use_mutex=%d -> served=%d, peak=%d (slots=%d), limit respected: %s\n",
           cars, use_sem, use_mutex, served, peak, SLOTS,
           peak <= SLOTS ? "yes" : "no");
    sem_destroy(&slots);
    free(tid);
    return 0;
}
