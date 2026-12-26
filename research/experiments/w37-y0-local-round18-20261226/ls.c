/* Round18 task-84: fast C/OpenMP unseeded local search on the fixed-Y0 residual.
 *
 * Residual ground set: the 300 isotropic lines of W(3,7) outside Y0.
 * State: a fixed-size subset S of 100 free lines (so exactly 100 - |S cap Y0|
 * lines remain free; Y0 itself is never touched -> every result is disjoint
 * from Y0 by construction).
 * Energy: E(S) = sum_{p=0}^{399} (load_p - 2)^2, loads counted from S only.
 * With I(S)=sum_p C(load_p,2), sum_p load_p=800, E = 2*I - 800, so E is even
 * and E=0 iff every point has load exactly 2 iff S is a 2-cover disjoint Y0.
 *
 * Incremental move machinery (a in S removed, b outside S added):
 *   deg[x] = sum_{p in x} load_p over all 300 free lines x.
 *   dE = 2 * (8 - deg[a] + deg[b] - adj(a,b)),  adj(a,b) in {0,1}
 *   (independent of whether a,b intersect; verified by selftest against a
 *    full recomputation for every move).
 *   On an accepted swap only the <=16 affected points and the 6 free lines
 *   through each changed point update loads/deg in O(1).
 *
 * Modes: selftest | tabu | sa | descent
 * Usage: ls.exe MODE tasks secs seed0 [key=val ...]
 *   common keys: threads=16 stop_on_hit=0
 *   tabu: tmin=8 tmax=12
 *   sa:   T0=12 T1=0.2 cycles=2
 *   descent: each task is one steepest-descent run from an independent
 *            uniformly random 100-subset to a single-swap local minimum.
 *
 * stdout: '#' config lines, TASK rows, HIT rows (only after exact check).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <limits.h>
#include <omp.h>

#define M 300
#define N 400
#define LSIZE 8
#define PDEG 6

static int lpts[M][LSIZE];
static int ptlines[N][PDEG];
static unsigned char adjm[M][M];
static short interp[M][M];
static int free2orig[M];
static volatile int gFound = 0;

typedef struct {
    int loads[N];
    int deg[M];
    unsigned char sel[M];
    int selList[100], unselList[200];
    int selPos[M], unselPos[M];
    int tabu[M];
    int E;
} State;

typedef struct { uint64_t s; } Rng;

static inline uint64_t rnext(Rng *r) {
    uint64_t x = r->s;
    x ^= x >> 12; x ^= x << 25; x ^= x >> 27;
    r->s = x;
    return x * 2685821657736338717ULL;
}
static inline uint32_t rbelow(Rng *r, uint32_t n) { return (uint32_t)(rnext(r) % n); }
static inline double runiform(Rng *r) { return (double)(rnext(r) >> 11) * (1.0 / 9007199254740992.0); }
static uint64_t splitmix64(uint64_t *x) {
    uint64_t z = (*x += 0x9E3779B97F4A7C15ULL);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
    return z ^ (z >> 31);
}
static uint64_t task_seed(uint64_t seed0, int task) {
    uint64_t x = seed0 + 0x9E3779B97F4A7C15ULL * (uint64_t)(task + 1);
    uint64_t s = splitmix64(&x);
    return s ? s : 0x9E3779B97F4A7C15ULL;
}

static int load_problem(const char *dir) {
    char path[1024];
    snprintf(path, sizeof path, "%s/problem.txt", dir);
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); return 0; }
    int m, n;
    if (fscanf(f, "%d %d", &m, &n) != 2 || m != M || n != N) { fprintf(stderr, "bad header\n"); fclose(f); return 0; }
    for (int i = 0; i < M; i++) for (int k = 0; k < LSIZE; k++)
        if (fscanf(f, "%d", &lpts[i][k]) != 1 || lpts[i][k] < 0 || lpts[i][k] >= N) { fprintf(stderr, "bad line pts\n"); fclose(f); return 0; }
    for (int p = 0; p < N; p++) for (int k = 0; k < PDEG; k++)
        if (fscanf(f, "%d", &ptlines[p][k]) != 1 || ptlines[p][k] < 0 || ptlines[p][k] >= M) { fprintf(stderr, "bad pt lines\n"); fclose(f); return 0; }
    fclose(f);
    snprintf(path, sizeof path, "%s/free_to_orig.txt", dir);
    f = fopen(path, "r");
    if (!f) { perror(path); return 0; }
    for (int i = 0; i < M; i++) if (fscanf(f, "%d", &free2orig[i]) != 1) { fprintf(stderr, "bad free map\n"); fclose(f); return 0; }
    fclose(f);
    /* adjacency & unique intersection point of free lines */
    for (int a = 0; a < M; a++) for (int b = 0; b < M; b++) {
        interp[a][b] = -1;
        adjm[a][b] = 0;
        if (a == b) continue;
        for (int i = 0; i < LSIZE; i++) for (int j = 0; j < LSIZE; j++)
            if (lpts[a][i] == lpts[b][j]) { interp[a][b] = (short)lpts[a][i]; adjm[a][b] = 1; }
    }
    /* audit structure */
    int edges = 0;
    for (int a = 0; a < M; a++) {
        int deg = 0, self = 0;
        for (int b = 0; b < M; b++) { deg += adjm[a][b]; if (a == b) self = adjm[a][b]; }
        if (deg != 40 || self) { fprintf(stderr, "adj audit failed a=%d deg=%d self=%d\n", a, deg, self); return 0; }
        edges += deg;
    }
    for (int p = 0; p < N; p++) {
        for (int k = 0; k < PDEG; k++) {
            int x = ptlines[p][k], found = 0;
            for (int i = 0; i < LSIZE; i++) if (lpts[x][i] == p) found = 1;
            if (!found) { fprintf(stderr, "incidence audit failed p=%d x=%d\n", p, x); return 0; }
        }
    }
    fprintf(stderr, "loaded M=%d N=%d free-line-neighbours=40 edges=%d; orig free map %d..%d\n",
            M, N, edges / 2, free2orig[0], free2orig[M - 1]);
    return 1;
}

static void mask_hex(const State *s, char out[101]) {
    static const char hexd[] = "0123456789abcdef";
    int nib[100];
    memset(nib, 0, sizeof nib);
    for (int i = 0; i < 100; i++) {
        int x = s->selList[i];
        int o = free2orig[x];
        if (o < 0 || o >= 400) { fprintf(stderr, "bad orig id\n"); exit(4); }
        nib[o >> 2] |= 1 << (o & 3);
    }
    for (int j = 0; j < 100; j++) out[j] = hexd[nib[99 - j]];
    out[100] = 0;
}

static inline void init_state(State *s, Rng *r) {
    int arr[M];
    for (int i = 0; i < M; i++) arr[i] = i;
    for (int i = 0; i < 100; i++) {
        uint32_t j = i + rbelow(r, (uint32_t)(M - i));
        int t = arr[i]; arr[i] = arr[j]; arr[j] = t;
    }
    memset(s->sel, 0, sizeof s->sel);
    memset(s->loads, 0, sizeof s->loads);
    memset(s->deg, 0, sizeof s->deg);
    memset(s->tabu, 0, sizeof s->tabu);
    for (int i = 0; i < 100; i++) s->sel[arr[i]] = 1;
    int sl = 0, ul = 0;
    for (int x = 0; x < M; x++) {
        if (s->sel[x]) { s->selPos[x] = sl; s->selList[sl++] = x; }
        else { s->unselPos[x] = ul; s->unselList[ul++] = x; }
    }
    for (int i = 0; i < 100; i++) {
        int x = s->selList[i];
        for (int k = 0; k < LSIZE; k++) s->loads[lpts[x][k]]++;
    }
    for (int x = 0; x < M; x++) {
        int d = 0;
        for (int k = 0; k < LSIZE; k++) d += s->loads[lpts[x][k]];
        s->deg[x] = d;
    }
    int E = 0;
    for (int p = 0; p < N; p++) { int d = s->loads[p] - 2; E += d * d; }
    s->E = E;
}

static inline void apply_swap(State *s, int a, int b) {
    int ip = interp[a][b];
    for (int k = 0; k < LSIZE; k++) {
        int p = lpts[a][k];
        if (p == ip) continue;
        s->loads[p]--;
        const int *pl = ptlines[p];
        for (int j = 0; j < PDEG; j++) s->deg[pl[j]]--;
    }
    for (int k = 0; k < LSIZE; k++) {
        int p = lpts[b][k];
        if (p == ip) continue;
        s->loads[p]++;
        const int *pl = ptlines[p];
        for (int j = 0; j < PDEG; j++) s->deg[pl[j]]++;
    }
    int ia = s->selPos[a], ib = s->unselPos[b];
    s->sel[a] = 0; s->sel[b] = 1;
    s->selList[ia] = b; s->selPos[b] = ia;
    s->unselList[ib] = a; s->unselPos[a] = ib;
}

/* full recomputation audit of a state against incremental arrays */
static int check_state(const State *s, const char *tag, int task, long steps) {
    int ld[N];
    memset(ld, 0, sizeof ld);
    int seen[M];
    memset(seen, 0, sizeof seen);
    if (s->selList[0] < 0) return 0;
    for (int i = 0; i < 100; i++) {
        int x = s->selList[i];
        if (x < 0 || x >= M || seen[x] || !s->sel[x]) { fprintf(stderr, "check %s task %d step %ld: bad selList i=%d x=%d\n", tag, task, steps, i, x); return 0; }
        seen[x] = 1;
        for (int k = 0; k < LSIZE; k++) ld[lpts[x][k]]++;
    }
    int selsum = 0;
    for (int x = 0; x < M; x++) selsum += s->sel[x];
    if (selsum != 100) { fprintf(stderr, "check %s task %d step %ld: sel count %d\n", tag, task, steps, selsum); return 0; }
    int E = 0, I = 0, suml = 0;
    for (int p = 0; p < N; p++) {
        if (ld[p] != s->loads[p]) { fprintf(stderr, "check %s task %d step %ld: load p=%d inc=%d real=%d\n", tag, task, steps, p, s->loads[p], ld[p]); return 0; }
        int d = ld[p] - 2; E += d * d; I += ld[p] * (ld[p] - 1) / 2; suml += ld[p];
    }
    if (suml != 800 || E != 2 * I - 800 || E != s->E) { fprintf(stderr, "check %s task %d step %ld: E=%d comp=%d I=%d suml=%d\n", tag, task, steps, s->E, E, I, suml); return 0; }
    for (int x = 0; x < M; x++) {
        int d = 0;
        for (int k = 0; k < LSIZE; k++) d += s->loads[lpts[x][k]];
        if (d != s->deg[x]) { fprintf(stderr, "check %s task %d step %ld: deg x=%d inc=%d real=%d\n", tag, task, steps, x, s->deg[x], d); return 0; }
    }
    return 1;
}

static int selftest(int tasks, double secs, uint64_t seed0) {
    (void)secs;
    int n = tasks > 0 ? tasks : 4;
    long total_moves = 0;
    for (int t = 0; t < n; t++) {
        Rng r = { task_seed(seed0, t) };
        State s;
        init_state(&s, &r);
        if (!check_state(&s, "selftest-init", t, 0)) return 1;
        for (long it = 0; it < 50000; it++) {
            int a = s.selList[rbelow(&r, 100)];
            int b = s.unselList[rbelow(&r, 200)];
            int d = 2 * (8 - s.deg[a] + s.deg[b] - (int)adjm[a][b]);
            int oldE = s.E;
            s.E = oldE + d;
            apply_swap(&s, a, b);
            if (!check_state(&s, "selftest-move", t, it)) {
                fprintf(stderr, "selftest FAILED move a=%d b=%d oldE=%d pred=%d adj=%d inter=%d\n", a, b, oldE, d, adjm[a][b], interp[a][b]);
                return 1;
            }
            total_moves++;
        }
    }
    printf("SELFTEST_OK tasks=%d moves=%ld every_move_full_recompute_delta_loads_deg_energy_identity\n", n, total_moves);
    return 0;
}

static void run_tabu(int task, double secs, Rng *r, int tmin, int tmax, int stopOnHit) {
    State s;
    init_state(&s, r);
    if (!check_state(&s, "tabu-init", task, 0)) exit(3);
    char bestHex[101];
    int bestE = s.E;
    mask_hex(&s, bestHex);
    double t0 = omp_get_wtime();
    long steps = 0, hits = 0, firstStep = -1;
    double firstMs = -1.0;
    int stop = 0;
    while (!stop) {
        if ((steps & 63) == 0 && (steps > 0 || secs <= 0.0)) {
            if (omp_get_wtime() - t0 >= secs) break;
        }
        if (steps == 0 && secs <= 0.0) break;
        if (stopOnHit && gFound) break;
        int bestD = INT_MAX, bestA = -1, bestB = -1;
        uint64_t ties = 0;
        for (int ia = 0; ia < 100; ia++) {
            int a = s.selList[ia];
            int base = 8 - s.deg[a];
            int ta = s.tabu[a] > (int)steps;
            const unsigned char *row = adjm[a];
            for (int ib = 0; ib < 200; ib++) {
                int b = s.unselList[ib];
                int d = 2 * (base + s.deg[b] - (int)row[b]);
                if ((ta || s.tabu[b] > (int)steps) && s.E + d >= bestE) continue;
                if (d < bestD) { bestD = d; bestA = a; bestB = b; ties = 1; }
                else if (d == bestD) {
                    ties++;
                    if (rnext(r) % ties == 0) { bestA = a; bestB = b; }
                }
            }
        }
        if (bestA < 0) { memset(s.tabu, 0, sizeof s.tabu); continue; }
        s.E += bestD;
        apply_swap(&s, bestA, bestB);
        int ten = tmin + (int)rbelow(r, (uint32_t)(tmax - tmin + 1));
        s.tabu[bestA] = (int)steps + 1 + ten;
        s.tabu[bestB] = (int)steps + 1 + ten;
        steps++;
        if (s.E < bestE) {
            bestE = s.E;
            mask_hex(&s, bestHex);
        }
        if (s.E == 0) {
            if (!check_state(&s, "tabu-hit", task, steps)) { fprintf(stderr, "FATAL check at hit\n"); exit(3); }
            hits++;
            if (firstStep < 0) { firstStep = steps; firstMs = (omp_get_wtime() - t0) * 1000.0; }
            char h[101];
            mask_hex(&s, h);
            double ms = (omp_get_wtime() - t0) * 1000.0;
            #pragma omp critical
            {
                printf("HIT\ttabu\t%d\t%ld\t%.2f\t%d\t%s\tten=%d\n", task, steps, ms, s.E, h, ten);
                fflush(stdout);
            }
            gFound = 1;
            if (stopOnHit) stop = 1;
        }
        if ((steps & ((1L << 20) - 1)) == 0) {
            if (!check_state(&s, "tabu-periodic", task, steps)) exit(3);
        }
    }
    double ms = (omp_get_wtime() - t0) * 1000.0;
    #pragma omp critical
    {
        printf("TASK\ttabu\t%d\t%llu\t%ld\t%.2f\t%d\t%d\t%ld\t%ld\t%.2f\t%s\ttmin=%d\ttmax=%d\n",
               task, (unsigned long long)r->s, steps, ms, bestE, s.E, hits, firstStep, firstMs, bestHex, tmin, tmax);
        fflush(stdout);
    }
}

static void run_sa(int task, double secs, Rng *r, double T0, double T1, int cycles, int stopOnHit) {
    double t0 = omp_get_wtime();
    char bestHex[101];
    int bestE = INT_MAX;
    strcpy(bestHex, "0");
    long totalSteps = 0, totalProp = 0, hits = 0, firstStep = -1, firstProp = -1;
    double firstMs = -1.0;
    int stop = 0;
    double acc[257];
    for (int c = 0; c < cycles && !stop; c++) {
        State s;
        init_state(&s, r);
        if (!check_state(&s, "sa-init", task, 0)) exit(3);
        if (s.E < bestE) { bestE = s.E; mask_hex(&s, bestHex); }
        double tc0 = omp_get_wtime();
        double dur = secs / (double)cycles;
        double tc1 = tc0 + dur;
        long prop = 0;
        int Tdirty = 1;
        while (1) {
            if ((prop & 127) == 0) {
                double now = omp_get_wtime();
                if (now >= tc1) break;
                if (stopOnHit && gFound) { stop = 1; break; }
                Tdirty = 0;
                double frac = (now - tc0) / dur; if (frac < 0) frac = 0; if (frac > 1) frac = 1;
                double T = T0 * pow(T1 / T0, frac);
                for (int d = 1; d <= 256; d++) acc[d] = exp(-(double)d / T);
            }
            int a = s.selList[rbelow(r, 100)];
            int b = s.unselList[rbelow(r, 200)];
            int d = 2 * (8 - s.deg[a] + s.deg[b] - (int)adjm[a][b]);
            prop++;
            if (d <= 0 || (d <= 256 && runiform(r) < acc[d])) {
                s.E += d;
                apply_swap(&s, a, b);
                totalSteps++;
                if (s.E < bestE) { bestE = s.E; mask_hex(&s, bestHex); }
                if (s.E == 0) {
                    if (!check_state(&s, "sa-hit", task, totalSteps)) exit(3);
                    hits++;
                    if (firstStep < 0) { firstStep = totalSteps; firstProp = totalProp + prop; firstMs = (omp_get_wtime() - t0) * 1000.0; }
                    char h[101];
                    mask_hex(&s, h);
                    double ms = (omp_get_wtime() - t0) * 1000.0;
                    #pragma omp critical
                    {
                        printf("HIT\tsa\t%d\t%ld\t%.2f\t%d\t%s\tprop=%ld\n", task, totalSteps, ms, s.E, h, totalProp + prop);
                        fflush(stdout);
                    }
                    gFound = 1;
                    if (stopOnHit) stop = 1;
                }
            }
        }
        totalProp += prop;
        (void)Tdirty;
    }
    double ms = (omp_get_wtime() - t0) * 1000.0;
    #pragma omp critical
    {
        printf("TASK\tsa\t%d\t%llu\t%ld\t%.2f\t%d\tNA\t%ld\t%ld\t%.2f\t%s\tT0=%.3f\tT1=%.3f\tcycles=%d\tprop=%ld\tfirstProp=%ld\n",
               task, (unsigned long long)r->s, totalSteps, ms, bestE, hits, firstStep, firstMs, bestHex, T0, T1, cycles, totalProp, firstProp);
        fflush(stdout);
    }
}

/* one steepest-descent run from a random 100-subset to a single-swap local min */
static void run_descent(int task, double secs, Rng *r) {
    (void)secs;
    State s;
    init_state(&s, r);
    double t0 = omp_get_wtime();
    long steps = 0;
    int startE = s.E;
    while (1) {
        int bestD = 0, bestA = -1, bestB = -1;
        uint64_t ties = 0;
        for (int ia = 0; ia < 100; ia++) {
            int a = s.selList[ia];
            int base = 8 - s.deg[a];
            const unsigned char *row = adjm[a];
            for (int ib = 0; ib < 200; ib++) {
                int b = s.unselList[ib];
                int d = 2 * (base + s.deg[b] - (int)row[b]);
                if (d < bestD) { bestD = d; bestA = a; bestB = b; ties = 1; }
                else if (d == bestD && d < 0) { ties++; if (rnext(r) % ties == 0) { bestA = a; bestB = b; } }
            }
        }
        if (bestA < 0) break;
        s.E += bestD;
        apply_swap(&s, bestA, bestB);
        steps++;
    }
    if (!check_state(&s, "descent-min", task, steps)) exit(3);
    char h[101];
    mask_hex(&s, h);
    double ms = (omp_get_wtime() - t0) * 1000.0;
    #pragma omp critical
    {
        printf("TASK\tdescent\t%d\t%ld\t%.3f\t%d\t%d\t%s\tstartE=%d\n", task, steps, ms, s.E, s.E, h, startE);
        fflush(stdout);
    }
}

int main(int argc, char **argv) {
    if (argc < 5) {
        fprintf(stderr, "usage: %s MODE tasks secs seed0 [key=val ...] [dir=...]\n", argv[0]);
        return 2;
    }
    const char *mode = argv[1];
    int tasks = atoi(argv[2]);
    double secs = atof(argv[3]);
    uint64_t seed0 = strtoull(argv[4], NULL, 10);
    int threads = 16, stopOnHit = 0, tmin = 8, tmax = 12, cycles = 2;
    double T0 = 12.0, T1 = 0.2;
    const char *dir = ".";
    for (int i = 5; i < argc; i++) {
        if (!strncmp(argv[i], "threads=", 8)) threads = atoi(argv[i] + 8);
        else if (!strncmp(argv[i], "stop_on_hit=", 12)) stopOnHit = atoi(argv[i] + 12);
        else if (!strncmp(argv[i], "tmin=", 5)) tmin = atoi(argv[i] + 5);
        else if (!strncmp(argv[i], "tmax=", 5)) tmax = atoi(argv[i] + 5);
        else if (!strncmp(argv[i], "T0=", 3)) T0 = atof(argv[i] + 3);
        else if (!strncmp(argv[i], "T1=", 3)) T1 = atof(argv[i] + 3);
        else if (!strncmp(argv[i], "cycles=", 7)) cycles = atoi(argv[i] + 7);
        else if (!strncmp(argv[i], "dir=", 4)) dir = argv[i] + 4;
        else { fprintf(stderr, "unknown arg %s\n", argv[i]); return 2; }
    }
    if (threads < 1) threads = 1;
    if (tmin < 1) tmin = 1;
    if (tmax < tmin) tmax = tmin;
    if (!load_problem(dir)) return 3;
    if (!strcmp(mode, "selftest")) return selftest(tasks, secs, seed0);
    if (strcmp(mode, "tabu") && strcmp(mode, "sa") && strcmp(mode, "descent")) {
        fprintf(stderr, "unknown mode %s\n", mode); return 2;
    }
    printf("# mode=%s tasks=%d secs=%.3f seed0=%llu threads=%d stop_on_hit=%d tmin=%d tmax=%d T0=%.3f T1=%.3f cycles=%d\n",
           mode, tasks, secs, (unsigned long long)seed0, threads, stopOnHit, tmin, tmax, T0, T1, cycles);
    fflush(stdout);
    double wall0 = omp_get_wtime();
    #pragma omp parallel num_threads(threads)
    {
        #pragma omp for schedule(dynamic, 1)
        for (int task = 0; task < tasks; task++) {
            Rng r = { task_seed(seed0, task) };
            if (!strcmp(mode, "tabu")) run_tabu(task, secs, &r, tmin, tmax, stopOnHit);
            else if (!strcmp(mode, "sa")) run_sa(task, secs, &r, T0, T1, cycles, stopOnHit);
            else run_descent(task, secs, &r);
        }
    }
    fprintf(stderr, "wall_s=%.3f\n", omp_get_wtime() - wall0);
    return 0;
}
