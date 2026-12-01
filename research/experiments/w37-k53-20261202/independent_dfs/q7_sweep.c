/*
 * q7_sweep.c -- complete DFS for blocking sets of size 50+m in W(3,7), fixed extra
 *               set E of size m.  Batch mode sweeps a list of E's (one per line).
 *
 * REDUCTION (re-derived; mirrors the q=5 pair-major DFS of
 * w35-tau28-20261202/independent_dfs/w35_pair.c).
 *   Fix a spread S = {L_1,...,L_50}.  A blocking C with |C| = 50+m meets every L_i, so
 *   sum_i (|C cap L_i| - 1) = |C| - 50 = m, and C = T u E with T a transversal of S
 *   (exactly one point per class) and E = C \ T, |E| = m, T(class(e)) != e.
 *   Every spread line is met by T.  With E fixed, T must cover all "required" lines =
 *   non-spread lines disjoint from E.  A partial assignment covering every required
 *   line always extends to a full transversal (each class keeps >= 7 free points), so
 *   SAT for the CSP <=> blocking set of size 50+m containing E as its extra part.
 *
 * TWO PRUNES
 *  (1) cover propagation (as in w35_pair.c): cnt[line] = number of still-unassigned
 *      classes that could hit the line; a required line reaching 0 unsatisfied fails.
 *  (2) CAPACITY / WASTE prune.  A point lies on q+1 = 8 lines, exactly one of which
 *      is its spread line, so a transversal point carries 7 NON-spread line markers
 *      and T carries 350 of them, while there are only 350 non-spread lines and all
 *      of them must end up covered.  With E contributing 7m markers, the final
 *      number of "wasted" markers (markers landing on an already covered line) is
 *      exactly 7m.  Waste is monotone under extension, so any node with
 *      waste > 7m is dead.  Consequence: T has at most 7m collinear pairs, i.e. it
 *      is a near-ovoid (W(3,7) has no ovoid for odd q).
 *
 * usage:
 *   q7_sweep board spread single <m> <e1>..<em> [nodeCap]
 *   q7_sweep board spread batch <m> <tripleFile> <lo> <hi> [nodeCap]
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
static int classOf[NP];
static int nsLine[NL];
static int nsLinesOf[NP][DEG];      /* the 7 non-spread lines through a point */
static int nNsOf[NP];

static int eg[MAXM], mG;
static long long nodeCap = 0, nodes = 0;
static int capped = 0, found = 0;

static int needLine[NL], M;
static int satList[NP][9], nsat[NP];
static int loseList[NP][80], nlose[NP];
static int cnt[NL], stt[NL], asgPt[NCLS];
static int trail[400000], trailType[400000], trailN;

static int mult[NL], waste, wasteCap;
static int mtrail[400000], mtrailN;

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
    if (fscanf(f, "%d %d", &n, &m) != 2 || n != NP || m != NL) { fclose(f); return 0; }
    for (int l = 0; l < NL; l++)
        for (int j = 0; j < DEG; j++)
            if (fscanf(f, "%d", &L[l][j]) != 1) { fclose(f); return 0; }
    fclose(f);
    return 1;
}

static int build(void) {
    for (int l = 0; l < NL; l++) nsLine[l] = 0;
    for (int i = 0; i < NCLS; i++) nsLine[spreadLi[i]] = 1;
    for (int p = 0; p < NP; p++) classOf[p] = -1;
    for (int i = 0; i < NCLS; i++)
        for (int j = 0; j < DEG; j++) classOf[L[spreadLi[i]][j]] = i;
    for (int p = 0; p < NP; p++) if (classOf[p] < 0) return 0;
    for (int p = 0; p < NP; p++) {
        nNsOf[p] = 0;
        for (int l = 0; l < NL; l++) {
            if (nsLine[l]) continue;
            for (int j = 0; j < DEG; j++) if (L[l][j] == p) { nsLinesOf[p][nNsOf[p]++] = l; break; }
        }
        if (nNsOf[p] != DEG - 1) { fprintf(stderr, "point %d has %d non-spread lines\n", p, nNsOf[p]); return 0; }
    }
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

static int verify_witness(int *maxline) {
    int seen[NP];
    memset(seen, 0, sizeof(seen));
    for (int i = 0; i < witN; i++) {
        int p = witPts[i];
        if (p < 0 || p >= NP || seen[p]) return 0;
        seen[p] = 1;
    }
    int kmax = 0;
    for (int l = 0; l < NL; l++) {
        int c = 0;
        for (int j = 0; j < DEG; j++) if (seen[L[l][j]]) c++;
        if (c == 0) return 0;
        if (c > kmax) kmax = c;
    }
    *maxline = kmax;
    return 1;
}

static void rec(void);

static void try_point(int pt) {
    int c = classOf[pt];
    if (asgPt[c] >= 0) return;
    for (int t = 0; t < mG; t++) if (pt == eg[t]) return;
    asgPt[c] = pt;
    int mark = trailN, mmark = mtrailN;
    int wadd = 0, ok = 1;
    /* capacity / waste */
    for (int j = 0; j < nNsOf[pt]; j++) {
        int l = nsLinesOf[pt][j];
        mtrail[mtrailN++] = l;
        mult[l]++;
        if (mult[l] > 1) { wadd++; waste++; }
    }
    if (waste > wasteCap) goto undo;
    /* covering propagation */
    for (int j = 0; j < nsat[pt]; j++) {
        int i = satList[pt][j];
        if (!stt[i]) { stt[i] = 1; trailType[trailN] = 0; trail[trailN++] = i; }
    }
    for (int j = 0; j < nlose[pt]; j++) {
        int i = loseList[pt][j];
        if (!stt[i]) {
            cnt[i]--;
            trailType[trailN] = 1; trail[trailN++] = i;
            if (cnt[i] == 0) { ok = 0; break; }
        }
    }
    if (ok) rec();
undo:
    for (int j = trailN - 1; j >= mark; j--) {
        if (trailType[j] == 0) stt[trail[j]] = 0;
        else cnt[trail[j]]++;
    }
    trailN = mark;
    for (int j = mtrailN - 1; j >= mmark; j--) mult[mtrail[j]]--;
    mtrailN = mmark;
    waste -= wadd;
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
    M = 0;
    for (int l = 0; l < NL; l++) {
        if (nsLine[l]) continue;
        int skip = 0;
        for (int t = 0; t < mG; t++) if (on_line(eg[t], l)) skip = 1;
        if (skip) continue;
        needLine[M++] = l;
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
    for (int l = 0; l < NL; l++) mult[l] = 0;
    for (int t = 0; t < mG; t++)
        for (int j = 0; j < nNsOf[eg[t]]; j++) mult[nsLinesOf[eg[t]][j]]++;
    waste = 0;
    wasteCap = (DEG - 1) * mG;
    trailN = 0; mtrailN = 0; nodes = 0; found = 0; capped = 0;
    rec();
    return found;
}

int main(int argc, char **argv) {
    if (argc < 5) {
        fprintf(stderr, "usage: %s board spread single m e1..em [cap] | batch m file lo hi [cap]\n", argv[0]);
        return 2;
    }
    if (!read_board(argv[1])) return 1;
    {
        FILE *f = fopen(argv[2], "r");
        if (!f) { fprintf(stderr, "cannot open spread\n"); return 1; }
        for (int i = 0; i < NCLS; i++) if (fscanf(f, "%d", &spreadLi[i]) != 1) return 1;
        fclose(f);
    }
    if (!build()) return 1;
    const char *mode = argv[3];
    if (!strcmp(mode, "single")) {
        mG = atoi(argv[4]);
        if (mG < 1 || mG > MAXM || argc < 5 + mG) { fprintf(stderr, "bad m\n"); return 2; }
        for (int t = 0; t < mG; t++) eg[t] = atoi(argv[5 + t]);
        nodeCap = (argc > 5 + mG) ? atoll(argv[5 + mG]) : 0;
        long long t0 = now_ns();
        int ok = solve();
        long long t1 = now_ns();
        printf("E %d", mG); for (int t = 0; t < mG; t++) printf(" %d", eg[t]);
        printf(" M=%d nodes=%lld wasteCap=%d status=%s\n", M, nodes, wasteCap,
               ok ? "FOUND" : (capped ? "CAPPED" : "UNSAT"));
        if (ok) {
            int kmax = 0;
            int vok = verify_witness(&kmax);
            printf("WITNESS n=%d", witN);
            for (int i = 0; i < witN; i++) printf(" %d", witPts[i]);
            printf("\nVERIFY %s MAX_LINE_HIT %d (cap bound %d)\n",
                   vok ? "OK" : "FAIL", kmax, witN - 49);
        }
        printf("WALL_MS %lld\n", (t1 - t0) / 1000000LL);
        fflush(stdout);
        return 0;
    }
    mG = atoi(argv[4]);
    if (mG < 1 || mG > MAXM) { fprintf(stderr, "bad m\n"); return 2; }

    /* batch mode */
    const char *path = argv[5];
    int lo = atoi(argv[6]), hi = atoi(argv[7]);
    nodeCap = (argc > 8) ? atoll(argv[8]) : 0;
    FILE *f = fopen(path, "r");
    if (!f) { fprintf(stderr, "cannot open %s\n", path); return 1; }
    int idx = 0, sol = 0, unsat = 0, cap = 0;
    long long totNodes = 0;
    long long t0 = now_ns();
    char line[256];
    while (fgets(line, sizeof(line), f)) {
        int v[MAXM];
        int got = 0;
        char *p = line;
        while (got < mG) {
            int x;
            int adv = 0;
            if (sscanf(p, "%d%n", &x, &adv) != 1) break;
            v[got++] = x;
            p += adv;
        }
        if (got < mG) continue;
        if (idx < lo) { idx++; continue; }
        if (idx >= hi) break;
        idx++;
        for (int t = 0; t < mG; t++) eg[t] = v[t];
        int ok = solve();
        totNodes += nodes;
        printf("ORBIT %d E", idx - 1);
        for (int t = 0; t < mG; t++) printf(" %d", eg[t]);
        printf(" M=%d nodes=%lld status=%s\n", M, nodes,
               ok ? "SAT" : (capped ? "TIMEOUT" : "UNSAT"));
        if (ok) {
            int kmax = 0;
            int vok = verify_witness(&kmax);
            printf("  WITNESS n=%d", witN);
            for (int i = 0; i < witN; i++) printf(" %d", witPts[i]);
            printf("\n  VERIFY %s MAX_LINE_HIT %d\n", vok ? "OK" : "FAIL", kmax);
            sol++;
        } else if (capped) cap++; else unsat++;
        fflush(stdout);
    }
    fclose(f);
    long long t1 = now_ns();
    printf("DONE [%d,%d) SAT=%d UNSAT=%d TIMEOUT=%d totalNodes=%lld wall_ms=%lld\n",
           lo, hi, sol, unsat, cap, totNodes, (t1 - t0) / 1000000LL);
    return 0;
}
