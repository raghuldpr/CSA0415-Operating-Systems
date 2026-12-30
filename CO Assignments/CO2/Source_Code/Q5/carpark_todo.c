#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <pthread.h>
#include <semaphore.h>
#include <time.h>

#define SLOTS 3
#define CARS 8

sem_t slots;
pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
int inside = 0, peak = 0, served = 0;

static void pause_ms(long ms)
{
    struct timespec t = {0, ms * 1000000L};
    nanosleep(&t, NULL);
}

void *car(void *arg)
{
    (void)arg;
    sem_wait(&slots);
    pthread_mutex_lock(&lock);
    inside++;
    if (inside > peak) peak = inside;
    served++;
    pthread_mutex_unlock(&lock);

    pause_ms(20);

    pthread_mutex_lock(&lock);
    inside--;
    pthread_mutex_unlock(&lock);
    sem_post(&slots);
    return NULL;
}

int main(void)
{
    sem_init(&slots, 0, SLOTS);
    pthread_t tid[CARS];
    for (int i = 0; i < CARS; i++) pthread_create(&tid[i], NULL, car, NULL);
    for (int i = 0; i < CARS; i++) pthread_join(tid[i], NULL);
    printf("cars served: %d, limit respected: %s\n", served,
           peak <= SLOTS ? "yes" : "no");
    sem_destroy(&slots);
    return 0;
}
