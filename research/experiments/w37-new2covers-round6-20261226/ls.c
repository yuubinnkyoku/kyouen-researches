/* Fast fixed-cardinality line-side 2-cover search for W(3,7).
 *
 * For a 100-subset S of the 400 isotropic lines let I(S) be the number of
 * intersecting pairs of selected lines.  Each pair meets in at most one point,
 * so I = sum_p C(load_p,2).  With sum_p load_p = 800 and 400 points,
 * sum_p (load_p-2)^2 = 2*(I-400), hence I>=400 and equality iff S is a 2-cover.
 * A swap a in S -> b outside S changes I by -deg_S(a)+deg_S(b)-[a~b].
 * We maintain deg_S[v] incrementally, making each swap delta O(1).
 *
 * Modes: sa (random-swap simulated annealing), tabu (full-neighbourhood tabu),
 * ils (steepest descent + random kicks).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>

#define N 400
#define K 100
#define DEG 56

static int adj[N][DEG];
static unsigned char adjm[N][N];
static int inS[N], sel[K], unsel[N-K], posSel[N], posUnsel[N];
static int allowed[N], pool[N], pool_size = N, nUnsel = N - K;
static int y0mask[N];
static int wmask[N];
static int use_weights = 0;
static int allvalid = 0;
static int degS[N];
static int curI;
static int bestI;
static int bestSel[K];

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

static void load_instance(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) { perror("instance"); exit(2); }
    int a, b;
    if (fscanf(f, "%d %d", &a, &b) != 2 || a != N || b != N) exit(2);
    /* instance.txt starts with 400 lines x 8 point indices; skip those rows */
    for (int i = 0; i < N * 8; i++) {
        int dummy;
        if (fscanf(f, "%d", &dummy) != 1) { fprintf(stderr, "bad line rows\n"); exit(2); }
    }
    for (int i = 0; i < N; i++) {
        int n = 0;
        while (n < DEG && fscanf(f, "%d", &adj[i][n]) == 1) n++;
        if (n != DEG) { fprintf(stderr, "bad adj row %d\n", i); exit(2); }
        for (int q = 0; q < DEG; q++) adjm[i][adj[i][q]] = 1;
    }
    fclose(f);
}

/* Read integer list, ignoring '#' comment lines and blank lines (also commas). */
static int read_int_list(const char *path, int *out, int maxn) {
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); exit(2); }
    char buf[65536];
    int n = 0;
    while (fgets(buf, sizeof(buf), f) && n < maxn) {
        char *p = buf;
        while (*p == ' ' || *p == '\t') p++;
        if (*p == '#' || *p == '\n' || *p == '\r' || *p == 0) continue;
        char *end;
        long x = strtol(p, &end, 10);
        while (end != p && n < maxn) {
            out[n++] = (int)x;
            p = end;
            while (*p == ' ' || *p == '\t' || *p == ',') p++;
            if (*p == '#' || *p == '\n' || *p == '\r' || *p == 0) break;
            x = strtol(p, &end, 10);
            if (end == p) break;
        }
    }
    fclose(f);
    return n;
}

/* Read one nonnegative integer per line (comments skipped). */
static void read_weights(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); exit(2); }
    char buf[4096];
    int idx = 0;
    while (fgets(buf, sizeof(buf), f) && idx < N) {
        char *p = buf;
        while (*p == ' ' || *p == '\t') p++;
        if (*p == '#' || *p == '\n' || *p == '\r' || *p == 0) continue;
        wmask[idx++] = (int)strtol(p, NULL, 10);
    }
    fclose(f);
    if (idx != N) { fprintf(stderr, "weights: expected %d got %d\n", N, idx); exit(2); }
    use_weights = 1;
}

static void recompute_I(void) {
    curI = 0;
    for (int k = 0; k < K; k++) curI += degS[sel[k]];
    curI /= 2;
}

static void rebuild_degrees(void) {
    memset(degS, 0, sizeof(degS));
    for (int v = 0; v < N; v++) {
        int d = 0;
        for (int q = 0; q < DEG; q++) d += inS[adj[v][q]];
        degS[v] = d;
    }
    recompute_I();
}

static void set_selection(const int *list) {
    unsigned char mark[N];
    memset(mark, 0, sizeof(mark));
    for (int k = 0; k < K; k++) {
        int v = list[k];
        if (v < 0 || v >= N || mark[v]) { fprintf(stderr, "invalid seed list\n"); exit(2); }
        if (!allowed[v]) { fprintf(stderr, "seed line %d is forbidden\n", v); exit(2); }
        mark[v] = 1;
    }
    int ns = 0;
    nUnsel = 0;
    for (int v = 0; v < N; v++) {
        if (mark[v]) { inS[v] = 1; posSel[v] = ns; sel[ns++] = v; }
        else {
            inS[v] = 0;
            if (allowed[v]) { posUnsel[v] = nUnsel; unsel[nUnsel++] = v; }
        }
    }
    if (ns != K || nUnsel != pool_size - K) { fprintf(stderr, "bad selection pool sizes %d %d\n", ns, nUnsel); exit(2); }
    rebuild_degrees();
}

static void random_init(void) {
    int perm[N];
    for (int i = 0; i < pool_size; i++) perm[i] = pool[i];
    for (int i = 0; i < K; i++) {
        int j = i + irand(pool_size - i);
        int t = perm[i]; perm[i] = perm[j]; perm[j] = t;
    }
    set_selection(perm);
}

/* Apply swap sel[ia] -> unsel[ib], updating all state. */
static inline void apply_swap(int ia, int ib) {
    int a = sel[ia], b = unsel[ib];
    int delta = -degS[a] + degS[b] - adjm[a][b];
    curI += delta;
    /* remove a from S */
    for (int q = 0; q < DEG; q++) degS[adj[a][q]]--;
    /* add b to S */
    for (int q = 0; q < DEG; q++) degS[adj[b][q]]++;
    inS[a] = 0; inS[b] = 1;
    sel[ia] = b; posSel[b] = ia;
    unsel[ib] = a; posUnsel[a] = ib;
}

static void save_best(void) {
    memcpy(bestSel, sel, sizeof(int) * K);
    bestI = curI;
}

static void write_candidate(const char *prefix, const char *mode, unsigned long long seed,
                            unsigned long long iters, double elapsed) {
    int out[K];
    for (int k = 0; k < K; k++) out[k] = bestSel[k];
    for (int i = 0; i < K; i++)
        for (int j = i + 1; j < K; j++)
            if (out[j] < out[i]) { int t = out[i]; out[i] = out[j]; out[j] = t; }
    char path[4096];
    snprintf(path, sizeof(path), "%s_candidate.txt", prefix);
    FILE *f = fopen(path, "w");
    if (!f) { perror("candidate"); return; }
    fprintf(f, "# mode=%s seed=%llu iters=%llu elapsed=%.6f I=%d\n",
            mode, seed, iters, elapsed, bestI);
    for (int k = 0; k < K; k++) fprintf(f, "%d\n", out[k]);
    fclose(f);
}

static void write_best(const char *prefix, const char *mode, unsigned long long seed,
                       unsigned long long iters, double elapsed) {
    char path[4096];
    snprintf(path, sizeof(path), "%s_best.txt", prefix);
    FILE *f = fopen(path, "w");
    if (!f) return;
    int out[K];
    memcpy(out, bestSel, sizeof(out));
    for (int i = 0; i < K; i++)
        for (int j = i + 1; j < K; j++)
            if (out[j] < out[i]) { int t = out[i]; out[i] = out[j]; out[j] = t; }
    fprintf(f, "# mode=%s seed=%llu iters=%llu elapsed=%.6f I=%d\n",
            mode, seed, iters, elapsed, bestI);
    for (int k = 0; k < K; k++) fprintf(f, "%d\n", out[k]);
    fclose(f);
}

/* Write current `sel` immediately for incremental overlap-penalty candidates. */
static void write_current_ov(const char *prefix, int ov, unsigned long long seed,
                             unsigned long long iters, double elapsed) {
    int out[K];
    memcpy(out, sel, sizeof(out));
    for (int i = 0; i < K; i++)
        for (int j = i + 1; j < K; j++)
            if (out[j] < out[i]) { int t = out[i]; out[i] = out[j]; out[j] = t; }
    char path[4096];
    snprintf(path, sizeof(path), "%s_ov%d_candidate.txt", prefix, ov);
    FILE *f = fopen(path, "w");
    if (!f) { perror("candidate_ov"); return; }
    fprintf(f, "# mode=tabu_pen overlapY0=%d seed=%llu iters=%llu elapsed=%.6f I=%d\n",
            ov, seed, iters, elapsed, curI);
    for (int k = 0; k < K; k++) fprintf(f, "%d\n", out[k]);
    fclose(f);
}

/* Generic weighted-penalty valid-cover writer. */
static void write_current_w(const char *prefix, int w, unsigned long long seed,
                            unsigned long long iters, double elapsed, int pen) {
    int out[K];
    memcpy(out, sel, sizeof(out));
    for (int i = 0; i < K; i++)
        for (int j = i + 1; j < K; j++)
            if (out[j] < out[i]) { int t = out[i]; out[i] = out[j]; out[j] = t; }
    char path[4096];
    snprintf(path, sizeof(path), "%s_valid_w%d_it%llu.txt", prefix, w, iters);
    FILE *f = fopen(path, "w");
    if (!f) { perror("valid_w"); return; }
    fprintf(f, "# mode=wpen W=%d penalty=%d seed=%llu iters=%llu elapsed=%.6f I=%d\n",
            w, pen, seed, iters, elapsed, curI);
    for (int k = 0; k < K; k++) fprintf(f, "%d\n", out[k]);
    fclose(f);
}

/* ---------- SA ---------- */
static void run_sa(double secs, const char *prefix, unsigned long long seed,
                   unsigned long long iters0, double T0, double T1, int cycles,
                   int have_init) {
    double t0 = now();
    unsigned long long total = 0;
    unsigned long long accepted = 0;
    bestI = 1000000;
    double cycle_secs = secs / (cycles > 0 ? cycles : 1);
    for (int cy = 0; cy < cycles && (now() - t0) < secs; cy++) {
        if (cy > 0 || !have_init) random_init();
        if (curI < bestI) save_best();
        double cs = now();
        double ce = cs + cycle_secs;
        unsigned long long it = 0;
        double T = T0;
        double logratio = log(T1 / T0) / cycle_secs;
        while (1) {
            if ((it & 0x3fff) == 0) {
                double tn = now();
                if (tn >= ce || tn - t0 >= secs) break;
                T = T0 * exp(logratio * (tn - cs));
            }
            int ia = irand(K), ib = irand(nUnsel);
            int a = sel[ia], b = unsel[ib];
            int d = -degS[a] + degS[b] - adjm[a][b];
            if (d <= 0 || urand() < exp(-(double)d / T)) {
                apply_swap(ia, ib);
                accepted++;
                if (curI < bestI) {
                    save_best();
                }
                if (curI == 400 && accepted > 0) {
                    double el = now() - t0;
                    printf("FOUND mode=sa seed=%llu cycle=%d iters=%llu accepted=%llu elapsed=%.3f I=%d\n",
                           seed, cy, total + it + 1, accepted, el, curI);
                    fflush(stdout);
                    write_candidate(prefix, "sa", seed, total + it + 1, el);
                    return;
                }
            }
            it++;
        }
        total += it;
        printf("cycle mode=sa seed=%llu cy=%d iters=%llu cycle_it=%llu elapsed=%.3f curI=%d bestI=%d\n",
               seed, cy, total, it, now() - t0, curI, bestI);
        fflush(stdout);
    }
    write_best(prefix, "sa", seed, total, now() - t0);
}

/* ---------- steepest descent ---------- */
static unsigned long long descent(void) {
    unsigned long long steps = 0;
    while (1) {
        int bestD = 0, ba = -1, bb = -1, ties = 0;
        for (int ia = 0; ia < K; ia++) {
            int a = sel[ia];
            int da = degS[a];
            for (int ib = 0; ib < nUnsel; ib++) {
                int b = unsel[ib];
                int d = -da + degS[b] - adjm[a][b];
                if (d < bestD) { bestD = d; ba = ia; bb = ib; ties = 1; }
                else if (d == bestD && d < 0) {
                    ties++;
                    if (irand(ties) == 0) { ba = ia; bb = ib; }
                }
            }
        }
        if (bestD >= 0) break;
        apply_swap(ba, bb);
        steps++;
        if (curI < bestI) save_best();
    }
    return steps;
}

static void run_ils(double secs, const char *prefix, unsigned long long seed,
                    int kick, int kickmode) {
    double t0 = now();
    unsigned long long total = 0;
    bestI = 1000000;
    int restarts = 0, kicks = 0;
    while ((now() - t0) < secs) {
        random_init();
        restarts++;
        if (curI < bestI) { save_best(); if (curI == 400) goto found; }
        total += descent();
        if (curI < bestI) { save_best(); if (curI == 400) goto found; }
        while (bestI > 400 && (now() - t0) < secs) {
            /* kick: random swaps, accept without Metropolis to leave local minimum */
            int kk = kick + irand(3);
            for (int k = 0; k < kk; k++) {
                int ia = irand(K), ib = irand(nUnsel);
                apply_swap(ia, ib);
            }
            kicks++;
            total += descent();
            if (curI < bestI) {
                save_best();
                if (curI == 400) goto found;
            }
            if (kicks % 200 == 0) {
                printf("ils seed=%llu restarts=%d kicks=%d elapsed=%.3f bestI=%d curI=%d\n",
                       seed, restarts, kicks, now() - t0, bestI, curI);
                fflush(stdout);
            }
            /* If kicked basin is much worse, reset to best */
            if (curI > bestI + (kickmode ? 8 : 30)) {
                set_selection(bestSel);
            }
        }
    }
    write_best(prefix, "ils", seed, total, now() - t0);
    printf("done mode=ils seed=%llu restarts=%d kicks=%d elapsed=%.3f bestI=%d\n",
           seed, restarts, kicks, now() - t0, bestI);
    return;
found:
    {
        double el = now() - t0;
        printf("FOUND mode=ils seed=%llu restarts=%d kicks=%d elapsed=%.3f I=%d iters=%llu\n",
               seed, restarts, kicks, el, curI, total);
        fflush(stdout);
        write_candidate(prefix, "ils", seed, total, el);
    }
}

/* ---------- tabu search ---------- */
static void run_tabu(double secs, const char *prefix, unsigned long long seed,
                     int tenure, int restart_steps, int warm) {
    double t0 = now();
    unsigned long long iters = 0;
    bestI = 1000000;
    int round = 0;
    int found = 0;
    while ((now() - t0) < secs) {
        if (warm && round == 0) { /* keep supplied initial selection */ }
        else random_init();
        round++;
        if (curI < bestI) { save_best(); if (curI == 400) break; }
        int tabu[N];
        for (int v = 0; v < N; v++) tabu[v] = -1000000;
        int localBest = curI;
        for (int st = 0; st < restart_steps; st++) {
            if ((st & 0xff) == 0 && (now() - t0) >= secs) break;
            int bestD = 1000000000, ba = -1, bb = -1, ties = 0;
            int aspD = 1000000000, aa = -1, ab = -1;
            for (int ia = 0; ia < K; ia++) {
                int a = sel[ia];
                int da = degS[a];
                int ta = tabu[a];
                for (int ib = 0; ib < nUnsel; ib++) {
                    int b = unsel[ib];
                    int d = -da + degS[b] - adjm[a][b];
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
            apply_swap(ia, ib);
            iters++;
            int ten = tenure + irand(tenure + 1);
            /* a just left S: forbid re-adding; b just entered: allow tenure too */
            tabu[a] = st + ten;
            tabu[b] = st + ten / 2;
            if (curI < bestI) {
                save_best();
            }
            if (curI == 400) { found = 1; break; }
            if (curI < localBest) localBest = curI;
            if (st - 0 > 200 && localBest >= 1000000000) {}
            if ((st & 1023) == 1023) {
                printf("tabu seed=%llu round=%d st=%d iters=%llu elapsed=%.3f curI=%d localBest=%d bestI=%d\n",
                       seed, round, st, iters, now() - t0, curI, localBest, bestI);
                fflush(stdout);
            }
        }
        printf("tabu_round seed=%llu round=%d iters=%llu elapsed=%.3f bestI=%d\n",
               seed, round, iters, now() - t0, bestI);
        fflush(stdout);
        if (found) break;
    }
    if (found) {
        double el = now() - t0;
        printf("FOUND mode=tabu seed=%llu iters=%llu elapsed=%.3f I=%d\n", seed, iters, el, bestI);
        fflush(stdout);
        write_candidate(prefix, "tabu", seed, iters, el);
    } else {
        write_best(prefix, "tabu", seed, iters, now() - t0);
        printf("done mode=tabu seed=%llu iters=%llu elapsed=%.3f bestI=%d\n",
               seed, iters, now() - t0, bestI);
    }
}

/* ---------- iterated tabu: tabu rounds with kicks from the incumbent ---------- */
static void run_itabu(double secs, const char *prefix, unsigned long long seed,
                      int tenure, int restart_steps, int kick, int have_init) {
    double t0 = now();
    unsigned long long iters = 0;
    bestI = 1000000;
    int round = 0;
    int found = 0;
    int adaptive = 1;
    while ((now() - t0) < secs) {
        if (round == 0) {
            if (!have_init) random_init();
        } else {
            set_selection(bestSel);
            int kk = kick + irand(kick + 1);
            for (int k = 0; k < kk; k++) {
                int ia = irand(K), ib = irand(nUnsel);
                apply_swap(ia, ib);
            }
        }
        round++;
        if (curI < bestI) { save_best(); if (curI == 400) { found = 1; break; } }
        int tabu[N];
        for (int v = 0; v < N; v++) tabu[v] = -1000000;
        int localBest = curI;
        int lastImp = 0;
        for (int st = 0; st < restart_steps; st++) {
            if ((st & 0xff) == 0 && (now() - t0) >= secs) break;
            int bestD = 1000000000, ba = -1, bb = -1, ties = 0;
            int aspD = 1000000000, aa = -1, ab = -1;
            for (int ia = 0; ia < K; ia++) {
                int a = sel[ia];
                int da = degS[a];
                int ta = tabu[a];
                for (int ib = 0; ib < nUnsel; ib++) {
                    int b = unsel[ib];
                    int d = -da + degS[b] - adjm[a][b];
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
            apply_swap(ia, ib);
            iters++;
            int curTen = tenure;
            if (adaptive && st - lastImp > 250) curTen = tenure * 2 + irand(tenure + 1);
            int ten = curTen + irand(curTen + 1);
            tabu[a] = st + ten;
            tabu[b] = st + ten / 2;
            if (curI < bestI) {
                lastImp = st;
                save_best();
                if (curI == 400) { found = 1; break; }
            }
            if (curI < localBest) { localBest = curI; }
        }
        printf("itabu_round seed=%llu round=%d iters=%llu elapsed=%.3f curI=%d localBest=%d bestI=%d\n",
               seed, round, iters, now() - t0, curI, localBest, bestI);
        fflush(stdout);
        if (found) break;
    }
    if (found) {
        double el = now() - t0;
        printf("FOUND mode=itabu seed=%llu iters=%llu elapsed=%.3f I=%d\n", seed, iters, el, bestI);
        fflush(stdout);
        write_candidate(prefix, "itabu", seed, iters, el);
    } else {
        write_best(prefix, "itabu", seed, iters, now() - t0);
        printf("done mode=itabu seed=%llu iters=%llu elapsed=%.3f bestI=%d\n", seed, iters, now() - t0, bestI);
    }
}

/* ---------- tabu on J = I + penalty * sum_{v in S} w_v (Y0 special case) ---------- */
static void run_tabu_pen(double secs, const char *prefix, unsigned long long seed,
                         int tenure, int restart_steps, int warm, int penalty) {
    double t0 = now();
    unsigned long long iters = 0;
    int round = 0;
    int bestValidOv = 1000000000;
    int bestJ = 1000000000;
    int bestJsel[K], bestJI = 1000000, bestJOv = -1;
    memcpy(bestJsel, sel, sizeof(bestJsel));
    bestJI = curI;
    for (int k = 0; k < K; k++) bestJOv += wmask[sel[k]];
    bestJOv++;
    while ((now() - t0) < secs) {
        if (!(warm && round == 0)) random_init();
        round++;
        int curOv = 0;
        for (int k = 0; k < K; k++) curOv += wmask[sel[k]];
        int curJ = curI + penalty * curOv;
        if (curJ < bestJ) {
            bestJ = curJ; memcpy(bestJsel, sel, sizeof(bestJsel));
            bestJI = curI; bestJOv = curOv;
        }
        int initialValid = (warm && round == 1 && curI == 400);
        if (initialValid) bestValidOv = curOv;
        if (curI == 400 && !initialValid && curOv < bestValidOv) {
            bestValidOv = curOv;
            double el = now() - t0;
            printf("VALID_PEN seed=%llu round=%d ov=%d iters=%llu elapsed=%.3f I=%d J=%d\n",
                   seed, round, curOv, iters, el, curI, curJ);
            fflush(stdout);
            if (use_weights) write_current_w(prefix, curOv, seed, iters, el, penalty);
            else write_current_ov(prefix, curOv, seed, iters, el);
        }
        int tabu[N];
        for (int v = 0; v < N; v++) tabu[v] = -1000000;
        int localBestJ = curJ;
        for (int st = 0; st < restart_steps; st++) {
            if ((st & 0xff) == 0 && (now() - t0) >= secs) break;
            int bestDJ = 1000000000, ba = -1, bb = -1, ties = 0;
            int aspDJ = 1000000000, aa = -1, ab = -1;
            for (int ia = 0; ia < K; ia++) {
                int a = sel[ia], da = degS[a], ta = tabu[a];
                for (int ib = 0; ib < nUnsel; ib++) {
                    int b = unsel[ib];
                    int dI = -da + degS[b] - adjm[a][b];
                    int dJ = dI + penalty * (wmask[b] - wmask[a]);
                    int nj = curJ + dJ;
                    if (nj < bestJ && dJ < aspDJ) { aspDJ = dJ; aa = ia; ab = ib; }
                    if (ta > st || tabu[b] > st) continue;
                    if (dJ < bestDJ) { bestDJ = dJ; ba = ia; bb = ib; ties = 1; }
                    else if (dJ == bestDJ) { ties++; if (irand(ties) == 0) { ba = ia; bb = ib; } }
                }
            }
            int ia = ba, ib = bb;
            if (aa >= 0 && aspDJ <= bestDJ) { ia = aa; ib = ab; }
            if (ia < 0) break;
            int a = sel[ia], b = unsel[ib];
            int dover = wmask[b] - wmask[a];
            int dI = -degS[a] + degS[b] - adjm[a][b];
            apply_swap(ia, ib);
            curOv += dover;
            curJ += dI + penalty * dover;
            if (curJ < bestJ) {
                bestJ = curJ; memcpy(bestJsel, sel, sizeof(bestJsel));
                bestJI = curI; bestJOv = curOv;
            }
            iters++;
            int ten = tenure + irand(tenure + 1);
            tabu[a] = st + ten;
            tabu[b] = st + ten / 2;
            if (curJ < localBestJ) localBestJ = curJ;
            if (curI == 400 && curOv < bestValidOv) {
                bestValidOv = curOv;
                double el = now() - t0;
                printf("VALID_PEN seed=%llu round=%d ov=%d iters=%llu elapsed=%.3f I=%d J=%d bestJ=%d\n",
                       seed, round, curOv, iters, el, curI, curJ, bestJ);
                fflush(stdout);
                if (use_weights) write_current_w(prefix, curOv, seed, iters, el, penalty);
                else write_current_ov(prefix, curOv, seed, iters, el);
            }
            if ((st & 4095) == 4095) {
                printf("pen seed=%llu round=%d st=%d iters=%llu elapsed=%.3f I=%d ov=%d J=%d bestJ=%d bestValidOv=%d\n",
                       seed, round, st, iters, now() - t0, curI, curOv, curJ, bestJ, bestValidOv);
                fflush(stdout);
            }
        }
        printf("pen_round seed=%llu round=%d iters=%llu elapsed=%.3f bestJ=%d bestValidOv=%d\n",
               seed, round, iters, now() - t0, bestJ, bestValidOv);
        fflush(stdout);
    }
    printf("done_pen seed=%llu iters=%llu elapsed=%.3f bestJ=%d bestValidOv=%d\n",
           seed, iters, now() - t0, bestJ, bestValidOv);
    {
        int out[K];
        memcpy(out, bestJsel, sizeof(out));
        for (int i = 0; i < K; i++)
            for (int j = i + 1; j < K; j++)
                if (out[j] < out[i]) { int t = out[i]; out[i] = out[j]; out[j] = t; }
        char path[4096];
        snprintf(path, sizeof(path), "%s_bestJ.txt", prefix);
        FILE *f = fopen(path, "w");
        if (f) {
            fprintf(f, "# mode=%s seed=%llu iters=%llu elapsed=%.6f J=%d I=%d W=%d penalty=%d\n",
                    use_weights ? "wpen" : "pen", seed, iters, now() - t0, bestJ, bestJI, bestJOv, penalty);
            for (int k = 0; k < K; k++) fprintf(f, "%d\n", out[k]);
            fclose(f);
        }
    }
}

int main(int argc, char **argv) {
    const char *mode = "sa", *initfile = NULL, *prefix = "run", *instance = "instance.txt", *excludefile = NULL, *y0file = NULL, *weightsfile = NULL;
    double secs = 10.0, T0 = 8.0, T1 = 0.05;
    unsigned long long seed = 1, iters0 = 0;
    int cycles = 1, kick = 6, kickmode = 0, tenure = 12, restart_steps = 3000, warm = 0, penalty = 0;
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--mode") && i + 1 < argc) mode = argv[++i];
        else if (!strcmp(argv[i], "--init") && i + 1 < argc) initfile = argv[++i];
        else if (!strcmp(argv[i], "--prefix") && i + 1 < argc) prefix = argv[++i];
        else if (!strcmp(argv[i], "--instance") && i + 1 < argc) instance = argv[++i];
        else if (!strcmp(argv[i], "--seconds") && i + 1 < argc) secs = atof(argv[++i]);
        else if (!strcmp(argv[i], "--seed") && i + 1 < argc) seed = strtoull(argv[++i], NULL, 10);
        else if (!strcmp(argv[i], "--T0") && i + 1 < argc) T0 = atof(argv[++i]);
        else if (!strcmp(argv[i], "--T1") && i + 1 < argc) T1 = atof(argv[++i]);
        else if (!strcmp(argv[i], "--cycles") && i + 1 < argc) cycles = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--iters0") && i + 1 < argc) iters0 = strtoull(argv[++i], NULL, 10);
        else if (!strcmp(argv[i], "--kick") && i + 1 < argc) kick = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--kickmode") && i + 1 < argc) kickmode = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--tenure") && i + 1 < argc) tenure = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--restart") && i + 1 < argc) restart_steps = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--warm") && i + 1 < argc) warm = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--exclude") && i + 1 < argc) excludefile = argv[++i];
        else if (!strcmp(argv[i], "--y0file") && i + 1 < argc) y0file = argv[++i];
        else if (!strcmp(argv[i], "--weights") && i + 1 < argc) weightsfile = argv[++i];
        else if (!strcmp(argv[i], "--allvalid") && i + 1 < argc) allvalid = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--penalty") && i + 1 < argc) penalty = atoi(argv[++i]);
        else { fprintf(stderr, "unknown arg %s\n", argv[i]); return 2; }
    }
    rngstate = seed * 0x9e3779b97f4a7c15ULL + 0x123456789abcdefULL;
    if (rngstate == 0) rngstate = 1;
    load_instance(instance);
    if (y0file) {
        int vals[1024];
        int cnt = read_int_list(y0file, vals, 1024);
        for (int i = 0; i < cnt; i++) if (vals[i] >= 0 && vals[i] < N) { y0mask[vals[i]] = 1; wmask[vals[i]] = 1; }
    }
    if (weightsfile) read_weights(weightsfile);
    for (int v = 0; v < N; v++) allowed[v] = 1;
    if (excludefile) {
        int vals[1024];
        int cnt = read_int_list(excludefile, vals, 1024);
        for (int i = 0; i < cnt; i++) if (vals[i] >= 0 && vals[i] < N) { allowed[vals[i]] = 0; }
        fprintf(stderr, "excluded %d forbidden line entries\n", cnt);
    }
    pool_size = 0;
    for (int v = 0; v < N; v++) if (allowed[v]) pool[pool_size++] = v;
    nUnsel = pool_size - K;
    if (pool_size < K) { fprintf(stderr, "pool too small\n"); return 2; }
    if (initfile) {
        int list0[1024];
        int n0 = read_int_list(initfile, list0, 1024);
        int list[K], n = n0 < K ? n0 : K;
        for (int i = 0; i < n; i++) list[i] = list0[i];
        if (n != K) { fprintf(stderr, "init length %d\n", n); return 2; }
        set_selection(list);
        warm = 1;
    } else {
        random_init();
    }
    if (!y0file && !weightsfile) for (int v = 0; v < N; v++) wmask[v] = 0;
    if (!strcmp(mode, "sa")) run_sa(secs, prefix, seed, iters0, T0, T1, cycles, initfile != NULL);
    else if (!strcmp(mode, "ils")) run_ils(secs, prefix, seed, kick, kickmode);
    else if (!strcmp(mode, "tabu")) run_tabu(secs, prefix, seed, tenure, restart_steps, warm && initfile != NULL);
    else if (!strcmp(mode, "itabu")) run_itabu(secs, prefix, seed, tenure, restart_steps, kick, initfile != NULL);
    else if (!strcmp(mode, "pen") || !strcmp(mode, "wpen")) run_tabu_pen(secs, prefix, seed, tenure, restart_steps, initfile != NULL, penalty);
    else { fprintf(stderr, "bad mode\n"); return 2; }
    return 0;
}
