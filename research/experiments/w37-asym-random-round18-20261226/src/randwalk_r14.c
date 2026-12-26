/* randwalk.c -- unseeded random-multistart stochastic search for W(3,7) 2-covers.
 *
 * Scratch research code (round14, task-60). Adapted in spirit from tracked
 * w37-m2-walk-round13 walker.c but every task starts from an INDEPENDENT
 * uniformly random 100-line subset of the 400 isotropic lines (no seeds).
 *
 * Fixed |S|=100. Let I(S)=sum_p C(load_p,2), P(S)=sum_p(load_p-2)^2.
 * Since sum_p load_p = 100*8 = 800, P = 2*(I-400); P=0 (E0) iff every point
 * has load exactly 2, i.e. S is a valid 2-cover.
 *
 * Modes:
 *   tabu : full-neighbourhood steepest-descent tabu walk on I; exact O(1)
 *          delta dI = -degS[a]+degS[b]-adj(a,b), aspiration on best I,
 *          random tabu tenure in [tmin,tmax]. Records every P=0 state.
 *   sa   : random-swap simulated annealing on exact P with incremental
 *          load-based delta; geometric temperature schedules, random
 *          reinitialization per cycle. Records every time P reaches 0.
 *
 * HIT lines: HIT\tmode\ttask\tcycle\tstep\telapsed\t<100-hex mask>
 * STAT lines are written to stderr: STAT\tmode\ttask\tsteps\tminP\thits\tfinalP\telapsed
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

/* ---------------- tabu mode ---------------- */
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

/* ---------------- simulated annealing mode ---------------- */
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
    if (argc < 5) { fprintf(stderr, "usage: %s tabu|sa geom out secs tasks [...]\n", argv[0]); return 2; }
    const char *mode = argv[1];
    load_geom(argv[2]);
    FILE *out = fopen(argv[3], "w");
    if (!out) { perror(argv[3]); return 2; }
    double secs = atof(argv[4]);
    int tasks = atoi(argv[5]);
    if (!strcmp(mode, "tabu")) {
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
            uint64_t seed = seed0 + 0x9E3779B97F4A7C15ULL * (uint64_t)(task + 1);
            run_sa(task, seed, secs, T0, T1, cycles, out);
        }
        #pragma omp critical
        fprintf(stderr, "ALLDONE\tmode=sa\ttasks=%d\twall=%.2f\n", tasks, now_s() - t0);
    } else { fprintf(stderr, "unknown mode %s\n", mode); return 2; }
    fclose(out);
    return 0;
}
