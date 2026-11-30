/* Exhaustive DFS for a blocking set of W(3,5) of size exactly K.
 *
 * Bookkeeping: waste := sum_L (|C cap L| - 1) = 6K - 156 when every line is met,
 * waste is monotone non-decreasing, so prune when waste > 6K-156.
 * Further prunes: (#uncovered) > 6*(points left); a pairwise-disjoint family of
 * P uncovered lines needs >= P further points.
 * WLOG point 0 in C (Sp(4,5) is point-transitive).
 *
 * Usage: dfs K seconds   (exit 0 found, 1 exhausted, 3 timeout)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define NP 156
#define NL 156

static int linePt[NL][6], ptLine[NP][6];
static int cnt[NL];
static unsigned char inC[NP];
static int covDeg[NP];             /* number of covered lines through p */
static int uncList[NL], uncPos[NL], nUnc;
static int K, budget, m, covered, waste;
static int sol[64], nsol = 0;
static long long nodes = 0;
static int timeoutHit = 0;
static double t0;
static int limit_s;

static inline void uncRemove(int li) {
    int i = uncPos[li];
    int last = uncList[--nUnc];
    uncList[i] = last;
    uncPos[last] = i;
    uncPos[li] = -1;
}
static inline void uncAdd(int li) {
    uncList[nUnc] = li;
    uncPos[li] = nUnc;
    nUnc++;
}

static int packingLowerBound(void) {
    static unsigned char used[NP];
    memset(used, 0, sizeof(used));
    int p = 0;
    for (int i = 0; i < nUnc; i++) {
        int li = uncList[i];
        int ok = 1;
        for (int j = 0; j < 6; j++) if (used[linePt[li][j]]) { ok = 0; break; }
        if (!ok) continue;
        for (int j = 0; j < 6; j++) used[linePt[li][j]] = 1;
        p++;
    }
    return p;
}

static void record(void) {
    nsol = 0;
    for (int p = 0; p < NP; p++) if (inC[p]) { if (nsol < 64) sol[nsol] = p; nsol++; }
}

static int dfs(void) {
    nodes++;
    if ((nodes & 0x3FFFF) == 0) {
        if ((double)(clock() - t0) / CLOCKS_PER_SEC > limit_s) { timeoutHit = 1; return 0; }
    }
    if (nUnc == 0) { record(); return 1; }
    int remaining = K - m;
    if (nUnc > 6 * remaining) return 0;
    if (remaining <= 24 && packingLowerBound() > remaining) return 0;

    int bestLine = -1, bestCount = 99;
    for (int i = 0; i < nUnc; i++) {
        int li = uncList[i];
        int c = 0;
        for (int j = 0; j < 6; j++) {
            int p = linePt[li][j];
            if (!inC[p] && waste + covDeg[p] <= budget) c++;
        }
        if (c < bestCount) { bestCount = c; bestLine = li; if (c == 0) break; }
    }
    if (bestLine < 0 || bestCount == 0) return 0;

    int cand[6], nc = 0;
    for (int j = 0; j < 6; j++) {
        int p = linePt[bestLine][j];
        if (!inC[p] && waste + covDeg[p] <= budget) cand[nc++] = p;
    }
    for (int i = 0; i < nc; i++)
        for (int j = i + 1; j < nc; j++)
            if (covDeg[cand[j]] < covDeg[cand[i]]) { int t = cand[i]; cand[i] = cand[j]; cand[j] = t; }

    for (int i = 0; i < nc; i++) {
        int p = cand[i];
        int w = covDeg[p];
        for (int t = 0; t < 6; t++) {
            int li = ptLine[p][t];
            if (cnt[li] == 0) {
                covered++;
                uncRemove(li);
                for (int j = 0; j < 6; j++) covDeg[linePt[li][j]]++;
            }
            cnt[li]++;
        }
        waste += w;
        inC[p] = 1; m++;
        int r = dfs();
        m--; inC[p] = 0;
        waste -= w;
        for (int t = 0; t < 6; t++) {
            int li = ptLine[p][t];
            cnt[li]--;
            if (cnt[li] == 0) {
                covered--;
                uncAdd(li);
                for (int j = 0; j < 6; j++) covDeg[linePt[li][j]]--;
            }
        }
        if (r) return 1;
        if (timeoutHit) return 0;
    }
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: dfs K seconds\n"); return 2; }
    K = atoi(argv[1]);
    limit_s = atoi(argv[2]);
    budget = 6 * K - 156;
    if (budget < 0) { fprintf(stderr, "K too small\n"); return 2; }
    FILE *f = fopen("board.txt", "r");
    if (!f) { fprintf(stderr, "no board.txt\n"); return 2; }
    int np, nl;
    if (fscanf(f, "%d %d", &np, &nl) != 2 || np != NP || nl != NL) { fprintf(stderr, "bad board\n"); return 2; }
    for (int i = 0; i < NL; i++)
        for (int j = 0; j < 6; j++)
            if (fscanf(f, "%d", &linePt[i][j]) != 1) { fprintf(stderr, "bad\n"); return 2; }
    fclose(f);
    for (int i = 0; i < NP; i++) for (int j = 0; j < 6; j++) ptLine[i][j] = -1;
    for (int i = 0; i < NL; i++)
        for (int j = 0; j < 6; j++) {
            int p = linePt[i][j];
            for (int t = 0; t < 6; t++) if (ptLine[p][t] < 0) { ptLine[p][t] = i; break; }
        }
    memset(cnt, 0, sizeof(cnt));
    memset(inC, 0, sizeof(inC));
    memset(covDeg, 0, sizeof(covDeg));
    nUnc = NL;
    for (int i = 0; i < NL; i++) { uncList[i] = i; uncPos[i] = i; }
    t0 = clock();
    inC[0] = 1; m = 1;
    for (int t = 0; t < 6; t++) {
        int li = ptLine[0][t];
        cnt[li] = 1;
        uncRemove(li);
        for (int j = 0; j < 6; j++) covDeg[linePt[li][j]]++;
    }
    covered = 6; waste = 0;
    int found = dfs();
    double el = (double)(clock() - t0) / CLOCKS_PER_SEC;
    if (found) {
        printf("FOUND %d nodes=%lld time=%.2f\n", nsol, nodes, el);
        for (int i = 0; i < nsol; i++) printf("%d ", sol[i]);
        printf("\n");
        return 0;
    }
    if (timeoutHit) { printf("TIMEOUT nodes=%lld time=%.2f\n", nodes, el); return 3; }
    printf("EXHAUSTED nodes=%lld time=%.2f budget=%d\n", nodes, el, budget);
    return 1;
}
