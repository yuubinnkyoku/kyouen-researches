/* Follow-up probes for the k=9/10/11 fine structure of the W_22 s=5 game.
 *
 * 1. k=10: cross-tab (h = # hexads disjoint from S) x (G, flags-class).
 *    Tests whether G3@10 = subW16-only splits by h.
 * 2. per-class child-profile hashes at k=9,10,11 (uniformity within classes
 *    defined by G, family flags, and terminal-child counts).
 * 3. k=10: flags cross-tab of the t11=1 subclass (parents of terminal 11-caps).
 * 4. complement map: g / terminal status of V\S for k=10 classes.
 *
 * Build: gcc -O2 -o layers2 layers2.c
 * Run:   ./layers2 ../design-kyouen-witt-20261125/output/board_w22.txt
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int n = 22, nb;
static uint32_t blocks[256];
static int pcnt[32][256], npc[32];
static uint32_t allmask;

static uint8_t *g, *tsize;
static uint8_t *subW8, *subW10, *subW12, *subW16, *supW8, *supW10, *compT12, *isW10;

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

/* sparse map key -> count */
typedef struct { uint64_t *keys; long long *vals; size_t cap, used; } Map;
static void map_init(Map *m, size_t cap) {
    m->cap = cap; m->used = 0;
    m->keys = calloc(cap, 8); m->vals = calloc(cap, 8);
}
static void map_add(Map *m, uint64_t key) {
    size_t h = (size_t)((key * 0x9E3779B97F4A7C15ull) >> 40) & (m->cap - 1);
    while (m->keys[h] && m->keys[h] != key) h = (h + 1) & (m->cap - 1);
    if (!m->keys[h]) { m->keys[h] = key; m->used++; }
    m->vals[h]++;
}
typedef struct { uint64_t key; long long v; } Ent;
static int cmp_ent(const void *a, const void *b) {
    return ((const Ent *)a)->key < ((const Ent *)b)->key ? -1 :
           ((const Ent *)a)->key > ((const Ent *)b)->key ? 1 : 0;
}
static void map_dump(Map *m, FILE *fo, const char *name) {
    Ent *e = malloc(m->used * sizeof(Ent)); size_t z = 0;
    for (size_t i = 0; i < m->cap; i++)
        if (m->keys[i]) { e[z].key = m->keys[i]; e[z].v = m->vals[i]; z++; }
    qsort(e, z, sizeof(Ent), cmp_ent);
    fprintf(fo, "  \"%s\": [", name);
    for (size_t i = 0; i < z; i++)
        fprintf(fo, "%s{\"key\": %llu, \"count\": %lld}", i ? ", " : "", (unsigned long long)e[i].key, e[i].v);
    fprintf(fo, "],\n");
    free(e);
}

static int hexads_disjoint(uint32_t m) {
    int c = 0;
    for (int i = 0; i < nb; i++)
        if (!(m & blocks[i])) c++;
    return c;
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

    g = malloc(1ull << n); tsize = calloc(1ull << n, 1);
    subW8 = calloc(1ull << n, 1); subW10 = calloc(1ull << n, 1);
    subW12 = calloc(1ull << n, 1); subW16 = calloc(1ull << n, 1);
    supW8 = calloc(1ull << n, 1); supW10 = calloc(1ull << n, 1);
    compT12 = calloc(1ull << n, 1); isW10 = calloc(1ull << n, 1);
    { FILE *fg = fopen("output/grundy.bin", "rb"); if (!fg) { perror("grundy.bin"); return 2; }
      fread(g, 1, 1ull << n, fg); fclose(fg); }
    for (uint32_t m = 0; m <= allmask; m++) {
        if (g[m] == 0xFF) continue;
        int k = __builtin_popcount(m);
        if (k == 11) tsize[m] = 1; else if (k == 12) tsize[m] = 2; else if (k == 15) tsize[m] = 3;
        /* terminal check: no legal move */
        if (k == 11 || k == 12 || k == 15) {
            int moves = 0;
            for (int p = 0; p < n && !moves; p++) {
                if (m & (1u << p)) continue;
                int legal = 1;
                for (int i = 0; i < npc[p]; i++)
                    if (__builtin_popcount(m & blocks[pcnt[p][i]]) >= 5) { legal = 0; break; }
                if (legal) moves = 1;
            }
            if (moves) tsize[m] = 0;
        }
    }
    int nw8, nw10, nw12, nw16;
    uint32_t *w8 = load_words("output/code_words_w8.txt", &nw8);
    uint32_t *w10 = load_words("output/code_words_w10.txt", &nw10);
    uint32_t *w12 = load_words("output/code_words_w12.txt", &nw12);
    uint32_t *w16 = load_words("output/code_words_w16.txt", &nw16);
    for (int i = 0; i < nw10; i++) isW10[w10[i]] = 1;
    for (int i = 0; i < nw8; i++) { mark_sub(subW8, w8[i]); mark_sup(supW8, w8[i]); }
    for (int i = 0; i < nw10; i++) { mark_sub(subW10, w10[i]); mark_sup(supW10, w10[i]); }
    for (int i = 0; i < nw12; i++) mark_sub(subW12, w12[i]);
    for (int i = 0; i < nw16; i++) mark_sub(subW16, w16[i]);
    for (uint32_t m = 0; m <= allmask; m++)
        if (tsize[m] == 2) compT12[allmask & ~m] = 1;

    Map h10, prof, t11flags, comp10;
    map_init(&h10, 1u << 14);
    map_init(&prof, 1u << 20);
    map_init(&t11flags, 1u << 10);
    map_init(&comp10, 1u << 12);

    /* k=10 full cross-tab: (h, g5 = #hexads with |S∩H|=5, moves, G, flags) */
    {
        uint32_t m = (1u << 10) - 1;
        while ((m & (1u << n)) == 0) {
            if (g[m] != 0xFF) {
                int h = hexads_disjoint(m);
                int g5 = 0;
                for (int i = 0; i < nb; i++)
                    if (__builtin_popcount(m & blocks[i]) == 5) g5++;
                int t11 = 0, moves = 0;
                for (int p = 0; p < n; p++) {
                    if (m & (1u << p)) continue;
                    int legal = 1;
                    for (int i = 0; i < npc[p]; i++)
                        if (__builtin_popcount(m & blocks[pcnt[p][i]]) >= 5) { legal = 0; break; }
                    if (!legal) continue;
                    moves++;
                    uint32_t c = m | (1u << p);
                    if (tsize[c] == 1) t11++;
                }
                uint32_t fl = (subW8[m] ? 1 : 0) | (subW10[m] ? 2 : 0) | (subW12[m] ? 4 : 0) |
                              (subW16[m] ? 8 : 0) | (supW8[m] ? 16 : 0) | (supW10[m] ? 32 : 0) |
                              (t11 ? 64 : 0) | (isW10[m] ? 128 : 0) | (compT12[m] ? 256 : 0);
                map_add(&h10, ((uint64_t)h << 26) | ((uint64_t)g5 << 18) | ((uint64_t)moves << 14) |
                              ((uint64_t)g[m] << 12) | fl);
                map_add(&comp10, ((uint64_t)g[m] << 8) | (g[allmask & ~m] == 0xFF ? 15 : g[allmask & ~m]));
            }
            uint32_t c = m & -m, r = m + c;
            if (r == 0 || (r & (1u << n))) break;
            m = r | (((r ^ m) >> 2) / c);
        }
    }
    fprintf(stderr, "k=10 cross-tab done\n");

    /* per-class child-profile hashes at k = 9, 10, 11 (order-insensitive:
     * commutative sum of a mixed per-child-state word). */
    for (int k = 8; k <= 11; k++) {
        uint32_t m = (1u << k) - 1;
        while ((m & (1u << n)) == 0) {
            if (g[m] != 0xFF) {
                uint32_t fl = (subW8[m] ? 1 : 0) | (subW10[m] ? 2 : 0) | (subW12[m] ? 4 : 0) |
                              (subW16[m] ? 8 : 0) | (supW8[m] ? 16 : 0) | (supW10[m] ? 32 : 0);
                uint64_t h = 0;
                for (int p = 0; p < n; p++) {
                    if (m & (1u << p)) continue;
                    int legal = 1;
                    for (int i = 0; i < npc[p]; i++)
                        if (__builtin_popcount(m & blocks[pcnt[p][i]]) >= 5) { legal = 0; break; }
                    if (!legal) continue;
                    uint32_t c = m | (1u << p);
                    uint32_t st = (uint32_t)g[c] + 4u * (uint32_t)tsize[c];
                    uint64_t z = st * 0x9E3779B97F4A7C15ull;
                    z ^= z >> 29; z *= 0xBF58476D1CE4E5B9ull; z ^= z >> 32;
                    h += z;   /* commutative */
                }
                uint64_t classkey = ((uint64_t)k << 44) | ((uint64_t)g[m] << 42) | ((uint64_t)fl << 34);
                map_add(&prof, classkey | (h & 0x3FFFFFFFFull));  /* 34 bits */
            }
            uint32_t c = m & -m, r = m + c;
            if (r == 0 || (r & (1u << n))) break;
            m = r | (((r ^ m) >> 2) / c);
        }
    }
    fprintf(stderr, "per-class profiles done\n");

    FILE *fo = fopen("output/layers2_raw.json", "w");
    fprintf(fo, "{\n");
    fprintf(fo, "  \"note\": \"k10 key = h<<20 | G<<18 | flags(subW8:1,subW10:2,subW12:4,subW16:8,supW8:16,supW10:32,t11>0:64,isW10:128,compT12:256); comp10 key = G<<8 | complementG(15=unsafe)\",\n");
    map_dump(&h10, fo, "k10_h_G_flags");
    map_dump(&comp10, fo, "k10_G_vs_complementG");
    map_dump(&prof, fo, "class_child_profiles_k9_11");
    fprintf(fo, "  \"end\": true\n}\n");
    fclose(fo);
    fprintf(stderr, "layers2_raw.json written\n");
    return 0;
}
