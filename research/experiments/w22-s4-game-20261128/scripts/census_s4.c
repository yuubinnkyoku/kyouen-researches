/* Layer census of the W_22 s=4 game, from the grundy_dp_s4 outputs.
 *
 * Inputs (output/): grundy.bin (uint8[2^22], 0xFF unsafe), term.bin
 * (uint8[2^22] terminal flags).  Board: board_w22.txt (22 points, 77 hexads).
 *
 * Special families (hexad code recomputed here as in K1376's
 * families_census.c):
 *   W10 = the 616 weight-10 words of the [22,11] hexad code = exactly the
 *         terminal caps of size 10 of the s=4 game,
 *   T8  = the terminal caps of size 8 (61,050) = safe 8-sets contained in
 *         no W10 word.
 *
 * Census:
 *   1. per (k, G) class over all safe masks: size, w10-membership flag,
 *      terminal flag, child-G profile (order-insensitive), extension
 *      profile (t8, t10) = number of terminal 8-caps / W10 words
 *      containing the mask; single-profile check per class.
 *   2. W10 k-subset multiplicities: for each k, histogram of the number of
 *      W10 words containing a safe k-set, and the number of distinct
 *      W10 k-subsets.
 *   3. Identity checks: safe9 = W10 9-subsets (multiplicity 1 each),
 *      safe10 = W10 words, maximal 8-caps = safe 8-sets with w10cnt 0,
 *      non-maximal 8-sets = W10 8-subsets, terminal flags vs move counts,
 *      G = k mod 2 everywhere.
 *
 * Outputs (output/): layers_raw.json, w10_membership.json
 *
 * Build: gcc -O2 -o census_s4 census_s4.c
 * Run:   ./census_s4 board_w22.txt
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int n = 22, nb;
static uint32_t blocks[256];
static int pcnt[32][256], npc[32];
static uint32_t allmask;

static uint8_t *g, *term;
static uint32_t *t8cnt, *w10cnt;   /* containment counters per mask */

static long long safe_by_k[32];
static long long klass[16][8];              /* (k, G) -> count */
static long long klass_w10[16][8][2];       /* (k, G, w10cnt>0) -> count */
static long long klass_term[16][8][2];      /* (k, G, terminal) -> count */
static long long klass_child[16][8][16];    /* (k, G) -> child-G/move totals */
static long long klass_ext[16][8][4][3];    /* (k, G, t8 bucket, t10 bucket) */

static long long mult_hist[16][1024];       /* k -> histogram of w10cnt value */
static long long distinct_w10sub[16];       /* k -> # masks with w10cnt > 0 */

/* per (k,G) distinct child-G profiles: key = cnt(G0)*32 + cnt(G1) (counts <= 22) */
#define MAXPROF 64
static uint64_t prof_key[16][8][MAXPROF];
static long long prof_cnt[16][8][MAXPROF];
static int prof_n[16][8];
/* extension profiles: exact (t8 capped at 511, t10 bucketed 0/1/>1) counts */
#define EXTSPACE 1536
static long long ext_pairs[16][8][EXTSPACE];

static int nmoves4(uint32_t m) {
    int nm = 0;
    for (int p = 0; p < n; p++) {
        if (m & (1u << p)) continue;
        int bad = 0;
        for (int i = 0; i < npc[p]; i++)
            if (__builtin_popcount(m & blocks[pcnt[p][i]]) >= 4) { bad = 1; break; }
        if (!bad) nm++;
    }
    return nm;
}

static void foreach_k(int k, void (*f)(uint32_t)) {
    if (k == 0) { f(0); return; }
    uint32_t m = (1u << k) - 1;
    while ((m & (1u << n)) == 0) {
        f(m);
        uint32_t c = m & -m, r = m + c;
        if (r == 0 || (r & (1u << n))) break;
        m = r | (((r ^ m) >> 2) / c);
    }
}

/* enumerate all submasks of m (including m itself and 0), run body */
#define FOREACH_SUB(m, body) \
    for (uint32_t sub = (m); ; sub = (sub - 1) & (m)) { body; if (!sub) break; }

static long long n_t8, n_w10;
static uint32_t *t8list, *w10list;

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

    /* load DP outputs */
    g = malloc(1ull << n); term = malloc(1ull << n);
    t8cnt = calloc(1ull << n, 4); w10cnt = calloc(1ull << n, 4);
    if (!g || !term || !t8cnt || !w10cnt) { fprintf(stderr, "OOM\n"); return 2; }
    FILE *fg = fopen("output/grundy.bin", "rb");
    FILE *fq = fopen("output/term.bin", "rb");
    if (!fg || !fq) { fprintf(stderr, "missing DP outputs\n"); return 2; }
    if (fread(g, 1, 1ull << n, fg) != (1ull << n)) { fprintf(stderr, "short read g\n"); return 2; }
    if (fread(term, 1, 1ull << n, fq) != (1ull << n)) { fprintf(stderr, "short read term\n"); return 2; }
    fclose(fg); fclose(fq);

    /* hexad code span -> W10 words */
    uint32_t piv[32]; memset(piv, 0, sizeof piv);
    for (int i = 0; i < nb; i++) {
        uint32_t x = blocks[i];
        while (x) { int hb = 31 - __builtin_clz(x); if (piv[hb]) x ^= piv[hb]; else { piv[hb] = x; break; } }
    }
    uint32_t basis[32]; int nbasis = 0;
    for (int i = 0; i < 32; i++) if (piv[i]) basis[nbasis++] = piv[i];
    int nspan = 1 << nbasis;
    fprintf(stderr, "hexad code rank %d -> %d words\n", nbasis, nspan);
    long long wdist[32]; memset(wdist, 0, sizeof wdist);
    w10list = malloc((size_t)nspan * 4); n_w10 = 0;
    for (int v = 0; v < nspan; v++) {
        uint32_t x = 0;
        for (int i = 0; i < nbasis; i++) if ((v >> i) & 1) x ^= basis[i];
        int w = __builtin_popcount(x);
        wdist[w]++;
        if (w == 10) w10list[n_w10++] = x;
    }
    fprintf(stderr, "code weight distribution:");
    for (int w = 0; w <= n; w++) if (wdist[w]) fprintf(stderr, " %d:%lld", w, wdist[w]);
    fprintf(stderr, "\nW10 words %lld\n", n_w10);

    /* terminal caps from term.bin (expect only sizes 8 and 10) */
    t8list = malloc(70000 * 4); n_t8 = 0;
    long long nterm_tot = 0;
    for (uint32_t m = 0; m <= allmask; m++)
        if (term[m]) {
            nterm_tot++;
            if (__builtin_popcount(m) == 8) t8list[n_t8++] = m;
        }
    fprintf(stderr, "terminal caps %lld (size 8: %lld)\n", nterm_tot, n_t8);

    /* containment counters */
    for (long long i = 0; i < n_t8; i++) FOREACH_SUB(t8list[i], t8cnt[sub]++);
    for (long long i = 0; i < n_w10; i++) FOREACH_SUB(w10list[i], w10cnt[sub]++);
    fprintf(stderr, "containment counters done\n");

    /* main census over all masks */
    long long checks_fail = 0;
    for (uint32_t m = 0; m <= allmask; m++) {
        if (g[m] == 0xFF) continue;
        int k = __builtin_popcount(m);
        safe_by_k[k]++;
        int G = g[m];
        if (G < 0 || G > 1) { fprintf(stderr, "FATAL G=%d at mask %u\n", G, m); return 3; }
        klass[k][G]++;
        int w = w10cnt[m] > 0, t = term[m];
        klass_w10[k][G][w]++;
        klass_term[k][G][t]++;
        long long kexp = w10cnt[m];
        if (kexp < 1024) mult_hist[k][kexp]++; else { fprintf(stderr, "FATAL mult overflow\n"); return 3; }
        if (kexp > 0) distinct_w10sub[k]++;

        /* child G profile (independently recomputed moves, cross-checked
         * against term.bin) */
        long long cg0 = 0, cg1 = 0;
        int nmv = 0;
        for (int p = 0; p < n; p++) {
            if (m & (1u << p)) continue;
            int bad = 0;
            for (int i = 0; i < npc[p]; i++)
                if (__builtin_popcount(m & blocks[pcnt[p][i]]) >= 4) { bad = 1; break; }
            if (bad) continue;
            uint32_t ch = m | (1u << p);
            int cG = g[ch];
            if (cG == 0) cg0++; else if (cG == 1) cg1++; else { fprintf(stderr, "FATAL child G\n"); return 3; }
            nmv++;
        }
        if ((t == 1) != (nmv == 0)) { checks_fail++; fprintf(stderr, "FATAL term/move mismatch at %u\n", m); }
        if (cg0 > 23 || cg1 > 23) { fprintf(stderr, "FATAL child count overflow\n"); return 3; }
        uint64_t key = (uint64_t)cg0 * 32 + cg1;
        int found = -1;
        for (int i = 0; i < prof_n[k][G]; i++) if (prof_key[k][G][i] == key) { found = i; break; }
        if (found < 0) {
            if (prof_n[k][G] >= MAXPROF) { fprintf(stderr, "FATAL profile overflow\n"); return 3; }
            found = prof_n[k][G]++;
            prof_key[k][G][found] = key;
            prof_cnt[k][G][found] = 0;
        }
        prof_cnt[k][G][found]++;
        klass_child[k][G][0] += cg0;
        klass_child[k][G][1] += cg1;
        klass_child[k][G][2] += nmv;

        /* extension profile: exact (t8 capped at 511, t10 in {0,1,>1}) */
        long long a = t8cnt[m] > 511 ? 511 : t8cnt[m];
        long long b = w10cnt[m] > 1 ? 2 : w10cnt[m];
        long long idx = a * 3 + b;
        if (idx >= EXTSPACE) { fprintf(stderr, "FATAL ext idx\n"); return 3; }
        ext_pairs[k][G][idx]++;
        int tb = t8cnt[m] == 0 ? 0 : t8cnt[m] <= 5 ? 1 : t8cnt[m] <= 20 ? 2 : 3;
        klass_ext[k][G][tb][b]++;
    }

    /* identity checks */
    long long safe9 = safe_by_k[9], w9 = 0, w9m1 = 0;
    for (uint32_t m = 0; m <= allmask; m++) {
        if (g[m] == 0xFF || __builtin_popcount(m) != 9) continue;
        w9++;
        if (w10cnt[m] == 1) w9m1++; else checks_fail++;
    }
    if (!(w9 == safe9 && w9 == n_w10 * 10 && w9m1 == w9)) checks_fail++;
    long long safe10 = safe_by_k[10], w10c = 0;
    for (uint32_t m = 0; m <= allmask; m++) {
        if (g[m] == 0xFF || __builtin_popcount(m) != 10) continue;
        w10c++;
        if (!(w10cnt[m] == 1 && term[m])) checks_fail++;
    }
    if (!(w10c == safe10 && w10c == n_w10)) checks_fail++;
    long long max8 = 0, w8sub = 0, max8_bad = 0, w8sub_bad = 0;
    for (uint32_t m = 0; m <= allmask; m++) {
        if (g[m] == 0xFF || __builtin_popcount(m) != 8) continue;
        if (term[m]) { max8++; if (w10cnt[m] != 0) { checks_fail++; max8_bad++; } }
        else { w8sub++; if (w10cnt[m] <= 0) { checks_fail++; w8sub_bad++; } }
    }
    if (!(max8 == n_t8 && w8sub == n_w10 * 45 && max8 + w8sub == safe_by_k[8])) checks_fail++;
    for (int k = 0; k <= 10; k++) {
        int want = k % 2;
        if (klass[k][1 - want] != 0) checks_fail++;
    }
    long long safetot = 0; for (int k = 0; k <= 10; k++) safetot += safe_by_k[k];
    fprintf(stderr, "checks_fail %lld (max8 %lld, w8sub %lld, bad %lld/%lld)\n",
            checks_fail, max8, w8sub, max8_bad, w8sub_bad);

    /* ---- outputs ---- */
    FILE *fo = fopen("output/layers_raw.json", "w");
    fprintf(fo, "{\n \"board\": \"%s\",\n", argv[1]);
    fprintf(fo, " \"safe_total\": %lld,\n \"safe_by_size\": {", safetot);
    for (int k = 0, first = 1; k <= 10; k++) if (safe_by_k[k]) { fprintf(fo, "%s\"%d\": %lld", first ? "" : ", ", k, safe_by_k[k]); first = 0; }
    fprintf(fo, "},\n");
    { long long g0 = 0, g1 = 0; for (int k = 0; k <= 10; k++) { g0 += klass[k][0]; g1 += klass[k][1]; }
      fprintf(fo, " \"grundy_histogram\": {\"0\": %lld, \"1\": %lld},\n", g0, g1); }
    fprintf(fo, " \"classes\": [\n");
    for (int k = 0; k <= 10; k++) for (int v = 0; v < 2; v++) {
        if (!klass[k][v]) continue;
        fprintf(fo, "  {\"k\": %d, \"G\": %d, \"count\": %lld, \"with_w10\": %lld, \"terminal\": %lld,\n",
                k, v, klass[k][v], klass_w10[k][v][1], klass_term[k][v][1]);
        fprintf(fo, "   \"child_G_totals\": {\"G0\": %lld, \"G1\": %lld, \"moves\": %lld},\n",
                klass_child[k][v][0], klass_child[k][v][1], klass_child[k][v][2]);
        fprintf(fo, "   \"child_profiles\": [");
        for (int i = 0; i < prof_n[k][v]; i++)
            fprintf(fo, "%s{\"G0\": %llu, \"G1\": %llu, \"count\": %lld}", i ? ", " : "",
                    (unsigned long long)(prof_key[k][v][i] / 32), (unsigned long long)(prof_key[k][v][i] % 32), prof_cnt[k][v][i]);
        fprintf(fo, "],\n");
        fprintf(fo, "   \"ext_profiles\": [");
        { int printed = 0;
          for (long long idx = 0; idx < EXTSPACE; idx++) if (ext_pairs[k][v][idx])
              fprintf(fo, "%s{\"t8\": %lld, \"t10\": %lld, \"count\": %lld}", printed++ ? ", " : "",
                      idx / 3, idx % 3, ext_pairs[k][v][idx]); }
        fprintf(fo, "]},\n");
    }
    fprintf(fo, "  {\"k\": -1}\n ],\n");
    fprintf(fo, " \"ext_bucketed\": [");
    for (int k = 0; k <= 10; k++) for (int v = 0; v < 2; v++) {
        if (!klass[k][v]) continue;
        static const char *TB[4] = { "0", "1-5", "6-20", ">20" };
        static const char *TBN[3] = { "0", "1", ">1" };
        for (int tb = 0; tb < 4; tb++) for (int b = 0; b < 3; b++)
            if (klass_ext[k][v][tb][b])
                fprintf(fo, "{\"k\": %d, \"G\": %d, \"t8_bucket\": \"%s\", \"t10\": \"%s\", \"count\": %lld}, ",
                        k, v, TB[tb], TBN[b], klass_ext[k][v][tb][b]);
    }
    fprintf(fo, "{\"k\": -1}],\n");
    fprintf(fo, " \"checks_fail\": %lld,\n", checks_fail);
    fprintf(fo, " \"counts\": {\"terminal8\": %lld, \"w10\": %lld, \"w10_sub8_distinct\": %lld, \"w10_sub9_distinct\": %lld, \"maximal_total\": %lld}\n",
            n_t8, n_w10, distinct_w10sub[8], distinct_w10sub[9], nterm_tot);
    fprintf(fo, "}\n");
    fclose(fo);

    FILE *fm = fopen("output/w10_membership.json", "w");
    fprintf(fm, "{\n \"w10_words\": %lld,\n \"membership_hist\": {\n", n_w10);
    for (int k = 0; k <= 10; k++) {
        fprintf(fm, "  \"%d\": {", k);
        int first = 1;
        for (int c = 0; c < 1024; c++) if (mult_hist[k][c]) {
            fprintf(fm, "%s\"%d\": %lld", first ? "" : ", ", c, mult_hist[k][c]); first = 0;
        }
        if (distinct_w10sub[k]) fprintf(fm, "%s\"distinct_w10_subsets\": %lld", first ? "" : ", ", distinct_w10sub[k]);
        fprintf(fm, "}%s", k < 10 ? ",\n" : "\n");
    }
    fprintf(fm, " }\n}\n");
    fclose(fm);

    fprintf(stderr, "w10 subset membership by k:\n");
    for (int k = 0; k <= 10; k++) {
        fprintf(stderr, " k=%d:", k);
        for (int c = 0; c < 1024; c++) if (mult_hist[k][c]) fprintf(stderr, " %d:%lld", c, mult_hist[k][c]);
        fprintf(stderr, " | distinct %lld\n", distinct_w10sub[k]);
    }
    fprintf(stderr, "done\n");
    return 0;
}
