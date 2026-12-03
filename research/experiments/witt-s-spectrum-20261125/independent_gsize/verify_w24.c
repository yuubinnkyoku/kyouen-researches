/*
 * Independent verifier for the W_24 "at most s points per octad" game.
 *
 * Written from scratch for the independent_gsize audit (2026-11-26).
 * It does NOT reuse grundy_s_stats.c: positions are stored in uint32_t
 * masks (n = 24 < 32), child values are looked up in a direct array
 * indexed by the 24-bit mask (no hash table), and the DP walks sizes
 * from the top down.  The legality test is recomputed from the 759
 * block masks for every position.
 *
 * Build:  gcc -O3 -march=native -o verify_w24 verify_w24.c
 * Usage:
 *    ./verify_w24 --structure board.txt
 *    ./verify_w24 board.txt s [probes.txt]
 *
 * Board format: first line "n b", then b lines "8 p1 ... p8" (0-based).
 *
 * Output (s run):
 *   POINTS n
 *   CIRCLES b
 *   SAFE total
 *   MAXK k
 *   SIZE k count maximal grundy0
 *   GRUNDY g count
 *   GSIZE k g count
 *   PROBE mask g            (only for masks listed in probes.txt)
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXN 64
#define MAXB 4096

static int n, nblk;
static int blen[MAXB];
static uint32_t bmask[MAXB];
static int blist[MAXN][MAXB];   /* blocks containing each point */
static int bdeg[MAXN];

/* incremental DFS state */
static int cntB[MAXB];          /* |S intersect B| */
static int blk[MAXN];           /* #blocks with cntB == s_cap containing p */
static unsigned char inS[MAXN];
static int allowed[MAXN], apos[MAXN], nallowed;

static uint32_t *bucket[MAXN + 1];
static long long bcount[MAXN + 1];
static unsigned char *gval;     /* indexed by 24-bit mask */

static int s_cap;
static long long gsize[MAXN + 1][MAXN + 2];
static long long g0count[MAXN + 1], maximal[MAXN + 1], ghist[MAXN + 2];

static long long binom[25][26];

static void init_binom(void) {
    memset(binom, 0, sizeof(binom));
    for (int i = 0; i <= 24; i++) {
        binom[i][0] = 1;
        for (int j = 1; j <= i; j++)
            binom[i][j] = binom[i - 1][j - 1] + binom[i - 1][j];
    }
}

static int parse_board(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); return 0; }
    if (fscanf(f, "%d %d", &n, &nblk) != 2) {
        fprintf(stderr, "bad header\n"); fclose(f); return 0;
    }
    if (n < 1 || n > MAXN || nblk < 1 || nblk > MAXB) {
        fprintf(stderr, "board too large n=%d b=%d\n", n, nblk); fclose(f); return 0;
    }
    for (int c = 0; c < nblk; c++) {
        int len;
        if (fscanf(f, "%d", &len) != 1 || len < 1 || len > MAXN) {
            fprintf(stderr, "bad block %d\n", c); fclose(f); return 0;
        }
        blen[c] = len;
        uint32_t m = 0;
        for (int j = 0; j < len; j++) {
            int p;
            if (fscanf(f, "%d", &p) != 1 || p < 0 || p >= n) {
                fprintf(stderr, "bad point in block %d\n", c); fclose(f); return 0;
            }
            if ((m >> p) & 1u) {
                fprintf(stderr, "repeated point %d in block %d\n", p, c); fclose(f); return 0;
            }
            m |= 1u << p;
        }
        bmask[c] = m;
    }
    char extra;
    if (fscanf(f, " %c", &extra) == 1) {
        fprintf(stderr, "warning: trailing data in board file\n");
    }
    fclose(f);

    memset(bdeg, 0, sizeof(bdeg));
    for (int c = 0; c < nblk; c++)
        for (int p = 0; p < n; p++)
            if ((bmask[c] >> p) & 1u)
                blist[p][bdeg[p]++] = c;
    return 1;
}

/* ------------------------------------------------------------------ */
/* structure check                                                     */
/* ------------------------------------------------------------------ */

static int structure(const char *path) {
    init_binom();
    if (!parse_board(path)) return 1;
    int ok = 1;

    printf("STRUCT n %d\n", n);
    printf("STRUCT blocks %d\n", nblk);
    if (n != 24) { printf("STRUCT n_expected 24 FAIL\n"); ok = 0; }
    if (nblk != 759) { printf("STRUCT blocks_expected 759 FAIL\n"); ok = 0; }

    int lenok = 1;
    for (int c = 0; c < nblk; c++) if (blen[c] != 8) lenok = 0;
    printf("STRUCT block_length 8 %s\n", lenok ? "OK" : "FAIL");
    if (!lenok) ok = 0;

    int degok = 1;
    for (int p = 0; p < n; p++) if (bdeg[p] != 253) degok = 0;
    printf("STRUCT point_degree 253 %s\n", degok ? "OK" : "FAIL");
    if (!degok) ok = 0;

    /* lambda_t: every t-subset lies in a constant number of blocks */
    for (int t = 1; t <= 5; t++) {
        long long expect = (long long)nblk * binom[8][t] / binom[24][t];
        int sz = (int)binom[24][t];
        int *cnt = (int *)calloc((size_t)sz, sizeof(int));
        for (int c = 0; c < nblk; c++) {
            uint32_t bm = bmask[c];
            for (uint32_t sub = bm; sub; sub = (sub - 1) & bm) {
                if (__builtin_popcount(sub) != t) continue;
                int v[5], q = 0;
                uint32_t x = sub;
                while (x) { v[q++] = __builtin_ctz(x); x &= x - 1; }
                /* v[] is increasing */
                long long r = 0;
                for (int i = 0; i < t; i++) r += binom[v[i]][i + 1];
                cnt[r]++;
            }
        }
        int good = 1;
        for (int i = 0; i < sz; i++) if (cnt[i] != expect) { good = 0; break; }
        printf("STRUCT lambda_%d %lld %s (subsets=%d)\n", t, expect, good ? "OK" : "FAIL", sz);
        if (!good) ok = 0;
        free(cnt);
    }

    /* pairwise octad intersections: W_24 has 0, 2 or 4 */
    long long hist[9];
    memset(hist, 0, sizeof(hist));
    int interok = 1;
    for (int a = 0; a < nblk; a++)
        for (int c = a + 1; c < nblk; c++) {
            int is = __builtin_popcount(bmask[a] & bmask[c]);
            if (is > 8) is = 8;
            hist[is]++;
            if (is != 0 && is != 2 && is != 4) interok = 0;
        }
    printf("STRUCT intersections_even_le4 %s", interok ? "OK" : "FAIL");
    for (int i = 0; i <= 8; i++) if (hist[i]) printf(" [%d]=%lld", i, hist[i]);
    printf("\n");
    if (!interok) ok = 0;

    printf("STRUCT overall %s\n", ok ? "OK" : "FAIL");
    return ok ? 0 : 1;
}

/* ------------------------------------------------------------------ */
/* safe-position DFS                                                   */
/* ------------------------------------------------------------------ */

static inline void allow_remove(int p) {
    int i = apos[p];
    int last = allowed[--nallowed];
    allowed[i] = last;
    apos[last] = i;
}
static inline void allow_add(int p) {
    apos[p] = nallowed;
    allowed[nallowed++] = p;
}

static void addp(int p) {
    inS[p] = 1;
    allow_remove(p);
    for (int t = 0; t < bdeg[p]; t++) {
        int c = blist[p][t];
        if (++cntB[c] == s_cap) {
            uint32_t m = bmask[c];
            while (m) {
                int q = __builtin_ctz(m);
                m &= m - 1;
                if (!inS[q] && blk[q]++ == 0) allow_remove(q);
            }
        }
    }
}

static void remp(int p) {
    for (int t = 0; t < bdeg[p]; t++) {
        int c = blist[p][t];
        if (cntB[c] == s_cap) {
            uint32_t m = bmask[c];
            while (m) {
                int q = __builtin_ctz(m);
                m &= m - 1;
                if (!inS[q] && --blk[q] == 0) allow_add(q);
            }
        }
        cntB[c]--;
    }
    inS[p] = 0;
    if (blk[p] == 0) allow_add(p);
}

static void dfs(int size, uint32_t mask, int last) {
    if ((bcount[size] & 0xFFFF) == 0) {
        bucket[size] = (uint32_t *)realloc(bucket[size],
                         (size_t)(bcount[size] + 65536) * sizeof(uint32_t));
        if (!bucket[size]) { fprintf(stderr, "out of memory\n"); exit(1); }
    }
    bucket[size][bcount[size]++] = mask;

    int cand[MAXN];
    int nc = nallowed;
    memcpy(cand, allowed, (size_t)nc * sizeof(int));
    for (int j = 0; j < nc; j++) {
        int p = cand[j];
        if (p <= last || inS[p] || blk[p] > 0) continue;
        addp(p);
        dfs(size + 1, mask | (1u << p), p);
        remp(p);
    }
}

/* ------------------------------------------------------------------ */
/* Grundy DP                                                           */
/* ------------------------------------------------------------------ */

static int run(const char *path, int sarg, const char *probepath) {
    init_binom();
    if (!parse_board(path)) return 1;
    s_cap = sarg;
    if (s_cap < 1 || s_cap > n) { fprintf(stderr, "bad s\n"); return 1; }

    nallowed = n;
    for (int i = 0; i < n; i++) { allowed[i] = i; apos[i] = i; }
    gval = (unsigned char *)malloc((size_t)1 << n);
    if (!gval) { fprintf(stderr, "out of memory (gval)\n"); return 1; }
    memset(gval, 0xFF, (size_t)1 << n);

    dfs(0, 0u, -1);

    long long total = 0;
    int maxk = 0;
    for (int k = 0; k <= n; k++) {
        total += bcount[k];
        if (bcount[k]) maxk = k;
    }
    printf("POINTS %d\nCIRCLES %d\nSAFE %lld\nMAXK %d\n", n, nblk, total, maxk);

    uint32_t full = (n == 32) ? 0xFFFFFFFFu : (((uint32_t)1 << n) - 1u);
    for (int size = maxk; size >= 0; size--) {
        for (long long i = 0; i < bcount[size]; i++) {
            uint32_t mask = bucket[size][i];

            /* a point may be added iff no block already carries s_cap of S */
            uint32_t illegal = 0;
            for (int c = 0; c < nblk; c++)
                if (__builtin_popcount(mask & bmask[c]) == s_cap)
                    illegal |= bmask[c];

            uint64_t seen = 0;
            int nmoves = 0;
            uint32_t rem = full & ~mask;
            while (rem) {
                int p = __builtin_ctz(rem);
                rem &= rem - 1;
                if ((illegal >> p) & 1u) continue;
                unsigned char v = gval[mask | ((uint32_t)1 << p)];
                if (v == 0xFF) {
                    fprintf(stderr, "missing child size=%d mask=%u p=%d\n",
                            size, mask, p);
                    return 1;
                }
                if (v < 64) seen |= (uint64_t)1 << v;
                nmoves++;
            }
            int g = 0;
            while (g < 64 && ((seen >> g) & 1ULL)) g++;
            gval[mask] = (unsigned char)g;
            gsize[size][g]++;
            if (g == 0) g0count[size]++;
            if (nmoves == 0) maximal[size]++;
            ghist[g]++;
        }
    }

    for (int k = 0; k <= maxk; k++)
        if (bcount[k])
            printf("SIZE %d %lld %lld %lld\n", k, bcount[k], maximal[k], g0count[k]);
    for (int g = 0; g < 64; g++)
        if (ghist[g]) printf("GRUNDY %d %lld\n", g, ghist[g]);
    for (int k = 0; k <= maxk; k++)
        for (int g = 0; g < 64; g++)
            if (gsize[k][g]) printf("GSIZE %d %d %lld\n", k, g, gsize[k][g]);

    if (probepath) {
        FILE *pf = fopen(probepath, "r");
        if (!pf) { perror(probepath); return 1; }
        long long cnt;
        if (fscanf(pf, "%lld", &cnt) != 1) { fprintf(stderr, "bad probe file\n"); return 1; }
        for (long long z = 0; z < cnt; z++) {
            unsigned long long mm;
            if (fscanf(pf, "%llu", &mm) != 1) { fprintf(stderr, "short probe file\n"); return 1; }
            uint32_t mask = (uint32_t)mm;
            if (gval[mask] == 0xFF) {
                fprintf(stderr, "probe mask=%u is not a computed safe position "
                        "(size=%d, s=%d)\n", mask, __builtin_popcount(mask), s_cap);
                return 1;
            }
            printf("PROBE %llu %d\n", mm, (int)gval[mask]);
        }
        fclose(pf);
    }
    return 0;
}

int main(int argc, char **argv) {
    if (argc >= 3 && strcmp(argv[1], "--structure") == 0)
        return structure(argv[2]);
    if (argc < 3) {
        fprintf(stderr, "usage: %s board.txt s [probes.txt]\n", argv[0]);
        fprintf(stderr, "       %s --structure board.txt\n", argv[0]);
        return 2;
    }
    return run(argv[1], atoi(argv[2]), argc > 3 ? argv[3] : NULL);
}
