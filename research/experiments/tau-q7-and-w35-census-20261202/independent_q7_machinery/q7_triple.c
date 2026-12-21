/*
 * q7_triple.c -- complete DFS for a blocking set of size k = 50 + m in W(3,7),
 *                for fixed extra set E of size m (m = 3 -> k = 53, m = 4 -> k = 54).
 *
 * Reduction (independent machinery; mirrors the q=5 pair-major DFS of
 * w35-tau28-20261202/independent_dfs/w35_pair.c, re-derived):
 *
 *   Fix a spread S = {L_1,...,L_50}.  A blocking C with |C| = 50 + m meets every
 *   L_i, so sum_i (|C cap L_i| - 1) = |C| - 50 = m and C = T u E where T is a
 *   transversal of S (one point per class, |T| = 50) and E = C \ T, |E| = m,
 *   with T(class(e)) != e for e in E.
 *   Every spread line is met by T; every non-spread line must be met by T or E.
 *   With E fixed, T must cover the "required" lines = non-spread lines disjoint
 *   from E.  Any partial assignment that covers all required lines extends to a
 *   full transversal (each class keeps >= 7 admissible points), so a solution of
 *   the CSP is exactly a blocking set of size 50+m containing E as its extra part.
 *
 * Search: MRV on the required lines (fewest still-unassigned classes), branch
 * over the 8 points of that line; propagation as in w35_pair.c.
 *
 * usage: q7_triple <board> <spread> <m> <e1> [e2 ...] [nodeCap]
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

#define NP 400
#define NL 400
#define DEG 8
#define NCLS 50
#define MAXM 6

static int L[NL][DEG];
static int spreadLi[NCLS];
static int classOf[NP], posIn[NP];
static int ptLines[NP][DEG];
static int nsLine[NL];              /* 1 if line is a spread line */
static int linethrough[NP][NP];

static int eg[MAXM], mG;
static long long nodeCap = 0, nodes = 0;
static int capped = 0, found = 0;

static int needLine[NL], needIdx[NL], M;
static int satList[NP][9], nsat[NP];
static int loseList[NP][80], nlose[NP];
static int cnt[NL], stt[NL], asgPt[NCLS];
static int trailLine[200000], trailType[200000], trailN;

static int witPts[NCLS + MAXM], witN;

static long long now_ns(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (long long)ts.tv_sec * 1000000000LL + ts.tv_nsec;
}

static int read_board(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) { fprintf(stderr, "cannot open %s\n", path); return 0; }
    int n, m;
    if (fscanf(f, "%d %d", &n, &m) != 2 || n != NP || m != NL) { fprintf(stderr, "bad header\n"); fclose(f); return 0; }
    for (int l = 0; l < NL; l++)
        for (int j = 0; j < DEG; j++)
            if (fscanf(f, "%d", &L[l][j]) != 1) { fclose(f); return 0; }
    fclose(f);
    for (int p = 0; p < NP; p++) for (int q = 0; q < NP; q++) linethrough[p][q] = -1;
    for (int p = 0; p < NP; p++) { int d = 0; for (int l = 0; l < NL; l++) for (int j = 0; j < DEG; j++) if (L[l][j] == p) { ptLines[p][d++] = l; break; } if (d != DEG) return 0; }
    for (int l = 0; l < NL; l++)
        for (int a = 0; a < DEG; a++)
            for (int b = 0; b < DEG; b++)
                if (a != b) linethrough[L[l][a]][L[l][b]] = l;
    return 1;
}

static int read_spread(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) { fprintf(stderr, "cannot open %s\n", path); return 0; }
    for (int i = 0; i < NCLS; i++) if (fscanf(f, "%d", &spreadLi[i]) != 1) { fclose(f); return 0; }
    fclose(f);
    for (int l = 0; l < NL; l++) nsLine[l] = 0;
    for (int i = 0; i < NCLS; i++) nsLine[spreadLi[i]] = 1;
    for (int p = 0; p < NP; p++) classOf[p] = -1;
    for (int i = 0; i < NCLS; i++)
        for (int j = 0; j < DEG; j++) { classOf[L[spreadLi[i]][j]] = i; posIn[L[spreadLi[i]][j]] = j; }
    for (int p = 0; p < NP; p++) if (classOf[p] < 0) return 0;
    return 1;
}

static int on_line(int p, int l) {
    for (int j = 0; j < DEG; j++) if (L[l][j] == p) return 1;
    return 0;
}

static void fill_witness(void) {
    int n = 0;
    for (int i = 0; i < NCLS; i++) {
        if (asgPt[i] >= 0) { witPts[n++] = asgPt[i]; continue; }
        int li = spreadLi[i], pick = -1;
        for (int j = 0; j < DEG; j++) {
            int p = L[li][j], bad = 0;
            for (int t = 0; t < mG; t++) if (p == eg[t]) bad = 1;
            if (!bad) { pick = p; break; }
        }
        witPts[n++] = pick;
    }
    for (int t = 0; t < mG; t++) witPts[n++] = eg[t];
    witN = n;
}

/* full independent verification against all 400 lines */
static int verify_witness(void) {
    int seen[NP];
    memset(seen, 0, sizeof(seen));
    for (int i = 0; i < witN; i++) {
        int p = witPts[i];
        if (p < 0 || p >= NP || seen[p]) return 0;
        seen[p] = 1;
    }
    for (int l = 0; l < NL; l++) {
        int met = 0;
        for (int j = 0; j < DEG; j++) if (seen[L[l][j]]) { met = 1; break; }
        if (!met) return 0;
    }
    return 1;
}

static void rec(void);

static void try_point(int pt) {
    int c = classOf[pt];
    if (asgPt[c] >= 0) return;
    for (int t = 0; t < mG; t++) if (pt == eg[t]) return;
    asgPt[c] = pt;
    int mark = trailN;
    for (int j = 0; j < nsat[pt]; j++) {
        int i = satList[pt][j];
        if (!stt[i]) { stt[i] = 1; trailType[trailN] = 0; trailLine[trailN++] = i; }
    }
    for (int j = 0; j < nlose[pt]; j++) {
        int i = loseList[pt][j];
        if (!stt[i]) {
            cnt[i]--;
            trailType[trailN] = 1; trailLine[trailN++] = i;
            if (cnt[i] == 0) { goto undo; }
        }
    }
    rec();
undo:
    for (int j = trailN - 1; j >= mark; j--) {
        if (trailType[j] == 0) stt[trailLine[j]] = 0;
        else cnt[trailLine[j]]++;
    }
    trailN = mark;
    asgPt[c] = -1;
}

static void rec(void) {
    nodes++;
    if (nodeCap && nodes > nodeCap) { capped = 1; return; }
    if (found) return;
    int best = -1, bestn = 99;
    for (int i = 0; i < M; i++) {
        if (!stt[i] && cnt[i] < bestn) { bestn = cnt[i]; best = i; if (bestn <= 1) break; }
    }
    if (best < 0) { fill_witness(); found = 1; return; }
    if (bestn == 0) return;
    int li = needLine[best];
    for (int j = 0; j < DEG; j++) {
        try_point(L[li][j]);
        if (found || capped) return;
    }
}

static int solve(void) {
    for (int l = 0; l < NL; l++) needIdx[l] = -1;
    M = 0;
    for (int l = 0; l < NL; l++) {
        if (nsLine[l]) continue;
        int skip = 0;
        for (int t = 0; t < mG; t++) if (on_line(eg[t], l)) skip = 1;
        if (skip) continue;
        needLine[M] = l; needIdx[l] = M; M++;
    }
    for (int p = 0; p < NP; p++) { nsat[p] = 0; nlose[p] = 0; }
    for (int i = 0; i < M; i++) {
        int li = needLine[i];
        for (int j = 0; j < DEG; j++) satList[L[li][j]][nsat[L[li][j]]++] = i;
    }
    for (int i = 0; i < M; i++) {
        int li = needLine[i];
        for (int j = 0; j < DEG; j++) {
            int q = L[li][j], c = classOf[q], sp = spreadLi[c];
            for (int z = 0; z < DEG; z++) {
                int p = L[sp][z];
                if (p != q) loseList[p][nlose[p]++] = i;
            }
        }
    }
    for (int i = 0; i < M; i++) { cnt[i] = DEG; stt[i] = 0; }
    for (int i = 0; i < NCLS; i++) asgPt[i] = -1;
    trailN = 0; nodes = 0; found = 0; capped = 0;
    rec();
    return found;
}

int main(int argc, char **argv) {
    if (argc < 5) {
        fprintf(stderr, "usage: %s board spread m e1 [e2 ...] [nodeCap]\n", argv[0]);
        return 2;
    }
    const char *board = argv[1], *sp = argv[2];
    mG = atoi(argv[3]);
    if (mG < 1 || mG > MAXM || argc < 4 + mG) { fprintf(stderr, "bad m\n"); return 2; }
    for (int t = 0; t < mG; t++) eg[t] = atoi(argv[4 + t]);
    nodeCap = (argc > 4 + mG) ? atoll(argv[4 + mG]) : 0;
    long long t0 = now_ns();
    if (!read_board(board)) return 1;
    if (!read_spread(sp)) return 1;
    for (int t = 0; t < mG; t++) if (eg[t] < 0 || eg[t] >= NP) { fprintf(stderr, "bad extra\n"); return 2; }
    for (int t = 0; t < mG; t++) for (int u = t + 1; u < mG; u++) if (eg[t] == eg[u]) { fprintf(stderr, "dup extra\n"); return 2; }
    int ok = solve();
    long long t1 = now_ns();
    printf("E %d", mG); for (int t = 0; t < mG; t++) printf(" %d", eg[t]);
    printf(" M=%d nodes=%lld status=%s\n", M, nodes, ok ? "FOUND" : (capped ? "CAPPED" : "UNSAT"));
    if (ok) {
        printf("WITNESS n=%d", witN);
        for (int i = 0; i < witN; i++) printf(" %d", witPts[i]);
        printf("\nVERIFY %s\n", verify_witness() ? "OK" : "FAIL");
        /* also check the cap bound: |C cap L| <= k-49 */
        int kmax = 0;
        for (int l = 0; l < NL; l++) {
            int c = 0;
            for (int j = 0; j < DEG; j++)
                for (int i = 0; i < witN; i++) if (L[l][j] == witPts[i]) c++;
            if (c > kmax) kmax = c;
        }
        printf("MAX_LINE_HIT %d (cap bound %d)\n", kmax, witN - 49);
    }
    printf("WALL_MS %lld\n", (t1 - t0) / 1000000LL);
    fflush(stdout);
    return 0;
}
