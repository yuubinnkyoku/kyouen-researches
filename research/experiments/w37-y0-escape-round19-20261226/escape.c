/* Round19 fixed-Y0 residual escape engine (derived from tracked round18 ls.c).
 *
 * New scratch only. Residual: 300 free lines outside Y0, choose 100 so every
 * point has load exactly 2. True energy E=sum_p (load_p-2)^2.
 *
 * Extensions over round18:
 *  - warm starts from tracked round18 masks (E16/E24/E26 seeds)
 *  - generalized weighted energy WE=sum_p wt[p]*(load_p-2)^2 with exact O(1)
 *    incremental swap delta and two-swap delta (also used for kopt2 scout)
 *  - modes: selftest | kick (ILS with random kicks + short tabu) |
 *           gls (guided local search, dynamic point weights) |
 *           wtabu (tabu on weighted objective with fixed/random weights) |
 *           kopt2 (exhaustive best 2-swap scout / 2-opt descent)
 *
 * Usage: escape.exe MODE tasks secs seed0 [key=val ...] [dir=...]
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
#define MAXSEEDS 4096

static int lpts[M][LSIZE];
static int ptlines[N][PDEG];
static unsigned char adjm[M][M];
static short interp[M][M];
static int free2orig[M];
static int orig2free[N];
static __thread int wt[N];        /* point weights for WE (per-worker: tasks are serial per thread) */
static __thread int wsumLine[M];  /* sum of wt over points of each free line */
static volatile int gFound = 0;
static double gWall0 = 0.0;

/* D = deficit support of M2(Y0) overlap-2 seed = L103 union H117 (tracked round18) */
static const int Dpts[16] = {14,85,140,188,236,284,332,380, 16,86,143,200,208,265,322,372};
static unsigned char isD[N];

typedef struct {
    int loads[N];
    int deg[M];
    int wdeg[M];
    unsigned char sel[M];
    int selList[100], unselList[200];
    int selPos[M], unselPos[M];
    int tabu[M];
    int E;
    int WE;
} State;

typedef struct { uint64_t s; } Rng;
typedef struct { unsigned char sel[M]; int E; char label[160]; } Seed;
static Seed seeds[MAXSEEDS];
static int nSeeds = 0;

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
    for (int o = 0; o < N; o++) orig2free[o] = -1;
    for (int i = 0; i < M; i++) orig2free[free2orig[i]] = i;
    for (int p = 0; p < N; p++) isD[p] = 0;
    for (int i = 0; i < 16; i++) isD[Dpts[i]] = 1;
    for (int a = 0; a < M; a++) for (int b = 0; b < M; b++) {
        interp[a][b] = -1; adjm[a][b] = 0;
        if (a == b) continue;
        for (int i = 0; i < LSIZE; i++) for (int j = 0; j < LSIZE; j++)
            if (lpts[a][i] == lpts[b][j]) { interp[a][b] = (short)lpts[a][i]; adjm[a][b] = 1; }
    }
    int bad = 0, edges = 0;
    for (int a = 0; a < M; a++) {
        int deg = 0, self = 0;
        for (int b = 0; b < M; b++) { deg += adjm[a][b]; if (a == b) self = adjm[a][b]; }
        if (deg != 40 || self) bad++;
        edges += deg;
    }
    for (int p = 0; p < N; p++) {
        int seen = 0;
        for (int k = 0; k < PDEG; k++) {
            int x = ptlines[p][k], found = 0;
            for (int i = 0; i < LSIZE; i++) if (lpts[x][i] == p) found = 1;
            if (!found) bad++;
            if (x >= 0 && x < M) seen++;
        }
        if (seen != PDEG) bad++;
    }
    if (bad) { fprintf(stderr, "audit failed bad=%d\n", bad); return 0; }
    fprintf(stderr, "loaded M=%d N=%d free-neighbours=40 edges=%d; orig map %d..%d\n", M, N, edges / 2, free2orig[0], free2orig[M - 1]);
    return 1;
}

static int load_seed_file(const char *path, int maxE) {
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); return 0; }
    char line[1024];
    nSeeds = 0;
    while (fgets(line, sizeof line, f)) {
        if (line[0] == '#' || line[0] == '\n' || line[0] == '\r') continue;
        char *t1 = strchr(line, '\t'); if (!t1) continue;
        char *t2 = strchr(t1 + 1, '\t'); if (!t2) continue;
        *t1 = 0; *t2 = 0;
        int E = atoi(line);
        char *hex = t1 + 1;
        if (strlen(hex) != 100) { fprintf(stderr, "bad hex len in seed file\n"); continue; }
        if (E > maxE) continue;
        if (nSeeds >= MAXSEEDS) { fprintf(stderr, "too many seeds\n"); break; }
        Seed *sd = &seeds[nSeeds];
        memset(sd->sel, 0, M); sd->E = E;
        snprintf(sd->label, sizeof sd->label, "%s", t2 + 1);
        char *nl = strchr(sd->label, '\n'); if (nl) *nl = 0;
        char *cr = strchr(sd->label, '\r'); if (cr) *cr = 0;
        int cnt = 0, usedfree = 0;
        for (int x = 0; x < M; x++) {
            int o = free2orig[x];
            int j = 99 - (o >> 2);
            char c = hex[j];
            int v = (c >= '0' && c <= '9') ? c - '0' : (c >= 'a' && c <= 'f') ? c - 'a' + 10 : -1;
            if (v < 0) { fprintf(stderr, "bad hex char\n"); v = 0; }
            if ((v >> (o & 3)) & 1) { sd->sel[x] = 1; usedfree++; }
        }
        for (int j = 0; j < 100; j++) {
            char c = hex[j];
            int v = (c >= '0' && c <= '9') ? c - '0' : (c >= 'a' && c <= 'f') ? c - 'a' + 10 : 0;
            cnt += __builtin_popcount((unsigned)v);
        }
        if (usedfree != 100 || cnt != 100) { fprintf(stderr, "seed invalid free=%d bits=%d label=%s\n", usedfree, cnt, sd->label); continue; }
        nSeeds++;
    }
    fclose(f);
    fprintf(stderr, "seeds loaded=%d maxE=%d\n", nSeeds, maxE);
    return nSeeds;
}

static void set_uniform_weights(void) {
    for (int p = 0; p < N; p++) wt[p] = 1;
    for (int x = 0; x < M; x++) wsumLine[x] = LSIZE;
}
static void recompute_wsum(void) {
    for (int x = 0; x < M; x++) {
        int d = 0;
        for (int k = 0; k < LSIZE; k++) d += wt[lpts[x][k]];
        wsumLine[x] = d;
    }
}

static inline void recompute_weighted(State *s) {
    for (int x = 0; x < M; x++) {
        int d = 0;
        for (int k = 0; k < LSIZE; k++) d += wt[lpts[x][k]] * s->loads[lpts[x][k]];
        s->wdeg[x] = d;
    }
    int WE = 0;
    for (int p = 0; p < N; p++) { int d = s->loads[p] - 2; WE += wt[p] * d * d; }
    s->WE = WE;
}

/* Build state from selected bitmap. Requires weights/wsumLine already set. */
static void init_from_sel(State *s, const unsigned char *sel) {
    memset(s->loads, 0, sizeof s->loads);
    memset(s->deg, 0, sizeof s->deg);
    memset(s->tabu, 0, sizeof s->tabu);
    memcpy(s->sel, sel, M);
    int sl = 0, ul = 0;
    for (int x = 0; x < M; x++) {
        if (s->sel[x]) { s->selPos[x] = sl; s->selList[sl++] = x; }
        else { s->unselPos[x] = ul; s->unselList[ul++] = x; }
    }
    if (sl != 100 || ul != 200) { fprintf(stderr, "init_from_sel bad count %d %d\n", sl, ul); exit(3); }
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
    recompute_weighted(s);
}

static inline void init_random(State *s, Rng *r) {
    int arr[M];
    for (int i = 0; i < M; i++) arr[i] = i;
    for (int i = 0; i < 100; i++) {
        uint32_t j = i + rbelow(r, (uint32_t)(M - i));
        int t = arr[i]; arr[i] = arr[j]; arr[j] = t;
    }
    unsigned char sel[M];
    memset(sel, 0, M);
    for (int i = 0; i < 100; i++) sel[arr[i]] = 1;
    init_from_sel(s, sel);
}

static inline void apply_swap(State *s, int a, int b) {
    int ip = interp[a][b];
    for (int k = 0; k < LSIZE; k++) {
        int p = lpts[a][k];
        if (p == ip) continue;
        s->loads[p]--;
        int wp = wt[p];
        const int *pl = ptlines[p];
        for (int j = 0; j < PDEG; j++) { s->deg[pl[j]]--; s->wdeg[pl[j]] -= wp; }
    }
    for (int k = 0; k < LSIZE; k++) {
        int p = lpts[b][k];
        if (p == ip) continue;
        s->loads[p]++;
        int wp = wt[p];
        const int *pl = ptlines[p];
        for (int j = 0; j < PDEG; j++) { s->deg[pl[j]]++; s->wdeg[pl[j]] += wp; }
    }
    int ia = s->selPos[a], ib = s->unselPos[b];
    s->sel[a] = 0; s->sel[b] = 1;
    s->selList[ia] = b; s->selPos[b] = ia;
    s->unselList[ib] = a; s->unselPos[a] = ib;
}

static inline int delta_true(const State *s, int a, int b) {
    return 2 * (8 - s->deg[a] + s->deg[b] - (int)adjm[a][b]);
}
static inline int delta_weighted(const State *s, int a, int b) {
    int d = 5 * wsumLine[a] - 2 * s->wdeg[a] + 2 * s->wdeg[b] - 3 * wsumLine[b];
    if (adjm[a][b]) d -= 2 * wt[interp[a][b]];
    return d;
}
static inline void commit_move(State *s, int a, int b) {
    int dE = delta_true(s, a, b);
    int dWE = delta_weighted(s, a, b);
    s->E += dE;
    s->WE += dWE;
    apply_swap(s, a, b);
}

static int check_state(const State *s, const char *tag, int task, long steps) {
    int ld[N];
    memset(ld, 0, sizeof ld);
    int seen[M];
    memset(seen, 0, sizeof seen);
    for (int i = 0; i < 100; i++) {
        int x = s->selList[i];
        if (x < 0 || x >= M || seen[x] || !s->sel[x]) { fprintf(stderr, "check %s task %d step %ld: bad selList i=%d x=%d\n", tag, task, steps, i, x); return 0; }
        seen[x] = 1;
        for (int k = 0; k < LSIZE; k++) ld[lpts[x][k]]++;
    }
    int selsum = 0;
    for (int x = 0; x < M; x++) { selsum += s->sel[x]; if (s->sel[x] != seen[x]) { fprintf(stderr, "check %s: sel/list mismatch x=%d\n", tag, x); return 0; } }
    if (selsum != 100) { fprintf(stderr, "check %s task %d: sel count %d\n", tag, task, selsum); return 0; }
    int E = 0, WE = 0;
    for (int p = 0; p < N; p++) {
        if (ld[p] != s->loads[p]) { fprintf(stderr, "check %s task %d step %ld: load p=%d inc=%d real=%d\n", tag, task, steps, p, s->loads[p], ld[p]); return 0; }
        int d = ld[p] - 2; E += d * d; WE += wt[p] * d * d;
    }
    if (E != s->E) { fprintf(stderr, "check %s task %d step %ld: E inc=%d real=%d\n", tag, task, steps, s->E, E); return 0; }
    if (WE != s->WE) { fprintf(stderr, "check %s task %d step %ld: WE inc=%d real=%d\n", tag, task, steps, s->WE, WE); return 0; }
    for (int x = 0; x < M; x++) {
        int d = 0, dw = 0;
        for (int k = 0; k < LSIZE; k++) { d += s->loads[lpts[x][k]]; dw += wt[lpts[x][k]] * s->loads[lpts[x][k]]; }
        if (d != s->deg[x]) { fprintf(stderr, "check %s task %d step %ld: deg x=%d inc=%d real=%d\n", tag, task, steps, x, s->deg[x], d); return 0; }
        if (dw != s->wdeg[x]) { fprintf(stderr, "check %s task %d step %ld: wdeg x=%d inc=%d real=%d\n", tag, task, steps, x, s->wdeg[x], dw); return 0; }
    }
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

static void report_hit(const char *mode, int task, long steps, double ms, const State *s, const char *extra) {
    char h[101];
    mask_hex(s, h);
    if (!check_state(s, "hit", task, steps)) { fprintf(stderr, "FATAL check at hit\n"); exit(3); }
    int nz = 0;
    for (int p = 0; p < N; p++) if (s->loads[p] != 2) nz++;
    if (nz != 0) { fprintf(stderr, "FATAL hit but loads not all2\n"); exit(3); }
    #pragma omp critical
    {
        printf("HIT\t%s\t%d\t%ld\t%.2f\t%d\t%s\t%s\n", mode, task, steps, ms, s->E, h, extra);
        fflush(stdout);
    }
    gFound = 1;
}

/* Best single swap for tabu (weighted or unweighted). Returns 1 if found. */
static int best_move(State *s, Rng *r, long step, int weighted, int aspirationObj, int *outA, int *outB, int *outD) {
    int bestD = INT_MAX, bestA = -1, bestB = -1;
    uint64_t ties = 0;
    if (!weighted) {
        int cur = s->E;
        for (int ia = 0; ia < 100; ia++) {
            int a = s->selList[ia];
            int baseA = 16 - 2 * s->deg[a];
            int ta = s->tabu[a] > (int)step;
            const unsigned char *row = adjm[a];
            for (int ib = 0; ib < 200; ib++) {
                int b = s->unselList[ib];
                int d = baseA + 2 * s->deg[b] - 2 * (int)row[b];
                if ((ta || s->tabu[b] > (int)step) && cur + d >= aspirationObj) continue;
                if (d < bestD) { bestD = d; bestA = a; bestB = b; ties = 1; }
                else if (d == bestD) { ties++; if (rnext(r) % ties == 0) { bestA = a; bestB = b; } }
            }
        }
    } else {
        int cur = s->WE;
        int baseB[200];
        for (int ib = 0; ib < 200; ib++) { int b = s->unselList[ib]; baseB[ib] = 2 * s->wdeg[b] - 3 * wsumLine[b]; }
        for (int ia = 0; ia < 100; ia++) {
            int a = s->selList[ia];
            int baseA = 5 * wsumLine[a] - 2 * s->wdeg[a];
            int ta = s->tabu[a] > (int)step;
            const unsigned char *row = adjm[a];
            const short *irow = interp[a];
            for (int ib = 0; ib < 200; ib++) {
                int b = s->unselList[ib];
                int d = baseA + baseB[ib];
                if (row[b]) d -= 2 * wt[(int)irow[b]];
                if ((ta || s->tabu[b] > (int)step) && cur + d >= aspirationObj) continue;
                if (d < bestD) { bestD = d; bestA = a; bestB = b; ties = 1; }
                else if (d == bestD) { ties++; if (rnext(r) % ties == 0) { bestA = a; bestB = b; } }
            }
        }
    }
    if (bestA < 0) return 0;
    *outA = bestA; *outB = bestB; *outD = bestD;
    return 1;
}

/* Exhaustive best two-swap (unweighted true E).
 * delta(a1,a2;b1,b2) = 32 - 2(deg[a1]+deg[a2]) + 2 adj(a1,a2)
 *   + 2(deg[b1]+deg[b2]) - 2 sum_{i,j} adj(ai,bj) + 2 adj(b1,b2).
 * Returns INT_MAX if no pair. */
static int kopt2_scan(State *s, Rng *r, int *oa1, int *oa2, int *ob1, int *ob2, long *negCount) {
    const int *deg = s->deg;
    int bestD = INT_MAX, ba1 = -1, ba2 = -1, bb1 = -1, bb2 = -1;
    uint64_t ties = 0;
    long neg = 0;
    for (int i = 0; i < 100; i++) {
        int a1 = s->selList[i];
        const unsigned char *r1 = adjm[a1];
        for (int j = i + 1; j < 100; j++) {
            int a2 = s->selList[j];
            const unsigned char *r2 = adjm[a2];
            int baseA = 32 - 2 * (deg[a1] + deg[a2]) + 2 * (int)r1[a2];
            int val[200];
            for (int ib = 0; ib < 200; ib++) {
                int b = s->unselList[ib];
                val[ib] = 2 * deg[b] - 2 * ((int)r1[b] + (int)r2[b]);
            }
            for (int ib1 = 0; ib1 < 199; ib1++) {
                int b1 = s->unselList[ib1];
                int v1 = baseA + val[ib1];
                const unsigned char *rb = adjm[b1];
                for (int ib2 = ib1 + 1; ib2 < 200; ib2++) {
                    int b2 = s->unselList[ib2];
                    int d = v1 + val[ib2] + 2 * (int)rb[b2];
                    if (d < 0) neg++;
                    if (d < bestD) { bestD = d; ba1 = a1; ba2 = a2; bb1 = b1; bb2 = b2; ties = 1; }
                    else if (d == bestD) { ties++; if (rnext(r) % ties == 0) { ba1 = a1; ba2 = a2; bb1 = b1; bb2 = b2; } }
                }
            }
        }
    }
    if (negCount) *negCount = neg;
    *oa1 = ba1; *oa2 = ba2; *ob1 = bb1; *ob2 = bb2;
    return bestD;
}

static int selftest(int tasks, double secs, uint64_t seed0) {
    (void)secs;
    int n = tasks > 0 ? tasks : 4;
    long total_moves = 0;
    for (int t = 0; t < n; t++) {
        Rng r = { task_seed(seed0, t) };
        /* varied positive integer weights */
        for (int p = 0; p < N; p++) wt[p] = 1 + (int)rbelow(&r, 5) + (p % 3 == 0 ? 3 : 0);
        recompute_wsum();
        State s;
        init_random(&s, &r);
        if (!check_state(&s, "selftest-winit", t, 0)) return 1;
        for (long it = 0; it < 40000; it++) {
            int a = s.selList[rbelow(&r, 100)];
            int b = s.unselList[rbelow(&r, 200)];
            int oldE = s.E, oldWE = s.WE;
            int pdE = delta_true(&s, a, b), pdWE = delta_weighted(&s, a, b);
            commit_move(&s, a, b);
            if (s.E != oldE + pdE || s.WE != oldWE + pdWE) { fprintf(stderr, "selftest pred mismatch E %d+%d vs %d WE %d+%d vs %d\n", oldE, pdE, s.E, oldWE, pdWE, s.WE); return 1; }
            if (!check_state(&s, "selftest-wmove", t, it)) { fprintf(stderr, "selftest weighted FAILED it=%ld a=%d b=%d\n", it, a, b); return 1; }
            total_moves++;
            /* occasionally check the two-swap closed form against sequential commits */
            if ((it & 255) == 0) {
                State tmp = s;
                int a1 = s.selList[rbelow(&r, 100)], a2 = s.selList[rbelow(&r, 100)];
                if (a1 == a2) continue;
                int b1 = s.unselList[rbelow(&r, 200)], b2 = s.unselList[rbelow(&r, 200)];
                if (b1 == b2) continue;
                int pred = 32 - 2 * (s.deg[a1] + s.deg[a2]) + 2 * (int)adjm[a1][a2]
                    + 2 * (s.deg[b1] + s.deg[b2])
                    - 2 * ((int)adjm[a1][b1] + (int)adjm[a1][b2] + (int)adjm[a2][b1] + (int)adjm[a2][b2])
                    + 2 * (int)adjm[b1][b2];
                int oldE = tmp.E;
                commit_move(&tmp, a1, b1);
                commit_move(&tmp, a2, b2);
                if (tmp.E - oldE != pred) { fprintf(stderr, "selftest 2swap formula mismatch pred=%d actual=%d\n", pred, tmp.E - oldE); return 1; }
                if (!check_state(&tmp, "selftest-2swap", t, it)) return 1;
            }
        }
    }
    printf("SELFTEST_OK tasks=%d moves=%ld weighted_incremental_WE_and_2swap_formula_verified_by_full_recompute\n", n, total_moves);
    return 0;
}

/* ---------------- mode: kick (iterated local search) ---------------- */
typedef struct {
    int tmin, tmax;
    int kickmin, kickmax;
    int segSteps;
    double accT;
    int resetAfter;
    int visitmax;
    int warm;          /* use warm seeds? */
    int maxSeedE;
    int seedOffset;
} KickCfg;

static void run_kick(int task, double secs, Rng *r, const KickCfg *cfg, int stopOnHit) {
    double t0 = omp_get_wtime();
    double deadline = t0 + secs;
    set_uniform_weights();
    State cur;
    int sidx = -1;
    if (cfg->warm && nSeeds > 0) {
        sidx = (cfg->seedOffset + task) % nSeeds;
        init_from_sel(&cur, seeds[sidx].sel);
    } else init_random(&cur, r);
    if (!check_state(&cur, "kick-init", task, 0)) exit(3);
    char seedLabel[200];
    if (sidx >= 0) snprintf(seedLabel, sizeof seedLabel, "%s", seeds[sidx].label);
    else snprintf(seedLabel, sizeof seedLabel, "random");
    int startE = cur.E;
    State best = cur;
    int bestE = cur.E;
    char bestHex[101];
    mask_hex(&best, bestHex);
    long totalSteps = 0, it = 0, lastImproveIt = 0;
    long hits = 0, firstStep = -1;
    double firstMs = -1.0;
    int stop = 0;
    int minSegE = INT_MAX, nSegLE16 = 0, nSegLE24 = 0, nSegLTstart = 0, nSegBest = 0;
    while (!stop) {
        if (omp_get_wtime() >= deadline) break;
        if (stopOnHit && gFound) break;
        State s = cur;
        int k = cfg->kickmin + (int)rbelow(r, (uint32_t)(cfg->kickmax - cfg->kickmin + 1));
        for (int i = 0; i < k; i++) {
            int a = s.selList[rbelow(r, 100)];
            int b = s.unselList[rbelow(r, 200)];
            commit_move(&s, a, b);
        }
        memset(s.tabu, 0, sizeof s.tabu);
        if (s.E < 0) { fprintf(stderr, "negative E after kick\n"); exit(3); }
        State segBest = s;
        int segBestE = s.E;
        int timedOut = 0;
        for (int ls = 0; ls < cfg->segSteps; ls++) {
            if ((ls & 31) == 0) {
                if (omp_get_wtime() >= deadline) { timedOut = 1; break; }
                if (stopOnHit && gFound) { timedOut = 1; break; }
            }
            int a = -1, b = -1, d = 0;
            if (!best_move(&s, r, ls, 0, segBestE, &a, &b, &d)) { memset(s.tabu, 0, sizeof s.tabu); continue; }
            commit_move(&s, a, b);
            int ten = cfg->tmin + (int)rbelow(r, (uint32_t)(cfg->tmax - cfg->tmin + 1));
            s.tabu[a] = ls + 1 + ten;
            s.tabu[b] = ls + 1 + ten;
            totalSteps++;
            if (s.E < segBestE) { segBestE = s.E; segBest = s; }
            if (s.E == 0) {
                char extra[256];
                snprintf(extra, sizeof extra, "startE=%d seed=%s kick=%d it=%ld", startE, seedLabel, k, it);
                report_hit("kick", task, totalSteps, (omp_get_wtime() - t0) * 1000.0, &s, extra);
                hits++;
                if (firstStep < 0) { firstStep = totalSteps; firstMs = (omp_get_wtime() - t0) * 1000.0; }
                if (stopOnHit) { timedOut = 1; stop = 1; }
            }
        }
        it++;
        if (segBestE < minSegE) minSegE = segBestE;
        if (segBestE <= 16) nSegLE16++;
        if (segBestE <= 24) nSegLE24++;
        if (segBestE < startE) nSegLTstart++;
        if (segBestE < bestE) nSegBest++;
        if (segBestE < bestE) {
            bestE = segBestE; best = segBest; mask_hex(&best, bestHex); lastImproveIt = it;
        }
        if (cfg->visitmax > 0 && segBestE <= cfg->visitmax) {
            char h[101];
            mask_hex(&segBest, h);
            #pragma omp critical
            {
                printf("VISIT\tkick\t%d\t%ld\t%d\t%s\tseed=%s\tkick=%d\titE=%d\n", task, it, segBestE, h, seedLabel, k, cur.E);
                fflush(stdout);
            }
        }
        /* acceptance */
        int accept = 0;
        if (segBestE <= cur.E) accept = 1;
        else if (cfg->accT > 0.0 && runiform(r) < exp(-(double)(segBestE - cur.E) / cfg->accT)) accept = 1;
        if (accept) cur = segBest;
        if (cfg->resetAfter > 0 && it - lastImproveIt >= cfg->resetAfter) {
            cur = best;
            lastImproveIt = it;
        }
        if (timedOut) break;
    }
    double ms = (omp_get_wtime() - t0) * 1000.0;
    #pragma omp critical
    {
        printf("TASK\tkick\t%d\t%llu\t%ld\t%.2f\t%d\t%d\t%d\t%ld\t%ld\t%.2f\t%s\tseed=%s\tkmin=%d\tkmax=%d\tseg=%d\ttmin=%d\ttmax=%d\taccT=%.3f\treset=%d\tits=%ld\tminSegE=%d\tnSegLE16=%d\tnSegLE24=%d\tnSegLTstart=%d\tnSegBest=%d\n",
               task, (unsigned long long)r->s, totalSteps, ms, startE, bestE, cur.E, hits, firstStep, firstMs, bestHex,
               seedLabel, cfg->kickmin, cfg->kickmax, cfg->segSteps, cfg->tmin, cfg->tmax, cfg->accT, cfg->resetAfter, it,
               minSegE, nSegLE16, nSegLE24, nSegLTstart, nSegBest);
        fflush(stdout);
    }
}

/* ---------------- mode: gls (guided local search) ---------------- */
typedef struct {
    int lambda;
    int updatemode;  /* 0 all defects +lambda; 1 all defects, D weighted x3; 2 all defects +lambda*|d|; 3 only D defects +lambda (fallback all) */
    int wmax;        /* decay weights when max exceeds this; 0 = no cap */
    int glskick;     /* random kick swaps after each reweight; 0 none */
    int visitmax;
    int warm, maxSeedE, seedOffset;
    int initmode;    /* 0 uniform weights; 1 D weights=1+lambda before start; 2 random weights */
} GlsCfg;

static long descent_weighted(State *s, Rng *r, double deadline, int task, long *stepsAbs, int *bestE, State *best, char *bestHex, long *hits, long *firstStep, double *firstMs, double t0, int stopOnHit, int *hitStop) {
    long steps = 0;
    memset(s->tabu, 0, sizeof s->tabu);
    while (1) {
        if ((steps & 15) == 0) {
            if (omp_get_wtime() >= deadline) break;
            if (stopOnHit && gFound) break;
        }
        int a = -1, b = -1, d = 0;
        if (!best_move(s, r, 0, 1, INT_MIN / 2, &a, &b, &d)) break;
        if (d >= 0 || a < 0) break;
        commit_move(s, a, b);
        steps++; (*stepsAbs)++;
        if (s->E < *bestE) { *bestE = s->E; *best = *s; mask_hex(best, bestHex); }
        if (s->E == 0) {
            report_hit("gls", task, *stepsAbs, (omp_get_wtime() - t0) * 1000.0, s, "descent");
            (*hits)++;
            if (*firstStep < 0) { *firstStep = *stepsAbs; *firstMs = (omp_get_wtime() - t0) * 1000.0; }
            if (stopOnHit) { *hitStop = 1; break; }
        }
        if ((steps & 1023) == 0 && !check_state(s, "gls-periodic", task, *stepsAbs)) exit(3);
    }
    return steps;
}

static void run_gls(int task, double secs, Rng *r, const GlsCfg *cfg, int stopOnHit) {
    double t0 = omp_get_wtime();
    double deadline = t0 + secs;
    if (cfg->initmode == 0) set_uniform_weights();
    else if (cfg->initmode == 1) {
        for (int p = 0; p < N; p++) wt[p] = isD[p] ? 1 + cfg->lambda : 1;
        recompute_wsum();
    } else {
        for (int p = 0; p < N; p++) wt[p] = 1 + (int)rbelow(r, 4);
        recompute_wsum();
    }
    State s;
    int sidx = -1;
    if (cfg->warm && nSeeds > 0) { sidx = (cfg->seedOffset + task) % nSeeds; init_from_sel(&s, seeds[sidx].sel); }
    else init_random(&s, r);
    if (!check_state(&s, "gls-init", task, 0)) exit(3);
    char seedLabel[200];
    if (sidx >= 0) snprintf(seedLabel, sizeof seedLabel, "%s", seeds[sidx].label); else snprintf(seedLabel, sizeof seedLabel, "random");
    int startE = s.E;
    int bestE = s.E;
    State best = s;
    char bestHex[101];
    mask_hex(&best, bestHex);
    long stepsAbs = 0, it = 0, hits = 0, firstStep = -1;
    double firstMs = -1.0;
    int hitStop = 0;
    while (1) {
        if (omp_get_wtime() >= deadline) break;
        if (stopOnHit && gFound) break;
        if (cfg->glskick > 0 && it > 0) {
            /* weights were just changed; optional small random kick */
            for (int i = 0; i < cfg->glskick; i++) {
                int a = s.selList[rbelow(r, 100)], b = s.unselList[rbelow(r, 200)];
                commit_move(&s, a, b);
            }
        }
        long ds = descent_weighted(&s, r, deadline, task, &stepsAbs, &bestE, &best, bestHex, &hits, &firstStep, &firstMs, t0, stopOnHit, &hitStop);
        (void)ds;
        if (s.E < bestE) { bestE = s.E; best = s; mask_hex(&best, bestHex); }
        if (hitStop) break;
        if (s.E == 0) { /* already reported inside descent */ }
        if (omp_get_wtime() >= deadline) break;
        if (cfg->visitmax > 0 && s.E <= cfg->visitmax) {
            char h[101];
            mask_hex(&s, h);
            long wsum = 0; for (int p = 0; p < N; p++) wsum += wt[p];
            #pragma omp critical
            {
                printf("VISIT\tgls\t%d\t%ld\t%d\t%s\tseed=%s\tWE=%d\twsum=%ld\n", task, it, s.E, h, seedLabel, s.WE, wsum);
                fflush(stdout);
            }
        }
        /* GLS penalty update on current (weighted-)local minimum */
        long wsum = 0;
        int any = 0;
        for (int p = 0; p < N; p++) {
            int d = s.loads[p] - 2;
            if (d == 0) continue;
            int add = cfg->lambda;
            if (cfg->updatemode == 1) add *= isD[p] ? 3 : 1;
            else if (cfg->updatemode == 2) add *= abs(d);
            else if (cfg->updatemode == 3 && !isD[p]) add = 0;
            wt[p] += add; any = 1;
        }
        if (!any) { /* D-only mode local min with defects outside D: penalise all defects normally */
            for (int p = 0; p < N; p++) if (s.loads[p] != 2) wt[p] += cfg->lambda;
        }
        if (cfg->wmax > 0) {
            int mx = 0;
            for (int p = 0; p < N; p++) if (wt[p] > mx) mx = wt[p];
            if (mx > cfg->wmax) {
                for (int p = 0; p < N; p++) wt[p] = 1 + (wt[p] - 1) / 2;
            }
        }
        recompute_wsum();
        recompute_weighted(&s);
        it++;
        if (!check_state(&s, "gls-reweight", task, stepsAbs)) exit(3);
        if (it % 25 == 0) { /* occasional long-cycle safety refresh */ }
        wsum = 0; for (int p = 0; p < N; p++) wsum += wt[p]; (void)wsum;
    }
    double ms = (omp_get_wtime() - t0) * 1000.0;
    #pragma omp critical
    {
        printf("TASK\tgls\t%d\t%llu\t%ld\t%.2f\t%d\t%d\t%d\t%ld\t%ld\t%.2f\t%s\tseed=%s\tlambda=%d\tupd=%d\twmax=%d\tglskick=%d\tinitmode=%d\tits=%ld\n",
               task, (unsigned long long)r->s, stepsAbs, ms, startE, bestE, s.E, hits, firstStep, firstMs, bestHex,
               seedLabel, cfg->lambda, cfg->updatemode, cfg->wmax, cfg->glskick, cfg->initmode, it);
        fflush(stdout);
    }
}

/* ---------------- mode: wtabu (tabu on weighted objective, fixed weights) ---------------- */
typedef struct {
    int tmin, tmax;
    int wmode;   /* 0 uniform; 1 D weight wparam; 2 random weights 1..wparam; 3 L103 weight wparam; 4 H117 weight wparam; 5 D weight wparam + random others */
    int wparam;
    int warm, maxSeedE, seedOffset;
    int visitmax;
} WtabuCfg;

static void setup_weights(int wmode, int wparam, Rng *r) {
    if (wmode == 0) set_uniform_weights();
    else if (wmode == 1 || wmode == 5) {
        for (int p = 0; p < N; p++) wt[p] = isD[p] ? wparam : 1;
        if (wmode == 5) for (int p = 0; p < N; p++) if (!isD[p]) wt[p] = 1 + (int)rbelow(r, (uint32_t)wparam);
        recompute_wsum();
    } else if (wmode == 2) {
        for (int p = 0; p < N; p++) wt[p] = 1 + (int)rbelow(r, (uint32_t)wparam);
        recompute_wsum();
    } else if (wmode == 3 || wmode == 4) {
        for (int p = 0; p < N; p++) wt[p] = 1;
        for (int i = 0; i < 8; i++) wt[(wmode == 3 ? Dpts[i] : Dpts[8 + i])] = wparam;
        recompute_wsum();
    } else { set_uniform_weights(); }
}

static void run_wtabu(int task, double secs, Rng *r, const WtabuCfg *cfg, int stopOnHit) {
    double t0 = omp_get_wtime();
    double deadline = t0 + secs;
    setup_weights(cfg->wmode, cfg->wparam, r);
    State s;
    int sidx = -1;
    if (cfg->warm && nSeeds > 0) { sidx = (cfg->seedOffset + task) % nSeeds; init_from_sel(&s, seeds[sidx].sel); }
    else init_random(&s, r);
    if (!check_state(&s, "wtabu-init", task, 0)) exit(3);
    char seedLabel[200];
    if (sidx >= 0) snprintf(seedLabel, sizeof seedLabel, "%s", seeds[sidx].label); else snprintf(seedLabel, sizeof seedLabel, "random");
    int startE = s.E, startWE = s.WE;
    int bestE = s.E, bestWE = s.WE;
    State best = s, bestW = s;
    char bestHex[101], bestWhex[101];
    mask_hex(&best, bestHex); mask_hex(&bestW, bestWhex);
    long steps = 0, hits = 0, firstStep = -1;
    double firstMs = -1.0;
    int stop = 0;
    while (!stop) {
        if ((steps & 63) == 0 && (steps > 0 || secs <= 0.0)) {
            if (omp_get_wtime() >= deadline) break;
            if (stopOnHit && gFound) break;
        }
        if (steps == 0 && secs <= 0.0) break;
        int a = -1, b = -1, d = 0;
        if (!best_move(&s, r, steps, 1, bestWE, &a, &b, &d)) { memset(s.tabu, 0, sizeof s.tabu); continue; }
        commit_move(&s, a, b);
        int ten = cfg->tmin + (int)rbelow(r, (uint32_t)(cfg->tmax - cfg->tmin + 1));
        s.tabu[a] = (int)steps + 1 + ten;
        s.tabu[b] = (int)steps + 1 + ten;
        steps++;
        if (s.WE < bestWE) { bestWE = s.WE; bestW = s; mask_hex(&bestW, bestWhex); }
        if (s.E < bestE) { bestE = s.E; best = s; mask_hex(&best, bestHex); }
        if (cfg->visitmax > 0 && s.E <= cfg->visitmax) {
            char h[101]; mask_hex(&s, h);
            #pragma omp critical
            {
                printf("VISIT\twtabu\t%d\t%ld\t%d\t%s\tseed=%s\tWE=%d\twmode=%d\twparam=%d\n", task, steps, s.E, h, seedLabel, s.WE, cfg->wmode, cfg->wparam);
                fflush(stdout);
            }
        }
        if (s.E == 0) {
            char extra[256];
            snprintf(extra, sizeof extra, "startE=%d seed=%s wmode=%d wparam=%d", startE, seedLabel, cfg->wmode, cfg->wparam);
            report_hit("wtabu", task, steps, (omp_get_wtime() - t0) * 1000.0, &s, extra);
            hits++;
            if (firstStep < 0) { firstStep = steps; firstMs = (omp_get_wtime() - t0) * 1000.0; }
            if (stopOnHit) stop = 1;
        }
        if ((steps & ((1L << 19) - 1)) == 0) {
            if (!check_state(&s, "wtabu-periodic", task, steps)) exit(3);
        }
    }
    double ms = (omp_get_wtime() - t0) * 1000.0;
    #pragma omp critical
    {
        printf("TASK\twtabu\t%d\t%llu\t%ld\t%.2f\t%d\t%d\t%d\t%ld\t%ld\t%.2f\t%s\tseed=%s\twmode=%d\twparam=%d\tstartWE=%d\tbestWE=%d\tbestWEhex=%s\ttmin=%d\ttmax=%d\n",
               task, (unsigned long long)r->s, steps, ms, startE, bestE, s.E, hits, firstStep, firstMs, bestHex,
               seedLabel, cfg->wmode, cfg->wparam, startWE, bestWE, bestWhex, cfg->tmin, cfg->tmax);
        fflush(stdout);
    }
}

/* ---------------- mode: kopt2 ---------------- */

static void run_kopt2(int task, double secs, Rng *r, int warm, int seedOffset, int stopOnHit) {
    (void)secs;
    double t0 = omp_get_wtime();
    set_uniform_weights();
    State s;
    int sidx = (warm && nSeeds > 0) ? (seedOffset + task) % nSeeds : -1;
    if (sidx >= 0) init_from_sel(&s, seeds[sidx].sel); else init_random(&s, r);
    char label[200];
    if (sidx >= 0) snprintf(label, sizeof label, "%s", seeds[sidx].label); else snprintf(label, sizeof label, "random");
    int startE = s.E, bestE = s.E;
    State best = s;
    char bestHex[101]; mask_hex(&best, bestHex);
    long rounds = 0, twoSteps = 0, oneSteps = 0, hits = 0, firstStep = 0; double firstMs = -1;
    int lastD = 0, stop = 0;
    long lastNeg = 0;
    while (!stop) {
        /* exhaustive best 2-swap scan */
        int a1, a2, b1, b2; long neg = 0;
        int d = kopt2_scan(&s, r, &a1, &a2, &b1, &b2, &neg);
        lastD = d;
        lastNeg = neg;
        rounds++;
        if (d < 0) {
            int oldE = s.E;
            commit_move(&s, a1, b1);
            commit_move(&s, a2, b2);
            if (s.E != oldE + d) { fprintf(stderr, "kopt2 delta mismatch task %d old=%d pred=%d new=%d\n", task, oldE, d, s.E); exit(3); }
            twoSteps++;
            if (!check_state(&s, "kopt2-2swap", task, twoSteps)) exit(3);
            if (s.E < bestE) { bestE = s.E; best = s; mask_hex(&best, bestHex); }
            if (s.E == 0) {
                report_hit("kopt2", task, twoSteps, (omp_get_wtime() - t0) * 1000.0, &s, label);
                hits++; if (firstStep == 0) { firstStep = twoSteps; firstMs = (omp_get_wtime() - t0) * 1000.0; }
                if (stopOnHit) { stop = 1; break; }
            }
            /* follow with single-swap steepest descent on true E */
            while (1) {
                int a = -1, b = -1, dd = 0;
                if (!best_move(&s, r, 0, 0, INT_MIN / 2, &a, &b, &dd)) break;
                if (dd >= 0) break;
                commit_move(&s, a, b);
                oneSteps++;
                if (s.E < bestE) { bestE = s.E; best = s; mask_hex(&best, bestHex); }
                if (s.E == 0) {
                    report_hit("kopt2", task, twoSteps + oneSteps, (omp_get_wtime() - t0) * 1000.0, &s, label);
                    hits++; if (firstStep == 0) { firstStep = twoSteps + oneSteps; firstMs = (omp_get_wtime() - t0) * 1000.0; }
                    if (stopOnHit) { stop = 1; break; }
                }
            }
            if (stop) break;
        } else break;
    }
    double ms = (omp_get_wtime() - t0) * 1000.0;
    #pragma omp critical
    {
        printf("TASK\tkopt2\t%d\t%ld\t%.2f\t%d\t%d\t%d\t%ld\t%ld\t%.2f\t%d\t%ld\t%ld\t%ld\t%s\tseed=%s\n",
               task, rounds, ms, startE, bestE, s.E, hits, firstStep, firstMs, lastD, twoSteps, oneSteps, lastNeg, bestHex, label);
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
    int threads = 16, stopOnHit = 0;
    const char *dir = ".";
    const char *seedfile = "seeds_low.tsv";
    int useSeedFile = 0;
    KickCfg kc = { .tmin = 8, .tmax = 12, .kickmin = 5, .kickmax = 15, .segSteps = 2000, .accT = 0.0, .resetAfter = 0, .visitmax = 24, .warm = 1, .maxSeedE = 26, .seedOffset = 0 };
    GlsCfg gc = { .lambda = 1, .updatemode = 0, .wmax = 0, .glskick = 0, .visitmax = 24, .warm = 1, .maxSeedE = 26, .seedOffset = 0, .initmode = 0 };
    WtabuCfg wc = { .tmin = 8, .tmax = 12, .wmode = 0, .wparam = 2, .warm = 1, .maxSeedE = 26, .seedOffset = 0, .visitmax = 24 };
    int koptSeedOffset = 0, koptWarm = 1;
    for (int i = 5; i < argc; i++) {
        const char *a = argv[i];
        if (!strncmp(a, "threads=", 8)) threads = atoi(a + 8);
        else if (!strncmp(a, "stop_on_hit=", 12)) stopOnHit = atoi(a + 12);
        else if (!strncmp(a, "dir=", 4)) dir = a + 4;
        else if (!strncmp(a, "seedfile=", 9)) { seedfile = a + 9; useSeedFile = 1; }
        else if (!strncmp(a, "seedoffset=", 11)) { int v = atoi(a + 11); kc.seedOffset = v; gc.seedOffset = v; wc.seedOffset = v; koptSeedOffset = v; }
        else if (!strncmp(a, "maxseedE=", 9)) { int v = atoi(a + 9); kc.maxSeedE = v; gc.maxSeedE = v; wc.maxSeedE = v; }
        else if (!strncmp(a, "warm=", 5)) { int v = atoi(a + 5); kc.warm = v; gc.warm = v; wc.warm = v; koptWarm = v; }
        else if (!strncmp(a, "visitmax=", 9)) { int v = atoi(a + 9); kc.visitmax = v; gc.visitmax = v; wc.visitmax = v; }
        else if (!strncmp(a, "tmin=", 5)) { int v = atoi(a + 5); kc.tmin = v; wc.tmin = v; }
        else if (!strncmp(a, "tmax=", 5)) { int v = atoi(a + 5); kc.tmax = v; wc.tmax = v; }
        else if (!strncmp(a, "kickmin=", 8)) kc.kickmin = atoi(a + 8);
        else if (!strncmp(a, "kickmax=", 8)) kc.kickmax = atoi(a + 8);
        else if (!strncmp(a, "seg=", 4)) kc.segSteps = atoi(a + 4);
        else if (!strncmp(a, "accT=", 5)) kc.accT = atof(a + 5);
        else if (!strncmp(a, "reset=", 6)) kc.resetAfter = atoi(a + 6);
        else if (!strncmp(a, "lambda=", 7)) gc.lambda = atoi(a + 7);
        else if (!strncmp(a, "upd=", 4)) gc.updatemode = atoi(a + 4);
        else if (!strncmp(a, "wmax=", 5)) gc.wmax = atoi(a + 5);
        else if (!strncmp(a, "glskick=", 8)) gc.glskick = atoi(a + 8);
        else if (!strncmp(a, "initmode=", 9)) gc.initmode = atoi(a + 9);
        else if (!strncmp(a, "wmode=", 6)) wc.wmode = atoi(a + 6);
        else if (!strncmp(a, "wparam=", 7)) wc.wparam = atoi(a + 7);
        else { fprintf(stderr, "unknown arg %s\n", a); return 2; }
    }
    if (threads < 1) threads = 1;
    if (kc.tmin < 1) kc.tmin = 1;
    if (kc.tmax < kc.tmin) kc.tmax = kc.tmin;
    if (wc.tmin < 1) wc.tmin = 1;
    if (wc.tmax < wc.tmin) wc.tmax = wc.tmin;
    if (!load_problem(dir)) return 3;
    if (!strcmp(mode, "selftest")) return selftest(tasks, secs, seed0);
    if (strcmp(mode, "kick") && strcmp(mode, "gls") && strcmp(mode, "wtabu") && strcmp(mode, "kopt2")) {
        fprintf(stderr, "unknown mode %s\n", mode); return 2;
    }
    if (strcmp(mode, "kopt2")) {
        int maxE = !strcmp(mode, "kick") ? kc.maxSeedE : !strcmp(mode, "gls") ? gc.maxSeedE : wc.maxSeedE;
        load_seed_file(seedfile, maxE);
    } else if (koptWarm) load_seed_file(seedfile, kc.maxSeedE);
    printf("# mode=%s tasks=%d secs=%.3f seed0=%llu threads=%d stop_on_hit=%d\n", mode, tasks, secs, (unsigned long long)seed0, threads, stopOnHit);
    fflush(stdout);
    gWall0 = omp_get_wtime();
    #pragma omp parallel num_threads(threads)
    {
        #pragma omp for schedule(dynamic, 1)
        for (int task = 0; task < tasks; task++) {
            Rng r = { task_seed(seed0, task) };
            if (!strcmp(mode, "kick")) run_kick(task, secs, &r, &kc, stopOnHit);
            else if (!strcmp(mode, "gls")) run_gls(task, secs, &r, &gc, stopOnHit);
            else if (!strcmp(mode, "wtabu")) run_wtabu(task, secs, &r, &wc, stopOnHit);
            else run_kopt2(task, secs, &r, koptWarm, koptSeedOffset, stopOnHit);
        }
    }
    fprintf(stderr, "wall_s=%.3f\n", omp_get_wtime() - gWall0);
    return 0;
}
