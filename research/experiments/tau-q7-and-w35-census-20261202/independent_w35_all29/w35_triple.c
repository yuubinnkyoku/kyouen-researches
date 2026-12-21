/*
 * w35_triple.c -- complete DFS census of 29-point blocking sets of W(3,5)
 *                 via a fixed spread decomposition C = T u {e1,e2,e3}.
 *
 * W(3,5) = GQ(5,5): 156 points, 156 lines, 6 points per line, 6 lines per point.
 * Fix a spread (26 pairwise disjoint lines partitioning the points).  A blocking
 * set C with |C| = 29 meets every spread line, so with a_c = |C cap class c|,
 * sum_c (a_c - 1) = 3 and a_c >= 1: hence C = T u E with E = {e1,e2,e3} and
 * T a transversal (exactly one point per class) disjoint from E.
 *
 * Conversely, for a fixed triple E, any transversal T with
 *    (i) T(class(e)) != e for each e in E, and
 *    (ii) T meets every non-spread line that E misses
 * gives a 29-point blocking set (spread lines are met by T by construction).
 *
 * The DFS assigns classes through the required lines with MRV-on-lines: branch
 * on a required line with the fewest still-unassigned classes, over its 6 points.
 * cnt[i] = number of still-unassigned classes of required line i; a required line
 * whose cnt hits 0 while unsatisfied is a dead end.  For a REQUIRED line all six
 * points are non-E (else the line would meet E), so cnt starts at 6.
 *
 * COUNTING uses the key shortcut: once every required line is satisfied, the
 * remaining classes are completely free, so the number of completions is the
 * product over unassigned classes c of (6 - |E cap class c|).  Each transversal
 * is counted exactly once: at any node the MRV line is a function of the partial
 * assignment, and a transversal T can only be followed through the branch that
 * assigns T's own point on that line.
 *
 * Modes:
 *   count  <board> <e1> <e2> <e3>              one triple
 *   sweep  <board> <a0> <a1>                   triples with first point a in [a0,a1)
 *   enum   <board> <a0> <a1> <rawfile>         enumerate every (T,E) as 29 sorted ids
 *   enum3  <board> <e1> <e2> <e3> <rawfile>    enumerate one triple
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

#define NP 156
#define NL 156
#define DEG 6
#define NCLS 26
#define NNS 130

static int L[NL][DEG], ptLines[NP][DEG], deg[NP];
static int spreadLi[NCLS], classOf[NP];
static int nsIdx[NL], nsLine[NNS];
static int satAll[NP][DEG], nsatAll[NP];
static int loseAll[NP][32], nloseAll[NP];
static int spreadOf[NP];            /* class -> its 6 points */
static int clsPts[NCLS][DEG];

/* per-triple state */
static int req[NNS], stt[NNS], cnt[NNS], asgPt[NCLS], forbid[NCLS];
static int reqList[NNS], nreq;
static int e1g, e2g, e3g;
static long long nodes, solCount;
static long long nodeCap;
static int capped;
static int trailT[4096], trailI[4096], trailN;

/* enumeration */
static FILE *outF;
static long long enumSets;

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
            if (fscanf(f, "%d", &L[l][j]) != 1) { fprintf(stderr, "bad line %d\n", l); fclose(f); return 0; }
    fclose(f);
    for (int p = 0; p < NP; p++) deg[p] = 0;
    for (int l = 0; l < NL; l++)
        for (int j = 0; j < DEG; j++) {
            int p = L[l][j];
            if (p < 0 || p >= NP || deg[p] >= DEG) { fprintf(stderr, "bad incidence\n"); return 0; }
            ptLines[p][deg[p]++] = l;
        }
    for (int p = 0; p < NP; p++) if (deg[p] != DEG) { fprintf(stderr, "degree\n"); return 0; }
    /* sanity: line sets distinct, point sets of lines distinct */
    for (int a = 0; a < NL; a++) for (int b = a + 1; b < NL; b++) {
        int same = 1;
        for (int j = 0; j < DEG; j++) if (L[a][j] != L[b][j]) { same = 0; break; }
        if (same) { fprintf(stderr, "duplicate line %d %d\n", a, b); return 0; }
    }
    return 1;
}

static int build_spread(void) {
    unsigned char used[NP];
    memset(used, 0, sizeof used);
    int ncls = 0;
    for (int p = 0; p < NP && ncls < NCLS; p++) {
        if (used[p]) continue;
        int chosenl = -1;
        for (int t = 0; t < DEG; t++) {
            int l = ptLines[p][t], ok = 1;
            for (int j = 0; j < DEG; j++) if (used[L[l][j]]) { ok = 0; break; }
            if (ok) { chosenl = l; break; }
        }
        if (chosenl < 0) return 0;
        spreadLi[ncls] = chosenl;
        for (int j = 0; j < DEG; j++) used[L[chosenl][j]] = 1;
        ncls++;
    }
    if (ncls != NCLS) return 0;
    for (int p = 0; p < NP; p++) classOf[p] = -1;
    for (int i = 0; i < NCLS; i++) {
        int li = spreadLi[i];
        for (int j = 0; j < DEG; j++) { classOf[L[li][j]] = i; clsPts[i][j] = L[li][j]; }
    }
    for (int p = 0; p < NP; p++) if (classOf[p] < 0) return 0;
    for (int l = 0; l < NL; l++) nsIdx[l] = -1;
    for (int i = 0; i < NCLS; i++) nsIdx[spreadLi[i]] = -2;
    int k = 0;
    for (int l = 0; l < NL; l++) if (nsIdx[l] == -1) { nsIdx[l] = k; nsLine[k++] = l; }
    if (k != NNS) return 0;
    /* satAll: the five non-spread lines through a point */
    for (int p = 0; p < NP; p++) {
        nsatAll[p] = 0;
        for (int t = 0; t < DEG; t++) {
            int idx = nsIdx[ptLines[p][t]];
            if (idx >= 0) satAll[p][nsatAll[p]++] = idx;
        }
    }
    /* loseAll[p]: non-spread lines meeting class(p) at a point q != p */
    for (int p = 0; p < NP; p++) {
        nloseAll[p] = 0;
        int c = classOf[p];
        for (int z = 0; z < DEG; z++) {
            int q = clsPts[c][z];
            if (q == p) continue;
            for (int t = 0; t < DEG; t++) {
                int idx = nsIdx[ptLines[q][t]];
                if (idx >= 0) loseAll[p][nloseAll[p]++] = idx;
            }
        }
    }
    return 1;
}

static inline int on_line(int p, int l) {
    for (int j = 0; j < DEG; j++) if (L[l][j] == p) return 1;
    return 0;
}

/* ---------------- enumeration: expand completions ---------------- */
static int fullSet[64];

static void emit(void) {
    int s[29], n = 0;
    for (int c = 0; c < NCLS; c++) s[n++] = asgPt[c];
    s[n++] = e1g; s[n++] = e2g; s[n++] = e3g;
    /* insertion sort, 29 elements */
    for (int i = 1; i < 29; i++) {
        int v = s[i], j = i - 1;
        while (j >= 0 && s[j] > v) { s[j + 1] = s[j]; j--; }
        s[j + 1] = v;
    }
    fwrite(s, sizeof(int), 29, outF);
    enumSets++;
}

static void complete(int ci) {
    while (ci < NCLS && asgPt[ci] >= 0) ci++;
    if (ci == NCLS) { emit(); return; }
    for (int z = 0; z < DEG; z++) {
        int p = clsPts[ci][z];
        if (p == e1g || p == e2g || p == e3g) continue;
        asgPt[ci] = p;
        complete(ci + 1);
    }
    asgPt[ci] = -1;
}

/* ---------------- search ---------------- */
static void rec(void);

static void try_point(int pt) {
    int c = classOf[pt];
    if (asgPt[c] >= 0) return;
    asgPt[c] = pt;
    int mark = trailN;
    for (int j = 0; j < nsatAll[pt]; j++) {
        int i = satAll[pt][j];
        if (req[i] && !stt[i]) { stt[i] = 1; trailT[trailN] = 0; trailI[trailN++] = i; }
    }
    for (int j = 0; j < nloseAll[pt]; j++) {
        int i = loseAll[pt][j];
        if (!req[i] || stt[i]) continue;
        cnt[i]--;
        trailT[trailN] = 1; trailI[trailN++] = i;
        if (cnt[i] == 0) goto undo;
    }
    rec();
undo:
    for (int j = trailN - 1; j >= mark; j--) {
        if (trailT[j] == 0) stt[trailI[j]] = 0;
        else cnt[trailI[j]]++;
    }
    trailN = mark;
    asgPt[c] = -1;
}

static void rec(void) {
    nodes++;
    if (capped) return;
    if (nodeCap && nodes > nodeCap) { capped = 1; return; }
    int best = -1, bestn = 99;
    for (int t = 0; t < nreq; t++) {
        int i = reqList[t];
        if (stt[i]) continue;
        if (cnt[i] < bestn) { bestn = cnt[i]; best = i; if (bestn <= 1) break; }
    }
    if (best < 0) {
        /* every required line satisfied: all remaining classes are free */
        long long mult = 1;
        for (int c = 0; c < NCLS; c++) if (asgPt[c] < 0) mult *= (long long)(DEG - forbid[c]);
        solCount += mult;
        if (outF) complete(0);
        return;
    }
    if (bestn == 0) return;
    int li = nsLine[best];
    for (int j = 0; j < DEG; j++) {
        try_point(L[li][j]);
        if (capped) return;
    }
}

/* set up the required-line structure for triple (a,b,c) */
static void setup(int a, int b, int c3) {
    e1g = a; e2g = b; e3g = c3;
    for (int i = 0; i < NNS; i++) req[i] = 1;
    for (int i = 0; i < nsatAll[a]; i++) req[satAll[a][i]] = 0;
    for (int i = 0; i < nsatAll[b]; i++) req[satAll[b][i]] = 0;
    for (int i = 0; i < nsatAll[c3]; i++) req[satAll[c3][i]] = 0;
    nreq = 0;
    for (int i = 0; i < NNS; i++) if (req[i]) { cnt[i] = DEG; stt[i] = 0; reqList[nreq++] = i; }
    for (int i = 0; i < NCLS; i++) { asgPt[i] = -1; forbid[i] = 0; }
    forbid[classOf[a]]++; forbid[classOf[b]]++; forbid[classOf[c3]]++;
    trailN = 0;
    nodes = 0; solCount = 0; capped = 0;
}

static void run(void) { rec(); }

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "usage: %s count|sweep|enum|enum3 board ...\n", argv[0]);
        return 2;
    }
    const char *mode = argv[1];
    if (!read_board(argv[2])) return 1;
    if (!build_spread()) { fprintf(stderr, "spread build failed\n"); return 1; }
    long long t0 = now_ns();

    if (!strcmp(mode, "count")) {
        if (argc < 6) return 2;
        setup(atoi(argv[3]), atoi(argv[4]), atoi(argv[5]));
        run();
        long long t1 = now_ns();
        printf("TRIPLE %d %d %d nreq=%d nodes=%lld count=%lld %s ms=%lld\n",
               e1g, e2g, e3g, nreq, nodes, solCount, capped ? "CAPPED" : "", (t1 - t0) / 1000000LL);
        return 0;
    }
    if (!strcmp(mode, "sweep")) {
        int a0 = atoi(argv[3]), a1 = atoi(argv[4]);
        long long tot = 0, totnodes = 0, nonzero = 0, ntr = 0;
        for (int a = a0; a < a1; a++)
            for (int b = a + 1; b < NP; b++)
                for (int c3 = b + 1; c3 < NP; c3++) {
                    setup(a, b, c3);
                    run();
                    if (solCount) { nonzero++; tot += solCount; printf("NZ %d %d %d %lld\n", a, b, c3, solCount); }
                    totnodes += nodes;
                    ntr++;
                }
        long long t1 = now_ns();
        printf("SWEEP a=[%d,%d) triples=%lld nz=%lld pairs_total=%lld nodes=%lld ms=%lld\n",
               a0, a1, ntr, nonzero, tot, totnodes, (t1 - t0) / 1000000LL);
        return 0;
    }
    if (!strcmp(mode, "enum")) {
        int a0 = atoi(argv[3]), a1 = atoi(argv[4]);
        outF = fopen(argv[5], "wb");
        if (!outF) { fprintf(stderr, "cannot write %s\n", argv[5]); return 1; }
        long long tot = 0;
        for (int a = a0; a < a1; a++)
            for (int b = a + 1; b < NP; b++)
                for (int c3 = b + 1; c3 < NP; c3++) {
                    setup(a, b, c3);
                    run();
                    tot += solCount;
                }
        fclose(outF);
        long long t1 = now_ns();
        printf("ENUM a=[%d,%d) pairs=%lld sets_written=%lld ms=%lld\n",
               a0, a1, tot, enumSets, (t1 - t0) / 1000000LL);
        return 0;
    }
    if (!strcmp(mode, "enum3")) {
        outF = fopen(argv[6], "wb");
        if (!outF) { fprintf(stderr, "cannot write\n"); return 1; }
        setup(atoi(argv[3]), atoi(argv[4]), atoi(argv[5]));
        run();
        fclose(outF);
        long long t1 = now_ns();
        printf("ENUM3 %d %d %d count=%lld nodes=%lld ms=%lld\n", e1g, e2g, e3g, solCount, nodes, (t1 - t0) / 1000000LL);
        return 0;
    }
    fprintf(stderr, "bad mode\n");
    return 2;
}
