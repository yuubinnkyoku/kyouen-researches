/*
 * w35_pair.c -- pair-major complete DFS for a 28-point blocking set of W(3,5)
 *
 * C = T u {e1,e2}, where T is a transversal of a fixed spread (exactly one
 * point per spread class) with T(class(e1)) != e1 and T(class(e2)) != e2.
 * Every line not already met by {e1,e2} must be met by T; spread lines are met
 * by T by construction.  If every required line is met, the partial
 * transversal can always be extended to a full transversal (each class keeps
 * at least 4 admissible points), so a blocking set of size 28 exists.
 *
 * Search: MRV on the required (non-spread, pair-uncovered) lines -- branch on
 * the line with the fewest still-unassigned classes, over its 6 points.
 * Assigning a class to a point satisfies the required lines through that point
 * and removes that class from the other required lines of the class; a line
 * whose unassigned-class count hits 0 while unsatisfied is an immediate
 * failure (no extra points are left: e1,e2 are fixed).
 *
 * Optional -E: collinear-pair budget E(C) <= 18 (the filter of the task).
 * The default run has NO E filter, so its verdict does not depend on the
 * E <= 18 assumption.
 *
 * Usage: w35_pair <board> <e1> <e2> <useE> [nodeCap]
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

static int L[NL][DEG];
static int ptLines[NP][DEG];
static int deg[NP];
static int spreadLi[NCLS];
static int classOf[NP], posIn[NP];
static uint64_t adj[NP][3];
static int nsLine[NNS], nsIdx[NL];

static int e1g, e2g, e3test = -1, useE, ebudget = 18;
static long long nodeCap = 0, nodes = 0;
static int capped = 0;

static int needLine[NNS], needIdx[NL], M;
static int satList[NP][6], nsat[NP];
static int loseList[NP][32], nlose[NP];
static int cnt[NNS], stt[NNS], asgPt[NCLS];
static uint64_t chosen[3];
static int Ecur;
static int trailType[4096], trailIdx[4096], trailN;
static int found = 0;
static int witPts[64], witE;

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
    return 1;
}

static int build_spread(void) {
    unsigned char used[NP] = {0};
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
    for (int i = 0; i < NCLS; i++) {
        int li = spreadLi[i];
        for (int j = 0; j < DEG; j++) { classOf[L[li][j]] = i; posIn[L[li][j]] = j; }
    }
    for (int p = 0; p < NP; p++) if (classOf[p] < 0) return 0;
    int k = 0;
    for (int l = 0; l < NL; l++) nsIdx[l] = -1;
    for (int i = 0; i < NCLS; i++) nsIdx[spreadLi[i]] = -2;
    for (int l = 0; l < NL; l++) if (nsIdx[l] == -1) { nsIdx[l] = k; nsLine[k++] = l; }
    if (k != NNS) return 0;
    for (int p = 0; p < NP; p++) {
        adj[p][0] = adj[p][1] = adj[p][2] = 0;
        for (int t = 0; t < DEG; t++) {
            int l = ptLines[p][t];
            for (int j = 0; j < DEG; j++) { int q = L[l][j]; adj[p][q >> 6] |= 1ULL << (q & 63); }
        }
        adj[p][p >> 6] &= ~(1ULL << (p & 63));
    }
    return 1;
}

static inline int on_line(int p, int l) {
    for (int j = 0; j < DEG; j++) if (L[l][j] == p) return 1;
    return 0;
}

static void fill_witness(void) {
    int n = 0;
    for (int i = 0; i < NCLS; i++) {
        if (asgPt[i] >= 0) { witPts[n++] = asgPt[i]; continue; }
        int li = spreadLi[i], pick = -1;
        for (int j = 0; j < DEG; j++) { int p = L[li][j]; if (p != e1g && p != e2g) { pick = p; break; } }
        witPts[n++] = pick;
    }
    witPts[n++] = e1g;
    witPts[n++] = e2g;
    if (e3test >= 0) witPts[n++] = e3test;
}

static int verify_witness(int nwit) {
    int seen[NP] = {0};
    for (int j = 0; j < nwit; j++) {
        int p = witPts[j];
        if (p < 0 || p >= NP || seen[p]) return 0;
        seen[p] = 1;
    }
    for (int l = 0; l < NL; l++) {
        int met = 0;
        for (int j = 0; j < DEG; j++) if (seen[L[l][j]]) { met = 1; break; }
        if (!met) return 0;
    }
    int E = 0;
    for (int a = 0; a < nwit; a++) for (int b = a + 1; b < nwit; b++)
        if ((adj[witPts[a]][witPts[b] >> 6] >> (witPts[b] & 63)) & 1ULL) E++;
    witE = E;
    return 1;
}

static void rec(void);

static int try_point(int pt) {
    int c = classOf[pt];
    if (asgPt[c] >= 0) return 0;
    if (pt == e1g || pt == e2g) return 0;
    int addE = 0;
    if (useE) {
        addE = __builtin_popcountll(adj[pt][0] & chosen[0])
             + __builtin_popcountll(adj[pt][1] & chosen[1])
             + __builtin_popcountll(adj[pt][2] & chosen[2]);
        if (Ecur + addE > ebudget) return 0;
    }
    asgPt[c] = pt;
    chosen[pt >> 6] |= 1ULL << (pt & 63);
    Ecur += addE;
    int mark = trailN;
    for (int j = 0; j < nsat[pt]; j++) {
        int i = satList[pt][j];
        if (!stt[i]) { stt[i] = 1; trailType[trailN] = 0; trailIdx[trailN++] = i; }
    }
    int ok = 1;
    for (int j = 0; j < nlose[pt]; j++) {
        int i = loseList[pt][j];
        if (!stt[i]) {
            cnt[i]--;
            trailType[trailN] = 1; trailIdx[trailN++] = i;
            if (cnt[i] == 0) { ok = 0; break; }
        }
    }
    if (ok) rec();
    for (int j = trailN - 1; j >= mark; j--) {
        if (trailType[j] == 0) stt[trailIdx[j]] = 0;
        else cnt[trailIdx[j]]++;
    }
    trailN = mark;
    Ecur -= addE;
    chosen[pt >> 6] &= ~(1ULL << (pt & 63));
    asgPt[c] = -1;
    return ok;
}

static void rec(void) {
    nodes++;
    if (nodeCap && nodes > nodeCap) { capped = 1; return; }
    if (found) return;
    int best = -1, bestn = 99;
    for (int i = 0; i < M; i++) {
        if (!stt[i] && cnt[i] < bestn) {
            bestn = cnt[i];
            best = i;
            if (bestn <= 1) break;
        }
    }
    if (best < 0) {
        fill_witness();
        found = 1;
        return;
    }
    if (bestn == 0) return;
    int li = needLine[best];
    for (int j = 0; j < DEG; j++) {
        try_point(L[li][j]);
        if (found || capped) return;
    }
}

static int solve_pair(int e1, int e2) {
    e1g = e1; e2g = e2;
    for (int i = 0; i < NL; i++) needIdx[i] = -1;
    M = 0;
    for (int k = 0; k < NNS; k++) {
        int li = nsLine[k];
        if (on_line(e1, li) || on_line(e2, li)) continue;
        if (e3test >= 0 && on_line(e3test, li)) continue;   /* positive-control mode only */
        needLine[M] = li;
        needIdx[li] = M;
        M++;
    }
    for (int p = 0; p < NP; p++) { nsat[p] = 0; nlose[p] = 0; }
    for (int i = 0; i < M; i++) {
        int li = needLine[i];
        for (int j = 0; j < DEG; j++) {
            int p = L[li][j];
            satList[p][nsat[p]++] = i;
        }
    }
    /* lose: line li with class c on it, point p in class c, p not on li */
    for (int i = 0; i < M; i++) {
        int li = needLine[i];
        for (int j = 0; j < DEG; j++) {
            int q = L[li][j], c = classOf[q];
            int sp = spreadLi[c];
            for (int z = 0; z < DEG; z++) {
                int p = L[sp][z];
                if (p != q) loseList[p][nlose[p]++] = i;
            }
        }
    }
    for (int i = 0; i < M; i++) { cnt[i] = DEG; stt[i] = 0; }
    for (int i = 0; i < NCLS; i++) asgPt[i] = -1;
    chosen[0] = chosen[1] = chosen[2] = 0;
    chosen[e1 >> 6] |= 1ULL << (e1 & 63);
    chosen[e2 >> 6] |= 1ULL << (e2 & 63);
    Ecur = (int)((adj[e1][e2 >> 6] >> (e2 & 63)) & 1ULL);
    trailN = 0;
    nodes = 0;
    found = 0;
    capped = 0;
    rec();
    return found;
}

int main(int argc, char **argv) {
    if (argc < 5) {
        fprintf(stderr, "usage: %s board e1 e2 useE [nodeCap]\n", argv[0]);
        return 2;
    }
    const char *board = argv[1];
    int e1 = atoi(argv[2]), e2 = atoi(argv[3]);
    useE = atoi(argv[4]);
    nodeCap = (argc > 5) ? atoll(argv[5]) : 0;
    e3test = (argc > 6) ? atoi(argv[6]) : -1;
    long long t0 = now_ns();
    if (!read_board(board)) return 1;
    if (!build_spread()) return 1;
    if (e1 < 0 || e1 >= NP || e2 < 0 || e2 >= NP || e1 == e2) { fprintf(stderr, "bad pair\n"); return 2; }
    int foundFlag = solve_pair(e1, e2);
    long long t1 = now_ns();
    printf("PAIR %d %d useE=%d e3test=%d M=%d nodes=%lld status=%s\n", e1, e2, useE, e3test, M, nodes,
           foundFlag ? "FOUND" : (capped ? "CAPPED" : "UNSAT"));
    if (foundFlag) {
        int nwit = 28 + (e3test >= 0 ? 1 : 0);
        printf("WITNESS n=%d", nwit);
        for (int j = 0; j < nwit; j++) printf(" %d", witPts[j]);
        int vok = verify_witness(nwit);
        printf("\nVERIFY %s E=%d\n", vok ? "OK" : "FAIL", witE);
    }
    printf("WALL_MS %lld\n", (t1 - t0) / 1000000LL);
    fflush(stdout);
    return 0;
}

