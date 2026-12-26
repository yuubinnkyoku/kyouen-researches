/* randwalk2.c -- round18 extension of tracked round14 randwalk.c.
 *
 * Scratch research code. Same W(3,7) geometry/energies as tracked
 * w37-m2-random-round14-20261226/randwalk.c:
 *   I(S)=sum_p C(load_p,2), P(S)=sum_p(load_p-2)^2 = 2*(I-400).
 * E0 (P=0) iff S is a valid 100-line 2-cover.
 *
 * New mode `rtabu` (random-restart tabu): each OpenMP task repeatedly starts
 * an INDEPENDENT uniformly random 100-line subset, runs the exact same
 * full-neighbourhood steepest tabu walk as tracked randwalk.c tabu variant,
 * and as soon as a first E0 hit is reached records it and starts a fresh
 * independent random start. A restart that does not hit is abandoned after
 * `cap` seconds (cap<=0 means it may use all remaining task time). Every
 * restart attempt is logged to stderr as RESTART for hazard analysis.
 *
 * HIT line (stdout file):
 *   HIT\trtabu\t<task>\t<restart_index>\t<steps_in_restart>\t<task_elapsed>\t<restart_elapsed>\t<mask_hex>
 * RESTART line (stderr):
 *   RESTART\trtabu\t<task>\t<restart_index>\tsteps=<n>\tminP=<p>\thit=<0|1>\trelapsed=<s>\telapsed=<s>
 * STAT line (stderr):
 *   STAT\trtabu\t<task>\trestarts=<n>\tsteps=<n>\thits=<n>\tminP=<p>\tfinalP=<p>\telapsed=<s>
 *
 * Also retains the tracked `tabu` and `sa` modes unchanged (so behavior can
 * be cross-checked against round14). Usage:
 *   randwalk2 rtabu geom out secs tasks tmin tmax tvariant seed0 [threads] [cap]
 *   randwalk2 tabu  geom out secs tasks tmin tmax tvariant seed0 [threads]
 *   randwalk2 sa    geom out secs tasks T0 T1 cycles seed0 [threads]
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>
#ifdef _OPENMP
#include <omp.h>
#endif

#define NL 400
#define NP 400
#define K 8
#define DEG 56
#define SEL 100
#define UNSEL 300

static int lines[NL][K];
static int16_t inter[NL][NL];
static int adj[NL][DEG];
static unsigned char adjm[NL][NL];
static int g_init_glist = 0;

static double now_s(void) {
#ifdef _OPENMP
    return omp_get_wtime();
#else
    return (double)clock() / CLOCKS_PER_SEC;
#endif
}
static inline uint64_t rnd64(uint64_t *s) {
    uint64_t x = *s;
    x ^= x >> 12; x ^= x << 25; x ^= x >> 27;
    *s = x;
    return x * 2685821657736338717ULL;
}
static inline double urand(uint64_t *s) {
    return (rnd64(s) >> 11) * (1.0 / 9007199254740992.0);
}
static inline int irand(uint64_t *s, int n) {
    return (int)((rnd64(s) >> 32) % (uint64_t)n);
}

static void load_geom(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); exit(2); }
    for (int l = 0; l < NL; l++) {
        for (int k = 0; k < K; k++) {
            int p;
            if (fscanf(f, "%d", &p) != 1 || p < 0 || p >= NP) { fprintf(stderr, "bad geom line %d\n", l); exit(2); }
            lines[l][k] = p;
        }
    }
    fclose(f);
    memset(adjm, 0, sizeof(adjm));
    int cnt[NL]; memset(cnt, 0, sizeof(cnt));
    for (int a = 0; a < NL; a++) {
        int mark[NP]; memset(mark, 0, sizeof(mark));
        for (int k = 0; k < K; k++) mark[lines[a][k]] = 1;
        for (int b = 0; b < NL; b++) {
            if (a == b) { inter[a][b] = -1; continue; }
            int q = -1;
            if (b > a) {
                for (int k = 0; k < K; k++) if (mark[lines[b][k]]) { q = lines[b][k]; break; }
            } else q = inter[b][a];
            inter[a][b] = (int16_t)q;
            if (q >= 0) adjm[a][b] = 1;
        }
        for (int b = 0; b < NL; b++) if (b != a && inter[a][b] >= 0) adj[a][cnt[a]++] = b;
        if (cnt[a] != DEG) { fprintf(stderr, "line %d degree %d != %d\n", a, cnt[a], DEG); exit(2); }
    }
}

/* hex string format(mask,'0100x') : bit l = line l, most significant nibble first. */
static void mask_hex(const unsigned char *inS, char out[101]) {
    for (int g = 99; g >= 0; g--) {
        int v = 0;
        for (int b = 0; b < 4; b++) { int l = 4 * g + b; if (l < NL && inS[l]) v |= 1 << b; }
        out[99 - g] = "0123456789abcdef"[v];
    }
    out[100] = 0;
}

typedef struct {
    int sel[SEL];
    int unsel[UNSEL];
    unsigned char inS[NL];
    int degS[NL];       /* tabu: # selected lines intersecting v */
    int loads[NP];      /* sa: point loads */
    int I;              /* tabu: sum_p C(load,2) */
    int P;              /* sa: sum_p (load-2)^2 */
    uint64_t rng;
} State;

static void init_random(State *st, uint64_t seed, int use_deg) {
    st->rng = seed;
    int perm[NL];
    for (int i = 0; i < NL; i++) perm[i] = i;
    for (int i = 0; i < SEL; i++) { int j = i + irand(&st->rng, NL - i); int t = perm[i]; perm[i] = perm[j]; perm[j] = t; }
    memset(st->inS, 0, sizeof(st->inS));
    for (int i = 0; i < SEL; i++) { st->sel[i] = perm[i]; st->inS[perm[i]] = 1; }
    for (int i = 0; i < UNSEL; i++) st->unsel[i] = perm[SEL + i];
    if (use_deg) {
        for (int v = 0; v < NL; v++) { int d = 0; for (int q = 0; q < DEG; q++) d += st->inS[adj[v][q]]; st->degS[v] = d; }
        int s = 0;
        for (int i = 0; i < SEL; i++) s += st->degS[st->sel[i]];
        if (s & 1) { fprintf(stderr, "odd degree sum\n"); exit(3); }
        st->I = s / 2;
    } else {
        memset(st->loads, 0, sizeof(st->loads));
        for (int i = 0; i < SEL; i++) { const int *L = lines[st->sel[i]]; for (int k = 0; k < K; k++) st->loads[L[k]]++; }
        int P = 0; for (int p = 0; p < NP; p++) { int d = st->loads[p] - 2; P += d * d; }
        st->P = P;
    }
}

/* Randomized greedy construction: build S of 100 lines one at a time.  Each
 * step samples `glist` candidate unselected lines uniformly (with replacement)
 * and selects the candidate whose addition increases I least, i.e. minimizes
 * the sum of current point loads over its 8 points (ties broken uniformly).
 * Still uses no known cover; yields much lower initial P than random subsets. */
static void init_greedy(State *st, uint64_t seed, int glist) {
    st->rng = seed;
    memset(st->inS, 0, sizeof(st->inS));
    memset(st->loads, 0, sizeof(st->loads));
    int nsel = 0;
    for (int i = 0; i < SEL; i++) {
        int bestc = 1000000000, bestl = -1, ties = 0;
        for (int t = 0; t < glist; t++) {
            int l;
            do { l = irand(&st->rng, NL); } while (st->inS[l]);
            int c = 0;
            const int *L = lines[l];
            for (int k = 0; k < K; k++) c += st->loads[L[k]];
            if (c < bestc) { bestc = c; bestl = l; ties = 1; }
            else if (c == bestc) { ties++; if (irand(&st->rng, ties) == 0) bestl = l; }
        }
        st->inS[bestl] = 1;
        st->sel[nsel++] = bestl;
        const int *L = lines[bestl];
        for (int k = 0; k < K; k++) st->loads[L[k]]++;
    }
    int u = 0;
    for (int l = 0; l < NL; l++) if (!st->inS[l]) st->unsel[u++] = l;
    int I = 0;
    for (int p = 0; p < NP; p++) I += st->loads[p] * (st->loads[p] - 1) / 2;
    st->I = I;
    for (int v = 0; v < NL; v++) {
        int d = 0;
        for (int q = 0; q < DEG; q++) d += st->inS[adj[v][q]];
        st->degS[v] = d;
    }
}

static int exact_I_from_sel(const int *sel) {
    int loads[NP]; memset(loads, 0, sizeof(loads));
    for (int i = 0; i < SEL; i++) { const int *L = lines[sel[i]]; for (int k = 0; k < K; k++) loads[L[k]]++; }
    int I = 0; for (int p = 0; p < NP; p++) I += loads[p] * (loads[p] - 1) / 2;
    return I;
}
static int exact_P_from_sel(const int *sel) {
    int loads[NP]; memset(loads, 0, sizeof(loads));
    for (int i = 0; i < SEL; i++) { const int *L = lines[sel[i]]; for (int k = 0; k < K; k++) loads[L[k]]++; }
    int P = 0; for (int p = 0; p < NP; p++) { int d = loads[p] - 2; P += d * d; }
    return P;
}

/* tabu swap: a=sel[ia] leaves, b=unsel[ib] enters */
static inline void apply_swap_tabu(State *st, int ia, int ib) {
    int a = st->sel[ia], b = st->unsel[ib];
    st->I += -st->degS[a] + st->degS[b] - (int)adjm[a][b];
    for (int q = 0; q < DEG; q++) st->degS[adj[a][q]]--;
    for (int q = 0; q < DEG; q++) st->degS[adj[b][q]]++;
    st->inS[a] = 0; st->inS[b] = 1;
    st->sel[ia] = b; st->unsel[ib] = a;
}

/* ---------------- random-restart tabu mode ---------------- */
static void run_rtabu(int task, uint64_t seed, double secs, int tmin, int tmax, int tvariant, double cap, FILE *out) {
    State st;
    int tabu[NL];
    double t0 = now_s();
    uint64_t master = seed;
    long long total_steps = 0;
    int restarts = 0, hits = 0;
    int global_minP = 1000000000;
    while (1) {
        double tn = now_s();
        if (tn - t0 >= secs) break;
        double budget = secs - (tn - t0);
        if (cap > 0.0 && cap < budget) budget = cap;
        uint64_t rseed = rnd64(&master);
        if (g_init_glist > 0) init_greedy(&st, rseed, g_init_glist);
        else init_random(&st, rseed, 1);
        for (int v = 0; v < NL; v++) tabu[v] = -1000000000;
        double r0 = now_s();
        long long step = 0;
        int minI = st.I, bestI = st.I, hit = 0;
        while (1) {
            if ((step & 127) == 0 && now_s() - r0 >= budget) break;
            int bestD = 1000000000, ba = -1, bb = -1, ties = 0;
            for (int ia = 0; ia < SEL; ia++) {
                int a = st.sel[ia];
                int da = st.degS[a];
                int ta = tabu[a];
                const unsigned char *am = adjm[a];
                for (int ib = 0; ib < UNSEL; ib++) {
                    int b = st.unsel[ib];
                    int d = -da + st.degS[b] - (int)am[b];
                    int isTabu = (ta > step || tabu[b] > step);
                    if (isTabu && st.I + d >= bestI) continue; /* aspiration only if new global best I */
                    if (d < bestD) { bestD = d; ba = ia; bb = ib; ties = 1; }
                    else if (d == bestD) { ties++; if (irand(&st.rng, ties) == 0) { ba = ia; bb = ib; } }
                }
            }
            if (ba < 0) { /* everything tabu: pick uniform random move */
                ba = irand(&st.rng, SEL); bb = irand(&st.rng, UNSEL);
                bestD = -st.degS[st.sel[ba]] + st.degS[st.unsel[bb]] - (int)adjm[st.sel[ba]][st.unsel[bb]];
            }
            int a = st.sel[ba], b = st.unsel[bb];
            apply_swap_tabu(&st, ba, bb);
            step++; total_steps++;
            int ten = tmin + irand(&st.rng, tmax - tmin + 1);
            int tbase = (int)(step > 2000000000LL ? 2000000000 : step);
            if (tvariant == 0) { tabu[a] = tbase + ten; tabu[b] = tbase + ten; }
            else { tabu[a] = tbase + ten; tabu[b] = tbase + ten / 2; }
            if (st.I < minI) minI = st.I;
            if (st.I < bestI) bestI = st.I;
            if (st.I == 400) {
                int p2 = exact_P_from_sel(st.sel);
                if (p2 != 0 || exact_I_from_sel(st.sel) != 400) { fprintf(stderr, "E0 check failed task %d\n", task); exit(5); }
                char hex[101]; mask_hex(st.inS, hex);
                double el = now_s() - t0;
                double rel = now_s() - r0;
                #pragma omp critical
                {
                    fprintf(out, "HIT\trtabu\t%d\t%d\t%lld\t%.3f\t%.3f\t%s\n", task, restarts, step, el, rel, hex);
                    fflush(out);
                }
                hits++; hit = 1;
                break; /* restart immediately from fresh independent random subset */
            }
            if ((total_steps & 0x3fffffLL) == 0) {
                int i2 = exact_I_from_sel(st.sel);
                if (i2 != st.I) { fprintf(stderr, "rtabu drift task %d I=%d exact=%d\n", task, st.I, i2); exit(6); }
            }
        }
        int rp = 2 * (minI - 400);
        if (rp < global_minP) global_minP = rp;
        double rel = now_s() - r0, el = now_s() - t0;
        #pragma omp critical
        {
            fprintf(stderr, "RESTART\trtabu\t%d\t%d\tsteps=%lld\tminP=%d\thit=%d\trelapsed=%.3f\telapsed=%.3f\n",
                    task, restarts, step, rp, hit, rel, el);
            fflush(stderr);
        }
        restarts++;
    }
    #pragma omp critical
    {
        fprintf(stderr, "STAT\trtabu\t%d\trestarts=%d\tsteps=%lld\thits=%d\tminP=%d\tfinalP=%d\telapsed=%.3f\n",
                task, restarts, total_steps, hits, global_minP, 2 * (st.I - 400), now_s() - t0);
        fflush(stderr);
    }
}

/* ---------------- tabu mode (tracked round14 behavior unchanged) ---------------- */
static void run_tabu(int task, uint64_t seed, double secs, int tmin, int tmax, int tvariant, FILE *out) {
    State st;
    init_random(&st, seed, 1);
    int tabu[NL];
    for (int v = 0; v < NL; v++) tabu[v] = -1000000000;
    double t0 = now_s();
    long long step = 0, hits = 0;
    int minI = st.I;
    int bestI = st.I;
    int hitState[SEL]; int haveHitState = 0;
    while (1) {
        if ((step & 127) == 0 && now_s() - t0 >= secs) break;
        int bestD = 1000000000, ba = -1, bb = -1, ties = 0;
        for (int ia = 0; ia < SEL; ia++) {
            int a = st.sel[ia];
            int da = st.degS[a];
            int ta = tabu[a];
            const unsigned char *am = adjm[a];
            for (int ib = 0; ib < UNSEL; ib++) {
                int b = st.unsel[ib];
                int d = -da + st.degS[b] - (int)am[b];
                int isTabu = (ta > step || tabu[b] > step);
                if (isTabu && st.I + d >= bestI) continue; /* aspiration only if new global best I */
                if (d < bestD) { bestD = d; ba = ia; bb = ib; ties = 1; }
                else if (d == bestD) { ties++; if (irand(&st.rng, ties) == 0) { ba = ia; bb = ib; } }
            }
        }
        if (ba < 0) { /* everything tabu: pick uniform random move */
            ba = irand(&st.rng, SEL); bb = irand(&st.rng, UNSEL);
            bestD = -st.degS[st.sel[ba]] + st.degS[st.unsel[bb]] - (int)adjm[st.sel[ba]][st.unsel[bb]];
        }
        int a = st.sel[ba], b = st.unsel[bb];
        apply_swap_tabu(&st, ba, bb);
        step++;
        int ten = tmin + irand(&st.rng, tmax - tmin + 1);
        if (tvariant == 0) { tabu[a] = (int)(step > 2000000000LL ? 2000000000 : step) + ten; tabu[b] = (int)(step > 2000000000LL ? 2000000000 : step) + ten; }
        else { tabu[a] = (int)(step > 2000000000LL ? 2000000000 : step) + ten; tabu[b] = (int)(step > 2000000000LL ? 2000000000 : step) + ten / 2; }
        if (st.I < minI) minI = st.I;
        if (st.I < bestI) bestI = st.I;
        if (st.I == 400) {
            int p2 = exact_P_from_sel(st.sel);
            if (p2 != 0 || exact_I_from_sel(st.sel) != 400) { fprintf(stderr, "E0 check failed task %d\n", task); exit(5); }
            char hex[101]; mask_hex(st.inS, hex);
            double el = now_s() - t0;
            #pragma omp critical
            {
                fprintf(out, "HIT\ttabu\t%d\t%d\t%lld\t%.3f\t%s\n", task, 0, step, el, hex);
                fflush(out);
            }
            hits++;
            memcpy(hitState, st.sel, sizeof(hitState)); haveHitState = 1;
        }
        if ((step & 0x3fffffLL) == 0) {
            int i2 = exact_I_from_sel(st.sel);
            if (i2 != st.I) { fprintf(stderr, "tabu drift task %d I=%d exact=%d\n", task, st.I, i2); exit(6); }
        }
    }
    int p2 = exact_P_from_sel(st.sel);
    if (p2 != 2 * (st.I - 400)) { fprintf(stderr, "tabu final mismatch task %d\n", task); exit(6); }
    #pragma omp critical
    {
        fprintf(stderr, "STAT\ttabu\t%d\tsteps=%lld\tminP=%d\tbestP=%d\thits=%lld\tfinalP=%d\telapsed=%.3f\n",
                task, step, 2 * (minI - 400), 2 * (bestI - 400), hits, 2 * (st.I - 400), now_s() - t0);
        fflush(stderr);
    }
}

/* ---------------- simulated annealing mode (tracked round14 behavior unchanged) ---------------- */
static void run_sa(int task, uint64_t seed, double secs, double T0, double T1, int cycles, FILE *out) {
    State st;
    double t0 = now_s();
    long long iters = 0, hits = 0, accepted = 0;
    int minP = 1000000000;
    init_random(&st, seed, 0);
    minP = st.P;
    double cycle_secs = secs / (cycles > 0 ? cycles : 1);
    for (int cy = 0; cy < cycles && now_s() - t0 < secs; cy++) {
        init_random(&st, rnd64(&st.rng), 0);
        double cs = now_s();
        double ce = cs + cycle_secs;
        if (ce > t0 + secs) ce = t0 + secs;
        double logratio = log(T1 / T0) / cycle_secs;
        double ap[513];
        double T = T0;
        int lastT = -1;
        long long it = 0;
        int seen = (st.P == 0);
        while (1) {
            if ((it & 511) == 0) {
                double tn = now_s();
                if (tn >= ce || tn >= t0 + secs) break;
                int tk = (int)((tn - cs) * 32.0);
                if (tk != lastT) {
                    T = T0 * exp(logratio * (tn - cs));
                    for (int d = 0; d <= 256; d++) ap[d] = exp(-(double)(2 * d) / T);
                    lastT = tk;
                }
            }
            int ia = irand(&st.rng, SEL), ib = irand(&st.rng, UNSEL);
            int a = st.sel[ia], b = st.unsel[ib];
            int q = inter[a][b];
            int d = 0;
            const int *la = lines[a], *lb = lines[b];
            for (int k = 0; k < K; k++) { int p = la[k]; if (p != q) d += 5 - 2 * st.loads[p]; }
            for (int k = 0; k < K; k++) { int p = lb[k]; if (p != q) d += 2 * st.loads[p] - 3; }
            int accept = 0;
            if (d <= 0) accept = 1;
            else if (d <= 512 && urand(&st.rng) < ap[d >> 1]) accept = 1;
            it++; iters++;
            if (!accept) continue;
            accepted++;
            for (int k = 0; k < K; k++) { int p = la[k]; if (p != q) st.loads[p]--; }
            for (int k = 0; k < K; k++) { int p = lb[k]; if (p != q) st.loads[p]++; }
            st.P += d;
            st.inS[a] = 0; st.inS[b] = 1;
            st.sel[ia] = b; st.unsel[ib] = a;
            if (st.P < minP) minP = st.P;
            if (st.P == 0) {
                if (!seen) {
                    int p2 = exact_P_from_sel(st.sel);
                    if (p2 != 0) { fprintf(stderr, "SA drift P0 p2=%d task %d\n", p2, task); exit(6); }
                    char hex[101]; mask_hex(st.inS, hex);
                    #pragma omp critical
                    {
                        fprintf(out, "HIT\tsa\t%d\t%d\t%lld\t%.3f\t%s\n", task, cy, iters, now_s() - t0, hex);
                        fflush(out);
                    }
                    hits++;
                }
                seen = 1;
            } else seen = 0;
            if ((iters & 0x3ffffffLL) == 0) {
                int p2 = exact_P_from_sel(st.sel);
                if (p2 != st.P) { fprintf(stderr, "SA drift P=%d exact=%d task %d\n", st.P, p2, task); exit(6); }
            }
        }
    }
    #pragma omp critical
    {
        fprintf(stderr, "STAT\tsa\t%d\titers=%lld\taccepted=%lld\tminP=%d\thits=%lld\tfinalP=%d\telapsed=%.3f\n",
                task, iters, accepted, minP, hits, st.P, now_s() - t0);
        fflush(stderr);
    }
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: %s rtabu|tabu|sa geom out secs tasks [...]\n", argv[0]); return 2; }
    const char *mode = argv[1];
    load_geom(argv[2]);
    FILE *out = fopen(argv[3], "w");
    if (!out) { perror(argv[3]); return 2; }
    double secs = atof(argv[4]);
    int tasks = atoi(argv[5]);
    if (!strcmp(mode, "rtabu") || !strcmp(mode, "gtabu")) {
        /* rtabu|gtabu geom out secs tasks tmin tmax tvariant seed0 [threads] [cap] [glist] */
        if (argc < 10) { fprintf(stderr, "usage rtabu|gtabu geom out secs tasks tmin tmax tvariant seed0 [threads] [cap] [glist]\n"); return 2; }
        int tmin = atoi(argv[6]), tmax = atoi(argv[7]), tvariant = atoi(argv[8]);
        unsigned long long seed0 = strtoull(argv[9], NULL, 10);
        int threads = argc > 10 ? atoi(argv[10]) : 16;
        double cap = argc > 11 ? atof(argv[11]) : 0.0;
        g_init_glist = (!strcmp(mode, "gtabu")) ? (argc > 12 ? atoi(argv[12]) : 10) : 0;
#ifdef _OPENMP
        omp_set_num_threads(threads);
#endif
        double t0 = now_s();
        #pragma omp parallel for schedule(dynamic, 1)
        for (int task = 0; task < tasks; task++) {
            uint64_t seed = seed0 + 0x9E3779B97F4A7C15ULL * (uint64_t)(task + 1);
            run_rtabu(task, seed, secs, tmin, tmax, tvariant, cap, out);
        }
        #pragma omp critical
        fprintf(stderr, "ALLDONE\tmode=%s\ttasks=%d\tglist=%d\twall=%.2f\n", mode, tasks, g_init_glist, now_s() - t0);
    } else if (!strcmp(mode, "tabu")) {
        /* tabu geom out secs tasks tmin tmax tvariant seed0 [threads] */
        if (argc < 10) { fprintf(stderr, "usage tabu geom out secs tasks tmin tmax tvariant seed0 [threads]\n"); return 2; }
        int tmin = atoi(argv[6]), tmax = atoi(argv[7]), tvariant = atoi(argv[8]);
        unsigned long long seed0 = strtoull(argv[9], NULL, 10);
        int threads = argc > 10 ? atoi(argv[10]) : 16;
#ifdef _OPENMP
        omp_set_num_threads(threads);
#endif
        double t0 = now_s();
        #pragma omp parallel for schedule(dynamic, 1)
        for (int task = 0; task < tasks; task++) {
            uint64_t seed = seed0 + 0x9E3779B97F4A7C15ULL * (uint64_t)(task + 1);
            run_tabu(task, seed, secs, tmin, tmax, tvariant, out);
        }
        #pragma omp critical
        fprintf(stderr, "ALLDONE\tmode=tabu\ttasks=%d\twall=%.2f\n", tasks, now_s() - t0);
    } else if (!strcmp(mode, "sa")) {
        /* sa geom out secs tasks T0 T1 cycles seed0 [threads] */
        if (argc < 11) { fprintf(stderr, "usage sa geom out secs tasks T0 T1 cycles seed0 [threads]\n"); return 2; }
        double T0 = atof(argv[6]), T1 = atof(argv[7]);
        int cycles = atoi(argv[8]);
        unsigned long long seed0 = strtoull(argv[9], NULL, 10);
        int threads = argc > 10 ? atoi(argv[10]) : 16;
#ifdef _OPENMP
        omp_set_num_threads(threads);
#endif
        double t0 = now_s();
        #pragma omp parallel for schedule(dynamic, 1)
        for (int task = 0; task < tasks; task++) {
            uint64_t seed = seed0 + 0x9E3779B97F4A7C15ULL * (task + 1);
            run_sa(task, seed, secs, T0, T1, cycles, out);
        }
        #pragma omp critical
        fprintf(stderr, "ALLDONE\tmode=sa\ttasks=%d\twall=%.2f\n", tasks, now_s() - t0);
    } else { fprintf(stderr, "unknown mode %s\n", mode); return 2; }
    fclose(out);
    return 0;
}
