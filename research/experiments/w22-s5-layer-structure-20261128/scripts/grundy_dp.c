/* Full exhaustive Grundy DP of the W_22 s=5 kyouen game over all 2^22 masks.
 *
 * Board: board_w22.txt (n=22, 77 hexads of the 3-(22,6,1) Witt design).
 * s=5 game: a position is a point set meeting every hexad in at most 5 points
 * (equivalently: containing no full hexad); a move adds one point keeping that
 * property; normal play, grundy(S) = mex { grundy(S+p) : legal p }.
 *
 * Method (different from the published grundy_s_stats.c DFS+hash-map engine):
 *   pass 1  scan all 2^22 masks, mark safe (no hexad fully contained);
 *   pass 2  for k = 15 down to 0, enumerate every mask of popcount k
 *           (Gosper's hack), and for each safe mask take the mex over the
 *           children's Grundy values read directly from the g[] array.
 * This is a strict bottom-up DP with no recursion and no hash tables.
 *
 * Outputs (output/):
 *   stats.txt      SAFE/ROOT/SIZE/GRUNDY/GSIZE rows (same format as the
 *                  published stats_w22_s5.txt of K1341, for direct diff)
 *   maxcaps.txt    all terminal (maximal) cap masks, one per line: "size mask"
 *   grundy.bin     uint8[2^22]: Grundy value per mask, 0xFF = unsafe
 *   term.bin       uint8[2^22]: 1 = terminal (maximal cap), 0 = non-terminal or unsafe
 *
 * Build: gcc -O2 -o grundy_dp grundy_dp.c
 * Run:   ./grundy_dp ../../design-kyouen-witt-20261125/output/board_w22.txt
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int n = 22, nb;
static uint32_t blocks[256];
static int pcnt[32][256], npc[32];      /* hexads through each point */
static uint32_t allmask;

static uint8_t *g;        /* grundy per mask, 0xFF unsafe */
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

static uint32_t cur;

static void process(uint32_t m) {
    cur = m;
    if (g[m] == 0xFF) return;          /* unsafe */
    /* legal moves: p outside m with no hexad H, p in H, H\{p} subset of m */
    uint64_t seen = 0;
    int nmoves = 0;
    for (int p = 0; p < n; p++) {
        if (m & (1u << p)) continue;
        int legal = 1;
        for (int i = 0; i < npc[p]; i++) {
            int b = pcnt[p][i];
            /* H = blocks[b]; need H \ {p} subset of m, i.e. popcount(m & H) >= 5 */
            if (__builtin_popcount(m & blocks[b]) >= 5) { legal = 0; break; }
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
    memset(npc, 0, sizeof npc);
    for (int i = 0; i < nb; i++)
        for (int p = 0; p < n; p++)
            if (blocks[i] & (1u << p)) pcnt[p][npc[p]++] = i;
    allmask = (1u << n) - 1;

    g = malloc(1ull << n);
    term = calloc(1ull << n, 1);
    if (!g || !term) { fprintf(stderr, "OOM\n"); return 2; }
    memset(g, 0xFF, 1ull << n);

    /* pass 1: safety = no hexad fully contained */
    long long safe_total = 0;
    for (uint32_t m = 0; m <= allmask; m++) {
        int ok = 1;
        for (int i = 0; i < nb; i++)
            if ((m & blocks[i]) == blocks[i]) { ok = 0; break; }
        if (ok) { g[m] = 0xFE; safe_total++; }   /* 0xFE = safe, unprocessed */
    }
    fprintf(stderr, "safe %lld\n", safe_total);

    /* pass 2: strict DP from size 15 down to 0 */
    int maxk = 15;
    for (int k = maxk; k >= 0; k--) foreach_k(k, process);
    fprintf(stderr, "DP done\n");

    /* root */
    printf("SAFE %lld\nROOT %d 0\n", safe_total, g[0]);
    for (int k = 0; k <= maxk; k++)
        if (cnt_by_k[k])
            printf("SIZE %d %lld %lld %lld\n", k, cnt_by_k[k], maximal_by_k[k], g0_by_k[k]);
    for (int v = 0; v < 32; v++)
        if (ghist[v]) printf("GRUNDY %d %lld\n", v, ghist[v]);
    for (int k = 0; k <= maxk; k++)
        for (int v = 0; v < 32; v++)
            if (gsize[k][v]) printf("GSIZE %d %d %lld\n", k, v, gsize[k][v]);

    /* terminal caps file */
    FILE *ft = fopen("output/maxcaps.txt", "w");
    long long nterm = 0;
    for (uint32_t m = 0; m <= allmask; m++)
        if (term[m]) { fprintf(ft, "%d %u\n", __builtin_popcount(m), m); nterm++; }
    fclose(ft);
    fprintf(stderr, "terminal caps %lld\n", nterm);

    /* raw arrays */
    FILE *fg = fopen("output/grundy.bin", "wb");
    fwrite(g, 1, 1ull << n, fg); fclose(fg);
    FILE *fq = fopen("output/term.bin", "wb");
    fwrite(term, 1, 1ull << n, fq); fclose(fq);
    return 0;
}
