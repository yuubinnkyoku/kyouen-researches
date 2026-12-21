/*
 * w24_s8_bruteforce.c -- full 2^24 Grundy DP for the W_24 (S(5,8,24)) board
 * at s = 8 = L (uniform block size 8).
 *
 * Reads the published board file (24 points, 759 octads of size 8), verifies
 * that the block family is 8-uniform, then computes
 *     g(mask) = mex { g(mask | bit) : bit not in mask }
 * over all 2^24 subsets (all of them safe because |S cap B| <= 8).
 * Checks g(S) = (24 - |S|) mod 2 for every S, counts the Grundy distribution,
 * and counts maximal safe sets.  A 100000-mask deterministic sample is checked
 * against every block for the safety inequality.
 *
 * Build: gcc -O2 -o w24_s8_bruteforce.exe w24_s8_bruteforce.c
 * Usage: ./w24_s8_bruteforce.exe <board_w24.txt>
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

#define N 24
#define NMASK (1u << N)
#define MAXB 1024
#define NSAMPLE 100000

static int n, b;
static int bsize[MAXB];
static uint32_t bmask[MAXB];

int main(int argc, char **argv) {
    if (argc < 2) {
        fprintf(stderr, "usage: %s <board_w24.txt>\n", argv[0]);
        return 2;
    }
    FILE *f = fopen(argv[1], "r");
    if (!f) {
        perror("fopen");
        return 2;
    }
    if (fscanf(f, "%d %d", &n, &b) != 2 || n != N || b > MAXB) {
        fprintf(stderr, "bad header\n");
        return 2;
    }
    int maxk = 0, min_k = 99;
    for (int i = 0; i < b; i++) {
        if (fscanf(f, "%d", &bsize[i]) != 1) {
            fprintf(stderr, "bad block size\n");
            return 2;
        }
        if (bsize[i] > maxk) maxk = bsize[i];
        if (bsize[i] < min_k) min_k = bsize[i];
        bmask[i] = 0;
        for (int j = 0; j < bsize[i]; j++) {
            int p;
            if (fscanf(f, "%d", &p) != 1 || p < 0 || p >= N) {
                fprintf(stderr, "bad point\n");
                return 2;
            }
            bmask[i] |= (1u << p);
        }
    }
    fclose(f);

    printf("board: n=%d blocks=%d block_sizes=%d..%d uniform=%d\n",
           n, b, min_k, maxk, (min_k == maxk));
    printf("claim hypothesis: s=8 >= L=%d -> all 2^%d sets safe\n", maxk, N);

    /* sample safety check: |S cap B| <= 8 for every block */
    long long sample_viol = 0;
    uint32_t x = 123456789u;
    for (int t = 0; t < NSAMPLE; t++) {
        x = x * 1664525u + 1013904223u;   /* deterministic LCG */
        uint32_t m = x & (NMASK - 1);
        for (int i = 0; i < b; i++) {
            if (__builtin_popcount(m & bmask[i]) > 8) {
                sample_viol++;
                break;
            }
        }
    }
    printf("sample_safety_violations(%d masks)=%lld\n", NSAMPLE, sample_viol);

    unsigned char *g = malloc((size_t)NMASK);
    if (!g) {
        fprintf(stderr, "malloc failed\n");
        return 2;
    }
    long long mism = 0;
    long long dist[256] = {0};
    for (uint32_t mask = NMASK - 1;; mask--) {
        uint32_t seen = 0;
        for (int p = 0; p < N; p++) {
            if (!((mask >> p) & 1u)) {
                uint32_t ch = mask | (1u << p);
                seen |= (1u << g[ch]);
            }
        }
        int v = 0;
        while ((seen >> v) & 1u) v++;
        g[mask] = (unsigned char)v;
        dist[v]++;
        int pc = __builtin_popcount(mask);
        if (v != ((N - pc) & 1)) mism++;
        if (mask == 0) break;
    }

    /* all sets are safe, so a set has no legal move iff every point is in it */
    long long maximal = 1;

    printf("safe_sets=%u (all subsets)\n", NMASK);
    printf("maximal_safe_sets=%lld\n", maximal);
    printf("grundy_dist: g0=%lld g1=%lld g2=%lld g3=%lld\n",
           dist[0], dist[1], dist[2], dist[3]);
    printf("root_grundy=%d\n", g[0]);
    printf("formula_violations=%lld\n", mism);
    printf("result=%s\n", (mism == 0 && maximal == 1 &&
                           sample_viol == 0 && min_k == maxk && maxk == 8)
                              ? "PASS" : "FAIL");
    free(g);
    return 0;
}
