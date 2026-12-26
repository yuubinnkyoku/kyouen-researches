/* walker.c -- E0-solution-graph exploration for W(3,7) 2-covers (scratch only).
 *
 * Fixed |S|=100 lines; energy P=sum_p(load_p-2)^2 = 2*(I-400) with
 * I=sum_p C(load_p,2). E0 (P=0) iff S is a valid 2-cover.
 *
 * Modes:
 *   tabu : full-neighbourhood tabu walk on I. Starts from each seed (valid E0
 *          cover), always takes a least-uphill non-tabu swap even at E0, and
 *          records EVERY revisit to I=400 (not just the first/best).
 *   sa   : random-swap simulated annealing on P with incremental exact delta;
 *          reheating cycles; records every time P reaches 0.
 *
 * Every hit is printed as HIT <mode> <seedidx> <cycle> <iters> <elapsed> <100-hex>.
 * Final validation/dedup is done independently in Python.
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
#define MAXC 2200

static int lines[NL][K];
static int inter[NL][NL];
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
            inter[a][b] = q;
            if (q >= 0) adjm[a][b] = 1;
        }
        for (int b = 0; b < NL; b++) if (b != a && inter[a][b] >= 0) adj[a][cnt[a]++] = b;
        if (cnt[a] != DEG) { fprintf(stderr, "line %d degree %d != %d\n", a, cnt[a], DEG); exit(2); }
    }
}

typedef struct { char cid[64]; int H[SEL]; } Seed;
static int load_seeds(const char *path, Seed *seeds) {
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); exit(2); }
    char buf[16384];
    int n = 0;
    while (fgets(buf, sizeof(buf), f)) {
        char *p = buf;
        while (*p == ' ' || *p == '\t' || *p == '\n' || *p == '\r') p++;
        if (!*p || *p == '#') continue;
        if (n >= MAXC) { fprintf(stderr, "too many seeds\n"); exit(2); }
        int k = 0;
        while (*p && *p != ' ' && *p != '\t' && *p != '\n' && *p != '\r' && k < 63) seeds[n].cid[k++] = *p++;
        seeds[n].cid[k] = 0;
        for (int i = 0; i < SEL; i++) {
            while (*p == ' ' || *p == '\t') p++;
            char *end;
            long x = strtol(p, &end, 10);
            if (end == p || x < 0 || x >= NL) { fprintf(stderr, "bad seed %s field %d\n", seeds[n].cid, i); exit(2); }
            seeds[n].H[i] = (int)x;
            p = end;
        }
        n++;
    }
    fclose(f);
    return n;
}

typedef struct {
    int sel[SEL];
    int unsel[UNSEL];
    unsigned char inS[NL];
    int degS[NL];
    int loads[NP];
    int I, P;
    uint64_t rng;
} State;

static int exact_P_from_sel(const int *sel) {
    int loads[NP]; memset(loads, 0, sizeof(loads));
    for (int i = 0; i < SEL; i++) { const int *L = lines[sel[i]]; for (int k = 0; k < K; k++) loads[L[k]]++; }
    int P = 0; for (int p = 0; p < NP; p++) { int d = loads[p] - 2; P += d * d; }
    return P;
}
static int sort_cmp(const void *a, const void *b) { int x = *(const int *)a, y = *(const int *)b; return (x > y) - (x < y); }

static void init_state(State *st, const int *H, uint64_t seed) {
    memset(st->inS, 0, sizeof(st->inS));
    for (int k = 0; k < SEL; k++) st->inS[H[k]] = 1;
    int ns = 0, nu = 0;
    for (int v = 0; v < NL; v++) {
        if (st->inS[v]) st->sel[ns++] = v; else st->unsel[nu++] = v;
    }
    if (ns != SEL || nu != UNSEL) { fprintf(stderr, "bad selection sizes %d %d\n", ns, nu); exit(3); }
    for (int v = 0; v < NL; v++) {
        int d = 0;
        for (int q = 0; q < DEG; q++) d += st->inS[adj[v][q]];
        st->degS[v] = d;
    }
    int s = 0;
    for (int i = 0; i < SEL; i++) s += st->degS[st->sel[i]];
    if (s & 1) { fprintf(stderr, "odd degree sum\n"); exit(3); }
    st->I = s / 2;
    memset(st->loads, 0, sizeof(st->loads));
    for (int i = 0; i < SEL; i++) { const int *L = lines[st->sel[i]]; for (int k = 0; k < K; k++) st->loads[L[k]]++; }
    st->P = exact_P_from_sel(st->sel);
    if (st->P != 2 * (st->I - 400)) { fprintf(stderr, "P/I mismatch %d %d\n", st->P, st->I); exit(4); }
    st->rng = seed;
}

static inline void apply_swap(State *st, int ia, int ib) {
    int a = st->sel[ia], b = st->unsel[ib];
    st->I += -st->degS[a] + st->degS[b] - (int)adjm[a][b];
    for (int q = 0; q < DEG; q++) st->degS[adj[a][q]]--;
    for (int q = 0; q < DEG; q++) st->degS[adj[b][q]]++;
    const int *la = lines[a], *lb = lines[b];
    for (int k = 0; k < K; k++) st->loads[la[k]]--;
    for (int k = 0; k < K; k++) st->loads[lb[k]]++;
    st->P = 2 * (st->I - 400);
    st->inS[a] = 0; st->inS[b] = 1;
    st->sel[ia] = b; st->unsel[ib] = a;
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
static int is_E0(const State *st) {
    for (int p = 0; p < NP; p++) if (st->loads[p] != 2) return 0;
    return 1;
}

/* ---------------- tabu walk ---------------- */
static void run_tabu(const Seed *sd, int ci, int run, uint64_t seed, double secs,
                     int ten_base, int reset_after, int kick_init, FILE *out) {
    State st; init_state(&st, sd->H, seed);
    for (int k = 0; k < kick_init; k++) apply_swap(&st, irand(&st.rng, SEL), irand(&st.rng, UNSEL));
    int tabu[NL];
    for (int v = 0; v < NL; v++) tabu[v] = -1000000000;
    double t0 = now_s();
    long long step = 0, lastHit = 0, hits = 0, totalHits = 0;
    int trajectory = 0;
    int minP = st.P;
    int hitState[SEL]; int haveHitState = 0;
    long long period = reset_after < 0 ? -(long long)reset_after : (long long)reset_after;
    while (1) {
        if ((step & 127) == 0 && now_s() - t0 >= secs) break;
        int bestD = 1000000000, ba = -1, bb = -1, ties = 0;
        const int curI = st.I;
        for (int ia = 0; ia < SEL; ia++) {
            int a = st.sel[ia];
            int da = st.degS[a];
            int ta = tabu[a];
            const unsigned char *am = adjm[a];
            for (int ib = 0; ib < UNSEL; ib++) {
                int b = st.unsel[ib];
                int d = -da + st.degS[b] - (int)am[b];
                (void)curI;
                if (ta > step || tabu[b] > step) continue;
                if (d < bestD) { bestD = d; ba = ia; bb = ib; ties = 1; }
                else if (d == bestD) { ties++; if (irand(&st.rng, ties) == 0) { ba = ia; bb = ib; } }
            }
        }
        if (ba < 0) { /* all tabu: clear */
            for (int v = 0; v < NL; v++) tabu[v] = -1000000000;
            continue;
        }
        int a = st.sel[ba], b = st.unsel[bb];
        apply_swap(&st, ba, bb);
        step++;
        int ten = ten_base + irand(&st.rng, ten_base + 1);
        tabu[a] = (int)step + ten;
        tabu[b] = (int)step + ten / 2;
        if (st.P < minP) minP = st.P;
        if (st.I == 400) {
            /* exact independent check */
            int p2 = exact_P_from_sel(st.sel);
            if (p2 != 0 || !is_E0(&st)) { fprintf(stderr, "E0 check failed\n"); exit(5); }
            char hex[101]; mask_hex(st.inS, hex);
            double el = now_s() - t0;
            #pragma omp critical
            {
                fprintf(out, "HIT\ttabu\t%d\t%d\t%d\t%lld\t%.3f\t%s\n", ci, run, trajectory, step, el, hex);
                fflush(out);
            }
            hits++; totalHits++;
            lastHit = step;
            memcpy(hitState, st.sel, sizeof(hitState)); haveHitState = 1;
        }
        int do_reset = 0;
        if (reset_after > 0) do_reset = (step - lastHit >= period);
        else if (reset_after < 0) do_reset = (step % period == 0);
        if (do_reset) {
            /* positive: restart from same seed (old behavior);
             * negative: basin-hopping chain from most recent E0 state if any. */
            trajectory++;
            init_state(&st, (reset_after < 0 && haveHitState) ? hitState : sd->H, st.rng);
            int kk = kick_init + irand(&st.rng, 9);
            for (int k = 0; k < kk; k++) apply_swap(&st, irand(&st.rng, SEL), irand(&st.rng, UNSEL));
            for (int v = 0; v < NL; v++) tabu[v] = -1000000000;
            lastHit = step;
        }
    }
    #pragma omp critical
    {
        fprintf(stderr, "TASK\ttabu\t%s\t%d\t%d\titers=%lld\thits=%lld\tminP=%d\tlastHit=%lld\telapsed=%.3f\n",
                sd->cid, run, trajectory, step, hits, minP, lastHit, now_s() - t0);
        fflush(stderr);
    }
}

/* ---------------- simulated annealing ---------------- */
static void run_sa(const Seed *sd, int ci, int run, uint64_t seed, double secs,
                   double T0, double T1, int cycles, int kick_init, FILE *out) {
    State st; init_state(&st, sd->H, seed);
    double t0 = now_s();
    long long iters = 0, hits = 0;
    int minP = st.P;
    double cycle_secs = secs / (cycles > 0 ? cycles : 1);
    for (int cy = 0; cy < cycles && now_s() - t0 < secs; cy++) {
        if (cy > 0 || kick_init > 0) {
            init_state(&st, sd->H, st.rng);
            int kk = kick_init + (cy > 0 ? irand(&st.rng, 9) : 0);
            for (int k = 0; k < kk; k++) apply_swap(&st, irand(&st.rng, SEL), irand(&st.rng, UNSEL));
        }
        double cs = now_s();
        double ce = cs + cycle_secs;
        if (ce > t0 + secs) ce = t0 + secs;
        double logratio = log(T1 / T0) / cycle_secs;
        double ap[257]; /* ap[d] = exp(-d/T), d even 0..512 */
        int lastT = -1;
        double T = T0;
        long long it = 0;
        int seen = (st.P == 0);
        while (1) {
            if ((it & 1023) == 0) {
                double tn = now_s();
                if (tn >= ce || tn >= t0 + secs) break;
                int tk = (int)((tn - cs) * 16.0);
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
            else if (d <= 512 && urand(&st.rng) < ap[d / 2]) accept = 1;
            it++; iters++;
            if (!accept) continue;
            for (int k = 0; k < K; k++) { int p = la[k]; if (p != q) st.loads[p]--; }
            for (int k = 0; k < K; k++) { int p = lb[k]; if (p != q) st.loads[p]++; }
            st.P += d;
            st.I += d / 2;
            st.inS[a] = 0; st.inS[b] = 1;
            st.sel[ia] = b; st.unsel[ib] = a;
            if (st.P < minP) minP = st.P;
            if (st.P == 0) {
                if (!seen) {
                    int p2 = exact_P_from_sel(st.sel);
                    if (p2 != 0) { fprintf(stderr, "SA drift P0 p2=%d\n", p2); exit(6); }
                    if (!is_E0(&st)) { fprintf(stderr, "SA load check failed\n"); exit(6); }
                    char hex[101]; mask_hex(st.inS, hex);
                    #pragma omp critical
                    {
                        fprintf(out, "HIT\tsa\t%d\t%d\t%d\t%lld\t%.3f\t%s\n", ci, cy, 0, iters, now_s() - t0, hex);
                        fflush(out);
                    }
                    hits++;
                }
                seen = 1;
            } else seen = 0;
            if ((iters & 0x3fffff) == 0) {
                int p2 = exact_P_from_sel(st.sel);
                if (p2 != st.P) { fprintf(stderr, "SA drift P=%d p2=%d\n", st.P, p2); exit(6); }
            }
        }
    }
    #pragma omp critical
    {
        fprintf(stderr, "TASK\tsa\t%s\t%d\t%d\titers=%lld\thits=%lld\tminP=%d\telapsed=%.3f\n",
                sd->cid, run, cycles, iters, hits, minP, now_s() - t0);
        fflush(stderr);
    }
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s tabu|sa geom seeds out [args]\n", argv[0]); return 2; }
    const char *mode = argv[1];
    load_geom(argv[2]);
    static Seed seeds[MAXC];
    int nseed = load_seeds(argv[3], seeds);
    FILE *out = fopen(argv[4], "w");
    if (!out) { perror(argv[4]); return 2; }
    if (!strcmp(mode, "tabu")) {
        /* tabu geom seeds out secs restarts ten_base reset_after kick_init seed0 [threads] [first] [count] */
        if (argc < 11) { fprintf(stderr, "usage tabu geom seeds out secs restarts ten_base reset_after kick_init seed0 [threads] [first] [count]\n"); return 2; }
        double secs = atof(argv[5]);
        int restarts = atoi(argv[6]);
        int ten_base = atoi(argv[7]);
        int reset_after = atoi(argv[8]);
        int kick_init = atoi(argv[9]);
        unsigned long long seed0 = strtoull(argv[10], NULL, 10);
        int threads = argc > 11 ? atoi(argv[11]) : 16;
        int first = argc > 12 ? atoi(argv[12]) : 0;
        int count = argc > 13 ? atoi(argv[13]) : nseed - first;
        if (count > nseed - first) count = nseed - first;
        int ntasks = count * restarts;
#ifdef _OPENMP
        omp_set_num_threads(threads);
#endif
        double t0 = now_s();
        #pragma omp parallel for schedule(dynamic, 1)
        for (int task = 0; task < ntasks; task++) {
            int ci = first + task / restarts, run = task % restarts;
            uint64_t seed = seed0 + 0x9E3779B97F4A7C15ULL * (uint64_t)(task + 1);
            run_tabu(&seeds[ci], ci, run, seed, secs, ten_base, reset_after, kick_init, out);
        }
        #pragma omp critical
        fprintf(stderr, "ALLDONE\tmode=tabu\ttasks=%d\twall=%.2f\n", ntasks, now_s() - t0);
    } else if (!strcmp(mode, "sa")) {
        /* sa geom seeds out secs restarts T0 T1 cycles kick_init seed0 [threads] [first] [count] */
        if (argc < 12) { fprintf(stderr, "usage sa geom seeds out secs restarts T0 T1 cycles kick_init seed0 [threads] [first] [count]\n"); return 2; }
        double secs = atof(argv[5]);
        int restarts = atoi(argv[6]);
        double T0 = atof(argv[7]), T1 = atof(argv[8]);
        int cycles = atoi(argv[9]);
        int kick_init = atoi(argv[10]);
        unsigned long long seed0 = strtoull(argv[11], NULL, 10);
        int threads = argc > 12 ? atoi(argv[12]) : 16;
        int first = argc > 13 ? atoi(argv[13]) : 0;
        int count = argc > 14 ? atoi(argv[14]) : nseed - first;
        if (count > nseed - first) count = nseed - first;
        int ntasks = count * restarts;
#ifdef _OPENMP
        omp_set_num_threads(threads);
#endif
        double t0 = now_s();
        #pragma omp parallel for schedule(dynamic, 1)
        for (int task = 0; task < ntasks; task++) {
            int ci = first + task / restarts, run = task % restarts;
            uint64_t seed = seed0 + 0x9E3779B97F4A7C15ULL * (uint64_t)(task + 1);
            run_sa(&seeds[ci], ci, run, seed, secs, T0, T1, cycles, kick_init, out);
        }
        #pragma omp critical
        fprintf(stderr, "ALLDONE\tmode=sa\ttasks=%d\twall=%.2f\n", ntasks, now_s() - t0);
    } else { fprintf(stderr, "unknown mode %s\n", mode); return 2; }
    fclose(out);
    return 0;
}
