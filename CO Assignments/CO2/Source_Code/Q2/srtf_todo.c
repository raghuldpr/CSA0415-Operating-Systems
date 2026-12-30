#include <stdio.h>
#define N 4

int main(void)
{
    const char *name[N] = {"P1", "P2", "P3", "P4"};
    int arrival[N] = {0, 2, 4, 5};
    int burst[N]   = {7, 4, 1, 4};
    int left[N], finish[N] = {0};
    for (int i = 0; i < N; i++) left[i] = burst[i];
    int time = 0, done = 0, last = -1, start = 0;
    printf("Gantt:");
    while (done < N) {
        int p = -1;
        for (int i = 0; i < N; i++) {
            if (arrival[i] <= time && left[i] > 0) {
                if (p == -1 || left[i] < left[p]) p = i;
            }
        }
        if (p == -1) {
            time++;
            continue;
        }
        if (p != last) {
            if (last >= 0) printf(" %s(%d-%d)", name[last], start, time);
            last = p;
            start = time;
        }
        left[p]--;
        time++;
        if (left[p] == 0) {
            finish[p] = time;
            done++;
        }
    }
    printf(" %s(%d-%d)\n", name[last], start, time);
    double tw = 0, tt = 0;
    printf("Process TAT WT\n");
    for (int i = 0; i < N; i++) {
        int tat = finish[i] - arrival[i], wt = tat - burst[i];
        tt += tat;
        tw += wt;
        printf("%-7s %3d %2d\n", name[i], tat, wt);
    }
    printf("Average TAT = %.2f, average WT = %.2f\n", tt / N, tw / N);
    return 0;
}
