/* Exhaustive Grundy DP of the W_22 s=5 kyouen game, focused dump for the
 * k=10 G=3 layer identification (experiment w22-s5-k10-g3-layer-20261128).
 *
 * Same game rules and same strict bottom-up DP as
 * research/experiments/w22-s5-layer-structure-20261128/scripts/grundy_dp.c
 * (the implementation that reproduced K1341's published artifact exactly):
 *   board: board_w22.txt (n=22, 77 hexads of the 3-(22,6,1) Witt design),
 *   position = point set containing no full hexad ("safe", "cap"),
 *   move = add one point keeping the position safe; normal play;
 *   grundy(S) = mex { grundy(S + p) : p legal }.
 * Method: pass 1 marks safe masks over all 2^22, pass 2 runs the DP from
 * size 15 down to 0 (Gosper enumeration, children read from the g[] array,
 * no recursion, no hash tables).
 *
 * Outputs (output/):
 *   stats_grundy10.txt   SAFE/ROOT/SIZE/GRUNDY/GSIZE rows, same format as
 *                        K1341's published stats_w22_s5.txt (for diff)
 *   masks_g0_k10.txt     masks of safe 10-caps with G=0 (one per line)
 *   masks_g1_k10.txt     masks of safe 10-caps with G=1
 *   masks_g3_k10.txt     masks of safe 10-caps with G=3 (the 73,920 layer)
 *   grundy.bin           uint8[2^22] Grundy per mask, 0xFF = unsafe
 *                        (regenerable input for g3_invariants.c; deleted
 *                        before commit, see README)
 *
 * Build: gcc -O2 -o scripts/grundy_dp10.exe scripts/grundy_dp10.c
 * Run (from the experiment dir):
 *   ./scripts/grundy_dp10.exe data/board_w22.txt
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int n = 22, nb;
static uint32_t blocks[256];
static int pcnt[32][256], npc[32];
static uint32_t allmask;

static uint8_t *g;
static uint8_t *term;

static long long cnt_by_k[32], maximal_by_k[32], g0_by_k[32];
static long long ghist[32];
static long long gsize[32][32];

/* enumerate all masks of popcount k in increasing order, call f(m) */
static void foreach_k(int k, void (*f)(uint32_t)) {
    if (k == 0) { f(0); return; }
    uint32_t m = (1u << k) - 1;
    while ((m & (1u << n)) == 0) {
        f(m);
        uint32_t c = m & -m, r = m + c;
        if (r == 0) break;
        m = r | (((r ^ m) >> 2) / c);
    }
}

static void process(uint32_t m) {
    if (g[m] == 0xFF) return;              /* unsafe */
    uint64_t seen = 0;
    int nmoves = 0;
    for (int p = 0; p < n; p++) {
        if (m & (1u << p)) continue;
        int legal = 1;
        for (int i = 0; i < npc[p]; i++)
            if (__builtin_popcount(m & blocks[pcnt[p][i]]) >= 5) { legal = 0; break; }
        if (!legal) continue;
        uint32_t child = m | (1u << p);
        int cg = g[child];
        if (cg > 31) { fprintf(stderr, "FATAL child %u uncomputed\n", child); exit(3); }
        seen |= 1ull << cg;
        nmoves++;
    }
    int mex = 0;
    while (seen & (1ull << mex)) mex++;
    g[m] = (uint8_t)mex;
    int k = __builtin_popcount(m);
    cnt_by_k[k]++;
    ghist[mex]++;
    gsize[k][mex]++;
    if (nmoves == 0) { term[m] = 1; maximal_by_k[k]++; }
    if (mex == 0) g0_by_k[k]++;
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
    for (int k = 15; k >= 0; k--) foreach_k(k, process);
    fprintf(stderr, "DP done\n");

    printf("SAFE %lld\nROOT %d 0\n", safe_total, g[0]);
    for (int k = 0; k <= 15; k++)
        if (cnt_by_k[k])
            printf("SIZE %d %lld %lld %lld\n", k, cnt_by_k[k], maximal_by_k[k], g0_by_k[k]);
    for (int v = 0; v < 32; v++)
        if (ghist[v]) printf("GRUNDY %d %lld\n", v, ghist[v]);
    for (int k = 0; k <= 15; k++)
        for (int v = 0; v < 32; v++)
            if (gsize[k][v]) printf("GSIZE %d %d %lld\n", k, v, gsize[k][v]);

    /* k=10 cap masks grouped by G value */
    long long n10[32] = {0};
    FILE *f0 = fopen("output/masks_g0_k10.txt", "wb");
    FILE *f1 = fopen("output/masks_g1_k10.txt", "wb");
    FILE *f3 = fopen("output/masks_g3_k10.txt", "wb");
    if (!f0 || !f1 || !f3) { perror("masks out"); return 2; }
    uint32_t m = (1u << 10) - 1;
    while ((m & (1u << n)) == 0) {
        if (g[m] != 0xFF) {
            n10[g[m]]++;
            if (g[m] == 0) fprintf(f0, "%u\n", m);
            else if (g[m] == 1) fprintf(f1, "%u\n", m);
            else if (g[m] == 3) fprintf(f3, "%u\n", m);
            else fprintf(stderr, "FATAL k=10 G=%d\n", g[m]), exit(4);
        }
        uint32_t c = m & -m, r = m + c;
        if (r == 0) break;
        m = r | (((r ^ m) >> 2) / c);
    }
    fclose(f0); fclose(f1); fclose(f3);
    fprintf(stderr, "k=10 caps: G0=%lld G1=%lld G3=%lld\n", n10[0], n10[1], n10[3]);

    FILE *fg = fopen("output/grundy.bin", "wb");
    fwrite(g, 1, 1ull << n, fg); fclose(fg);
    return 0;
}
