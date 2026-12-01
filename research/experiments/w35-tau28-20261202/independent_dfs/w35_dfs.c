/*
 * w35_dfs.c -- complete deterministic DFS for small blocking sets of W(3,5)=GQ(5,5)
 *
 * Board: 156 points, 156 lines, 6 points per line, 6 lines per point,
 * srg(156,30,4,6); collinear = on a common line.
 *
 * A spread of 26 pairwise disjoint lines covers all 156 points.  Every
 * blocking set C with |C| = 26 + k (k small) meets every spread class, hence
 *
 *      C = T u {e_1,...,e_k},   T a transversal (one point per class).
 *
 * For a transversal T let U(T) be the set of non-spread lines not met by T.
 * T extends to a (26+k)-point blocking set iff U(T) can be covered by k
 * points (a point meets exactly 5 non-spread lines: its 6th line is its
 * spread class).  Moreover, with c_L = |C cap L| for the 26 spread classes,
 * sum_L (c_L - 1) = k and the pairs inside classes L contribute
 * sum_L C(c_L,2) >= k collinear pairs; those are disjoint from the pairs
 * inside T, from pairs (extra,T) and from pairs between extras.  Hence
 *
 *      E_T = # collinear pairs inside T  <=  E(C) - k .
 *
 * With the required bound E(C) <= 18 this gives E_T <= 16 for k=2 (the
 * different-class case contributes 2, the same-class case 3 pairs; 16 is the
 * weaker of 16 and 15, so the bound at 16 covers BOTH cases).
 *
 * DFS: classes 0..25 in order.
 *   prune E  : curE + added pairs > ecapT
 *   prune D  : number of already complete but still uncovered non-spread lines
 *              exceeds maxDead (= 5k; k points cover at most 5k such lines)
 *              "complete" = all 6 of its classes already assigned, so no later
 *              transversal point can lie on it any more.
 * At depth 26: U = uncovered non-spread lines; if |U| <= 5k, try to cover U
 * with k extra points (WLOG the first extra lies on the first line of U, etc.;
 * if an extra already covers all of U the next extra is enumerated over every
 * remaining point, so nothing is missed) and check the total collinear-pair
 * count E(C).
 *
 * Usage:
 *   w35_dfs <board> <extras> <ecapT> <ecapFinal> <maxDead> <branch> <nodeCap> [seedfile]
 *     branch -1 = all six root choices in one process, 0..5 = one root subtree
 *     nodeCap 0 = unlimited; progress line every 1e8 nodes
 *     seedfile: diagnostics for a given point list (e.g. the known 29-set)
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
static int PL[NP][DEG];
static int PLdeg[NP];
static int classPt[NCLS][DEG];
static int spreadLine[NCLS];
static int ptClass[NP];
static int nsLine[NNS];
static int nsIdx[NL];
static int ptNS[NP][DEG];
static uint64_t adj[NP][3];
static uint64_t nsBit[NP][3];
static uint64_t coverMask[NP][3];     /* non-spread lines through the point    */
static uint64_t completeMask[NCLS][3];/* non-spread lines whose max class is i */

static int T[NCLS];
static uint64_t Tset[3];
static uint64_t covw[3];
static int curE, deadCnt;
static long long nodes, hist[NCLS + 1];
static long long pruneE[NCLS + 1], pruneD[NCLS + 1];
static long long nodeCap = 0, finalChecks = 0, blockingSets = 0;
static long long nextProgress = 100000000LL;
static long long t0global = 0;
static int extras, ecapT, ecapFinal, maxDead;
static int found = 0, capped = 0;
static long long firstWitnessNode = -1;
static int witnessCls[NCLS], witnessExtra[8], witnessE, witnessN, witnessK;
static long long leafTooMany = 0;

static inline int bs_has(const uint64_t *b, int x) { return (int)((b[x >> 6] >> (x & 63)) & 1ULL); }
static inline int pc(uint64_t x) { return __builtin_popcountll(x); }

static long long now_ns(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (long long)ts.tv_sec * 1000000000LL + ts.tv_nsec;
}

static int read_board(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) { fprintf(stderr, "cannot open %s\n", path); return 0; }
    int n, m;
    if (fscanf(f, "%d %d", &n, &m) != 2) { fprintf(stderr, "bad header\n"); fclose(f); return 0; }
    if (n != NP || m != NL) { fprintf(stderr, "unexpected header %d %d\n", n, m); fclose(f); return 0; }
    for (int l = 0; l < NL; l++)
        for (int j = 0; j < DEG; j++)
            if (fscanf(f, "%d", &L[l][j]) != 1) { fprintf(stderr, "bad line %d\n", l); fclose(f); return 0; }
    fclose(f);
    for (int p = 0; p < NP; p++) PLdeg[p] = 0;
    for (int l = 0; l < NL; l++)
        for (int j = 0; j < DEG; j++) {
            int p = L[l][j];
            if (p < 0 || p >= NP) { fprintf(stderr, "point out of range\n"); return 0; }
            if (PLdeg[p] >= DEG) { fprintf(stderr, "point %d on >6 lines\n", p); return 0; }
            PL[p][PLdeg[p]++] = l;
        }
    for (int p = 0; p < NP; p++) if (PLdeg[p] != DEG) { fprintf(stderr, "point %d degree %d\n", p, PLdeg[p]); return 0; }
    for (int l = 0; l < NL; l++) {
        for (int a = 0; a < DEG; a++) for (int b = a + 1; b < DEG; b++)
            if (L[l][a] == L[l][b]) { fprintf(stderr, "line %d repeated point\n", l); return 0; }
        for (int l2 = 0; l2 < l; l2++) {
            int same = 1;
            for (int j = 0; j < DEG; j++) if (L[l][j] != L[l2][j]) { same = 0; break; }
            if (same) { fprintf(stderr, "duplicate lines %d %d\n", l, l2); return 0; }
        }
    }
    return 1;
}

/* greedy exact cover: lowest uncovered point, lowest-index line through it
 * that consists only of uncovered points. */
static int build_spread(void) {
    unsigned char used[NP] = {0};
    int ncls = 0;
    for (int p = 0; p < NP && ncls < NCLS; p++) {
        if (used[p]) continue;
        int chosen = -1;
        for (int t = 0; t < DEG; t++) {
            int l = PL[p][t], ok = 1;
            for (int j = 0; j < DEG; j++) if (used[L[l][j]]) { ok = 0; break; }
            if (ok) { chosen = l; break; }
        }
        if (chosen < 0) { fprintf(stderr, "spread greedy failed at point %d after %d classes\n", p, ncls); return 0; }
        spreadLine[ncls] = chosen;
        for (int j = 0; j < DEG; j++) used[L[chosen][j]] = 1;
        ncls++;
    }
    if (ncls != NCLS) return 0;
    for (int i = 0; i < NCLS; i++)
        for (int j = 0; j < DEG; j++) {
            classPt[i][j] = L[spreadLine[i]][j];
            ptClass[classPt[i][j]] = i;
        }
    for (int p = 0; p < NP; p++) if (ptClass[p] < 0 || ptClass[p] >= NCLS) return 0;
    return 1;
}

static int build_tables(void) {
    for (int l = 0; l < NL; l++) nsIdx[l] = -1;
    int nns = 0;
    for (int l = 0; l < NL; l++) {
        int isSp = 0;
        for (int i = 0; i < NCLS; i++) if (spreadLine[i] == l) isSp = 1;
        if (isSp) continue;
        nsIdx[l] = nns;
        nsLine[nns] = l;
        nns++;
    }
    if (nns != NNS) { fprintf(stderr, "non-spread lines %d\n", nns); return 0; }
    for (int p = 0; p < NP; p++) {
        int cnt = 0;
        for (int t = 0; t < DEG; t++) {
            int l = PL[p][t];
            if (nsIdx[l] >= 0) ptNS[p][cnt++] = nsIdx[l];
        }
        if (cnt != 5) { fprintf(stderr, "point %d has %d non-spread lines\n", p, cnt); return 0; }
    }
    for (int k = 0; k < NNS; k++) {
        int mask = 0, mx = -1;
        for (int j = 0; j < DEG; j++) {
            int c = ptClass[L[nsLine[k]][j]];
            mask |= 1 << c;
            if (c > mx) mx = c;
        }
        if (__builtin_popcount((unsigned)mask) != DEG) { fprintf(stderr, "line %d classes not distinct\n", nsLine[k]); return 0; }
        completeMask[mx][k >> 6] |= 1ULL << (k & 63);
    }
    for (int p = 0; p < NP; p++) {
        adj[p][0] = adj[p][1] = adj[p][2] = 0;
        nsBit[p][0] = nsBit[p][1] = nsBit[p][2] = 0;
        for (int t = 0; t < DEG; t++) {
            int l = PL[p][t];
            for (int j = 0; j < DEG; j++) {
                int q = L[l][j];
                adj[p][q >> 6] |= 1ULL << (q & 63);
            }
        }
        for (int j = 0; j < 5; j++) {
            int k = ptNS[p][j];
            nsBit[p][k >> 6] |= 1ULL << (k & 63);
            coverMask[p][k >> 6] |= 1ULL << (k & 63);
        }
        adj[p][p >> 6] &= ~(1ULL << (p & 63));
    }
    long long pairs = 0;
    for (int p = 0; p < NP; p++) {
        int d = pc(adj[p][0]) + pc(adj[p][1]) + pc(adj[p][2]);
        if (d != 30) { fprintf(stderr, "point %d collinear degree %d (expected 30)\n", p, d); return 0; }
        pairs += d;
    }
    if (pairs / 2 != 2340) { fprintf(stderr, "collinear pairs %lld\n", pairs / 2); return 0; }
    /* every non-spread line must have exactly 6 classes */
    return 1;
}

static void final_check(void);
static void dfs(int i);

static int try_assign(int i, int pid) {
    int p = classPt[i][pid];
    const uint64_t *a = adj[p];
    int addE = pc(a[0] & Tset[0]) + pc(a[1] & Tset[1]) + pc(a[2] & Tset[2]);
    if (curE + addE > ecapT) { pruneE[i]++; return 0; }

    uint64_t o0 = covw[0], o1 = covw[1], o2 = covw[2];
    uint64_t n0 = o0 | coverMask[p][0];
    uint64_t n1 = o1 | coverMask[p][1];
    uint64_t n2 = o2 | coverMask[p][2];
    const uint64_t *cm = completeMask[i];
    int add = pc(cm[0] & ~n0) + pc(cm[1] & ~n1) + pc(cm[2] & ~n2);
    if (deadCnt + add > maxDead) { pruneD[i]++; return 0; }

    covw[0] = n0; covw[1] = n1; covw[2] = n2;
    T[i] = p;
    Tset[p >> 6] |= 1ULL << (p & 63);
    int oldE = curE, oldD = deadCnt;
    curE += addE;
    deadCnt += add;
    dfs(i + 1);
    curE = oldE;
    deadCnt = oldD;
    Tset[p >> 6] &= ~(1ULL << (p & 63));
    covw[0] = o0; covw[1] = o1; covw[2] = o2;
    return 1;
}

static void dfs(int i) {
    nodes++;
    hist[i]++;
    if (found) return;
    if (nodeCap && nodes > nodeCap) { capped = 1; return; }
    if (nodes >= nextProgress) {
        printf("PROGRESS nodes=%lld depth=%d ms=%lld hist=", nodes, i, (now_ns() - t0global) / 1000000LL);
        for (int d = 0; d <= NCLS; d++) printf("%s%lld", d ? "," : "", hist[d]);
        printf("\n");
        fflush(stdout);
        nextProgress = nodes + 100000000LL;
    }
    if (i == NCLS) { final_check(); return; }
    for (int pid = 0; pid < DEG; pid++) {
        try_assign(i, pid);
        if (found || capped) return;
    }
}

static int collinear(int a, int b) { return bs_has(adj[a], b); }

static int check_candidate(const int *chosen, int nch) {
    int E = curE;
    for (int j = 0; j < nch; j++) {
        int e = chosen[j];
        E += pc(adj[e][0] & Tset[0]) + pc(adj[e][1] & Tset[1]) + pc(adj[e][2] & Tset[2]);
        for (int t = 0; t < j; t++) if (collinear(e, chosen[t])) E++;
    }
    if (E > ecapFinal) return 0;
    blockingSets++;
    if (!found) {
        found = 1;
        firstWitnessNode = nodes;
        witnessE = E;
        witnessN = NCLS + nch;
        witnessK = nch;
        for (int i = 0; i < NCLS; i++) witnessCls[i] = T[i];
        for (int j = 0; j < nch; j++) witnessExtra[j] = chosen[j];
    }
    return 1;
}

static int cover_search(int *U, int nU, int left, int *chosen, int nch) {
    if (found) return 1;
    if (nU == 0) {
        if (left == 0) return check_candidate(chosen, nch);
        for (int e = 0; e < NP; e++) {
            if (bs_has(Tset, e)) continue;
            int dup = 0;
            for (int j = 0; j < nch; j++) if (chosen[j] == e) { dup = 1; break; }
            if (dup) continue;
            chosen[nch] = e;
            if (cover_search(U, 0, left - 1, chosen, nch + 1)) return 1;
        }
        return 0;
    }
    if (left == 0) return 0;
    int M0 = nsLine[U[0]];
    for (int t = 0; t < DEG; t++) {
        int e = L[M0][t];
        if (bs_has(Tset, e)) continue;
        int U1[NNS], n1 = 0;
        for (int j = 0; j < nU; j++) {
            int k = U[j];
            if (!bs_has(nsBit[e], k)) U1[n1++] = k;
        }
        chosen[nch] = e;
        if (cover_search(U1, n1, left - 1, chosen, nch + 1)) return 1;
    }
    return 0;
}

static void final_check(void) {
    finalChecks++;
    int U[NNS], nU = 0;
    for (int w = 0; w < 3; w++) {
        uint64_t x = ~covw[w];
        while (x) {
            int b = __builtin_ctzll(x);
            x &= x - 1;
            int k = (w << 6) + b;
            if (k < NNS) U[nU++] = k;
        }
    }
    if (nU != deadCnt) { fprintf(stderr, "SANITY FAIL |U|=%d dead=%d\n", nU, deadCnt); exit(3); }
    if (nU > 5 * extras) { leafTooMany++; return; }
    int chosen[8], nch = 0;
    cover_search(U, nU, extras, chosen, nch);
}

/* ------------------------- witness verification ------------------------- */

static int verify_set(const int *pts, int n, int *Eout, int *hist_out) {
    int seen[NP] = {0};
    for (int j = 0; j < n; j++) {
        int p = pts[j];
        if (p < 0 || p >= NP) { printf("  verify: point %d out of range\n", p); return 0; }
        if (seen[p]) { printf("  verify: duplicate point %d\n", p); return 0; }
        seen[p] = 1;
    }
    int E = 0;
    for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) if (collinear(pts[a], pts[b])) E++;
    *Eout = E;
    int hist[16] = {0};
    int allmet = 1;
    for (int l = 0; l < NL; l++) {
        int c = 0;
        for (int j = 0; j < DEG; j++) if (seen[L[l][j]]) c++;
        hist[c > 15 ? 15 : c]++;
        if (c == 0) allmet = 0;
    }
    for (int k = 0; k <= 15; k++) hist_out[k] = hist[k];
    printf("  verify: |C|=%d distinct=1 E=%d allLinesMet=%d\n", n, E, allmet);
    printf("  verify: line histogram {");
    for (int k = 1; k <= 15; k++) if (hist[k]) printf("%d:%d%s", k, hist[k], (k < 15 ? "," : ""));
    printf("}\n");
    return allmet;
}

static void report_witness(void) {
    int pts[64], n = 0;
    for (int i = 0; i < NCLS; i++) pts[n++] = witnessCls[i];
    for (int j = 0; j < witnessK; j++) pts[n++] = witnessExtra[j];
    printf("WITNESS n=%d E=%d node=%lld\n", n, witnessE, firstWitnessNode);
    printf("WITNESS_POINTS");
    for (int j = 0; j < n; j++) printf(" %d", pts[j]);
    printf("\n");
    int E2, h[16];
    verify_set(pts, n, &E2, h);
}

/* --------------------------- seed diagnostics --------------------------- */

static void seed_mode(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) { fprintf(stderr, "cannot open seed %s\n", path); exit(2); }
    int pts[256], n = 0;
    while (n < 256 && fscanf(f, "%d", &pts[n]) == 1) n++;
    fclose(f);
    printf("SEED n=%d\n", n);
    int E, h[16];
    verify_set(pts, n, &E, h);
    int cnt[NCLS] = {0}, extrasPts[64], nextra = 0;
    int Tseed[NCLS];
    for (int i = 0; i < NCLS; i++) Tseed[i] = -1;
    for (int j = 0; j < n; j++) {
        int c = ptClass[pts[j]];
        cnt[c]++;
        if (Tseed[c] < 0) Tseed[c] = pts[j];
        else extrasPts[nextra++] = pts[j];
    }
    printf("SEED classes:");
    for (int i = 0; i < NCLS; i++) printf(" %d", cnt[i]);
    printf("\nSEED extras=%d", nextra);
    for (int j = 0; j < nextra; j++) printf(" %d", extrasPts[j]);
    printf("\n");
    for (int i = 0; i < NCLS; i++) T[i] = Tseed[i];
    Tset[0] = Tset[1] = Tset[2] = 0;
    for (int i = 0; i < NCLS; i++) Tset[T[i] >> 6] |= 1ULL << (T[i] & 63);
    int E_T = 0;
    for (int i = 0; i < NCLS; i++) for (int j = 0; j < i; j++) if (collinear(T[i], T[j])) E_T++;
    printf("SEED E_T=%d\n", E_T);
    covw[0] = covw[1] = covw[2] = 0;
    for (int k = 0; k < NNS; k++) {
        int covk = 0;
        for (int j = 0; j < DEG; j++) if (bs_has(Tset, L[nsLine[k]][j])) { covk = 1; break; }
        if (covk) covw[k >> 6] |= 1ULL << (k & 63);
    }
    int U[NNS], nU = 0;
    for (int k = 0; k < NNS; k++) if (!bs_has(covw, k)) U[nU++] = k;
    deadCnt = nU;
    curE = E_T;
    printf("SEED U=%d:", nU);
    for (int j = 0; j < nU; j++) printf(" L%d", nsLine[U[j]]);
    printf("\n");
    ecapFinal = 1000000000;
    extras = nextra;
    found = 0;
    int chosen[8], nch = 0;
    cover_search(U, nU, extras, chosen, nch);
    printf("SEED cover_search: found=%d blockingSets=%lld", found, blockingSets);
    if (found) {
        printf(" E=%d extras:", witnessE);
        for (int j = 0; j < witnessK; j++) printf(" %d", witnessExtra[j]);
    }
    printf("\n");
}

/* -------------------------------- main --------------------------------- */

int main(int argc, char **argv) {
    if (argc < 8) {
        fprintf(stderr, "usage: %s board extras ecapT ecapFinal maxDead branch nodeCap [seedfile]\n", argv[0]);
        return 2;
    }
    const char *board = argv[1];
    extras = atoi(argv[2]);
    ecapT = atoi(argv[3]);
    ecapFinal = atoi(argv[4]);
    maxDead = atoi(argv[5]);
    int branch = atoi(argv[6]);
    nodeCap = atoll(argv[7]);
    const char *seed = (argc > 8) ? argv[8] : NULL;

    t0global = now_ns();
    if (!read_board(board)) return 1;
    if (!build_spread()) return 1;
    if (!build_tables()) return 1;

    printf("BOARD %s points=%d lines=%d spread=26\n", board, NP, NL);
    printf("SPREAD");
    for (int i = 0; i < NCLS; i++) printf(" %d", spreadLine[i]);
    printf("\nCLASSES");
    for (int i = 0; i < NCLS; i++) {
        printf(" |");
        for (int j = 0; j < DEG; j++) printf(" %d", classPt[i][j]);
    }
    printf("\nPARAMS extras=%d ecapT=%d ecapFinal=%d maxDead=%d branch=%d nodeCap=%lld\n",
           extras, ecapT, ecapFinal, maxDead, branch, nodeCap);

    if (seed) { seed_mode(seed); return 0; }

    covw[0] = covw[1] = covw[2] = 0;
    curE = deadCnt = 0;
    Tset[0] = Tset[1] = Tset[2] = 0;
    if (branch < 0) {
        dfs(0);
    } else {
        /* root branch: class 0 fixed; the branch counts only depths 1..26, so
         * the six branch histograms sum to the full tree minus its root. */
        nodes = 0;
        int p = classPt[0][branch];
        T[0] = p;
        Tset[p >> 6] |= 1ULL << (p & 63);
        uint64_t o0 = covw[0], o1 = covw[1], o2 = covw[2];
        (void)o0; (void)o1; (void)o2;
        covw[0] |= coverMask[p][0];
        covw[1] |= coverMask[p][1];
        covw[2] |= coverMask[p][2];
        int add = pc(completeMask[0][0] & ~covw[0]) + pc(completeMask[0][1] & ~covw[1])
                + pc(completeMask[0][2] & ~covw[2]);
        deadCnt = add;
        if (deadCnt <= maxDead) dfs(1);
    }
    long long t1 = now_ns();
    printf("HIST");
    for (int d = 0; d <= NCLS; d++) printf(" %lld", hist[d]);
    printf("\nPRUNE_E");
    for (int d = 0; d <= NCLS; d++) printf(" %lld", pruneE[d]);
    printf("\nPRUNE_D");
    for (int d = 0; d <= NCLS; d++) printf(" %lld", pruneD[d]);
    printf("\nNODES %lld\n", nodes);
    printf("LEAVES %lld\n", finalChecks);
    printf("LEAF_TOO_MANY %lld\n", leafTooMany);
    printf("BLOCKING_SETS %lld\n", blockingSets);
    long long pe = 0, pd = 0, succ = 0;
    for (int d = 0; d <= NCLS; d++) { pe += pruneE[d]; pd += pruneD[d]; }
    for (int d = 1; d <= NCLS; d++) succ += hist[d];
    printf("AUDIT prunes_e=%lld prunes_d=%lld successes=%lld attempts=%lld\n", pe, pd, succ,
           6 * (nodes - hist[NCLS]));
    printf("STATUS %s\n", found ? "WITNESS" : (capped ? "CAPPED" : "EXHAUSTIVE"));
    printf("WALL_MS %lld\n", (t1 - t0global) / 1000000LL);
    if (found) report_witness();
    fflush(stdout);
    return 0;
}
