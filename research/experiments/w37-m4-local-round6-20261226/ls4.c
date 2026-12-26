/* Fast load-based local search for m=4 line-side covers of W(3,7).
 *
 * S is a 200-subset of the 400 isotropic lines.  loads[p] = # selected lines
 * through point p.  I(S) = # intersecting unordered selected pairs
 *       = sum_p C(loads[p],2), and  sum_p (loads[p]-4)^2 = 2*I - 4800.
 * Hence S is an m=4 cover (all loads exactly 4) iff I = 2400.
 *
 * Exact swap delta (a in S -> b outside S), derived from point loads:
 *   d = -sum_{p in a} loads[p] + 8 + sum_{p in b} loads[p] - [a meets b].
 * (Remove a first; every point of a loses C(l,2) by -(l-1), every point of b
 * gains the post-removal load; a,b share at most one point.)
 *
 * Two equivalent incremental representations are maintained in different
 * modes:
 *  - loads[p] only: a proposal costs 16 loads reads; an accepted swap costs
 *    16 load updates.  Used by random-swap simulated annealing (sa).
 *  - loads[p] plus lineSum[v] = sum_{p in v} loads[p]: a swap delta is
 *    -lineSum[a] + 8 + lineSum[b] - adj(a,b) in O(1); accepted swaps update
 *    lineSum along the 8 points x 8 lines (114 increments).  Used by full
 *    neighbourhood tabu (tabu) and steepest-descent ILS (ils).
 *
 * Every state with curI == 2400 is double-checked against loads[p]==4 for
 * all p, deduplicated by exact 400-bit mask, and appended to --out as one line
 * "HIT mode=.. seed=.. iters=.. time=.. mask=<112 hex digits>".
 * Output is in wplane line indexing; bit i = line i.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>

#define N 400
#define K 200
#define DEG 56
#define MAXD 128

static int lpts[N][DEG];          /* 8 point indices per line */
static int through[N][DEG];       /* 8 line indices per point (filled from lpts) */
static unsigned char adjm[N][N];  /* 1 iff two distinct lines intersect */
static int loads[N];
static int lineSum[N];
static int sel[K], unsel[N - K], posSel[N], posUnsel[N], inS[N];
static int curI;
static int inited;

static uint64_t rngstate;
static inline uint64_t rnd64(void) {
    uint64_t z = (rngstate += 0x9e3779b97f4a7c15ULL);
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31);
}
static inline double urand(void) { return (rnd64() >> 11) * (1.0 / 9007199254740992.0); }
static inline int irand(int n) { return (int)(rnd64() % (uint64_t)n); }
static double now(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

/* ---------- hit dedup + writer ---------- */
#define HSIZE (1 << 17)
static uint64_t hbits[HSIZE][7];
static unsigned char hused[HSIZE];
static unsigned long long hits_raw, hits_unique, hits_written, hits_capped;
static FILE *outf;
static const char *g_mode = "?";
static unsigned long long g_seed;
static unsigned long long g_iters;
static double g_t0;
static int g_maxhits = 5000;

static inline uint64_t mix64(uint64_t x) {
    x ^= x >> 33; x *= 0xff51afd7ed558ccdULL;
    x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL;
    x ^= x >> 33; return x;
}
static int record_hit(int check) {
    if (curI != 2400) return 0;
    int bad = 0;
    if (check) for (int p = 0; p < N; p++) if (loads[p] != 4) bad++;
    if (bad) {
        fprintf(stderr, "FATAL: curI=2400 but %d bad loads\n", bad);
        exit(3);
    }
    hits_raw++;
    uint64_t bits[7] = {0, 0, 0, 0, 0, 0, 0};
    for (int k = 0; k < K; k++) { int v = sel[k]; bits[v >> 6] |= 1ULL << (v & 63); }
    uint64_t h = 0x123456789abcdefULL;
    for (int i = 0; i < 7; i++) h = mix64(h ^ bits[i] ^ (0x9e3779b97f4a7c15ULL * (uint64_t)(i + 1)));
    uint64_t ix = h & (HSIZE - 1);
    while (hused[ix]) {
        if (!memcmp(hbits[ix], bits, sizeof(bits))) return 0; /* duplicate */
        ix = (ix + 1) & (HSIZE - 1);
    }
    hused[ix] = 1;
    memcpy(hbits[ix], bits, sizeof(bits));
    hits_unique++;
    if (hits_written >= (unsigned long long)g_maxhits) { hits_capped++; return 1; }
    hits_written++;
    double el = now() - g_t0;
    /* canonical sorted line list needed for writing? mask enough, plus list */
    int out[K];
    memcpy(out, sel, sizeof(out));
    for (int i = 0; i < K; i++)
        for (int j = i + 1; j < K; j++)
            if (out[j] < out[i]) { int t = out[i]; out[i] = out[j]; out[j] = t; }
    if (outf) {
        fprintf(outf, "HIT mode=%s seed=%llu iters=%llu time=%.4f mask=", g_mode, g_seed, g_iters, el);
        for (int i = 6; i >= 0; i--) fprintf(outf, "%016llx", (unsigned long long)bits[i]);
        fputs(" lines=", outf);
        for (int i = 0; i < K; i++) fprintf(outf, "%d%s", out[i], i + 1 == K ? "\n" : ",");
        fflush(outf);
    }
    printf("HIT mode=%s seed=%llu iters=%llu time=%.4f mask=", g_mode, g_seed, g_iters, el);
    for (int i = 6; i >= 0; i--) printf("%016llx", (unsigned long long)bits[i]);
    printf(" unique=%llu\n", hits_unique);
    fflush(stdout);
    return 1;
}

/* ---------- state maintenance ---------- */
static void recompute_I(void) {
    curI = 0;
    for (int p = 0; p < N; p++) curI += loads[p] * (loads[p] - 1) / 2;
}
static void recompute_lineSum(void) {
    for (int v = 0; v < N; v++) {
        int s = 0;
        for (int q = 0; q < 8; q++) s += loads[lpts[v][q]];
        lineSum[v] = s;
    }
}
static void random_init(void) {
    int perm[N];
    for (int i = 0; i < N; i++) perm[i] = i;
    for (int i = 0; i < K; i++) {
        int j = i + irand(N - i);
        int t = perm[i]; perm[i] = perm[j]; perm[j] = t;
    }
    memset(loads, 0, sizeof(loads));
    memset(inS, 0, sizeof(inS));
    for (int k = 0; k < K; k++) {
        int v = perm[k];
        inS[v] = 1; sel[k] = v; posSel[v] = k;
        for (int q = 0; q < 8; q++) loads[lpts[v][q]]++;
    }
    int nu = 0;
    for (int v = 0; v < N; v++) if (!inS[v]) { posUnsel[v] = nu; unsel[nu++] = v; }
    recompute_I();
    recompute_lineSum();
    inited = 1;
}
static void set_init(const int *list) {
    memset(loads, 0, sizeof(loads));
    memset(inS, 0, sizeof(inS));
    for (int k = 0; k < K; k++) {
        int v = list[k];
        inS[v] = 1; sel[k] = v; posSel[v] = k;
        for (int q = 0; q < 8; q++) loads[lpts[v][q]]++;
    }
    int nu = 0;
    for (int v = 0; v < N; v++) if (!inS[v]) { posUnsel[v] = nu; unsel[nu++] = v; }
    recompute_I();
    recompute_lineSum();
    inited = 1;
}

static inline int delta_loads(int a, int b) {
    int sa = 0, sb = 0;
    for (int q = 0; q < 8; q++) { sa += loads[lpts[a][q]]; sb += loads[lpts[b][q]]; }
    return -sa + 8 + sb - adjm[a][b];
}
/* swap using precomputed exact delta; updates loads + sel/unsel */
static inline void apply_loads(int ia, int ib, int d) {
    int a = sel[ia], b = unsel[ib];
    curI += d;
    for (int q = 0; q < 8; q++) loads[lpts[a][q]]--;
    for (int q = 0; q < 8; q++) loads[lpts[b][q]]++;
    inS[a] = 0; inS[b] = 1;
    sel[ia] = b; posSel[b] = ia;
    unsel[ib] = a; posUnsel[a] = ib;
}
/* swap using precomputed exact delta; updates loads + lineSum + sel/unsel */
static inline void apply_ls(int ia, int ib, int d) {
    int a = sel[ia], b = unsel[ib];
    curI += d;
    /* remove a: loads on its points decrease */
    for (int q = 0; q < 8; q++) {
        int p = lpts[a][q];
        loads[p]--;
        for (int r = 0; r < 8; r++) {
            int v = through[p][r];
            if (v != a) lineSum[v]--;
        }
    }
    lineSum[a] -= 8;
    /* add b */
    for (int q = 0; q < 8; q++) {
        int p = lpts[b][q];
        loads[p]++;
        for (int r = 0; r < 8; r++) {
            int v = through[p][r];
            if (v != b) lineSum[v]++;
        }
    }
    lineSum[b] += 8;
    inS[a] = 0; inS[b] = 1;
    sel[ia] = b; posSel[b] = ia;
    unsel[ib] = a; posUnsel[a] = ib;
}

/* ---------- SA (loads only) ---------- */
static void run_sa(double secs, unsigned long long cyc_iters, double T0, double T1,
                   unsigned long long warmup) {
    double t0 = g_t0;
    unsigned long long total = 0, accepted = 0, cycles = 0, hits = 0;
    int bestI = 1000000, bestAtEnd = 1000000;
    int hist[5000]; memset(hist, 0, sizeof(hist));
    double cyc_secs_sum = 0;
    (void)warmup;
    float ptab[MAXD + 1];
    int tstamp = -1;
    while (now() - t0 < secs) {
        random_init();
        int cbest = curI;
        unsigned long long it = 0;
        int hit = 0;
        double logratio = log(T1 / T0) / (double)cyc_iters;
        for (it = 0; it < cyc_iters; it++) {
            if ((it & 8191) == 0) {
                if (now() - t0 >= secs) break;
                /* refresh acceptance table every 1024 iters */
            }
            if ((it & 1023) == 0 || tstamp < 0) {
                double T = T0 * exp(logratio * (double)it);
                if (T < 1e-6) T = 1e-6;
                ptab[0] = 1.0f;
                for (int dd = 1; dd <= MAXD; dd++) ptab[dd] = (float)exp(-(double)dd / T);
                tstamp = 0;
            }
            int ia = irand(K), ib = irand(K);
            int a = sel[ia], b = unsel[ib];
            int d = delta_loads(a, b);
            int acc;
            if (d <= 0) acc = 1;
            else if (d <= MAXD) acc = (urand() < (double)ptab[d]);
            else acc = (urand() < exp(-(double)d / (T0 * exp(logratio * (double)it))));
            if (acc) {
                apply_loads(ia, ib, d);
                accepted++;
                if (curI < cbest) cbest = curI;
                if (curI == 2400) {
                    /* consistency: rebuild I from loads and compare */
                    int save = curI; recompute_I();
                    if (save != curI || curI != 2400) { fprintf(stderr, "FATAL I tracking\n"); exit(3); }
                    g_iters = total + it + 1;
                    hit = record_hit(1);
                    hits++;
                    break;
                }
            }
        }
        total += it;
        cycles++;
        if (cbest < bestI) bestI = cbest;
        if (cbest < 5000) hist[cbest]++;
        if (cbest < bestAtEnd) bestAtEnd = cbest;
        if (hit) {
            if (hits <= 5 || (hits & 63) == 0) {
                printf("PROGRESS mode=sa seed=%llu cycles=%llu total_iters=%llu accepted=%llu elapsed=%.3f bestI=%d hits=%llu\n",
                       g_seed, cycles, total, accepted, now() - t0, bestI, hits);
                fflush(stdout);
            }
            continue;
        }
        if ((cycles & 63) == 0) {
            printf("PROGRESS mode=sa seed=%llu cycles=%llu total_iters=%llu accepted=%llu elapsed=%.3f bestI=%d last_cycle_best=%d hits=%llu\n",
                   g_seed, cycles, total, accepted, now() - t0, bestI, cbest, hits);
            fflush(stdout);
        }
    }
    printf("SUMMARY mode=sa seed=%llu cycles=%llu total_iters=%llu accepted=%llu elapsed=%.3f bestI=%d hits=%llu unique=%llu written=%llu capped=%llu\n",
           g_seed, cycles, total, accepted, now() - t0, bestI, hits, hits_unique, hits_written, hits_capped);
    printf("HIST mode=sa seed=%llu bestI=%d", g_seed, bestI);
    for (int i = 0; i < 5000; i++) if (hist[i]) printf(" %d:%d", i, hist[i]);
    printf("\n");
    fflush(stdout);
}

/* ---------- full-neighbourhood tabu ---------- */
static void run_tabu(double secs, int tenure, int restart_steps) {
    double t0 = g_t0;
    unsigned long long iters = 0, rounds = 0;
    int bestI = 1000000, bestAtEnd = 1000000;
    int hist[5000]; memset(hist, 0, sizeof(hist));
    int rounds_hist[64]; memset(rounds_hist, 0, sizeof(rounds_hist));
    while (now() - t0 < secs) {
        random_init();
        int cbest = curI;
        int localBest = curI;
        int hit = 0;
        int tabu[N];
        for (int v = 0; v < N; v++) tabu[v] = -1000000000;
        int st;
        for (st = 0; st < restart_steps; st++) {
            if ((st & 127) == 0 && now() - t0 >= secs) break;
            int bestD = 1000000000, ba = -1, bb = -1, ties = 0;
            int aspD = 1000000000, aa = -1, ab = -1;
            for (int ia = 0; ia < K; ia++) {
                int a = sel[ia];
                int base = 8 - lineSum[a];
                int ta = tabu[a];
                const unsigned char *row = adjm[a];
                for (int ib = 0; ib < K; ib++) {
                    int b = unsel[ib];
                    int d = base + lineSum[b] - row[b];
                    int ni = curI + d;
                    if (ni < bestI && d < aspD) { aspD = d; aa = ia; ab = ib; }
                    if (ta > st || tabu[b] > st) continue;
                    if (d < bestD) { bestD = d; ba = ia; bb = ib; ties = 1; }
                    else if (d == bestD) { ties++; if (irand(ties) == 0) { ba = ia; bb = ib; } }
                }
            }
            int ia = ba, ib = bb;
            if (aa >= 0 && aspD <= bestD) { ia = aa; ib = ab; }
            if (ia < 0) break;
            int a = sel[ia], b = unsel[ib];
            int d = 8 - lineSum[a] + lineSum[b] - adjm[a][b];
            if (d != bestD && !(ia == aa && ib == ab)) { fprintf(stderr, "FATAL delta mismatch %d %d\n", d, bestD); exit(3); }
            apply_ls(ia, ib, d);
            iters++;
            int ten = tenure + irand(tenure + 1);
            tabu[a] = st + ten;
            tabu[b] = st + ten / 2;
            if (curI < cbest) cbest = curI;
            if (curI < localBest) localBest = curI;
            if (curI < bestI) bestI = curI;
            if (curI == 2400) {
                int save = curI; recompute_I();
                if (save != curI) { fprintf(stderr, "FATAL I tracking tabu\n"); exit(3); }
                g_iters = iters;
                record_hit(1);
                hit = 1;
                break;
            }
            if ((st & 4095) == 4095) {
                printf("TABU mode=tabu seed=%llu rounds=%llu st=%d iters=%llu elapsed=%.3f curI=%d localBest=%d bestI=%d\n",
                       g_seed, rounds + 1, st, iters, now() - t0, curI, localBest, bestI);
                fflush(stdout);
            }
        }
        rounds++;
        if (cbest < bestI) bestI = cbest;
        if (cbest < 5000) hist[cbest]++;
        if (cbest < bestAtEnd) bestAtEnd = cbest;
        int rbin = st * 64 / restart_steps; if (rbin > 63) rbin = 63;
        if (!hit) rounds_hist[rbin]++;
        if ((rounds & 7) == 0 || hit) {
            printf("ROUND mode=tabu seed=%llu round=%llu st=%d iters=%llu elapsed=%.3f round_best=%d bestI=%d hits=%llu unique=%llu\n",
                   g_seed, rounds, st, iters, now() - t0, cbest, bestI, hits_raw, hits_unique);
            fflush(stdout);
        }
    }
    printf("SUMMARY mode=tabu seed=%llu rounds=%llu iters=%llu elapsed=%.3f bestI=%d hits=%llu unique=%llu written=%llu capped=%llu\n",
           g_seed, rounds, iters, now() - t0, bestI, hits_raw, hits_unique, hits_written, hits_capped);
    printf("HIST mode=tabu seed=%llu bestI=%d", g_seed, bestI);
    for (int i = 0; i < 5000; i++) if (hist[i]) printf(" %d:%d", i, hist[i]);
    printf(" STOPPEDBIN");
    for (int i = 0; i < 64; i++) if (rounds_hist[i]) printf(" %d:%d", i, rounds_hist[i]);
    printf("\n");
    fflush(stdout);
}

/* ---------- steepest descent + ILS ---------- */
static int descent(unsigned long long *steps) {
    while (1) {
        int bestD = 0, ba = -1, bb = -1, ties = 0;
        for (int ia = 0; ia < K; ia++) {
            int a = sel[ia];
            int base = 8 - lineSum[a];
            const unsigned char *row = adjm[a];
            for (int ib = 0; ib < K; ib++) {
                int b = unsel[ib];
                int d = base + lineSum[b] - row[b];
                if (d < bestD) { bestD = d; ba = ia; bb = ib; ties = 1; }
                else if (d == bestD && d < 0) { ties++; if (irand(ties) == 0) { ba = ia; bb = ib; } }
            }
        }
        if (bestD >= 0) break;
        int a = sel[ba], b = unsel[bb];
        int d = 8 - lineSum[a] + lineSum[b] - adjm[a][b];
        if (d != bestD) { fprintf(stderr, "FATAL descent delta %d %d\n", d, bestD); exit(3); }
        apply_ls(ba, bb, d);
        (*steps)++;
        if ((*steps & 65535) == 0) {
            int save = curI; recompute_I();
            if (save != curI) { fprintf(stderr, "FATAL I tracking descent\n"); exit(3); }
        }
    }
    return curI;
}

static void run_ils(double secs, int kick, int accept_mode) {
    double t0 = g_t0;
    unsigned long long iters = 0, restarts = 0, kicks = 0, hits = 0;
    int bestI = 1000000;
    int hist[5000]; memset(hist, 0, sizeof(hist));
    int curMin[K], curImin = 1000000;
    while (now() - t0 < secs) {
        random_init();
        restarts++;
        int Imin = descent(&iters);
        memcpy(curMin, sel, sizeof(curMin));
        curImin = Imin;
        if (Imin < bestI) bestI = Imin;
        if (Imin < 5000) hist[Imin]++;
        if (Imin == 2400) {
            g_iters = iters; hits++;
            record_hit(1);
            continue;
        }
        for (int loop = 0; loop < 100000; loop++) {
            if (now() - t0 >= secs) break;
            /* kick from current local minimum */
            int kk = kick + irand(3);
            for (int k = 0; k < kk; k++) {
                int ia = irand(K), ib = irand(K);
                int a = sel[ia], b = unsel[ib];
                int d = 8 - lineSum[a] + lineSum[b] - adjm[a][b];
                apply_ls(ia, ib, d);
            }
            iters += kk;
            kicks++;
            int Inew = descent(&iters);
            if (Inew < bestI) bestI = Inew;
            if (Inew < 5000) hist[Inew]++;
            if (Inew == 2400) {
                g_iters = iters; hits++;
                record_hit(1);
                break; /* new random restart */
            }
            int accept = 0;
            if (accept_mode == 0) accept = (Inew <= curImin);
            else if (accept_mode == 1) accept = (Inew < curImin + 4);
            else accept = 1;
            if (accept) { memcpy(curMin, sel, sizeof(curMin)); curImin = Inew; }
            else { set_init(curMin); }
            if ((kicks & 1023) == 0) {
                printf("ILS seed=%llu restarts=%llu kicks=%llu iters=%llu elapsed=%.3f curMin=%d bestI=%d hits=%llu\n",
                       g_seed, restarts, kicks, iters, now() - t0, curImin, bestI, hits);
                fflush(stdout);
            }
        }
        if (restarts % 4 == 0) {
            printf("ILS_RESTART seed=%llu restarts=%llu kicks=%llu iters=%llu elapsed=%.3f bestI=%d hits=%llu\n",
                   g_seed, restarts, kicks, iters, now() - t0, bestI, hits);
            fflush(stdout);
        }
    }
    printf("SUMMARY mode=ils seed=%llu restarts=%llu kicks=%llu iters=%llu elapsed=%.3f bestI=%d hits=%llu unique=%llu written=%llu capped=%llu\n",
           g_seed, restarts, kicks, iters, now() - t0, bestI, hits, hits_unique, hits_written, hits_capped);
    printf("HIST mode=ils seed=%llu bestI=%d", g_seed, bestI);
    for (int i = 0; i < 5000; i++) if (hist[i]) printf(" %d:%d", i, hist[i]);
    printf("\n");
    fflush(stdout);
}

/* ---------- seeded basin hopping around known valid covers ---------- */
static int seedLines[K];
static int seedLoaded;
static void load_seed(const char *path) {
    FILE *fi = fopen(path, "r");
    if (!fi) { perror("init"); exit(2); }
    char buf[4096];
    int n = 0, x;
    while (n < K && fscanf(fi, "%d", &x) == 1) seedLines[n++] = x;
    fclose(fi);
    if (n != K) { fprintf(stderr, "init length %d\n", n); exit(2); }
    unsigned char seen[N]; memset(seen, 0, sizeof(seen));
    for (int i = 0; i < K; i++) {
        if (seedLines[i] < 0 || seedLines[i] >= N || seen[seedLines[i]]) { fprintf(stderr, "bad seed line\n"); exit(2); }
        seen[seedLines[i]] = 1;
    }
    seedLoaded = 1;
}

/* Each trial: reset to a known valid cover, apply k uniformly random swaps
 * (k in [kmin,kmax]), then steepest descent on I to a local minimum.  If the
 * endpoint has I=2400 it is a valid m=4 cover and is recorded/deduplicated. */
static void run_basin(double secs, int kmin, int kmax, unsigned long long max_trials, int report) {
    if (!seedLoaded) { fprintf(stderr, "basin needs --init\n"); exit(2); }
    double t0 = g_t0;
    unsigned long long trials = 0, iters = 0, hits = 0, ret_init = 0;
    int bestI = 1000000, hist[5000];
    memset(hist, 0, sizeof(hist));
    while (now() - t0 < secs && trials < max_trials) {
        set_init(seedLines);
        int kk = kmin + irand(kmax - kmin + 1);
        for (int k = 0; k < kk; k++) {
            int ia = irand(K), ib = irand(K);
            int a = sel[ia], b = unsel[ib];
            int d = 8 - lineSum[a] + lineSum[b] - adjm[a][b];
            apply_ls(ia, ib, d);
            iters++;
        }
        int Istart = curI;
        int I = descent(&iters);
        trials++;
        if (I < bestI) bestI = I;
        if (I < 5000) hist[I]++;
        if (I == 2400) {
            hits++;
            g_iters = iters;
            if (record_hit(1)) {
                printf("BASIN_NEW seed=%llu trial=%llu k=%d Istart=%d iters=%llu elapsed=%.3f raw=%llu unique=%llu\n",
                       g_seed, trials, kk, Istart, iters, now() - t0, hits_raw, hits_unique);
                fflush(stdout);
            } else ret_init++;
        }
        if (report && (trials & 8191) == 0) {
            printf("BASIN mode=basin seed=%llu trials=%llu iters=%llu elapsed=%.3f lastIstart=%d lastI=%d bestEndI=%d raw=%llu unique=%llu returned_init=%llu\n",
                   g_seed, trials, iters, now() - t0, Istart, I, bestI, hits_raw, hits_unique, ret_init);
            fflush(stdout);
        }
    }
    printf("SUMMARY mode=basin seed=%llu k=%d..%d trials=%llu iters=%llu elapsed=%.3f bestEndI=%d raw_valid=%llu unique=%llu written=%llu returned_init=%llu capped=%llu\n",
           g_seed, kmin, kmax, trials, iters, now() - t0, bestI, hits_raw, hits_unique, hits_written, ret_init, hits_capped);
    printf("HIST mode=basin seed=%llu k=%d..%d", g_seed, kmin, kmax);
    for (int i = 0; i < 5000; i++) if (hist[i]) printf(" %d:%d", i, hist[i]);
    printf("\n");
    fflush(stdout);
}

/* ---------- zero-delta plateau walk with greedy negative exits ----------
 * From --init, at each state scan the full 40,000 single-swap neighbourhood.
 * If any move has d<0, take the most negative one (steepest descent step);
 * otherwise take a uniformly random d==0 move and continue.  Stops at a
 * strict local minimum (no d<=0 moves) or when time/steps run out. */
static void run_plateau(double secs, unsigned long long max_steps, int check_every) {
    if (!seedLoaded) { fprintf(stderr, "plateau needs --init\n"); exit(2); }
    set_init(seedLines);
    double t0 = g_t0;
    unsigned long long steps = 0, negsteps = 0;
    int startI = curI, bestI = curI;
    int checks = 0, exits = 0;
    long long best2 = 1000000000;
    while (now() - t0 < secs && steps < max_steps) {
        if (check_every > 0 && (steps % (unsigned long long)check_every) == 0) {
            int dmin = 1000000000, ca1 = -1, ca2 = -1, cb1 = -1, cb2 = -1;
            for (int ia1 = 0; ia1 < K; ia1++) {
                int a1 = sel[ia1];
                const unsigned char *row1 = adjm[a1];
                for (int ia2 = ia1 + 1; ia2 < K; ia2++) {
                    int a2 = sel[ia2];
                    const unsigned char *row2 = adjm[a2];
                    int C = 16 - lineSum[a1] - lineSum[a2] + row1[a2];
                    int W[K];
                    for (int ib = 0; ib < K; ib++) {
                        int b = unsel[ib];
                        W[ib] = lineSum[b] - row1[b] - row2[b];
                    }
                    for (int ib1 = 0; ib1 < K; ib1++) {
                        int b1 = unsel[ib1];
                        int base = C + W[ib1];
                        const unsigned char *rowb = adjm[b1];
                        for (int ib2 = ib1 + 1; ib2 < K; ib2++) {
                            int d = base + W[ib2] + rowb[unsel[ib2]];
                            if (d < dmin) { dmin = d; ca1 = ia1; ca2 = ia2; cb1 = ib1; cb2 = ib2; }
                        }
                    }
                }
            }
            checks++;
            if (dmin < best2) best2 = dmin;
            printf("PLATEAU_CHECK seed=%llu steps=%llu check=%d curI=%d min2Delta=%d best2=%lld elapsed=%.3f\n",
                   g_seed, steps, checks, curI, dmin, best2, now() - t0);
            fflush(stdout);
            if (dmin <= 0 && ca1 >= 0) {
                int a1 = sel[ca1], a2 = sel[ca2], b1 = unsel[cb1], b2 = unsel[cb2];
                int d1 = 8 - lineSum[a1] + lineSum[b1] - adjm[a1][b1];
                apply_ls(ca1, cb1, d1);
                int ia2 = posSel[a2], ib2 = posUnsel[b2];
                apply_ls(ia2, ib2, dmin - d1);
                exits++;
                steps += 2;
                printf("PLATEAU_2EXIT seed=%llu steps=%llu newI=%d d2swap=%d elapsed=%.3f\n",
                       g_seed, steps, curI, dmin, now() - t0);
                fflush(stdout);
                if (curI < bestI) bestI = curI;
                if (curI == 2400) {
                    recompute_I();
                    g_iters = steps;
                    record_hit(1);
                    break;
                }
                continue;
            }
        }
        int bestD = 1000000000, ba = -1, bb = -1;
        long long zeros = 0;
        for (int ia = 0; ia < K; ia++) {
            int a = sel[ia];
            int base = 8 - lineSum[a];
            const unsigned char *row = adjm[a];
            for (int ib = 0; ib < K; ib++) {
                int b = unsel[ib];
                int d = base + lineSum[b] - row[b];
                if (d < bestD) { bestD = d; ba = ia; bb = ib; }
                if (d == 0) {
                    zeros++;
                    if (irand((int)(zeros > 2000000000LL ? 2000000000LL : zeros)) == 0) { }
                }
            }
        }
        if (bestD > 0) {
            printf("PLATEAU_STUCK mode=plateau seed=%llu steps=%llu negsteps=%llu curI=%d minPositive=%d elapsed=%.3f\n",
                   g_seed, steps, negsteps, curI, bestD, now() - t0);
            break;
        }
        int ia, ib;
        if (bestD < 0) {
            ia = ba; ib = bb; negsteps++;
        } else {
            /* second pass: reservoir sample a zero move */
            long long z = 0; ia = -1; ib = -1;
            for (int ta = 0; ta < K; ta++) {
                int a = sel[ta];
                int base = 8 - lineSum[a];
                const unsigned char *row = adjm[a];
                for (int tb = 0; tb < K; tb++) {
                    int b = unsel[tb];
                    if (base + lineSum[b] - row[b] == 0) {
                        z++;
                        if (irand((int)(z > 2000000000LL ? 2000000000LL : z)) == 0) { ia = ta; ib = tb; }
                    }
                }
            }
            if (ia < 0) break;
        }
        int a = sel[ia], b = unsel[ib];
        int d = 8 - lineSum[a] + lineSum[b] - adjm[a][b];
        apply_ls(ia, ib, d);
        steps++;
        if (curI < bestI) bestI = curI;
        if (curI == 2400) {
            int save = curI; recompute_I();
            if (save != curI) { fprintf(stderr, "FATAL I tracking plateau\n"); exit(3); }
            g_iters = steps;
            record_hit(1);
            break;
        }
        if ((steps & 65535) == 0) {
            printf("PLATEAU mode=plateau seed=%llu steps=%llu negsteps=%llu curI=%d bestI=%d elapsed=%.3f zeros_at_last=%lld\n",
                   g_seed, steps, negsteps, curI, bestI, now() - t0, zeros);
            fflush(stdout);
        }
    }
    printf("SUMMARY mode=plateau seed=%llu startI=%d finalI=%d bestI=%d steps=%llu negsteps=%llu checks=%d exits=%d best2=%lld elapsed=%.3f unique=%llu\n",
           g_seed, startI, curI, bestI, steps, negsteps, checks, exits, best2, now() - t0, hits_unique);
    fflush(stdout);
}

/* ---------- exhaustive 2-swap (two selected out, two unselected in) ----------
 * For current loads l_p and L[v]=lineSum[v], the exact change from
 *   S -> S - {a1,a2} + {b1,b2}   (a1,a2 in S; b1,b2 outside S)
 * is, with A the line-adjacency matrix,
 *   Delta = 16 - L[a1] - L[a2] + A[a1][a2]
 *             + W[b1] + W[b2] + A[b1][b2],
 *   W[b] = L[b] - A[a1][b] - A[a2][b].
 * This is derived by composing remove a1, add b1, remove a2, add b2.
 * Scans all C(200,2)^2 = 396,010,000 unordered 2-swaps per improvement step.
 * Greedily applies the most negative 2-swap until none remains or --steps. */
static void run_twoopt(double secs, int max_steps, int take_zero) {
    if (!seedLoaded) { fprintf(stderr, "twoopt needs --init\n"); exit(2); }
    set_init(seedLines);
    double t0 = g_t0;
    long long total_evals = 0;
    int bestDeltaSeen = 1000000000;
    for (int step = 0; step <= max_steps; step++) {
        bestDeltaSeen = 1000000000;
        int ba1 = -1, ba2 = -1, bb1 = -1, bb2 = -1;
        long long negcnt = 0, zerocnt = 0, evals = 0;
        int dmin = 1000000000;
        for (int ia1 = 0; ia1 < K; ia1++) {
            int a1 = sel[ia1];
            const unsigned char *row1 = adjm[a1];
            for (int ia2 = ia1 + 1; ia2 < K; ia2++) {
                int a2 = sel[ia2];
                const unsigned char *row2 = adjm[a2];
                int C = 16 - lineSum[a1] - lineSum[a2] + row1[a2];
                int W[K];
                for (int ib = 0; ib < K; ib++) {
                    int b = unsel[ib];
                    W[ib] = lineSum[b] - row1[b] - row2[b];
                }
                for (int ib1 = 0; ib1 < K; ib1++) {
                    int b1 = unsel[ib1];
                    int base = C + W[ib1];
                    const unsigned char *rowb = adjm[b1];
                    for (int ib2 = ib1 + 1; ib2 < K; ib2++) {
                        int b2 = unsel[ib2];
                        int d = base + W[ib2] + rowb[b2];
                        evals++;
                        if (d < 0) negcnt++;
                        else if (d == 0) zerocnt++;
                        if (d < dmin) {
                            dmin = d; ba1 = ia1; ba2 = ia2; bb1 = ib1; bb2 = ib2;
                        }
                        if (d == 0 && take_zero > 0) {
                            /* reservoir sample a zero move for plateau walk */
                            if (irand((int)(zerocnt > 2000000000LL ? 2000000000LL : zerocnt)) == 0) {
                                ba1 = ia1; ba2 = ia2; bb1 = ib1; bb2 = ib2;
                            }
                        }
                    }
                }
            }
        }
        total_evals += evals;
        if (dmin < bestDeltaSeen) bestDeltaSeen = dmin;
        printf("TWOOPT mode=twoopt seed=%llu step=%d curI=%d minDelta=%d neg=%lld zero=%lld moves=%d,%d,%d,%d evals=%lld elapsed=%.3f\n",
               g_seed, step, curI, dmin, negcnt, zerocnt,
               ba1 >= 0 ? sel[ba1] : -1, ba2 >= 0 ? sel[ba2] : -1,
               bb1 >= 0 ? unsel[bb1] : -1, bb2 >= 0 ? unsel[bb2] : -1,
               total_evals, now() - t0);
        fflush(stdout);
        if (dmin > 0 || ba1 < 0) break;
        if (dmin == 0 && !(take_zero > 0 && step < max_steps)) break;
        int a1 = sel[ba1], a2 = sel[ba2], b1 = unsel[bb1], b2 = unsel[bb2];
        int d1 = 8 - lineSum[a1] + lineSum[b1] - adjm[a1][b1];
        apply_ls(ba1, bb1, d1);
        int ia2 = posSel[a2], ib2 = posUnsel[b2];
        int d2 = dmin - d1;
        apply_ls(ia2, ib2, d2);
        printf("TWOOPT_APPLY step=%d newI=%d d1=%d d2=%d\n", step, curI, d1, d2);
        fflush(stdout);
        if (curI < 5000) {
            int save = curI; recompute_I();
            if (save != curI) { fprintf(stderr, "FATAL I tracking twoopt\n"); exit(3); }
        }
        if (curI == 2400) {
            g_iters = total_evals;
            record_hit(1);
            break;
        }
        if (now() - t0 >= secs) break;
    }
    printf("SUMMARY mode=twoopt seed=%llu finalI=%d minDeltaSeen=%d evals=%lld elapsed=%.3f unique=%llu\n",
           g_seed, curI, bestDeltaSeen, total_evals, now() - t0, hits_unique);
    fflush(stdout);
}

/* ---------- warm-start annealed repair from a supplied 200-line state ----------
 * Each cycle resets to the --init state, applies k in [kmin,kmax] random swaps
 * (k=0 means no kick), then anneals T0 -> T1 over cycle-iters random-swap
 * proposals using the loads-only delta.  Every exact I=2400 state is recorded.
 * Works for an exact known cover (k>=1) or a near-m4 state (k=0). */
static void run_warm(double secs, unsigned long long cyc_iters, double T0, double T1,
                     int kmin, int kmax) {
    if (!seedLoaded) { fprintf(stderr, "warm needs --init\n"); exit(2); }
    double t0 = g_t0;
    unsigned long long total = 0, accepted = 0, cycles = 0, hits = 0;
    int bestI = 1000000, bestEnd = 1000000;
    int hist[5000]; memset(hist, 0, sizeof(hist));
    float ptab[MAXD + 1];
    while (now() - t0 < secs) {
        set_init(seedLines);
        int kk = (kmin == 0 && kmax == 0) ? 0 : (kmin + irand(kmax - kmin + 1));
        for (int k = 0; k < kk; k++) {
            int ia = irand(K), ib = irand(K);
            int a = sel[ia], b = unsel[ib];
            int d = delta_loads(a, b);
            apply_loads(ia, ib, d);
            total++;
        }
        int cbest = curI;
        int hit = 0;
        double logratio = log(T1 / T0) / (double)cyc_iters;
        unsigned long long it;
        for (it = 0; it < cyc_iters; it++) {
            if ((it & 8191) == 0 && now() - t0 >= secs) break;
            double T = T0 * exp(logratio * (double)it);
            if ((it & 1023) == 0) {
                if (T < 1e-6) T = 1e-6;
                ptab[0] = 1.0f;
                for (int dd = 1; dd <= MAXD; dd++) ptab[dd] = (float)exp(-(double)dd / T);
            }
            int ia = irand(K), ib = irand(K);
            int a = sel[ia], b = unsel[ib];
            int d = delta_loads(a, b);
            int acc;
            if (d <= 0) acc = 1;
            else if (d <= MAXD) acc = (urand() < (double)ptab[d]);
            else acc = (urand() < exp(-(double)d / T));
            if (acc) {
                apply_loads(ia, ib, d);
                accepted++;
                if (curI < cbest) cbest = curI;
                if (curI == 2400) {
                    int save = curI; recompute_I();
                    if (save != curI || curI != 2400) { fprintf(stderr, "FATAL I tracking warm\n"); exit(3); }
                    g_iters = total + it + 1;
                    record_hit(1);
                    hits++;
                    hit = 1;
                    break;
                }
            }
        }
        total += it;
        cycles++;
        if (cbest < bestI) bestI = cbest;
        if (cbest < bestEnd) bestEnd = cbest;
        if (cbest < 5000) hist[cbest]++;
        if ((cycles & 31) == 0 || hit) {
            printf("WARM mode=warm seed=%llu cycles=%llu total_iters=%llu accepted=%llu elapsed=%.3f k=%d cycle_best=%d bestI=%d raw_hits=%llu unique=%llu\n",
                   g_seed, cycles, total, accepted, now() - t0, kk, cbest, bestI, hits, hits_unique);
            fflush(stdout);
        }
    }
    printf("SUMMARY mode=warm seed=%llu k=%d..%d cycles=%llu total_iters=%llu accepted=%llu elapsed=%.3f bestI=%d raw_valid=%llu unique=%llu written=%llu capped=%llu\n",
           g_seed, kmin, kmax, cycles, total, accepted, now() - t0, bestI, hits, hits_unique, hits_written, hits_capped);
    printf("HIST mode=warm seed=%llu k=%d..%d", g_seed, kmin, kmax);
    for (int i = 0; i < 5000; i++) if (hist[i]) printf(" %d:%d", i, hist[i]);
    printf("\n");
    fflush(stdout);
}

int main(int argc, char **argv) {
    const char *mode = "sa", *instance = "instance.txt", *out = NULL, *initfile = NULL;
    double secs = 10.0, T0 = 2.0, T1 = 0.08;
    unsigned long long seed = 1, cyc_iters = 2000000, warmup = 0;
    int tenure = 24, restart_steps = 4000, kick = 6, accept_mode = 0, maxhits = 5000;
    int kmin = 1, kmax = 1, basin_report = 0, two_steps = 100, take_zero = 0, check2 = 0;
    unsigned long long max_trials = 1000000000ULL;
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--mode") && i + 1 < argc) mode = argv[++i];
        else if (!strcmp(argv[i], "--instance") && i + 1 < argc) instance = argv[++i];
        else if (!strcmp(argv[i], "--out") && i + 1 < argc) out = argv[++i];
        else if (!strcmp(argv[i], "--init") && i + 1 < argc) initfile = argv[++i];
        else if (!strcmp(argv[i], "--seconds") && i + 1 < argc) secs = atof(argv[++i]);
        else if (!strcmp(argv[i], "--seed") && i + 1 < argc) seed = strtoull(argv[++i], NULL, 10);
        else if (!strcmp(argv[i], "--T0") && i + 1 < argc) T0 = atof(argv[++i]);
        else if (!strcmp(argv[i], "--T1") && i + 1 < argc) T1 = atof(argv[++i]);
        else if (!strcmp(argv[i], "--cycle-iters") && i + 1 < argc) cyc_iters = strtoull(argv[++i], NULL, 10);
        else if (!strcmp(argv[i], "--warmup") && i + 1 < argc) warmup = strtoull(argv[++i], NULL, 10);
        else if (!strcmp(argv[i], "--tenure") && i + 1 < argc) tenure = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--restart") && i + 1 < argc) restart_steps = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--kick") && i + 1 < argc) kick = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--accept") && i + 1 < argc) accept_mode = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--maxhits") && i + 1 < argc) maxhits = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--kmin") && i + 1 < argc) kmin = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--kmax") && i + 1 < argc) kmax = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--trials") && i + 1 < argc) max_trials = strtoull(argv[++i], NULL, 10);
        else if (!strcmp(argv[i], "--report") && i + 1 < argc) basin_report = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--steps") && i + 1 < argc) two_steps = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--zero") && i + 1 < argc) take_zero = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--check2") && i + 1 < argc) check2 = atoi(argv[++i]);
        else { fprintf(stderr, "unknown arg %s\n", argv[i]); return 2; }
    }
    rngstate = seed * 0x9e3779b97f4a7c15ULL + 0x123456789abcdefULL;
    if (rngstate == 0) rngstate = 1;
    FILE *f = fopen(instance, "r");
    if (!f) { perror("instance"); return 2; }
    int a, b;
    if (fscanf(f, "%d %d", &a, &b) != 2 || a != N || b != N) { fprintf(stderr, "bad header\n"); return 2; }
    for (int i = 0; i < N; i++)
        for (int q = 0; q < 8; q++) if (fscanf(f, "%d", &lpts[i][q]) != 1) { fprintf(stderr, "bad line rows\n"); return 2; }
    for (int i = 0; i < N; i++) {
        for (int q = 0; q < DEG; q++) {
            int x;
            if (fscanf(f, "%d", &x) != 1) { fprintf(stderr, "bad adj rows\n"); return 2; }
            adjm[i][x] = 1;
        }
    }
    fclose(f);
    for (int i = 0; i < N; i++) if (adjm[i][i]) { fprintf(stderr, "self adj\n"); return 2; }
    memset(through, 0, sizeof(through));
    int tc[N]; memset(tc, 0, sizeof(tc));
    for (int v = 0; v < N; v++)
        for (int q = 0; q < 8; q++) {
            int p = lpts[v][q];
            if (p < 0 || p >= N || tc[p] >= 8) { fprintf(stderr, "bad incidence\n"); return 2; }
            through[p][tc[p]++] = v;
        }
    for (int p = 0; p < N; p++) if (tc[p] != 8) { fprintf(stderr, "point degree %d != 8\n", tc[p]); return 2; }
    g_mode = mode; g_seed = seed; g_maxhits = maxhits; g_t0 = now();
    if (out) { outf = fopen(out, "a"); if (!outf) { perror("out"); return 2; } }
    if (initfile) load_seed(initfile);
    if (!strcmp(mode, "sa")) {
        run_sa(secs, cyc_iters, T0, T1, warmup);
    } else if (!strcmp(mode, "tabu")) run_tabu(secs, tenure, restart_steps);
    else if (!strcmp(mode, "ils")) run_ils(secs, kick, accept_mode);
    else if (!strcmp(mode, "basin")) run_basin(secs, kmin, kmax, max_trials, basin_report);
    else if (!strcmp(mode, "warm")) run_warm(secs, cyc_iters, T0, T1, kmin, kmax);
    else if (!strcmp(mode, "twoopt")) run_twoopt(secs, two_steps, take_zero);
    else if (!strcmp(mode, "plateau")) run_plateau(secs, max_trials, check2);
    else { fprintf(stderr, "bad mode\n"); return 2; }
    if (outf) fclose(outf);
    return 0;
}
