/* Randomised tabu search for m-ovoids of W(3,9).
 *
 * z in {+1,-1}^820,  z_p = +1 iff point p is in S.
 * For a line L,  k_L = |L cap S|,  sum_{p in L} z_p = 2 k_L - 10.
 * Target line sum tau = 2m - (q+1) = 2m - 10.
 * Penalty  F = sum_L (sum_{p in L} z_p - tau)^2 = 4 * sum_L (k_L - m)^2.
 * F = 0 exactly iff S is an m-ovoid.
 *
 * Incremental: Sval[p] = sum of line sums over the 10 lines through p.
 * Flipping p: dz = -2 z_p, deltaF = -4 z_p (Sval[p] - 10 tau) + 40.
 *
 * Usage: search board.txt m seed_start seed_count max_steps log.txt conf.bin
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
#include <limits.h>

#define MAXP 1024
#define MAXL 1024
#define Q1 10

static int n, nl, m, tau;
static int line_pts[MAXL][Q1];
static int pt_lines[MAXP][Q1];
static int sums[MAXL];
static int Sval[MAXP];
static int z[MAXP];
static int tabu[MAXP];
static long long F;

/* tuning parameters (overridable via environment) */
static int TEN_MIN = 8, TEN_MAX = 24;
static int STAG_MIN = 600, STAG_MAX = 1800;
static int KICK_MIN = 6, KICK_MAX = 30;
static int RESTART_MODE = 0;      /* 1: restart from random start on stagnation */
static int PERTURB_BEST = 0;      /* 1: restart from best z + random flips */

static uint64_t rngs;
static inline uint64_t splitmix64(uint64_t *s) {
    uint64_t x = (*s += 0x9E3779B97F4A7C15ULL);
    x = (x ^ (x >> 30)) * 0xBF58476D1CE4E5B9ULL;
    x = (x ^ (x >> 27)) * 0x94D049BB133111EBULL;
    return x ^ (x >> 31);
}
static inline uint64_t rnd64(void) {
    uint64_t x = rngs;
    x ^= x << 13; x ^= x >> 7; x ^= x << 17;
    rngs = x;
    return x;
}
static inline int rndint(int k) { return (int)(rnd64() % (uint64_t)k); }

static void read_board(const char *fn) {
    FILE *f = fopen(fn, "r");
    if (!f) { perror("board"); exit(1); }
    if (fscanf(f, "%d %d", &n, &nl) != 2) { fprintf(stderr, "bad header\n"); exit(1); }
    if (n > MAXP || nl > MAXL || n < 1 || nl < 1) { fprintf(stderr, "board too big\n"); exit(1); }
    int deg[MAXP];
    memset(deg, 0, sizeof(deg));
    for (int l = 0; l < nl; l++) {
        for (int k = 0; k < Q1; k++) {
            int p;
            if (fscanf(f, "%d", &p) != 1 || p < 0 || p >= n) { fprintf(stderr, "bad line entry\n"); exit(1); }
            line_pts[l][k] = p;
            if (deg[p] >= Q1) { fprintf(stderr, "degree overflow at point %d\n", p); exit(1); }
            pt_lines[p][deg[p]++] = l;
        }
    }
    fclose(f);
    for (int p = 0; p < n; p++)
        if (deg[p] != Q1) { fprintf(stderr, "point %d degree %d != 10\n", p, deg[p]); exit(1); }
}

static void compute_state(void) {
    for (int l = 0; l < nl; l++) {
        int s = 0;
        for (int k = 0; k < Q1; k++) s += z[line_pts[l][k]];
        sums[l] = s;
    }
    for (int p = 0; p < n; p++) {
        int s = 0;
        for (int k = 0; k < Q1; k++) s += sums[pt_lines[p][k]];
        Sval[p] = s;
    }
    long long f = 0;
    for (int l = 0; l < nl; l++) {
        int d = sums[l] - tau;
        f += (long long)d * d;
    }
    F = f;
}

/* delta F when flipping p = sum over the 10 lines through p of
 * [ (s+dz-tau)^2 - (s-tau)^2 ] = -4 z_p (S_p - 10 tau) + 40,  dz = -2 z_p. */
static inline int df(int p) { return -4 * z[p] * (Sval[p] - Q1 * tau) + 40; }

static inline void apply_flip(int p) {
    int dz = -2 * z[p];
    z[p] = -z[p];
    for (int k = 0; k < Q1; k++) {
        int l = pt_lines[p][k];
        sums[l] += dz;
        const int *lp = line_pts[l];
        for (int t = 0; t < Q1; t++) Sval[lp[t]] += dz;
    }
}

static void init_random(int target) {
    for (int p = 0; p < n; p++) z[p] = -1;
    int perm[MAXP];
    for (int i = 0; i < n; i++) perm[i] = i;
    for (int i = 0; i < target; i++) {
        int j = i + rndint(n - i);
        int t = perm[i]; perm[i] = perm[j]; perm[j] = t;
        z[perm[i]] = 1;
    }
    memset(tabu, 0, sizeof(tabu));
    compute_state();
}

/* returns best penalty found; fills bestz[0..n-1] with +/-1 */
static long long run_seed(long long seed, long long maxsteps, int target,
                          int *bestz, long long *steps_out, int *solved) {
    uint64_t sm = (uint64_t)seed * 0x9E3779B97F4A7C15ULL + 0x123456789ABCDEFULL;
    rngs = splitmix64(&sm);
    for (int i = 0; i < 24; i++) rnd64();

    init_random(target);

    long long bestF = F;
    memcpy(bestz, z, (size_t)n * sizeof(int));
    long long lastImp = 0;
    long long stag = STAG_MIN + rndint(STAG_MAX - STAG_MIN + 1);
    long long step = 0;

    for (step = 1; step <= maxsteps; step++) {
        int bp = -1, bd = INT_MAX, ties = 0;
        for (int p = 0; p < n; p++) {
            int d = -4 * z[p] * (Sval[p] - Q1 * tau) + 40;
            if (tabu[p] > step && !(F + d < bestF)) continue;
            if (d < bd) { bd = d; bp = p; ties = 1; }
            else if (d == bd) { ties++; if (rndint(ties) == 0) bp = p; }
        }
        if (bp < 0) { bp = rndint(n); bd = -4 * z[bp] * (Sval[bp] - Q1 * tau) + 40; }
        apply_flip(bp);
        F += bd;
#ifdef VERIFY
        {
            long long t = 0;
            for (int l = 0; l < nl; l++) {
                int s = 0;
                for (int k = 0; k < Q1; k++) s += z[line_pts[l][k]];
                int d = s - tau;
                t += (long long)d * d;
            }
            if (t != F) {
                fprintf(stderr, "F mismatch at step %lld: incremental %lld true %lld\n", step, F, t);
                exit(2);
            }
            if (step % 4096 == 0) {
                for (int p = 0; p < n; p++) {
                    int s = 0;
                    for (int k = 0; k < Q1; k++) s += sums[pt_lines[p][k]];
                    if (s != Sval[p]) {
                        fprintf(stderr, "Sval mismatch p=%d step=%lld\n", p, step);
                        exit(2);
                    }
                }
            }
        }
#endif
        tabu[bp] = (int)(step + TEN_MIN + rndint(TEN_MAX - TEN_MIN + 1));

        if (F < bestF) {
            bestF = F;
            memcpy(bestz, z, (size_t)n * sizeof(int));
            lastImp = step;
            if (F == 0) break;
        }
        if (step - lastImp > stag) {
            if (RESTART_MODE) {
                init_random(target);
            } else if (PERTURB_BEST) {
                memcpy(z, bestz, (size_t)n * sizeof(int));
                int K = KICK_MIN + rndint(KICK_MAX - KICK_MIN + 1);
                for (int t = 0; t < K; t++) { int p = rndint(n); z[p] = -z[p]; }
                memset(tabu, 0, sizeof(tabu));
                compute_state();
            } else {
                int K = KICK_MIN + rndint(KICK_MAX - KICK_MIN + 1);
                for (int t = 0; t < K; t++) {
                    int p = rndint(n);
                    F += -4 * z[p] * (Sval[p] - Q1 * tau) + 40;
                    apply_flip(p);
                }
                memset(tabu, 0, sizeof(tabu));
            }
            lastImp = step;
            stag = STAG_MIN + rndint(STAG_MAX - STAG_MIN + 1);
        }
    }
    *steps_out = (step > maxsteps) ? maxsteps : step;
    *solved = (bestF == 0);
    return bestF;
}

int main(int argc, char **argv) {
    if (argc != 8) {
        fprintf(stderr, "usage: %s board.txt m seed_start seed_count max_steps log.txt conf.bin\n", argv[0]);
        return 1;
    }
    read_board(argv[1]);
    m = atoi(argv[2]);
    long long seed_start = atoll(argv[3]);
    int seed_count = atoi(argv[4]);
    long long maxsteps = atoll(argv[5]);
    const char *logfn = argv[6];
    const char *conffn = argv[7];

    tau = 2 * m - 10;
    int target = m * 82;

    /* optional env-var tuning */
    const char *e;
    if ((e = getenv("TEN_MIN"))) TEN_MIN = atoi(e);
    if ((e = getenv("TEN_MAX"))) TEN_MAX = atoi(e);
    if ((e = getenv("STAG_MIN"))) STAG_MIN = atoi(e);
    if ((e = getenv("STAG_MAX"))) STAG_MAX = atoi(e);
    if ((e = getenv("KICK_MIN"))) KICK_MIN = atoi(e);
    if ((e = getenv("KICK_MAX"))) KICK_MAX = atoi(e);
    if ((e = getenv("RESTART_MODE"))) RESTART_MODE = atoi(e);
    if ((e = getenv("PERTURB_BEST"))) PERTURB_BEST = atoi(e);
    if (TEN_MAX < TEN_MIN) TEN_MAX = TEN_MIN;
    if (STAG_MAX < STAG_MIN) STAG_MAX = STAG_MIN;
    if (KICK_MAX < KICK_MIN) KICK_MAX = KICK_MIN;

    FILE *logf = fopen(logfn, "w");
    FILE *conff = fopen(conffn, "wb");
    if (!logf || !conff) { perror("out"); return 1; }
    fprintf(logf, "# m=%d tau=%d target=%d n=%d nl=%d maxsteps=%lld seed_start=%lld\n",
            m, tau, target, n, nl, maxsteps, seed_start);

    int bestz[MAXP];
    int global_best[1024];
    long long global_bestF = -1;
    long long global_best_seed = -1;

    for (int s = 0; s < seed_count; s++) {
        long long seed = seed_start + s;
        long long steps = 0;
        int solved = 0;
        clock_t c0 = clock();
        long long bf = run_seed(seed, maxsteps, target, bestz, &steps, &solved);
        double secs = (double)(clock() - c0) / CLOCKS_PER_SEC;
        fprintf(logf, "%lld %lld %lld %d %.4f\n", seed, bf, steps, solved, secs);
        fflush(logf);
        for (int p = 0; p < n; p++) fputc(bestz[p] == 1 ? '1' : '0', conff);
        if (global_bestF < 0 || bf < global_bestF) {
            global_bestF = bf;
            global_best_seed = seed;
            memcpy(global_best, bestz, (size_t)n * sizeof(int));
        }
    }
    fclose(logf);
    fclose(conff);

    fprintf(stderr, "proc seeds [%lld,%lld) bestF=%lld at seed %lld\n",
            seed_start, seed_start + seed_count, global_bestF, global_best_seed);
    return 0;
}
