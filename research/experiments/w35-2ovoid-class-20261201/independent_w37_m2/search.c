/* Tabu search for a constant-intersection-m set of W(3,7) = GQ(7,7).
 *
 * z in {+1,-1}^400, x = (z+1)/2 is the 0/1 indicator, and
 *     sum_{p in L} x_p = m  for all 400 lines
 * is equivalent to  sum_{p in L} z_p = T := 2m - 8.
 * Penalty  F(z) = sum_L w_L * (s_L - T)^2 ,  s_L = sum_{p in L} z_p.
 * F = 0  <=>  2-ovoid (m=2, T=-4) / 6-ovoid (m=6, T=+4).
 *
 * Unit flips, incremental line sums, full gain recomputation O(400*8),
 * tabu tenure 6..24, aspiration, random kick on stagnation, and an optional
 * breakout weighting of persistently violated lines.
 *
 * usage: search.exe <m> <seed0> <nseeds> <max_steps> <weighted> <outdir>
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <stdint.h>
#include "board_data.h"

static uint64_t rs;
static uint64_t rnd64(void) {
    uint64_t x = rs;
    x ^= x << 13; x ^= x >> 7; x ^= x << 17;
    rs = x;
    return x;
}
static int rnd_int(int n) { return (int)(rnd64() % (uint64_t)n); }

int main(int argc, char **argv) {
    if (argc < 7) {
        fprintf(stderr, "usage: %s <m> <seed0> <nseeds> <max_steps> <weighted> <outdir>\n", argv[0]);
        return 1;
    }
    const int m = atoi(argv[1]);
    const int seed0 = atoi(argv[2]);
    const int nseeds = atoi(argv[3]);
    const long max_steps = atol(argv[4]);
    const int weighted = atoi(argv[5]);
    const char *outdir = argv[6];

    const int T = 2 * m - 8;
    const int nplus = 50 * m;           /* |S| = m(q^2+1) = 50m */
    const int kick_after = 3000;        /* stagnation kick */
    const int bump_after = 300;         /* breakout weight bump (weighted mode) */

    int z[NP];
    int s[NL];
    int w[NL];
    int tabu[NP];

    for (int si = 0; si < nseeds; si++) {
        int seed = seed0 + si;
        rs = (uint64_t)seed * 6364136223846793005ULL + (uint64_t)(m * 7919) + 88172645463325252ULL;
        for (int k = 0; k < 17; k++) rnd64();

        /* ---- initial state: exactly nplus entries +1, the rest -1 ---- */
        for (int p = 0; p < NP; p++) z[p] = -1;
        {
            int placed = 0;
            while (placed < nplus) {
                int p = rnd_int(NP);
                if (z[p] == -1) { z[p] = 1; placed++; }
            }
        }
        for (int L = 0; L < NL; L++) {
            int sum = 0;
            for (int k = 0; k < 8; k++) sum += z[LINE[L][k]];
            s[L] = sum;
            w[L] = 1;
        }
        long F = 0;
        for (int L = 0; L < NL; L++) { long d = s[L] - T; F += d * d; }
        long bestF = F;
        int bestz[NP];
        memcpy(bestz, z, sizeof(z));
        for (int p = 0; p < NP; p++) tabu[p] = 0;
        long last_improve = 0;
        long steps_used = 0;
        clock_t t0 = clock();

        for (long step = 1; step <= max_steps; step++) {
            steps_used = step;
            /* ---- gains ---- */
            int bg = 0x7fffffff;
            int cand[NP], nc = 0;
            for (int p = 0; p < NP; p++) {
                int Wp = 0, Sp = 0;
                const int *pl = PL[p];
                for (int k = 0; k < 8; k++) {
                    int L = pl[k];
                    Wp += w[L];
                    Sp += w[L] * (s[L] - T);
                }
                int g = 4 * (Wp - z[p] * Sp);
                int allowed = (tabu[p] <= step) || (F + g < bestF);
                if (!allowed) continue;
                if (g < bg) { bg = g; nc = 0; cand[nc++] = p; }
                else if (g == bg && nc < NP) { cand[nc++] = p; }
            }
            if (nc == 0) { /* everything tabu: take the best gain anyway */
                bg = 0x7fffffff; nc = 0;
                for (int p = 0; p < NP; p++) {
                    int Wp = 0, Sp = 0;
                    const int *pl = PL[p];
                    for (int k = 0; k < 8; k++) { int L = pl[k]; Wp += w[L]; Sp += w[L] * (s[L] - T); }
                    int g = 4 * (Wp - z[p] * Sp);
                    if (g < bg) { bg = g; nc = 0; cand[nc++] = p; }
                    else if (g == bg && nc < NP) { cand[nc++] = p; }
                }
            }
            int p = cand[rnd_int(nc)];
            int zp = z[p];
            for (int k = 0; k < 8; k++) s[PL[p][k]] -= 2 * zp;
            z[p] = -zp;
            F += bg;
            tabu[p] = (int)(step + 6 + rnd_int(19));   /* tenure 6..24 */

            if (F < bestF) {
                bestF = F;
                memcpy(bestz, z, sizeof(z));
                last_improve = step;
                if (bestF == 0) break;
            }
            if (weighted && F > 0 && step - last_improve > 0 && (step % bump_after) == 0) {
                for (int L = 0; L < NL; L++) if (s[L] != T && w[L] < 30) w[L]++;
            }
            if (step - last_improve > kick_after) {
                int K = 3 + rnd_int(6);
                for (int t = 0; t < K; t++) {
                    int q = rnd_int(NP);
                    int zq = z[q];
                    for (int k = 0; k < 8; k++) s[PL[q][k]] -= 2 * zq;
                    z[q] = -zq;
                }
                F = 0;
                for (int L = 0; L < NL; L++) { long d = s[L] - T; F += (long)w[L] * d * d; }
                last_improve = step;
            }
        }
        double secs = (double)(clock() - t0) / CLOCKS_PER_SEC;

        /* recompute F of best z and emit */
        long Fchk = 0;
        for (int L = 0; L < NL; L++) {
            int sum = 0;
            for (int k = 0; k < 8; k++) sum += bestz[LINE[L][k]];
            long d = sum - T;
            Fchk += d * d;
        }
        printf("m=%d seed=%d steps=%ld bestF=%ld bestF_recomputed=%ld time=%.3f\n",
               m, seed, steps_used, bestF, Fchk, secs);
        fflush(stdout);
        if (bestF == 0) {
            char path[1024];
            snprintf(path, sizeof(path), "%s/sol_m%d_seed%d.txt", outdir, m, seed);
            FILE *f = fopen(path, "w");
            if (!f) { fprintf(stderr, "cannot write %s\n", path); }
            else {
                for (int q = 0; q < NP; q++) fprintf(f, "%d\n", bestz[q] == 1 ? 1 : 0);
                fclose(f);
                printf("SOLVED m=%d seed=%d -> %s\n", m, seed, path);
                fflush(stdout);
            }
        }
    }
    return 0;
}
