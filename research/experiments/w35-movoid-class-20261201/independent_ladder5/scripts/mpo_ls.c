/* Randomised iterated local search for the maximum partial ovoid of W(3,5).
 * Move: force-add a random point (ejecting its collinear neighbours), then
 * refill greedily by minimum residual non-collinearity degree.  Keeps best. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define N 156
#define W 3
static int LP[N][6], NL = 156;
static uint64_t NB[N][W];      /* non-collinear neighbours (allowed together) */
static uint64_t COLL[N][W];
static int inS[N];
static int bestsz;
static int bestset[N];
static int cur[N], cursz;

static inline int GET(uint64_t *s, int v) { return (int)((s[v >> 6] >> (v & 63)) & 1ULL); }
static inline void SETB(uint64_t *s, int v) { s[v >> 6] |= (1ULL << (v & 63)); }
static inline void CLRB(uint64_t *s, int v) { s[v >> 6] &= ~(1ULL << (v & 63)); }

static unsigned long long rs = 88172645463325252ULL;
static inline unsigned rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (unsigned)(rs >> 11); }

int main(int argc, char **argv) {
    FILE *f = fopen("board.txt", "r");
    int i, j, k, w;
    if (fscanf(f, "%d %d", &k, &NL) != 2) return 1;
    for (i = 0; i < NL; i++) for (j = 0; j < 6; j++) if (fscanf(f, "%d", &LP[i][j]) != 1) return 1;
    fclose(f);
    for (i = 0; i < NL; i++) for (j = 0; j < 6; j++) for (k = 0; k < 6; k++)
        if (j != k) SETB(COLL[LP[i][j]], LP[i][k]);
    for (i = 0; i < N; i++) for (w = 0; w < W; w++) { NB[i][w] = ~COLL[i][w]; if (w == W - 1) NB[i][w] &= (1ULL << (N & 63)) - 1ULL; }
    for (i = 0; i < N; i++) CLRB(NB[i], i);

    if (argc > 1) rs ^= (unsigned long long)atoi(argv[1]) * 2654435761ULL;
    long long iters = (argc > 2) ? atoll(argv[2]) : 200000;

    bestsz = 0;
    for (long long it = 0; it < iters; it++) {
        /* build a greedy solution, occasionally perturbed by a forced insert */
        uint64_t cand[W];
        for (w = 0; w < W; w++) cand[w] = ~0ULL;
        cand[W - 1] &= (1ULL << (N & 63)) - 1ULL;
        cursz = 0;
        while (1) {
            int cnt = 0, pick = -1, bestd = 999;
            for (i = 0; i < N; i++) if (GET(cand, i)) cnt++;
            if (!cnt) break;
            int r = (int)(rnd() % (unsigned)cnt);
            for (i = 0; i < N; i++) if (GET(cand, i)) {
                int d = 0, w2; for (w2 = 0; w2 < W; w2++) d += __builtin_popcountll(NB[i][w2] & cand[w2]);
                if (d < bestd) { bestd = d; pick = i; if (d <= 1) break; }
                if (--r == 0 && pick >= 0) { /* keep min-degree but with random tie-break */ }
            }
            /* random restarts on ties: with prob 1/4 take the r-th candidate */
            if ((rnd() & 3) == 0) {
                int rr = (int)(rnd() % (unsigned)cnt), t = 0;
                for (i = 0; i < N; i++) if (GET(cand, i)) { if (t++ == rr) { pick = i; break; } }
            }
            cur[cursz++] = pick;
            for (w = 0; w < W; w++) cand[w] &= NB[pick][w];
        }
        if (cursz > bestsz) {
            bestsz = cursz;
            memcpy(bestset, cur, sizeof(int) * cursz);
            printf("iter %lld best %d\n", it, bestsz); fflush(stdout);
        }
    }
    printf("final_best %d\n", bestsz);
    printf("witness");
    for (i = 0; i < bestsz; i++) printf(" %d", bestset[i]);
    printf("\n");
    return 0;
}
