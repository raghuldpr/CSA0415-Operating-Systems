#include <stdio.h>
#include <string.h>

#define N 5

static const char *NAMES[N] = {"P1", "P2", "P3", "P4", "P5"};
static const int ARR[N]  = {0, 1, 2, 3, 4};
static const int BUR[N]  = {10, 3, 7, 2, 5};
static const int PRIO[N] = {3, 1, 4, 2, 5}; /* smaller = higher priority */

enum Mode { MODE_FCFS, MODE_SJF, MODE_SRTF, MODE_PRIO_PRE, MODE_RR };

static void print_stats(const char *label, int finish[N], int first_run[N], int ctx)
{
    double tw = 0, tt = 0, tr = 0;
    printf("=== %s (Context switches: %d) ===\n", label, ctx);
    printf("%-4s %4s %4s %4s %4s %4s\n", "Job", "Arr", "Bur", "TAT", "WT", "RT");
    for (int i = 0; i < N; i++) {
        int tat = finish[i] - ARR[i];
        int wt = tat - BUR[i];
        int rt = first_run[i] - ARR[i];
        tt += tat; tw += wt; tr += rt;
        printf("%-4s %4d %4d %4d %4d %4d\n", NAMES[i], ARR[i], BUR[i], tat, wt, rt);
    }
    printf("Averages: TAT = %.2f ms, WT = %.2f ms, RT = %.2f ms\n\n",
           tt / N, tw / N, tr / N);
}

static void sim_non_rr(enum Mode mode, const char *label)
{
    int left[N], finish[N] = {0}, first_run[N];
    for (int i = 0; i < N; i++) { left[i] = BUR[i]; first_run[i] = -1; }
    int time = 0, done = 0, last = -1, start = 0, cur = -1, ctx = 0;

    printf("%s Gantt:", label);
    while (done < N) {
        if (mode == MODE_FCFS || mode == MODE_SJF) {
            if (cur == -1 || left[cur] == 0) {
                int best = -1;
                for (int i = 0; i < N; i++) {
                    if (ARR[i] <= time && left[i] > 0) {
                        if (best == -1) best = i;
                        else if (mode == MODE_FCFS && ARR[i] < ARR[best]) best = i;
                        else if (mode == MODE_SJF && BUR[i] < BUR[best]) best = i;
                    }
                }
                cur = best;
            }
        } else {
            int best = -1;
            for (int i = 0; i < N; i++) {
                if (ARR[i] <= time && left[i] > 0) {
                    if (best == -1) best = i;
                    else if (mode == MODE_SRTF && left[i] < left[best]) best = i;
                    else if (mode == MODE_PRIO_PRE && PRIO[i] < PRIO[best]) best = i;
                }
            }
            cur = best;
        }
        if (cur == -1) { time++; continue; }
        if (cur != last) {
            if (last >= 0) { printf(" %s(%d-%d)", NAMES[last], start, time); ctx++; }
            last = cur; start = time;
        }
        if (first_run[cur] == -1) first_run[cur] = time;
        left[cur]--;
        time++;
        if (left[cur] == 0) { finish[cur] = time; done++; }
    }
    printf(" %s(%d-%d)\n", NAMES[last], start, time);
    print_stats(label, finish, first_run, ctx);
}

static void sim_rr(int quantum)
{
    int left[N], finish[N] = {0}, first_run[N], in_q[N] = {0};
    for (int i = 0; i < N; i++) { left[i] = BUR[i]; first_run[i] = -1; }
    int q[128], head = 0, tail = 0;
    int time = 0, done = 0, ctx = 0, last = -1;

    for (int i = 0; i < N; i++) {
        if (ARR[i] == 0) { q[tail++] = i; in_q[i] = 1; }
    }

    char label[32];
    snprintf(label, sizeof label, "RR (q=%d)", quantum);
    printf("%s Gantt:", label);

    while (done < N) {
        if (head == tail) {
            time++;
            for (int i = 0; i < N; i++) {
                if (!in_q[i] && ARR[i] <= time && left[i] > 0) { q[tail++] = i; in_q[i] = 1; }
            }
            continue;
        }
        int p = q[head++];
        if (last >= 0 && last != p) ctx++;
        if (first_run[p] == -1) first_run[p] = time;
        int run = left[p] < quantum ? left[p] : quantum;
        int start = time;
        for (int s = 0; s < run; s++) {
            left[p]--;
            time++;
            for (int i = 0; i < N; i++) {
                if (!in_q[i] && ARR[i] <= time && left[i] > 0) { q[tail++] = i; in_q[i] = 1; }
            }
        }
        printf(" %s(%d-%d)", NAMES[p], start, time);
        last = p;
        if (left[p] == 0) {
            finish[p] = time;
            done++;
        } else {
            q[tail++] = p;
        }
    }
    printf("\n");
    print_stats(label, finish, first_run, ctx);
}

int main(void)
{
    sim_non_rr(MODE_FCFS, "FCFS");
    sim_non_rr(MODE_SJF, "SJF (Non-Preemptive)");
    sim_non_rr(MODE_SRTF, "SRTF");
    sim_non_rr(MODE_PRIO_PRE, "Preemptive Priority");
    sim_rr(1);
    sim_rr(2);
    sim_rr(4);
    sim_rr(10);
    return 0;
}
