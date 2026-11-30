/* Randomised tabu search for an m-ovoid of W(3,7) = GQ(7,7).
 *
 * Encoding: z[p] in {+1,-1} for the 400 points, x[p] = (z[p]+1)/2 in {0,1}.
 * An m-ovoid needs  sum_{p in L} x[p] = m  for every line L, i.e.
 *     s_L := sum_{p in L} z[p] = 2m - 8 =: tau.
 * Penalty  F = sum_L (s_L - tau)^2 >= 0,  and  F == 0  iff m-ovoid.
 *
 * Move: flip one z[p].  Each incident line changes by -2*z[p], hence
 *     d[p] = 4 * (8 - z[p] * u[p]),   u[p] = sum_{L in PL[p]} (s_L - tau).
 * Incremental update: flipping p changes s_L for the 8 lines through p and
 * u[q] for the 64 points q on those lines.  (F is always a multiple of 8.)
 *
 * usage: search <m> <seed0> <seed1> <maxsteps> <secs> <tag> [stag] [kmin] [kmax]
 * seed1 exclusive.  Prints one line per seed:
 *     SEED <seed> <m> <bestF> <step_of_best> <steps> <seconds> <size>
 * writes sol_m<m>_<tag>_<seed>.txt (400 lines of 0/1) if bestF == 0, and
 * appends (seed,bestF,step,size,z-bits) to bestz_<tag>.bin.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include "board_data_m3.h"

static int z[NPOINT];
static int s[NLINE];
static int u[NPOINT];
static int d[NPOINT];
static int tbu[NPOINT];
static int bz[NPOINT];

static int tau, F, bestF;
static long long stepOfBest;

static unsigned long long rs;
static unsigned long long rnd(void) {
    rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17;
    return rs;
}
static int rndint(int n) { return (int)(rnd() % (unsigned long long)n); }

static void recompute_all(void) {
    int L, p, i;
    for (L = 0; L < NLINE; L++) {
        int t = 0;
        for (i = 0; i < 8; i++) t += z[LINE[L][i]];
        s[L] = t;
    }
    for (p = 0; p < NPOINT; p++) {
        int t = 0;
        for (i = 0; i < 8; i++) t += s[PL[p][i]] - tau;
        u[p] = t;
        d[p] = 4 * (8 - z[p] * t);
    }
    F = 0;
    for (L = 0; L < NLINE; L++) F += (s[L] - tau) * (s[L] - tau);
}

static inline void flip(int p) {
    int i, j, L, q;
    int zz = z[p];
    F += 4 * (8 - zz * u[p]);
    z[p] = -zz;
    for (i = 0; i < 8; i++) s[PL[p][i]] -= 2 * zz;
    for (i = 0; i < 8; i++) {
        L = PL[p][i];
        for (j = 0; j < 8; j++) {
            q = LINE[L][j];
            u[q] += -2 * zz;
            d[q] = 4 * (8 - z[q] * u[q]);
        }
    }
}

static int solve_seed(int m, int seed, long long maxsteps, double secs,
                      long long stag, int kmin, int kmax,
                      long long *out_steps, double *out_secs, int *out_size) {
    int p, i;
    int cand[NPOINT];
    long long step = 0, lastImprove = 0;
    int tenureBase;
    clock_t start;

    tau = 2 * m - 8;
    rs = 0x9E3779B97F4A7C15ULL ^ ((unsigned long long)seed * 0x2545F4914F6CDD1DULL)
         ^ ((unsigned long long)(m + 17) * 0xD1B54A32D192ED03ULL);
    if (!rs) rs = 88172645463325252ULL;
    for (i = 0; i < 24; i++) rnd();

    for (p = 0; p < NPOINT; p++) z[p] = (rnd() & 1) ? 1 : -1;
    memset(tbu, 0, sizeof(tbu));
    recompute_all();
    bestF = F;
    stepOfBest = 0;
    memcpy(bz, z, sizeof(z));
    tenureBase = 8 + rndint(9);           /* 8..16, tenure 8..24 */

    start = clock();
    while (step < maxsteps) {
        int bestD = 1 << 30, nc = 0, pick, allowed;
        if ((step & 2047) == 0) {
            double el = (double)(clock() - start) / CLOCKS_PER_SEC;
            if (el > secs) break;
        }
        for (p = 0; p < NPOINT; p++) {
            allowed = (tbu[p] <= step);
            if (!allowed && F + d[p] < bestF) allowed = 1;   /* aspiration */
            if (!allowed) continue;
            if (d[p] < bestD) { bestD = d[p]; nc = 0; cand[nc++] = p; }
            else if (d[p] == bestD) cand[nc++] = p;
        }
        if (nc == 0) {                        /* everything tabu: reset */
            memset(tbu, 0, sizeof(tbu));
            step++;
            continue;
        }
        pick = cand[rndint(nc)];
        flip(pick);
        tbu[pick] = (int)(step + tenureBase + rndint(9));
        step++;

        if (F < bestF) {
            bestF = F;
            stepOfBest = step;
            memcpy(bz, z, sizeof(z));
            lastImprove = step;
            if (bestF == 0) break;
        }
        if (step - lastImprove > stag) {
            int k = kmin + rndint(kmax - kmin + 1);
            for (i = 0; i < k; i++) {
                int q = rndint(NPOINT);
                flip(q);
                tbu[q] = 0;
            }
            memset(tbu, 0, sizeof(tbu));
            tenureBase = 8 + rndint(9);
            lastImprove = step;
        }
    }
    *out_steps = step;
    *out_secs = (double)(clock() - start) / CLOCKS_PER_SEC;

    memcpy(z, bz, sizeof(z));
    recompute_all();                          /* independent recheck */
    {
        int sz = 0;
        for (p = 0; p < NPOINT; p++) sz += (z[p] + 1) / 2;
        *out_size = sz;
    }
    return F;
}

int main(int argc, char **argv) {
    int m, seed0, seed1, seed;
    long long maxsteps, stag = 30000;
    double secs;
    int kmin = 4, kmax = 16;
    const char *tag = "x";
    char bzfn[256];
    FILE *bzf;
    if (argc < 7) {
        fprintf(stderr, "usage: %s <m> <seed0> <seed1> <maxsteps> <secs> <tag> [stag] [kmin] [kmax]\n", argv[0]);
        return 2;
    }
    m = atoi(argv[1]); seed0 = atoi(argv[2]); seed1 = atoi(argv[3]);
    maxsteps = atoll(argv[4]); secs = atof(argv[5]); tag = argv[6];
    if (argc > 7) stag = atoll(argv[7]);
    if (argc > 8) kmin = atoi(argv[8]);
    if (argc > 9) kmax = atoi(argv[9]);
    setvbuf(stdout, NULL, _IOLBF, 0);
    snprintf(bzfn, sizeof bzfn, "bestz_m%d_%s.bin", m, tag);
    bzf = fopen(bzfn, "wb");
    for (seed = seed0; seed < seed1; seed++) {
        long long steps;
        double el;
        int size;
        unsigned char bits[NPOINT];
        int f = solve_seed(m, seed, maxsteps, secs, stag, kmin, kmax, &steps, &el, &size);
        printf("SEED %d %d %d %lld %lld %.3f %d\n", seed, m, f, stepOfBest, steps, el, size);
        for (int p = 0; p < NPOINT; p++) bits[p] = (unsigned char)((z[p] + 1) / 2);
        if (bzf) {
            fwrite(&seed, 4, 1, bzf);
            fwrite(&f, 4, 1, bzf);
            fwrite(&stepOfBest, 8, 1, bzf);
            fwrite(&size, 4, 1, bzf);
            fwrite(bits, 1, NPOINT, bzf);
            fflush(bzf);
        }
        if (f == 0) {
            char fn[256];
            FILE *fp;
            snprintf(fn, sizeof fn, "sol_m%d_%s_%d.txt", m, tag, seed);
            fp = fopen(fn, "w");
            if (fp) {
                for (int p = 0; p < NPOINT; p++) fprintf(fp, "%d\n", bits[p]);
                fclose(fp);
            }
            printf("SOLUTION seed %d m %d -> %s\n", seed, m, fn);
        }
    }
    if (bzf) fclose(bzf);
    return 0;
}
