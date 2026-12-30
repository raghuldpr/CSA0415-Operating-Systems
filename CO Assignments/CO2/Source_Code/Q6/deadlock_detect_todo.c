#include <stdio.h>
#include <string.h>
#define P 5
#define R 3

int avail[R] = {0, 0, 0};
int alloc[P][R]   = {{0, 1, 0}, {2, 0, 0}, {3, 0, 3}, {2, 1, 1}, {0, 0, 2}};
int request[P][R] = {{0, 0, 0}, {2, 0, 2}, {0, 0, 0}, {1, 0, 0}, {0, 0, 2}};

/* Deadlock detection for several instances per resource type. order[] receives
   the processes in the order they can finish (nfin of them); dead[] receives the
   deadlocked processes. Returns the number of deadlocked processes. */
int detect(int order[P], int *nfin, int dead[P])
{
    int work[R], finish[P], found = 1, count = 0, nd = 0;
    memcpy(work, avail, sizeof work);
    for (int p = 0; p < P; p++) {
        finish[p] = 1;                 /* holding nothing: cannot be deadlocked */
        for (int r = 0; r < R; r++)
            if (alloc[p][r] != 0) finish[p] = 0;
    }
    while (found) {
        found = 0;
        for (int p = 0; p < P; p++) {
            if (finish[p]) continue;
            int ok = 1;
            for (int r = 0; r < R; r++) {
                if (request[p][r] > work[r]) { ok = 0; break; }
            }
            if (ok) {
                for (int r = 0; r < R; r++) work[r] += alloc[p][r];
                finish[p] = 1;
                order[count++] = p;
                found = 1;
            }
        }
    }
    *nfin = count;
    for (int p = 0; p < P; p++)
        if (!finish[p]) dead[nd++] = p;
    return nd;
}

static void report(const char *title)
{
    int order[P], dead[P], nfin;
    int nd = detect(order, &nfin, dead);
    printf("%s:", title);
    if (nd == 0) {
        printf(" no deadlock, finish order");
        for (int i = 0; i < nfin; i++) printf(" P%d", order[i]);
    } else {
        printf(" deadlocked processes");
        for (int i = 0; i < nd; i++) printf(" P%d", dead[i]);
    }
    printf("\n");
}

int main(void)
{
    report("state 1");
    request[2][2] = 1;                 /* P2 now also asks for one unit of R2 */
    report("state 2");
    return 0;
}
