#include <stdio.h>
#define N 5

int main(void)
{
    const char *name[N] = {"P1", "P2", "P3", "P4", "P5"};
    int arrival[N] = {0, 1, 2, 3, 4};
    int burst[N]   = {10, 3, 7, 2, 5};
    int left[N], finish[N] = {0}, first_run[N];
    for (int i = 0; i < N; i++) {
        left[i] = burst[i];
        first_run[i] = -1;
    }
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
        if (first_run[p] == -1) first_run[p] = time;
        left[p]--;
        time++;
        if (left[p] == 0) {
            finish[p] = time;
            done++;
        }
    }
    printf(" %s(%d-%d)\n", name[last], start, time);
    double tw = 0, tt = 0, tr = 0;
    printf("Process TAT WT RT\n");
    for (int i = 0; i < N; i++) {
        int tat = finish[i] - arrival[i], wt = tat - burst[i], rt = first_run[i] - arrival[i];
        tt += tat;
        tw += wt;
        tr += rt;
        printf("%-7s %3d %2d %2d\n", name[i], tat, wt, rt);
    }
    printf("Average TAT = %.2f, average WT = %.2f, average RT = %.2f\n",
           tt / N, tw / N, tr / N);
    return 0;
}
