/* Local search (tabu / min-conflicts) for k-point blocking sets in W(3,5).
 *
 * Usage: search k seed seconds [outprefix]
 * Writes <outprefix>_k<k>_s<seed>.txt with either FOUND points or BEST uncovered.
 *
 * Board: board.txt in the same directory, "156 156" then 156 lines of 6 indices.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define NP 156
#define NL 156
#define KMAX 64

static int linePt[NL][6];
static int ptLine[NP][6];
static int cnt[NL];
static unsigned char inC[NP];
static int tabu[NP];

static unsigned long long rngState = 88172645463325252ULL;
static unsigned long long rnd(void) {
    rngState ^= rngState << 13;
    rngState ^= rngState >> 7;
    rngState ^= rngState << 17;
    return rngState;
}
static int rndInt(int n) { return (int)(rnd() % (unsigned)n); }

static int uncoveredCount(void) {
    int u = 0;
    for (int i = 0; i < NL; i++) if (cnt[i] == 0) u++;
    return u;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: search k seed seconds [outprefix]\n"); return 2; }
    int K = atoi(argv[1]);
    rngState ^= (unsigned long long)atoi(argv[2]) * 0x9E3779B97F4A7C15ULL + 12345;
    double seconds = atof(argv[3]);
    const char *outprefix = argc > 4 ? argv[4] : "best";

    FILE *f = fopen("board.txt", "r");
    if (!f) { fprintf(stderr, "no board.txt\n"); return 2; }
    int np, nl;
    if (fscanf(f, "%d %d", &np, &nl) != 2 || np != NP || nl != NL) { fprintf(stderr, "bad board\n"); return 2; }
    for (int i = 0; i < NL; i++)
        for (int j = 0; j < 6; j++)
            if (fscanf(f, "%d", &linePt[i][j]) != 1) { fprintf(stderr, "bad line\n"); return 2; }
    fclose(f);
    for (int i = 0; i < NP; i++) for (int j = 0; j < 6; j++) ptLine[i][j] = -1;
    for (int i = 0; i < NL; i++) {
        for (int j = 0; j < 6; j++) {
            int p = linePt[i][j];
            for (int t = 0; t < 6; t++) if (ptLine[p][t] < 0) { ptLine[p][t] = i; break; }
        }
    }

    clock_t t0 = clock();
    double elapsed = 0.0;
    long long iter = 0, bestU = NL;
    int bestSet[KMAX];
    int found = 0;
    int restart = 0;

    int u = 0;
    for (;;) {
        /* random K-set */
        memset(inC, 0, sizeof(inC));
        for (int i = 0; i < NL; i++) cnt[i] = 0;
        int placed = 0;
        while (placed < K) {
            int p = rndInt(NP);
            if (inC[p]) continue;
            inC[p] = 1;
            placed++;
            for (int t = 0; t < 6; t++) cnt[ptLine[p][t]]++;
        }
        u = uncoveredCount();
        for (int i = 0; i < NP; i++) tabu[i] = 0;
        long long lastImp = iter;

        for (;;) {
            iter++;
            if ((iter & 255) == 0) {
                elapsed = (double)(clock() - t0) / CLOCKS_PER_SEC;
                if (elapsed >= seconds) goto finish;
            }
            if (u < bestU) {
                bestU = u;
                int idx = 0;
                for (int p = 0; p < NP; p++) if (inC[p]) bestSet[idx++] = p;
                if (u == 0) { found = 1; goto done; }
                lastImp = iter;
            }
            if (iter - lastImp > 4000 + 20 * K) { restart++; break; } /* stagnation -> restart */

            /* pick a random uncovered line */
            int L, tries = 0;
            do { L = rndInt(NL); } while (cnt[L] != 0 && ++tries < 2000);
            if (cnt[L] != 0) { restart++; break; }

            /* candidate b on L not in C: maximise gain (= #uncovered lines through b) */
            int bestB = -1, bestGain = -99, ties = 0;
            for (int j = 0; j < 6; j++) {
                int b = linePt[L][j];
                if (inC[b]) continue;
                int g = 0;
                for (int t = 0; t < 6; t++) if (cnt[ptLine[b][t]] == 0) g++;
                if (g > bestGain) { bestGain = g; bestB = b; ties = 1; }
                else if (g == bestGain) { ties++; if (rndInt(ties) == 0) bestB = b; }
            }
            if (bestB < 0) goto nextrestart;
            int b = bestB;

            /* choose a in C to remove: minimise delta (exact), respecting tabu */
            int bestA = -1, bestDelta = 1 << 20, tiesA = 0;
            for (int p = 0; p < NP; p++) {
                if (!inC[p]) continue;
                int loss = 0;
                for (int t = 0; t < 6; t++) {
                    int M = ptLine[p][t];
                    int hasB = 0;
                    for (int q = 0; q < 6; q++) if (linePt[M][q] == b) { hasB = 1; break; }
                    if (hasB) { if (cnt[M] == 0) loss++; }
                    else { if (cnt[M] == 1) loss++; }
                }
                int delta = -bestGain + loss;
                int isTabu = (tabu[p] > iter);
                /* tabu points allowed only if they strictly improve the best-known u */
                if (isTabu && !(u + delta < bestU)) continue;
                if (delta < bestDelta) { bestDelta = delta; bestA = p; tiesA = 1; }
                else if (delta == bestDelta) { tiesA++; if (rndInt(tiesA) == 0) bestA = p; }
            }
            if (bestA < 0) { /* all tabu: pick random in C */
                int pick = rndInt(K), idx = 0;
                for (int p = 0; p < NP; p++) if (inC[p] && idx++ == pick) { bestA = p; break; }
            }
            int a = bestA;

            /* apply swap a -> b, exact count update */
            for (int t = 0; t < 6; t++) {
                int M = ptLine[a][t];
                cnt[M]--;
                if (cnt[M] == 0) u++;
            }
            for (int t = 0; t < 6; t++) {
                int M = ptLine[b][t];
                if (cnt[M] == 0) u--;
                cnt[M]++;
            }
            inC[a] = 0; inC[b] = 1;
            tabu[a] = (int)(iter + 2 + rndInt(10));
            if (u == 0) {
                bestU = 0;
                int idx = 0;
                for (int p = 0; p < NP; p++) if (inC[p]) bestSet[idx++] = p;
                found = 1;
                goto done;
            }
            continue;
        nextrestart:
            break;
        }
        /* time is up: also check current state */
        if (u < bestU) {
            bestU = u;
            int idx = 0;
            for (int p = 0; p < NP; p++) if (inC[p]) bestSet[idx++] = p;
        }
        break;
    }
done:
    elapsed = (double)(clock() - t0) / CLOCKS_PER_SEC;
    {
        char name[512];
        snprintf(name, sizeof(name), "%s_k%d_s%s.txt", outprefix, K, argv[2]);
        FILE *o = fopen(name, "w");
        if (!o) { fprintf(stderr, "cannot write %s\n", name); return 2; }
        if (found) {
            fprintf(o, "FOUND %d\n", K);
            for (int i = 0; i < K; i++) fprintf(o, "%d\n", bestSet[i]);
        } else {
            fprintf(o, "BEST uncovered=%lld\n", bestU);
            int u = uncoveredCount();
            fprintf(o, "current uncovered=%d\n", u);
            for (int p = 0; p < NP; p++) if (inC[p]) fprintf(o, "%d\n", p);
        }
        fclose(o);
    }
    printf("k=%d seed=%s found=%d bestU=%lld iter=%lld restarts=%d time=%.1f\n",
           K, argv[2], found, bestU, iter, restart, elapsed);
    return found ? 0 : 1;
}
