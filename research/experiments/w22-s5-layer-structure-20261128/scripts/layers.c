/* Layer-structure census of the W_22 s=5 game (analogue study of the
 * W_24 s=7 dodecad / maximal-13-cap decomposition, K1346/K1347/K1350).
 *
 * Inputs:
 *   board (argv[1]), output/grundy.bin, output/term.bin  (from grundy_dp)
 *   output/code_words_w{8,10,12,16}.txt                  (from families_census)
 *   output/maxcaps.txt, output/max4caps.txt, output/blocking7.txt
 *
 * What it computes
 * ----------------
 * 1. family markings over all 2^22 masks (saturating multiplicities):
 *    subW8/subW10/subW12/subW16  = # code words of that weight containing m
 *    supW8/supW10/supW12         = # code words of that weight contained in m
 *    subHept/supHept             = # blocking 7-sets (heptads) containing / inside m
 *    max4_8 flag                 = m is a maximal cap of the s=4 game of size 8
 * 2. sparse (k, G, family-flag-vector) combo histogram over all safe masks.
 * 3. mex mechanism: for every safe position (k, G): histogram of child
 *    (Grundy, terminal-size) values, total move count, terminal-child counts
 *    (t11,t12,t15), and the parent Grundy histogram (all k removals are legal).
 * 4. exact-layer checks: G=3@8 == W10 8-subsets, G=1@9 == W10 9-subsets,
 *    G=1@11 == 11-sets containing a W10 word, G=0@12 == terminal 12-caps,
 *    G0@10 == {W10 words} + {complements of terminal 12-caps}?, complement
 *    closure of G0@11, etc.
 * 5. family uniformity: (family, k, in-family) x G histograms, and per-member
 *    child/parent profiles (uniformity across members).
 * 6. containment: W10-in-T12/T11 incidence, W12/W8 in T12, heptads in T15
 *    (complement check), W12-vs-terminal checks.
 *
 * Build: gcc -O2 -o layers layers.c
 * Run:   ./layers ../design-kyouen-witt-20261125/output/board_w22.txt
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int n = 22, nb;
static uint32_t blocks[256];
static int pcnt[32][256], npc[32];
static uint32_t allmask;

static uint8_t *g, *term, *tsize;
static uint8_t *subW8, *subW10, *subW12, *subW16, *subHept;
static uint8_t *supW8, *supW10, *supW12, *supHept;
static uint8_t *max4_8, *compT12;
static uint8_t *isW10;   /* m is a weight-10 word */

#define SAT(x) ((x) < 255 ? (x) + 1 : 255)

static void mark_sub(uint8_t *arr, uint32_t W) {
    for (uint32_t s = W; s; s = (s - 1) & W) arr[s] = SAT(arr[s]);
    arr[0] = SAT(arr[0]);
}
static void mark_sup(uint8_t *arr, uint32_t W) {
    uint32_t C = allmask & ~W;
    for (uint32_t t = C;; t = (t - 1) & C) {
        arr[W | t] = SAT(arr[W | t]);
        if (!t) break;
    }
}

static uint32_t *load_words(const char *path, int *cnt) {
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); exit(2); }
    int cap = 1024, z = 0;
    uint32_t *v = malloc(cap * sizeof(uint32_t));
    char line[64];
    while (fgets(line, sizeof line, f)) {
        if (line[0] == '\n' || line[0] == '\r' || !line[0]) continue;
        if (z == cap) { cap *= 2; v = realloc(v, cap * sizeof(uint32_t)); }
        v[z++] = (uint32_t)strtoul(line, NULL, 10);
    }
    fclose(f);
    *cnt = z;
    return v;
}

/* ---- sparse hash ---- */
typedef struct { uint32_t *keys; long long *vals; size_t cap, used; } Map;
static void map_init(Map *m, size_t cap) {
    m->cap = cap; m->used = 0;
    m->keys = calloc(cap, sizeof(uint32_t));
    m->vals = calloc(cap, sizeof(long long));
}
static void map_add(Map *m, uint32_t key) {
    size_t h = (key * 2654435761u) & (m->cap - 1);
    while (m->keys[h] && m->keys[h] != key) h = (h + 1) & (m->cap - 1);
    if (!m->keys[h]) { m->keys[h] = key; m->used++; }
    m->vals[h]++;
}
typedef struct { uint32_t key; long long v; } Ent;
static int cmp_ent(const void *a, const void *b) {
    return ((const Ent *)a)->key < ((const Ent *)b)->key ? -1 :
           ((const Ent *)a)->key > ((const Ent *)b)->key ? 1 : 0;
}
static void map_dump(Map *m, FILE *fo, const char *name, int kshift, int gshift) {
    Ent *e = malloc(m->used * sizeof(Ent));
    size_t z = 0;
    for (size_t i = 0; i < m->cap; i++)
        if (m->keys[i]) { e[z].key = m->keys[i]; e[z].v = m->vals[i]; z++; }
    qsort(e, z, sizeof(Ent), cmp_ent);
    fprintf(fo, "  \"%s\": [\n", name);
    for (size_t i = 0; i < z; i++) {
        uint32_t key = e[i].key;
        int k = key >> kshift;
        int gs = (key >> gshift) & 3;
        uint32_t rest = key & ((1u << gshift) - 1);
        fprintf(fo, "    {\"k\": %d, \"G\": %d, \"rest\": %u, \"count\": %lld}%s\n",
                k, gs, rest, e[i].v, i + 1 < z ? "," : "");
    }
    fprintf(fo, "  ],\n");
    free(e);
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

    g = malloc(1ull << n); term = malloc(1ull << n);
    subW8 = calloc(1ull << n, 1); subW10 = calloc(1ull << n, 1);
    subW12 = calloc(1ull << n, 1); subW16 = calloc(1ull << n, 1);
    subHept = calloc(1ull << n, 1);
    supW8 = calloc(1ull << n, 1); supW10 = calloc(1ull << n, 1);
    supW12 = calloc(1ull << n, 1); supHept = calloc(1ull << n, 1);
    max4_8 = calloc(1ull << n, 1); compT12 = calloc(1ull << n, 1);
    isW10 = calloc(1ull << n, 1);
    tsize = calloc(1ull << n, 1);
    if (!g || !term || !subW8 || !subW10 || !subW12 || !subW16 || !subHept ||
        !supW8 || !supW10 || !supW12 || !supHept || !max4_8 || !compT12 || !isW10 || !tsize) {
        fprintf(stderr, "OOM\n"); return 2;
    }
    { FILE *fg = fopen("output/grundy.bin", "rb"); if (!fg) { perror("grundy.bin"); return 2; }
      fread(g, 1, 1ull << n, fg); fclose(fg); }
    { FILE *fg = fopen("output/term.bin", "rb"); if (!fg) { perror("term.bin"); return 2; }
      fread(term, 1, 1ull << n, fg); fclose(fg); }
    /* terminal size code: 1 = 11, 2 = 12, 3 = 15 */
    {
        int c11 = 0, c12 = 0, c15 = 0;
        for (uint32_t m = 0; m <= allmask; m++)
            if (term[m]) {
                int k = __builtin_popcount(m);
                if (k == 11) { tsize[m] = 1; c11++; }
                else if (k == 12) { tsize[m] = 2; c12++; }
                else if (k == 15) { tsize[m] = 3; c15++; }
                else { fprintf(stderr, "FATAL terminal size %d\n", k); return 3; }
            }
        fprintf(stderr, "terminals: T11 %d, T12 %d, T15 %d\n", c11, c12, c15);
    }

    int nw8, nw10, nw12, nw16, nhep, nm48;
    uint32_t *w8 = load_words("output/code_words_w8.txt", &nw8);
    uint32_t *w10 = load_words("output/code_words_w10.txt", &nw10);
    uint32_t *w12 = load_words("output/code_words_w12.txt", &nw12);
    uint32_t *w16 = load_words("output/code_words_w16.txt", &nw16);
    fprintf(stderr, "code words w8 %d, w10 %d, w12 %d, w16 %d\n", nw8, nw10, nw12, nw16);
    for (int i = 0; i < nw10; i++) isW10[w10[i]] = 1;
    for (int i = 0; i < nw8; i++) { mark_sub(subW8, w8[i]); mark_sup(supW8, w8[i]); }
    for (int i = 0; i < nw10; i++) { mark_sub(subW10, w10[i]); mark_sup(supW10, w10[i]); }
    for (int i = 0; i < nw12; i++) { mark_sub(subW12, w12[i]); mark_sup(supW12, w12[i]); }
    for (int i = 0; i < nw16; i++) mark_sub(subW16, w16[i]);
    /* heptads = blocking 7-sets (last field of blocking7.txt) */
    {
        FILE *fh = fopen("output/blocking7.txt", "r");
        char line[128]; uint32_t *hep = malloc(4096 * sizeof(uint32_t)); int z = 0;
        while (fgets(line, sizeof line, fh)) {
            char *sp = strrchr(line, ' ');
            hep[z++] = (uint32_t)strtoul(sp + 1, NULL, 10);
        }
        fclose(fh);
        nhep = z;
        fprintf(stderr, "heptads %d\n", nhep);
        for (int i = 0; i < nhep; i++) { mark_sub(subHept, hep[i]); mark_sup(supHept, hep[i]); }
        /* complement check: heptad complement must be a terminal 15-cap */
        int bad = 0;
        for (int i = 0; i < nhep; i++)
            if (tsize[allmask & ~hep[i]] != 3) bad++;
        fprintf(stderr, "heptad complements not T15: %d\n", bad);
        free(hep);
    }
    /* max4 caps of size 8 */
    {
        FILE *fh = fopen("output/max4caps.txt", "r");
        char line[64]; int z = 0;
        while (fgets(line, sizeof line, fh)) {
            int k; unsigned m; sscanf(line, "%d %u", &k, &m);
            if (k == 8) { max4_8[m] = 1; z++; }
        }
        fclose(fh);
        nm48 = z;
        fprintf(stderr, "max4 size-8 caps %d\n", nm48);
    }
    /* complements of terminal 12-caps */
    {
        int z = 0;
        for (uint32_t m = 0; m <= allmask; m++)
            if (tsize[m] == 2) { compT12[allmask & ~m] = 1; z++; }
        fprintf(stderr, "T12 complements marked %d\n", z);
    }

    /* ---- main scan ---- */
    static long long childh[15][4][4][4];    /* k, G(S), G(child), tcode(0/1/2/3) */
    static long long parenth[16][4][4];      /* k, G(S), G(parent) */
    static long long moves_tot[16][4];
    static long long tcnt[16][4][3];         /* terminal children by size */
    static long long famG[10][16][2][4];     /* family, k, in?, G */
    Map combos, extp;
    map_init(&combos, 1u << 16);
    map_init(&extp, 1u << 20);
    long long mism[8] = {0};
    long long g0_11_comp_same = 0, g0_11_total = 0;
    long long g0_10_w10 = 0, g0_10_compT12 = 0, g0_10_other = 0;
    long long safe_by_k[16] = {0};

    for (int k = 0; k <= 15; k++) {
        uint32_t m = (k == 0) ? 0 : (1u << k) - 1;
        while (k == 0 ? m == 0 : (m & (1u << n)) == 0) {
            if (g[m] != 0xFF) {
                int gs = g[m];
                safe_by_k[k]++;
                uint32_t flags =
                    (subW8[m] ? 1u : 0) | (subW10[m] ? 2u : 0) | (subW12[m] ? 4u : 0) |
                    (subW16[m] ? 8u : 0) | (subHept[m] ? 16u : 0) |
                    (supW8[m] ? 32u : 0) | (supW10[m] ? 64u : 0) | (supW12[m] ? 128u : 0) |
                    (max4_8[m] ? 256u : 0) | (tsize[m] ? 512u : 0);
                map_add(&combos, ((uint32_t)k << 12) | ((uint32_t)gs << 10) | flags);
                famG[0][k][subW8[m] != 0][gs]++;
                famG[1][k][subW10[m] != 0][gs]++;
                famG[2][k][subW12[m] != 0][gs]++;
                famG[3][k][subW16[m] != 0][gs]++;
                famG[4][k][subHept[m] != 0][gs]++;
                famG[5][k][supW8[m] != 0][gs]++;
                famG[6][k][supW10[m] != 0][gs]++;
                famG[7][k][supW12[m] != 0][gs]++;
                famG[8][k][max4_8[m] != 0][gs]++;
                famG[9][k][0][gs]++;   /* all safe positions */
                /* parents */
                if (k >= 1)
                    for (int p = 0; p < n; p++)
                        if (m & (1u << p)) parenth[k][gs][g[m & ~(1u << p)]]++;
                /* children */
                if (k <= 14) {
                    int t11 = 0, t12 = 0, t15 = 0;
                    for (int p = 0; p < n; p++) {
                        if (m & (1u << p)) continue;
                        int legal = 1;
                        for (int i = 0; i < npc[p]; i++)
                            if (__builtin_popcount(m & blocks[pcnt[p][i]]) >= 5) { legal = 0; break; }
                        if (!legal) continue;
                        uint32_t c = m | (1u << p);
                        int gc = g[c];
                        childh[k][gs][gc][tsize[c]]++;
                        moves_tot[k][gs]++;
                        if (tsize[c] == 1) t11++;
                        else if (tsize[c] == 2) t12++;
                        else if (tsize[c] == 3) t15++;
                    }
                    tcnt[k][gs][0] += t11; tcnt[k][gs][1] += t12; tcnt[k][gs][2] += t15;
                    map_add(&extp, ((uint32_t)k << 24) | ((uint32_t)gs << 22) |
                                   ((uint32_t)t11 << 17) | ((uint32_t)t12 << 12) | ((uint32_t)t15 << 7));
                }
                /* exact-layer checks */
                if (k == 8 && ((gs == 3) != (subW10[m] > 0))) mism[0]++;
                if (k == 9 && ((gs == 1) != (subW10[m] > 0))) mism[1]++;
                if (k == 11 && ((gs == 1) != (supW10[m] > 0))) mism[2]++;
                if (k == 12 && ((gs == 0) != (tsize[m] == 2))) mism[3]++;
                if (k == 10 && gs == 0) {
                    if (isW10[m]) g0_10_w10++;
                    else if (compT12[m]) g0_10_compT12++;
                    else g0_10_other++;
                }
                if (k == 11 && gs == 0) {
                    g0_11_total++;
                    if (g[allmask & ~m] == 0) g0_11_comp_same++;
                }
            }
            if (k == 0) break;
            uint32_t c = m & -m, r = m + c;
            if (r == 0 || (r & (1u << n))) break;
            m = r | (((r ^ m) >> 2) / c);
        }
    }
    fprintf(stderr, "main scan done\n");
    fprintf(stderr, "mismatches: G3@8==W10sub %lld, G1@9==W10sub %lld, G1@11==W10sup %lld, G0@12==terminal %lld\n",
            mism[0], mism[1], mism[2], mism[3]);
    fprintf(stderr, "G0@10: W10 %lld, compT12 %lld, other %lld\n", g0_10_w10, g0_10_compT12, g0_10_other);
    fprintf(stderr, "G0@11 total %lld, complement also G0 %lld\n", g0_11_total, g0_11_comp_same);

    /* ---- containment between families ---- */
    long long w10_in_T11[24] = {0}, w10_in_T12[80] = {0}, w10_in_T15[24] = {0};
    long long w12_is_T12 = 0, w12_in_T12[24] = {0}, w8_in_T12[24] = {0};
    long long hep_in_T15[24] = {0}, w10_in_hep = 0, w12_in_T15[24] = {0};
    for (int i = 0; i < nw10; i++) {
        uint32_t W = w10[i];
        int c11 = 0, c12 = 0, c15 = 0;
        uint32_t C = allmask & ~W;
        for (uint32_t t = C;; t = (t - 1) & C) {
            uint32_t E = W | t;
            if (tsize[E] == 1) c11++;
            else if (tsize[E] == 2) c12++;
            else if (tsize[E] == 3) c15++;
            if (!t) break;
        }
        w10_in_T11[c11]++; w10_in_T12[c12]++; w10_in_T15[c15]++;
    }
    for (int i = 0; i < nw12; i++) {
        uint32_t W = w12[i];
        if (tsize[W] == 2) w12_is_T12++;
        int c12 = 0, c15 = 0;
        uint32_t C = allmask & ~W;
        for (uint32_t t = C;; t = (t - 1) & C) {
            uint32_t E = W | t;
            if (tsize[E] == 2) c12++;
            else if (tsize[E] == 3) c15++;
            if (!t) break;
        }
        w12_in_T12[c12]++; w12_in_T15[c15]++;
    }
    for (int i = 0; i < nw8; i++) {
        uint32_t W = w8[i];
        int c12 = 0;
        uint32_t C = allmask & ~W;
        for (uint32_t t = C;; t = (t - 1) & C) {
            if (tsize[W | t] == 2) c12++;
            if (!t) break;
        }
        w8_in_T12[c12]++;
    }
    fprintf(stderr, "W10 in T11/T12/T15 hists computed\n");

    /* ---- per-member child profiles ---- */
    Map prof_w10, prof_w12, prof_t11p, prof_t12p, prof_t15p, prof_hepk;
    map_init(&prof_w10, 1u << 12);
    map_init(&prof_w12, 1u << 12);
    map_init(&prof_t11p, 1u << 12);
    map_init(&prof_t12p, 1u << 16);
    map_init(&prof_t15p, 1u << 10);
    map_init(&prof_hepk, 1u << 12);
    /* W10 children: per-word profile hash (uniformity detection) + aggregate */
    for (int i = 0; i < nw10; i++) {
        uint32_t W = w10[i];
        /* 12 children, each state gc+4*tcode (0..15): exact profile key =
         * product of small primes per state (order-sensitive) is overkill;
         * use a 32-bit FNV fold of the sorted-irrelevant child states. */
        uint64_t h = 1469598103934665603ull;
        for (int p = 0; p < n; p++) {
            if (W & (1u << p)) continue;
            int legal = 1;
            for (int j = 0; j < npc[p]; j++)
                if (__builtin_popcount(W & blocks[pcnt[p][j]]) >= 5) { legal = 0; break; }
            if (!legal) continue;
            uint32_t c = W | (1u << p);
            uint32_t st = (uint32_t)g[c] + 4u * (uint32_t)tsize[c];
            h = (h ^ st) * 1099511628211ull;
        }
        map_add(&prof_w10, (uint32_t)((h >> 32) ^ h) | 1u);
    }
    long long w10_child_agg[4][4] = {{0}};
    long long w10_child_nonterm_g[4] = {0};
    int w10_moves_uniform = 1; int w10_moves0 = -1;
    for (int i = 0; i < nw10; i++) {
        uint32_t W = w10[i];
        int nc = 0;
        long long loc[4][4] = {{0}};
        for (int p = 0; p < n; p++) {
            if (W & (1u << p)) continue;
            int legal = 1;
            for (int j = 0; j < npc[p]; j++)
                if (__builtin_popcount(W & blocks[pcnt[p][j]]) >= 5) { legal = 0; break; }
            if (!legal) continue;
            uint32_t c = W | (1u << p);
            loc[g[c]][tsize[c]]++; nc++;
        }
        if (w10_moves0 < 0) w10_moves0 = nc;
        else if (w10_moves0 != nc) w10_moves_uniform = 0;
        for (int a = 0; a < 4; a++) for (int b = 0; b < 4; b++) {
            w10_child_agg[a][b] += loc[a][b];
            if (b == 0) w10_child_nonterm_g[a] += loc[a][b];
        }
    }
    /* T11/T12/T15 parent-g profiles */
    for (uint32_t m = 0; m <= allmask; m++) {
        if (!tsize[m]) continue;
        uint64_t h = 1469598103934665603ull;
        for (int p = 0; p < n; p++)
            if (m & (1u << p)) {
                uint32_t gp = g[m & ~(1u << p)];
                h = (h ^ (gp + 1)) * 1099511628211ull;
            }
        uint32_t key = (uint32_t)((h >> 24) | 1u);
        if (tsize[m] == 1) map_add(&prof_t11p, key);
        else if (tsize[m] == 2) map_add(&prof_t12p, key);
        else map_add(&prof_t15p, key);
    }
    fprintf(stderr, "member profiles computed (w10 moves uniform: %d, moves %d)\n",
            w10_moves_uniform, w10_moves0);

    /* ---- output ---- */
    FILE *fo = fopen("output/layers_raw.json", "w");
    fprintf(fo, "{\n");
    fprintf(fo, "  \"board\": \"%s\",\n", argv[1]);
    fprintf(fo, "  \"exact_checks\": {\"G3at8_is_W10subset_mismatch\": %lld, \"G1at9_is_W10subset_mismatch\": %lld, \"G1at11_is_W10superset_mismatch\": %lld, \"G0at12_is_terminal12_mismatch\": %lld,\n",
            mism[0], mism[1], mism[2], mism[3]);
    fprintf(fo, "    \"G0at10\": {\"W10_words\": %lld, \"complements_of_T12\": %lld, \"other\": %lld},\n", g0_10_w10, g0_10_compT12, g0_10_other);
    fprintf(fo, "    \"G0at11\": {\"total\": %lld, \"complement_also_G0\": %lld}},\n", g0_11_total, g0_11_comp_same);
    map_dump(&combos, fo, "combos_k_G_flags", 12, 10);
    map_dump(&extp, fo, "ext_profiles_k_G_t11_t12_t15", 24, 22);
    fprintf(fo, "  \"child_hist\": [\n");
    for (int k = 0; k <= 14; k++)
        for (int a = 0; a < 4; a++)
            for (int b = 0; b < 4; b++)
                for (int t = 0; t < 4; t++)
                    if (childh[k][a][b][t])
                        fprintf(fo, "    {\"k\": %d, \"G\": %d, \"childG\": %d, \"childT\": %d, \"count\": %lld},\n",
                                k, a, b, t, childh[k][a][b][t]);
    fprintf(fo, "    {\"end\": true}\n  ],\n");
    fprintf(fo, "  \"parent_hist\": [\n");
    for (int k = 1; k <= 15; k++)
        for (int a = 0; a < 4; a++)
            for (int b = 0; b < 4; b++)
                if (parenth[k][a][b])
                    fprintf(fo, "    {\"k\": %d, \"G\": %d, \"parentG\": %d, \"count\": %lld},\n", k, a, b, parenth[k][a][b]);
    fprintf(fo, "    {\"end\": true}\n  ],\n");
    fprintf(fo, "  \"moves_tot\": [\n");
    for (int k = 0; k <= 15; k++)
        for (int a = 0; a < 4; a++)
            if (famG[9][k][0][a] && (k <= 14))
                fprintf(fo, "    {\"k\": %d, \"G\": %d, \"total_moves\": %lld, \"positions\": %lld},\n",
                        k, a, moves_tot[k][a], famG[9][k][0][a]);
    fprintf(fo, "    {\"end\": true}\n  ],\n");
    fprintf(fo, "  \"terminal_child_totals\": [\n");
    for (int k = 0; k <= 14; k++) for (int a = 0; a < 4; a++)
        if (tcnt[k][a][0] || tcnt[k][a][1] || tcnt[k][a][2])
            fprintf(fo, "    {\"k\": %d, \"G\": %d, \"t11\": %lld, \"t12\": %lld, \"t15\": %lld},\n",
                    k, a, tcnt[k][a][0], tcnt[k][a][1], tcnt[k][a][2]);
    fprintf(fo, "    {\"end\": true}\n  ],\n");
    fprintf(fo, "  \"family_G_histograms\": [\n");
    const char *famnames[10] = {"subW8", "subW10", "subW12", "subW16", "subHept", "supW8", "supW10", "supW12", "max4_8cap", "ALL"};
    for (int fi = 0; fi < 10; fi++) {
        fprintf(fo, "    {\"family\": \"%s\", \"cells\": [", famnames[fi]);
        int first = 1;
        for (int k = 0; k <= 15; k++) for (int in = 0; in < 2; in++) for (int a = 0; a < 4; a++)
            if (famG[fi][k][in][a]) {
                fprintf(fo, "%s{\"k\": %d, \"in\": %d, \"G\": %d, \"n\": %lld}", first ? "" : ", ", k, in, a, famG[fi][k][in][a]);
                first = 0;
            }
        fprintf(fo, "]}%s\n", fi < 9 ? "," : "");
    }
    fprintf(fo, "  ],\n");
    fprintf(fo, "  \"containment\": {\n");
    fprintf(fo, "    \"W10_in_T11_hist\": {"); for (int v = 0; v < 24; v++) if (w10_in_T11[v]) fprintf(fo, "\"%d\": %lld, ", v, w10_in_T11[v]);
    fprintf(fo, "\"_end\": 0},\n    \"W10_in_T12_hist\": {"); for (int v = 0; v < 80; v++) if (w10_in_T12[v]) fprintf(fo, "\"%d\": %lld, ", v, w10_in_T12[v]);
    fprintf(fo, "\"_end\": 0},\n    \"W10_in_T15_hist\": {"); for (int v = 0; v < 24; v++) if (w10_in_T15[v]) fprintf(fo, "\"%d\": %lld, ", v, w10_in_T15[v]);
    fprintf(fo, "\"_end\": 0},\n    \"W12_is_T12\": %lld,\n    \"W12_in_T12_hist\": {", w12_is_T12);
    for (int v = 0; v < 24; v++) if (w12_in_T12[v]) fprintf(fo, "\"%d\": %lld, ", v, w12_in_T12[v]);
    fprintf(fo, "\"_end\": 0},\n    \"W12_in_T15_hist\": {");
    for (int v = 0; v < 24; v++) if (w12_in_T15[v]) fprintf(fo, "\"%d\": %lld, ", v, w12_in_T15[v]);
    fprintf(fo, "\"_end\": 0},\n    \"W8_in_T12_hist\": {");
    for (int v = 0; v < 24; v++) if (w8_in_T12[v]) fprintf(fo, "\"%d\": %lld, ", v, w8_in_T12[v]);
    fprintf(fo, "\"_end\": 0}\n  },\n");
    fprintf(fo, "  \"w10_children_aggregate\": {\"gc_by_t\": [[%lld,%lld,%lld,%lld],[%lld,%lld,%lld,%lld],[%lld,%lld,%lld,%lld],[%lld,%lld,%lld,%lld]], \"moves_uniform\": %s, \"moves_per_word\": %d, \"nonterminal_children_g\": [%lld,%lld,%lld,%lld]},\n",
            w10_child_agg[0][0], w10_child_agg[0][1], w10_child_agg[0][2], w10_child_agg[0][3],
            w10_child_agg[1][0], w10_child_agg[1][1], w10_child_agg[1][2], w10_child_agg[1][3],
            w10_child_agg[2][0], w10_child_agg[2][1], w10_child_agg[2][2], w10_child_agg[2][3],
            w10_child_agg[3][0], w10_child_agg[3][1], w10_child_agg[3][2], w10_child_agg[3][3],
            w10_moves_uniform ? "true" : "false", w10_moves0,
            w10_child_nonterm_g[0], w10_child_nonterm_g[1], w10_child_nonterm_g[2], w10_child_nonterm_g[3]);
    fprintf(fo, "  \"profile_uniformity\": {\"w10_children_hash_hist\": ");
    { Ent *e = malloc(prof_w10.used * sizeof(Ent)); size_t z = 0;
      for (size_t i = 0; i < prof_w10.cap; i++) if (prof_w10.keys[i]) { e[z].key = prof_w10.keys[i]; e[z].v = prof_w10.vals[i]; z++; }
      qsort(e, z, sizeof(Ent), cmp_ent);
      fprintf(fo, "[");
      for (size_t i = 0; i < z; i++) fprintf(fo, "%s{\"h\": %u, \"n\": %lld}", i ? ", " : "", e[i].key, e[i].v);
      fprintf(fo, "], \"t11_parent_hash_hist\": [");
      free(e); e = malloc(prof_t11p.used * sizeof(Ent)); z = 0;
      for (size_t i = 0; i < prof_t11p.cap; i++) if (prof_t11p.keys[i]) { e[z].key = prof_t11p.keys[i]; e[z].v = prof_t11p.vals[i]; z++; }
      qsort(e, z, sizeof(Ent), cmp_ent);
      for (size_t i = 0; i < z; i++) fprintf(fo, "%s{\"h\": %u, \"n\": %lld}", i ? ", " : "", e[i].key, e[i].v);
      fprintf(fo, "], \"t12_parent_hash_hist\": [");
      free(e); e = malloc(prof_t12p.used * sizeof(Ent)); z = 0;
      for (size_t i = 0; i < prof_t12p.cap; i++) if (prof_t12p.keys[i]) { e[z].key = prof_t12p.keys[i]; e[z].v = prof_t12p.vals[i]; z++; }
      qsort(e, z, sizeof(Ent), cmp_ent);
      for (size_t i = 0; i < z; i++) fprintf(fo, "%s{\"h\": %u, \"n\": %lld}", i ? ", " : "", e[i].key, e[i].v);
      fprintf(fo, "], \"t15_parent_hash_hist\": [");
      free(e); e = malloc(prof_t15p.used * sizeof(Ent)); z = 0;
      for (size_t i = 0; i < prof_t15p.cap; i++) if (prof_t15p.keys[i]) { e[z].key = prof_t15p.keys[i]; e[z].v = prof_t15p.vals[i]; z++; }
      qsort(e, z, sizeof(Ent), cmp_ent);
      for (size_t i = 0; i < z; i++) fprintf(fo, "%s{\"h\": %u, \"n\": %lld}", i ? ", " : "", e[i].key, e[i].v);
      fprintf(fo, "]}\n"); free(e); }
    fprintf(fo, "}\n");
    fclose(fo);
    fprintf(stderr, "layers_raw.json written\n");
    return 0;
}
