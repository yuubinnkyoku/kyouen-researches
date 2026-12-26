/* repair_ls.c -- multithreaded local search repair of E=16 near-halves H0
 * (100 selected lines of W(3,7)) over ALL 400 isotropic lines, target exact
 * 2-cover: every point load exactly 2 (P = sum_p (load_p-2)^2 = 0).
 *
 * State: fixed-size 100 selected lines, swap moves a in S -> b not in S.
 * Energy: P = sum_p (load_p-2)^2.  With degS[v] = # selected lines meeting v:
 *   I(S) = sum_p C(load_p,2) = (sum_{a in S} degS[a])/2 = P/2 + 400.
 * So P=0 <=> I=400.  Swap delta: dI = -degS[a] + degS[b] - adjm[a][b].
 *
 * Modes:
 *   tabu : full-neighbourhood tabu search on I (O(1) move delta), restarts.
 *   sa   : random-swap simulated annealing on P with incremental exact delta.
 *
 * Every TASK line gives the exact best P of the run (recomputed from scratch
 * at the end by the caller/analyzer).  Every FOUND line is a complete 100-line
 * P=0 witness and is re-verified independently in Python.
 *
 * Usage:
 *   repair_ls tabu geom.txt cands.txt secs restarts tenure_csv stag_iters seed perturb_csv [threads]
 *   repair_ls sa   geom.txt cands.txt secs restarts T0 T1 cycles seed perturb_csv [threads]
 * Output: TSV lines on stdout:
 *   TASK mode cid run bestP finalP iters rounds elapsed_s
 *   FOUND mode cid run P iters elapsed_s H[0..99]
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
#define MAXC 400

static int lines[NL][K];
static int inter[NL][NL];      /* shared point or -1 */
static int adj[NL][DEG];       /* all 56 lines meeting v */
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
            if (q >= 0) {
                if (a != b) { adjm[a][b] = 1; }
            }
        }
        for (int b = 0; b < NL; b++) if (b != a && inter[a][b] >= 0) adj[a][cnt[a]++] = b;
        if (cnt[a] != DEG) { fprintf(stderr, "line %d degree %d != %d\n", a, cnt[a], DEG); exit(2); }
    }
}

typedef struct { char cid[48]; int H[SEL]; } Cand;

static int load_cands(const char *path, Cand *cands) {
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); exit(2); }
    char buf[8192];
    int n = 0;
    while (fgets(buf, sizeof(buf), f)) {
        char *p = buf;
        while (*p == ' ' || *p == '\t' || *p == '\n' || *p == '\r') p++;
        if (!*p || *p == '#') continue;
        if (n >= MAXC) { fprintf(stderr, "too many candidates\n"); exit(2); }
        int k = 0;
        while (*p && *p != ' ' && *p != '\t' && *p != '\n' && *p != '\r' && k < 47) cands[n].cid[k++] = *p++;
        cands[n].cid[k] = 0;
        for (int i = 0; i < SEL; i++) {
            while (*p == ' ' || *p == '\t') p++;
            char *end;
            long x = strtol(p, &end, 10);
            if (end == p || x < 0 || x >= NL) { fprintf(stderr, "bad candidate %s field %d\n", cands[n].cid, i); exit(2); }
            cands[n].H[i] = (int)x;
            p = end;
        }
        n++;
    }
    fclose(f);
    return n;
}

/* ---------------- shared state helpers ---------------- */
typedef struct {
    int sel[SEL];
    int unsel[UNSEL];
    unsigned char inS[NL];
    int degS[NL];
    int I;
    uint64_t rng;
} State;

static void init_state(State *st, const int *H, uint64_t rng) {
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
    st->rng = rng;
}

static inline void apply_swap(State *st, int ia, int ib) {
    int a = st->sel[ia], b = st->unsel[ib];
    st->I += -st->degS[a] + st->degS[b] - (int)adjm[a][b];
    for (int q = 0; q < DEG; q++) st->degS[adj[a][q]]--;
    for (int q = 0; q < DEG; q++) st->degS[adj[b][q]]++;
    st->inS[a] = 0; st->inS[b] = 1;
    st->sel[ia] = b; st->unsel[ib] = a;
}

static int exact_P_from_sel(const int *sel) {
    int loads[NP]; memset(loads, 0, sizeof(loads));
    for (int i = 0; i < SEL; i++) { const int *L = lines[sel[i]]; for (int k = 0; k < K; k++) loads[L[k]]++; }
    int P = 0; for (int p = 0; p < NP; p++) { int d = loads[p] - 2; P += d * d; }
    return P;
}
static int sort_cmp(const void *a, const void *b) { int x = *(const int *)a, y = *(const int *)b; return (x > y) - (x < y); }

/* ---------------- tabu search ---------------- */
typedef struct {
    long long iters;
    int rounds;
    double elapsed;
    int found;
    int bestP;
    int bestSel[SEL];
} TaskResult;

static void run_tabu_task(const Cand *cand, int run, uint64_t seed, double secs, long long stag_iters,
                          const int *tenures, int nt, int perturb_k, TaskResult *res) {
    double t0 = now_s();
    State st; init_state(&st, cand->H, seed);
    /* initial perturbation (run>0): random swaps; perturb_k==99 means full random restart */
    if (run > 0) {
        if (perturb_k >= 99) {
            int perm[NL]; for (int v = 0; v < NL; v++) perm[v] = v;
            for (int v = 0; v < NL; v++) { int j = v + irand(&st.rng, NL - v); int t = perm[v]; perm[v] = perm[j]; perm[j] = t; }
            init_state(&st, perm, seed);
        } else if (perturb_k > 0) {
            for (int k = 0; k < perturb_k; k++) {
                int ia = irand(&st.rng, SEL), ib = irand(&st.rng, UNSEL);
                apply_swap(&st, ia, ib);
            }
        }
    }
    int tabu[NL];
    for (int v = 0; v < NL; v++) tabu[v] = -1000000000;
    int bestI = st.I;
    memcpy(res->bestSel, st.sel, sizeof(st.sel));
    long long iters = 0; int rounds = 0; int found = 0;
    long long total_steps = 0;
    while (now_s() - t0 < secs) {
        rounds++;
        if (rounds > 1) {
            /* restart: perturbed H0 (or full random for perturb_k>=99) */
            if (perturb_k >= 99) {
                int perm[NL]; for (int v = 0; v < NL; v++) perm[v] = v;
                for (int v = 0; v < NL; v++) { int j = v + irand(&st.rng, NL - v); int t = perm[v]; perm[v] = perm[j]; perm[j] = t; }
                init_state(&st, perm, st.rng);
            } else {
                static const int kickcycle[] = {0, 2, 3, 4, 6, 8, 12, 16, 24};
                int kk = perturb_k + kickcycle[rounds % 9];
                init_state(&st, cand->H, st.rng);
                for (int k = 0; k < kk; k++) apply_swap(&st, irand(&st.rng, SEL), irand(&st.rng, UNSEL));
            }
            for (int v = 0; v < NL; v++) tabu[v] = -1000000000;
        }
        int tenure = tenures[(run + rounds - 1) % nt];
        if (tenure < 1) tenure = 1;
        int roundBest = st.I;
        long long lastImp = 0;
        long long step = 0;
        while (1) {
            if ((step & 127) == 0 && now_s() - t0 >= secs) break;
            int bestD = 1000000000, ba = -1, bb = -1, ties = 0;
            int aspD = 1000000000, aa = -1, ab = -1;
            const int curI = st.I;
            for (int ia = 0; ia < SEL; ia++) {
                int a = st.sel[ia];
                int da = st.degS[a];
                int ta = tabu[a];
                const unsigned char *am = adjm[a];
                for (int ib = 0; ib < UNSEL; ib++) {
                    int b = st.unsel[ib];
                    int d = -da + st.degS[b] - (int)am[b];
                    int ni = curI + d;
                    if (ni < bestI && d < aspD) { aspD = d; aa = ia; ab = ib; }
                    if (ta > step || tabu[b] > step) continue;
                    if (d < bestD) { bestD = d; ba = ia; bb = ib; ties = 1; }
                    else if (d == bestD) { ties++; if (irand(&st.rng, ties) == 0) { ba = ia; bb = ib; } }
                }
            }
            int ia = ba, ib = bb;
            if (aa >= 0 && aspD <= bestD) { ia = aa; ib = ab; }
            if (ia < 0) break;
            int a = st.sel[ia], b = st.unsel[ib];
            apply_swap(&st, ia, ib);
            iters++; step++; total_steps++;
            int ten = tenure + irand(&st.rng, tenure + 1);
            tabu[a] = (int)step + ten;
            tabu[b] = (int)step + ten / 2;
            if (st.I < bestI) {
                bestI = st.I;
                memcpy(res->bestSel, st.sel, sizeof(st.sel));
                lastImp = step;
                if (bestI == 400) { found = 1; break; }
            }
            if (st.I < roundBest) roundBest = st.I;
            if (step - lastImp >= stag_iters) break;
        }
        if (found) break;
    }
    res->iters = total_steps;
    res->rounds = rounds;
    res->elapsed = now_s() - t0;
    res->found = found;
    res->bestP = 2 * (bestI - 400);
}

/* ---------------- simulated annealing ---------------- */
static void run_sa_task(const Cand *cand, int run, uint64_t seed, double secs, double T0, double T1,
                        int cycles, int perturb_k, TaskResult *res) {
    double t0 = now_s();
    State st; init_state(&st, cand->H, seed);
    if (run > 0) {
        if (perturb_k >= 99) {
            int perm[NL]; for (int v = 0; v < NL; v++) perm[v] = v;
            for (int v = 0; v < NL; v++) { int j = v + irand(&st.rng, NL - v); int t = perm[v]; perm[v] = perm[j]; perm[j] = t; }
            init_state(&st, perm, seed);
        } else if (perturb_k > 0) {
            for (int k = 0; k < perturb_k; k++) apply_swap(&st, irand(&st.rng, SEL), irand(&st.rng, UNSEL));
        }
    }
    int bestI = st.I;
    memcpy(res->bestSel, st.sel, sizeof(st.sel));
    long long iters = 0; int found = 0;
    int loads[NP]; memset(loads, 0, sizeof(loads));
    for (int i = 0; i < SEL; i++) { const int *L = lines[st.sel[i]]; for (int k = 0; k < K; k++) loads[L[k]]++; }
    int P = exact_P_from_sel(st.sel);
    /* paranoia: P == 2*(I-400) */
    if (P != 2 * (st.I - 400)) { fprintf(stderr, "P/I mismatch %d %d\n", P, st.I); exit(4); }
    double cycle_secs = secs / (cycles > 0 ? cycles : 1);
    for (int cy = 0; cy < cycles && now_s() - t0 < secs; cy++) {
        if (cy > 0) {
            if (perturb_k >= 99) {
                int perm[NL]; for (int v = 0; v < NL; v++) perm[v] = v;
                for (int v = 0; v < NL; v++) { int j = v + irand(&st.rng, NL - v); int t = perm[v]; perm[v] = perm[j]; perm[j] = t; }
                init_state(&st, perm, st.rng);
            } else {
                init_state(&st, cand->H, st.rng);
                int kk = perturb_k + irand(&st.rng, 9);
                for (int k = 0; k < kk; k++) apply_swap(&st, irand(&st.rng, SEL), irand(&st.rng, UNSEL));
            }
            memset(loads, 0, sizeof(loads));
            for (int i = 0; i < SEL; i++) { const int *L = lines[st.sel[i]]; for (int k = 0; k < K; k++) loads[L[k]]++; }
            P = exact_P_from_sel(st.sel);
        }
        double cs = now_s();
        double ce = cs + cycle_secs;
        double T = T0;
        double logratio = log(T1 / T0) / cycle_secs;
        double ap[129]; /* ap[d] = exp(-d/T) for d even in [0,256] */
        int lastT = -1;
        long long it = 0, block = 0;
        while (1) {
            if ((it & 1023) == 0) {
                double tn = now_s();
                if (tn >= ce || tn - t0 >= secs) break;
                int tk = (int)((tn - cs) * 16.0);
                if (tk != lastT) {
                    T = T0 * exp(logratio * (tn - cs));
                    for (int d = 0; d <= 128; d++) ap[d] = exp(-(double)(2 * d) / T);
                    lastT = tk;
                }
            }
            int ia = irand(&st.rng, SEL), ib = irand(&st.rng, UNSEL);
            int a = st.sel[ia], b = st.unsel[ib];
            int q = inter[a][b];
            int d = 0;
            const int *la = lines[a];
            for (int k = 0; k < K; k++) { int p = la[k]; if (p != q) d += 5 - 2 * loads[p]; }
            const int *lb = lines[b];
            for (int k = 0; k < K; k++) { int p = lb[k]; if (p != q) d += 2 * loads[p] - 3; }
            int accept = 0;
            if (d <= 0) accept = 1;
            else if (d <= 256 && urand(&st.rng) < ap[d / 2]) accept = 1;
            if (accept) {
                for (int k = 0; k < K; k++) { int p = la[k]; if (p != q) loads[p]--; }
                for (int k = 0; k < K; k++) { int p = lb[k]; if (p != q) loads[p]++; }
                P += d;
                st.inS[a] = 0; st.inS[b] = 1;
                st.sel[ia] = b; st.unsel[ib] = a;
                it++; block++;
                if (P < 2 * (bestI - 400)) {
                    bestI = P / 2 + 400;
                    memcpy(res->bestSel, st.sel, sizeof(st.sel));
                    if (P == 0) { found = 1; break; }
                }
            } else { it++; block++; }
            if (found) break;
            /* cheap periodic consistency check */
            if (block >= 1048576) {
                iters += block; block = 0;
                int P2 = exact_P_from_sel(st.sel);
                if (P2 != P) { fprintf(stderr, "SA drift P=%d P2=%d\n", P, P2); exit(5); }
            }
        }
        iters += block;
        if (found) break;
    }
    res->iters = iters;
    res->rounds = cycles;
    res->elapsed = now_s() - t0;
    res->found = found;
    res->bestP = 2 * (bestI - 400);
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s tabu|sa geom cands ...\n", argv[0]); return 2; }
    const char *mode = argv[1];
    load_geom(argv[2]);
    static Cand cands[MAXC];
    int ncand = load_cands(argv[3], cands);
    if (!strcmp(mode, "tabu")) {
        if (argc < 10) { fprintf(stderr, "usage tabu geom cands secs restarts tenure_csv stag_iters seed perturb_csv [threads]\n"); return 2; }
        double secs = atof(argv[4]);
        int restarts = atoi(argv[5]);
        const char *tcsv = argv[6];
        long long stag = atoll(argv[7]);
        unsigned long long seed0 = strtoull(argv[8], NULL, 10);
        const char *pcsv = argv[9];
        int threads = argc > 10 ? atoi(argv[10]) : 16;
        int tenures[64], nt = 0;
        { char *tmp = strdup(tcsv), *tok = strtok(tmp, ","); while (tok && nt < 64) { tenures[nt++] = atoi(tok); tok = strtok(NULL, ","); } }
        int pert[64], np = 0;
        { char *tmp = strdup(pcsv), *tok = strtok(tmp, ","); while (tok && np < 64) { pert[np++] = atoi(tok); tok = strtok(NULL, ","); } }
        int ntasks = ncand * restarts;
#ifdef _OPENMP
        omp_set_num_threads(threads);
#endif
        double t0 = now_s();
        #pragma omp parallel for schedule(dynamic, 1)
        for (int task = 0; task < ntasks; task++) {
            int ci = task / restarts, run = task % restarts;
            TaskResult res;
            uint64_t seed = seed0 + 0x9E3779B97F4A7C15ULL * (uint64_t)(task + 1);
            int pk = pert[run % np];
            run_tabu_task(&cands[ci], run, seed, secs, stag, tenures, nt, pk, &res);
            int selcopy[SEL];
            if (res.found) {
                memcpy(selcopy, res.bestSel, sizeof(selcopy));
                qsort(selcopy, SEL, sizeof(int), sort_cmp);
                #pragma omp critical
                {
                    printf("FOUND\ttabu\t%s\t%d\t0\t%lld\t%.3f\t", cands[ci].cid, run, res.iters, res.elapsed);
                    for (int i = 0; i < SEL; i++) printf("%s%d", i ? " " : "", selcopy[i]);
                    printf("\n"); fflush(stdout);
                }
            }
            int P = exact_P_from_sel(res.bestSel);
            if (P != res.bestP) { fprintf(stderr, "TABU drift cid=%s run=%d P=%d bestP=%d\n", cands[ci].cid, run, P, res.bestP); exit(6); }
            #pragma omp critical
            {
                printf("TASK\ttabu\t%s\t%d\t%d\t%d\t%lld\t%d\t%.3f\t%d\t%d\n", cands[ci].cid, run, P, P, res.iters, res.rounds, res.elapsed, pk, res.found);
                fflush(stdout);
            }
        }
        fprintf(stderr, "ALLDONE tasks=%d wall=%.2f\n", ntasks, now_s() - t0);
    } else if (!strcmp(mode, "sa")) {
        if (argc < 11) { fprintf(stderr, "usage sa geom cands secs restarts T0 T1 cycles seed perturb_csv [threads]\n"); return 2; }
        double secs = atof(argv[4]);
        int restarts = atoi(argv[5]);
        double T0 = atof(argv[6]), T1 = atof(argv[7]);
        int cycles = atoi(argv[8]);
        unsigned long long seed0 = strtoull(argv[9], NULL, 10);
        const char *pcsv = argv[10];
        int threads = argc > 11 ? atoi(argv[11]) : 16;
        int pert[64], np = 0;
        { char *tmp = strdup(pcsv), *tok = strtok(tmp, ","); while (tok && np < 64) { pert[np++] = atoi(tok); tok = strtok(NULL, ","); } }
        int ntasks = ncand * restarts;
#ifdef _OPENMP
        omp_set_num_threads(threads);
#endif
        double t0 = now_s();
        #pragma omp parallel for schedule(dynamic, 1)
        for (int task = 0; task < ntasks; task++) {
            int ci = task / restarts, run = task % restarts;
            TaskResult res;
            uint64_t seed = seed0 + 0x9E3779B97F4A7C15ULL * (uint64_t)(task + 1);
            int pk = pert[run % np];
            run_sa_task(&cands[ci], run, seed, secs, T0, T1, cycles, pk, &res);
            if (res.found) {
                int selcopy[SEL]; memcpy(selcopy, res.bestSel, sizeof(selcopy));
                qsort(selcopy, SEL, sizeof(int), sort_cmp);
                #pragma omp critical
                {
                    printf("FOUND\tsa\t%s\t%d\t0\t%lld\t%.3f\t", cands[ci].cid, run, res.iters, res.elapsed);
                    for (int i = 0; i < SEL; i++) printf("%s%d", i ? " " : "", selcopy[i]);
                    printf("\n"); fflush(stdout);
                }
            }
            int P = exact_P_from_sel(res.bestSel);
            if (P != res.bestP) { fprintf(stderr, "SA drift cid=%s run=%d P=%d bestP=%d\n", cands[ci].cid, run, P, res.bestP); exit(7); }
            #pragma omp critical
            {
                printf("TASK\tsa\t%s\t%d\t%d\t%d\t%lld\t%d\t%.3f\t%d\t%d\n", cands[ci].cid, run, P, P, res.iters, res.rounds, res.elapsed, pk, res.found);
                fflush(stdout);
            }
        }
        fprintf(stderr, "ALLDONE tasks=%d wall=%.2f\n", ntasks, now_s() - t0);
    } else { fprintf(stderr, "unknown mode %s\n", mode); return 2; }
    return 0;
}
