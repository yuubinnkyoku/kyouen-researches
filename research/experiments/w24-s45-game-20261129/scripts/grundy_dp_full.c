/* Full exhaustive Grundy DP of an s-parameter kyouen game over all 2^n masks.
 *
 * Generic port of grundy_dp_s4.c (K1381, W_22 s=4) to arbitrary board / s / n.
 * Used for the design-parity census of 2026-11-29:
 *   W_22 s=2, W_22 s=3 (2^22 masks) and W_24 s=6 (2^24 masks).
 *
 * Board file: "n b" header, then per block "len p1 .. plen" (board_w22.txt /
 * board_w24.txt of design-kyouen-witt-20261125).  A position is a point set
 * meeting every block in at most s points; a move adds one point keeping that
 * property; normal play, grundy(S) = mex { grundy(S+p) : legal p }.
 *
 * Method (identical architecture to grundy_dp_s4.c, K1381):
 *   pass 1  scan all 2^n masks, mark safe (no block meets the mask in >= s+1
 *           points);
 *   pass 2  for k = maxk down to 0, enumerate every mask of popcount k
 *           (Gosper's hack), and for each safe mask take the mex over the
 *           children's Grundy values read directly from the g[] array.
 * A move p is illegal iff some block through p already meets m in >= s
 * points (adding p would make s+1).  Strict bottom-up DP, no recursion,
 * no hash tables.  Children of a safe mask reached by a legal move are safe
 * and have larger popcount, hence are already computed.
 *
 * Single-threaded (shared-machine load cap: max 4 workers).
 *
 * Outputs (with -o prefix, default "out"):
 *   <prefix>_stats.txt    SAFE/ROOT/SIZE/GRUNDY/GSIZE rows (same format as
 *                         the published stats files of K1341/K1381)
 *   <prefix>_maxcaps.txt  all terminal (maximal) cap masks: "size mask"
 *   <prefix>_grundy.bin   uint8[2^n]: Grundy value per mask, 0xFF = unsafe
 *   <prefix>_term.bin     uint8[2^n]: 1 = terminal (maximal cap)
 *
 * Build: gcc -O2 -o grundy_dp_full grundy_dp_full.c
 * Run:   ./grundy_dp_full board_w22.txt 2 2 out_w22_s2
 *        ./grundy_dp_full board_w22.txt 3 7 out_w22_s3
 *        ./grundy_dp_full board_w24.txt 6 12 out_w24_s6
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int n, nb, s_cap, maxk;
static uint32_t blocks[1024];
static int pcnt[32][1024], npc[32];      /* blocks through each point */
static uint32_t allmask;

static uint8_t *g;        /* grundy per mask, 0xFF unsafe, 0xFE safe-unprocessed */
static uint8_t *term;     /* terminal flag per mask */

static long long cnt_by_k[32], maximal_by_k[32], g0_by_k[32];
static long long ghist[32];
static long long gsize[32][32];

/* enumerate all masks of popcount k in increasing order, call f(m) */
static void foreach_k(int k, void (*f)(uint32_t)) {
    if (k == 0) { f(0); return; }
    uint32_t m = (1u << k) - 1;
    uint32_t lim = allmask;
    while (m <= lim && (m & (1u << n)) == 0) {
        f(m);
        /* Gosper step */
        uint32_t c = m & -m, r = m + c;
        if (r == 0) break;
        m = r | (((r ^ m) >> 2) / c);
    }
}

static void process(uint32_t m) {
    if (g[m] == 0xFF) return;          /* unsafe */
    /* legal moves: p outside m with no block B, p in B, |m cap B| >= s_cap */
    uint64_t seen = 0;
    int nmoves = 0;
    for (int p = 0; p < n; p++) {
        if (m & (1u << p)) continue;
        int legal = 1;
        for (int i = 0; i < npc[p]; i++) {
            int b = pcnt[p][i];
            /* adding p makes |S cap B| = |m cap B| + 1; illegal if >= s_cap + 1 */
            if (__builtin_popcount(m & blocks[b]) >= s_cap) { legal = 0; break; }
        }
        if (!legal) continue;
        uint32_t child = m | (1u << p);
        int cg = g[child];
        if (cg > 31) { fprintf(stderr, "FATAL child %u unsafe/uncomputed\n", child); exit(3); }
        seen |= 1ull << cg;
        nmoves++;
    }
    int mex = 0;
    while (seen & (1ull << mex)) mex++;
    g[m] = (uint8_t)mex;
    cnt_by_k[__builtin_popcount(m)]++;
    ghist[mex]++;
    gsize[__builtin_popcount(m)][mex]++;
    if (nmoves == 0) { term[m] = 1; maximal_by_k[__builtin_popcount(m)]++; }
    if (mex == 0) g0_by_k[__builtin_popcount(m)]++;
}

int main(int argc, char **argv) {
    if (argc < 5) {
        fprintf(stderr, "usage: %s board.txt s maxk [outprefix]\n", argv[0]);
        return 2;
    }
    FILE *f = fopen(argv[1], "r");
    if (!f) { perror("board"); return 2; }
    if (fscanf(f, "%d %d", &n, &nb) != 2) return 2;
    for (int i = 0; i < nb; i++) {
        int k, p; if (fscanf(f, "%d", &k) != 1) return 2;
        uint32_t m = 0;
        for (int j = 0; j < k; j++) { fscanf(f, "%d", &p); m |= 1u << p; }
        blocks[i] = m;
    }
    fclose(f);
    s_cap = atoi(argv[2]);
    maxk = atoi(argv[3]);
    const char *prefix = argc > 4 ? argv[4] : "out";
    if (n > 30 || s_cap < 1 || maxk < 0 || maxk > n) { fprintf(stderr, "bad args\n"); return 2; }
    memset(npc, 0, sizeof npc);
    for (int i = 0; i < nb; i++)
        for (int p = 0; p < n; p++)
            if (blocks[i] & (1u << p)) pcnt[p][npc[p]++] = i;
    allmask = (1u << n) - 1;

    g = malloc(1ull << n);
    term = calloc(1ull << n, 1);
    if (!g || !term) { fprintf(stderr, "OOM\n"); return 2; }
    memset(g, 0xFF, 1ull << n);

    /* pass 1: safety = no block meets the mask in s_cap + 1 or more points */
    long long safe_total = 0;
    for (uint32_t m = 0; m <= allmask; m++) {
        int ok = 1;
        for (int i = 0; i < nb; i++)
            if (__builtin_popcount(m & blocks[i]) > s_cap) { ok = 0; break; }
        if (ok) { g[m] = 0xFE; safe_total++; }   /* 0xFE = safe, unprocessed */
    }
    fprintf(stderr, "safe %lld\n", safe_total);

    /* pass 2: strict DP from size maxk down to 0 */
    for (int k = maxk; k >= 0; k--) foreach_k(k, process);
    fprintf(stderr, "DP done\n");

    /* root */
    char path[512];
    snprintf(path, sizeof path, "%s_stats.txt", prefix);
    FILE *fs = fopen(path, "w");
    fprintf(fs, "SAFE %lld\nROOT %d 0\n", safe_total, g[0]);
    for (int k = 0; k <= maxk; k++)
        if (cnt_by_k[k])
            fprintf(fs, "SIZE %d %lld %lld %lld\n", k, cnt_by_k[k], maximal_by_k[k], g0_by_k[k]);
    for (int v = 0; v < 32; v++)
        if (ghist[v]) fprintf(fs, "GRUNDY %d %lld\n", v, ghist[v]);
    for (int k = 0; k <= maxk; k++)
        for (int v = 0; v < 32; v++)
            if (gsize[k][v]) fprintf(fs, "GSIZE %d %d %lld\n", k, v, gsize[k][v]);
    fclose(fs);

    /* terminal caps file */
    snprintf(path, sizeof path, "%s_maxcaps.txt", prefix);
    FILE *ft = fopen(path, "w");
    long long nterm = 0;
    for (uint32_t m = 0; m <= allmask; m++)
        if (term[m]) { fprintf(ft, "%d %u\n", __builtin_popcount(m), m); nterm++; }
    fclose(ft);
    fprintf(stderr, "terminal caps %lld\n", nterm);

    /* raw arrays */
    snprintf(path, sizeof path, "%s_grundy.bin", prefix);
    FILE *fg = fopen(path, "wb");
    fwrite(g, 1, 1ull << n, fg); fclose(fg);
    snprintf(path, sizeof path, "%s_term.bin", prefix);
    FILE *fq = fopen(path, "wb");
    fwrite(term, 1, 1ull << n, fq); fclose(fq);
    return 0;
}
