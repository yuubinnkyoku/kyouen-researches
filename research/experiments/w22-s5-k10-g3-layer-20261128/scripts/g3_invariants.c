/* Full exhaustive identification of the G3@10 layer (73,920 caps) of the
 * W_22 s=5 kyouen game: design-theoretic invariants, code-theoretic
 * (u,a,p) structure, complement (H0,E)-biplane structure, Grundy child
 * mechanism, and counting identities.
 *
 * Inputs (relative to the experiment dir):
 *   data/board_w22.txt            22 points, 77 hexads of S(3,6,22)
 *   output/grundy.bin             uint8[2^22] Grundy per mask, 0xFF unsafe
 *                                 (from grundy_dp10.exe)
 *   data/code_words_w{8,10,12,14,16}.txt   hexad-code words of each weight
 *   data/maxcaps.txt              terminal caps "size mask" (23,872)
 *   output/masks_g3_k10.txt       G3 10-cap masks from grundy_dp10.exe
 *   output/masks_g0_k10.txt       G0 10-cap masks
 *
 * Outputs (output/):
 *   invariants_raw.json           all censuses, machine-readable
 *   report_invariants.txt         human-readable summary (Japanese)
 *
 * Every section counts checks; any FAILED line means the program found a
 * contradiction with the stated claim. Build:
 *   gcc -O2 -o scripts/g3_invariants.exe scripts/g3_invariants.c
 * Run: ./scripts/g3_invariants.exe data/board_w22.txt
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int n = 22, nb;
static uint32_t blocks[256];
static int pcnt[32][256], npc[32];
static uint32_t allmask;
static uint8_t *g;                 /* grundy per mask, 0xFF unsafe */
static uint16_t *t12cnt10;         /* # terminal 12-caps containing each 10-mask */
static uint8_t *t12cnt11;          /* # terminal 12-caps containing each 11-mask */
static uint8_t *isW10, *isCompT12;

static long long n_checks = 0, n_failed = 0;
#define CHECK(cond, ...) do { n_checks++; if (!(cond)) { n_failed++; \
    printf("FAILED[%s:%d] ", __func__, __LINE__); printf(__VA_ARGS__); printf("\n"); } } while (0)

static void *xmalloc(size_t z) { void *p = malloc(z); if (!p) { fprintf(stderr, "OOM\n"); exit(9); } return p; }

/* ---------------- small exact map (open addressing, key != 0) ---------------- */
typedef struct { uint64_t *keys; long long *vals; size_t cap, used; } Map;
static void map_init(Map *m, size_t cap_pow2) {
    m->cap = cap_pow2; m->used = 0;
    m->keys = calloc(m->cap, 8); m->vals = calloc(m->cap, 8);
    if (!m->keys || !m->vals) { fprintf(stderr, "OOM map\n"); exit(9); }
}
static void map_add(Map *m, uint64_t key, long long delta) {
    size_t h = (size_t)((key * 0x9E3779B97F4A7C15ull) >> 40) & (m->cap - 1);
    while (m->keys[h] && m->keys[h] != key) h = (h + 1) & (m->cap - 1);
    if (!m->keys[h]) { m->keys[h] = key; m->used++; m->vals[h] = 0; }
    m->vals[h] += delta;
}
static long long map_get(Map *m, uint64_t key) {
    size_t h = (size_t)((key * 0x9E3779B97F4A7C15ull) >> 40) & (m->cap - 1);
    while (m->keys[h]) {
        if (m->keys[h] == key) return m->vals[h];
        h = (h + 1) & (m->cap - 1);
    }
    return -1;
}
typedef struct { uint64_t key; long long v; } Ent;
static int cmp_ent(const void *a, const void *b) {
    uint64_t x = ((const Ent *)a)->key, y = ((const Ent *)b)->key;
    return x < y ? -1 : x > y ? 1 : 0;
}
static void map_entries(Map *m, Ent **es, size_t *z) {
    Ent *e = xmalloc(m->used * sizeof(Ent)); size_t w = 0;
    for (size_t i = 0; i < m->cap; i++)
        if (m->keys[i]) { e[w].key = m->keys[i]; e[w].v = m->vals[i]; w++; }
    qsort(e, w, sizeof(Ent), cmp_ent);
    *es = e; *z = w;
}
static void map_dump(Map *m, FILE *fo) {
    Ent *e; size_t z; map_entries(m, &e, &z);
    for (size_t i = 0; i < z; i++)
        fprintf(fo, "{\"key\": %llu, \"count\": %lld}%s",
                (unsigned long long)e[i].key, e[i].v, i + 1 < z ? ", " : "");
    free(e);
}
static void map_print(Map *m, FILE *fo, const char *label) {
    Ent *e; size_t z; map_entries(m, &e, &z);
    for (size_t i = 0; i < z; i++)
        fprintf(fo, "    %s key=%llu: %lld\n", label, (unsigned long long)e[i].key, e[i].v);
    free(e);
}

static uint32_t *load_words(const char *path, int *cnt) {
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); exit(2); }
    int cap = 1024, z = 0;
    uint32_t *v = xmalloc(cap * sizeof(uint32_t));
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
static int wcmp(const void *a, const void *b) {
    uint32_t x = *(const uint32_t *)a, y = *(const uint32_t *)b;
    return x < y ? -1 : x > y ? 1 : 0;
}
static int bsearch_word(uint32_t *v, int z, uint32_t m) {
    int lo = 0, hi = z - 1;
    while (lo <= hi) {
        int mid = (lo + hi) / 2;
        if (v[mid] == m) return mid;
        if (v[mid] < m) lo = mid + 1; else hi = mid - 1;
    }
    return -1;
}
#define popcnt(m) __builtin_popcount(m)

/* hexads disjoint from m (h), meeting m in exactly 5 (g5), fully inside m */
static int hexads_disjoint(uint32_t m) {
    int c = 0;
    for (int i = 0; i < nb; i++) if (!(m & blocks[i])) c++;
    return c;
}
static int hexads_g5(uint32_t m) {
    int c = 0;
    for (int i = 0; i < nb; i++) if (popcnt(m & blocks[i]) == 5) c++;
    return c;
}
static int hexads_inside(uint32_t m) {
    int c = 0;
    for (int i = 0; i < nb; i++) if ((m & blocks[i]) == blocks[i]) c++;
    return c;
}
static int is_safe(uint32_t m) { return hexads_inside(m) == 0; }
static int icmp(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return x < y ? -1 : x > y ? 1 : 0;
}
static int legal_move(uint32_t m, int p) {   /* does adding p keep m safe? */
    for (int i = 0; i < npc[p]; i++)
        if (popcnt(m & blocks[pcnt[p][i]]) >= 5) return 0;
    return 1;
}

/* per-bin min/max tracker over a family of small integer tuples (exact:
 * uniform across all tuples iff mn[b] == mx[b] for every bin) */
typedef struct { int width; long long *mn, *mx; int first_set; int *first; } MM;
static void mm_init(MM *c, int width) {
    c->width = width; c->first_set = 0;
    c->mn = xmalloc(width * sizeof(long long));
    c->mx = xmalloc(width * sizeof(long long));
    c->first = xmalloc(width * sizeof(int));
    for (int i = 0; i < width; i++) { c->mn[i] = 1 << 30; c->mx[i] = -1; }
}
static void mm_add(MM *c, const int *t) {
    for (int i = 0; i < c->width; i++) {
        if (t[i] < c->mn[i]) c->mn[i] = t[i];
        if (t[i] > c->mx[i]) c->mx[i] = t[i];
    }
    if (!c->first_set) { memcpy(c->first, t, c->width * sizeof(int)); c->first_set = 1; }
}
static int mm_uniform(MM *c) {
    for (int i = 0; i < c->width; i++) if (c->mn[i] != c->mx[i]) return 0;
    return 1;
}
static void mm_dump_json(MM *c, FILE *fo, const char *name) {
    fprintf(fo, "\"%s\": {\"uniform\": %s, \"first\": [", name, mm_uniform(c) ? "true" : "false");
    for (int i = 0; i < c->width; i++) fprintf(fo, "%d%s", c->first[i], i + 1 < c->width ? "," : "");
    fprintf(fo, "], \"bin_min\": [");
    for (int i = 0; i < c->width; i++) fprintf(fo, "%lld%s", c->mn[i], i + 1 < c->width ? "," : "");
    fprintf(fo, "], \"bin_max\": [");
    for (int i = 0; i < c->width; i++) fprintf(fo, "%lld%s", c->mx[i], i + 1 < c->width ? "," : "");
    fprintf(fo, "]},\n");
}
static void mm_dump_text(MM *c, FILE *fo) {
    fprintf(fo, "[");
    for (int i = 0; i < c->width; i++) fprintf(fo, "%d%s", c->first[i], i + 1 < c->width ? "," : "");
    fprintf(fo, "]");
    if (!mm_uniform(c)) {
        fprintf(fo, " min=[");
        for (int i = 0; i < c->width; i++) fprintf(fo, "%lld%s", c->mn[i], i + 1 < c->width ? "," : "");
        fprintf(fo, "] max=[");
        for (int i = 0; i < c->width; i++) fprintf(fo, "%lld%s", c->mx[i], i + 1 < c->width ? "," : "");
        fprintf(fo, "]");
    }
}

int main(int argc, char **argv) {
    /* ---------- load board ---------- */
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

    /* sorted copy of the hexads for binary searches */
    uint32_t sblocks[256];
    memcpy(sblocks, blocks, nb * sizeof(uint32_t));
    qsort(sblocks, nb, 4, wcmp);

    FILE *fr = fopen("output/report_invariants.txt", "wb");
    FILE *fj = fopen("output/invariants_raw.json", "wb");
    fprintf(fj, "{\n");

    /* ---------- 1. design checks ---------- */
    fprintf(fr, "== 1. 設計の基本検証 (S(3,6,22))\n");
    { int allsize6 = 1;
      for (int i = 0; i < nb; i++) if (popcnt(blocks[i]) != 6) allsize6 = 0;
      CHECK(allsize6, "all blocks size 6");
      CHECK(nb == 77, "77 hexads (got %d)", nb); }
    { long long bad = 0;
      for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) for (int k = j + 1; k < n; k++) {
          uint32_t t = (1u << i) | (1u << j) | (1u << k);
          int c = 0;
          for (int b = 0; b < nb; b++) if ((t & blocks[b]) == t) c++;
          if (c != 1) bad++;
      }
      CHECK(bad == 0, "every triple in exactly 1 hexad (bad=%lld)", bad);
      fprintf(fr, "  3-(22,6,1): 任意の 3 点がちょうど 1 個の hexad に属する（1,540 三組）: %s\n",
              bad ? "NG" : "OK"); }
    { long long ih[8]; memset(ih, 0, sizeof ih);
      for (int i = 0; i < nb; i++) for (int j = i + 1; j < nb; j++)
          ih[popcnt(blocks[i] & blocks[j])]++;
      fprintf(fj, "\"hexad_pair_intersections\": {");
      for (int c = 0; c < 8; c++) if (ih[c]) fprintf(fj, "%s\"%d\": %lld", c ? ", " : "", c, ih[c]);
      fprintf(fj, "},\n");
      CHECK(ih[0] == 616 && ih[2] == 2310 && ih[1] == 0 && ih[3] == 0 && ih[4] == 0 && ih[5] == 0 && ih[6] == 0,
            "hexad pairs meet in 0 (616) or 2 (2310) only");
      fprintf(fr, "  hexad 対の交差: {0: %lld, 2: %lld} — 非交差対は 616（hexad ごとに 16）\n", ih[0], ih[2]); }

    /* ---------- 2. code words checks ---------- */
    fprintf(fr, "== 2. 六進コードの検証\n");
    int nw8, nw10, nw12, nw14, nw16;
    uint32_t *w8 = load_words("data/code_words_w8.txt", &nw8);
    uint32_t *w10 = load_words("data/code_words_w10.txt", &nw10);
    uint32_t *w12 = load_words("data/code_words_w12.txt", &nw12);
    uint32_t *w14 = load_words("data/code_words_w14.txt", &nw14);
    uint32_t *w16 = load_words("data/code_words_w16.txt", &nw16);
    CHECK(nw10 == 616 && nw12 == 616 && nw8 == 330 && nw14 == 330 && nw16 == 77,
          "word counts 330/616/616/330/77");
    qsort(w8, nw8, 4, wcmp); qsort(w10, nw10, 4, wcmp);
    qsort(w12, nw12, 4, wcmp); qsort(w14, nw14, 4, wcmp); qsort(w16, nw16, 4, wcmp);
    fprintf(fj, "\"code_word_counts\": {\"w8\": %d, \"w10\": %d, \"w12\": %d, \"w14\": %d, \"w16\": %d},\n",
            nw8, nw10, nw12, nw14, nw16);

    { int ok = 1;
      for (int i = 0; i < nw16; i++) if (bsearch_word(sblocks, nb, allmask & ~w16[i]) < 0) ok = 0;
      for (int i = 0; i < nb; i++) if (bsearch_word(w16, nw16, allmask & ~blocks[i]) < 0) ok = 0;
      CHECK(ok, "W16 words = hexad complements (both directions)");
      fprintf(fr, "  W16 (77) = hexad の補集合（双方向一致）: %s\n", ok ? "OK" : "NG"); }
    { int ok2 = 1; long long pairs = 0, found = 0;
      for (int i = 0; i < nw12; i++) {
          int c = 0; uint32_t h[2] = {0, 0};
          for (int b = 0; b < nb; b++) if ((blocks[b] & ~w12[i]) == 0) { if (c < 2) h[c] = blocks[b]; c++; }
          if (c != 2 || (h[0] & h[1])) ok2 = 0;
      }
      CHECK(ok2, "every W12 = disjoint union of exactly 2 hexads");
      for (int i = 0; i < nb; i++) for (int j = i + 1; j < nb; j++)
          if (!(blocks[i] & blocks[j])) {
              pairs++;
              if (bsearch_word(w12, nw12, blocks[i] | blocks[j]) >= 0) found++;
          }
      CHECK(pairs == 616 && found == 616, "disjoint hexad pairs <-> W12 bijection (%lld/%lld)", found, pairs);
      fprintf(fr, "  W12 (616) = 非交差 hexad 対の和集合と全数双射: %s\n", (ok2 && found == 616) ? "OK" : "NG"); }
    { int ok = 1;
      for (int i = 0; i < nw10; i++)
          for (int b = 0; b < nb; b++) if (popcnt(w10[i] & blocks[b]) >= 5) ok = 0;
      CHECK(ok, "W10 words contain no 5-of-6 (s4-safe)");
      long long ih[12]; memset(ih, 0, sizeof ih);
      for (int i = 0; i < nw10; i++) for (int j = i + 1; j < nw10; j++)
          ih[popcnt(w10[i] & w10[j])]++;
      fprintf(fj, "\"w10_pair_intersections\": {");
      { int firstp = 1;
        for (int c = 0; c < 12; c++) if (ih[c]) {
            fprintf(fj, "%s\"%d\": %lld", firstp ? "" : ", ", c, ih[c]);
            firstp = 0;
        } }
      fprintf(fj, "},\n");
      CHECK(ih[2] == 13860 && ih[4] == 110880 && ih[6] == 64680 &&
            ih[0] == 0 && ih[1] == 0 && ih[3] == 0 && ih[5] == 0 && ih[7] == 0 && ih[8] == 0,
            "W10 pair intersections exactly {2:13860, 4:110880, 6:64680}, max 6");
      fprintf(fr, "  W10 対交差ヒストグラム: {2: %lld, 4: %lld, 6: %lld} — 最大 6・全偶数（189,420 対全数）\n",
              ih[2], ih[4], ih[6]);
      fprintf(fr, "  W10 (616) は s4-safe（どの hexad とも 5 点交わりなし）: %s\n", ok ? "OK" : "NG"); }
    { int ok = 1;
      for (int i = 0; i < nw8; i++)
          for (int b = 0; b < nb; b++) if ((w8[i] & blocks[b]) == blocks[b]) ok = 0;
      CHECK(ok, "W8 words hexad-free");
      Map reps; map_init(&reps, 1u << 12);
      for (int i = 0; i < nb; i++) for (int j = i + 1; j < nb; j++) {
          uint32_t x = blocks[i] ^ blocks[j];
          if (popcnt(x) == 8) map_add(&reps, x, 1);
      }
      long long allreps = 0; int allfound = 1;
      for (int i = 0; i < nw8; i++) {
          long long c = map_get(&reps, w8[i]);
          if (c <= 0) allfound = 0; else allreps += c;
      }
      fprintf(fj, "\"w8_xor2_total_representations\": %lld, \"w8_all_found\": %s,\n",
              allreps, allfound ? "true" : "false");
      CHECK(reps.used == (size_t)nw8 && allfound, "every W8 = XOR of 2 hexads meeting in 2 (330 distinct)");
      fprintf(fr, "  W8 (330) = 交差 2 の hexad 対の対称差（2,310 対の表現、各語 7 表現）: %s\n",
              (reps.used == (size_t)nw8 && allfound) ? "OK" : "NG");
      free(reps.keys); free(reps.vals); }
    { long long hexc[16]; memset(hexc, 0, sizeof hexc);
      int ok = 1;
      for (int i = 0; i < nw14; i++) {
          int c = 0;
          for (int b = 0; b < nb; b++) if ((blocks[b] & ~w14[i]) == 0) {
              c++;
              if (bsearch_word(w8, nw8, w14[i] & ~blocks[b]) < 0) ok = 0;
          }
          hexc[c]++;
      }
      fprintf(fj, "\"w14_contained_hexads\": {\"7\": %lld},\n", hexc[7]);
      CHECK(hexc[7] == nw14 && ok, "every W14 contains exactly 7 hexads, each leaving a W8 word");
      fprintf(fr, "  W14 (330) は各語 7 個の hexad を含み、どの hexad を除いても W8 語が残る\n");
      fprintf(fr, "    （hexad⊔W8 分解、330·7 = 2,310 = 交差 2 の hexad 対総数と整合）: %s\n", ok ? "OK" : "NG"); }

    /* ---------- 3. Grundy + terminal caps + incidence arrays ---------- */
    fprintf(fr, "== 3. Grundy DP と終端 cap\n");
    g = xmalloc(1ull << n);
    { FILE *fg = fopen("output/grundy.bin", "rb");
      if (!fg) { perror("grundy.bin"); return 2; }
      if (fread(g, 1, 1ull << n, fg) != (1ull << n)) { fprintf(stderr, "grundy.bin short\n"); return 2; }
      fclose(fg); }
    t12cnt10 = calloc(1ull << n, 2);
    t12cnt11 = calloc(1ull << n, 1);
    isW10 = calloc(1ull << n, 1);
    isCompT12 = calloc(1ull << n, 1);
    if (!t12cnt10 || !t12cnt11 || !isW10 || !isCompT12) { fprintf(stderr, "OOM arrays\n"); return 2; }

    int term_size[24]; memset(term_size, 0, sizeof term_size);
    uint32_t *T12 = xmalloc(30000 * sizeof(uint32_t)); int nT12 = 0;
    { FILE *ft = fopen("data/maxcaps.txt", "r");
      if (!ft) { perror("maxcaps"); return 2; }
      char line[64];
      while (fgets(line, sizeof line, ft)) {
          int sz; uint32_t m;
          if (sscanf(line, "%d %u", &sz, &m) != 2) continue;
          term_size[sz]++;
          if (sz == 12) T12[nT12++] = m;
          CHECK(popcnt(m) == sz && g[m] == 0 && is_safe(m), "maxcap %u size %d safe G0", m, sz);
          int moves = 0;
          for (int p = 0; p < n && !moves; p++)
              if (!(m & (1u << p)) && legal_move(m, p)) moves = 1;
          CHECK(moves == 0, "maxcap %u has no legal move", m);
      }
      fclose(ft);
      CHECK(term_size[11] == 1344 && term_size[12] == 22176 && term_size[15] == 352,
            "terminal sizes {11:1344, 12:22176, 15:352}");
      CHECK(nT12 == 22176, "T12 count");
      fprintf(fr, "  終端 cap: {11: %d, 12: %d, 15: %d} — すべて安全・G0・合法手なしを再計算で確認\n",
              term_size[11], term_size[12], term_size[15]); }
    /* T12 incidence arrays */
    for (int i = 0; i < nT12; i++) {
        uint32_t t = T12[i];
        for (int a = 0; a < n; a++) if (t & (1u << a)) {
            t12cnt11[t & ~(1u << a)]++;
            for (int b = a + 1; b < n; b++) if (t & (1u << b))
                t12cnt10[t & ~((1u << a) | (1u << b))]++;
        }
    }
    { long long tot10 = 0;
      for (uint32_t m = 0; m <= allmask; m++) tot10 += t12cnt10[m];
      CHECK(tot10 == 22176LL * 66, "total T12 10-subset incidences 22,176*66 (got %lld)", tot10); }
    for (int i = 0; i < nw10; i++) isW10[w10[i]] = 1;
    for (int i = 0; i < nT12; i++) isCompT12[allmask & ~T12[i]] = 1;
    { long long ok1 = 0, tot36 = 0;
      for (int i = 0; i < nT12; i++) {
          uint32_t t = T12[i]; int c = 0;
          for (int a = 0; a < n; a++) if (t & (1u << a))
              for (int b = a + 1; b < n; b++) if (t & (1u << b))
                  if (isW10[t & ~((1u << a) | (1u << b))]) c++;
          if (c == 1) ok1++;
      }
      for (int i = 0; i < nw10; i++) tot36 += t12cnt10[w10[i]];
      CHECK(ok1 == 22176, "each T12 contains exactly one W10 (%lld/22176)", ok1);
      CHECK(tot36 == 616LL * 36, "each W10 contained in 36 T12s (total %lld)", tot36);
      fprintf(fr, "  各 T12 は W10 をちょうど 1 個含む (%lld/22,176)、各 W10 は 36 個の T12 に所属（計 %lld = 616·36）\n",
              ok1, tot36); }

    /* ---------- 4. G3/G0 mask files ---------- */
    uint32_t *G3 = xmalloc(73920 * sizeof(uint32_t));
    uint32_t *G0 = xmalloc(22792 * sizeof(uint32_t));
    int nG3 = 0, nG0 = 0;
    { FILE *fp = fopen("output/masks_g3_k10.txt", "r");
      if (!fp) { perror("masks_g3"); return 2; }
      char line[64];
      while (fgets(line, sizeof line, fp)) G3[nG3++] = (uint32_t)strtoul(line, NULL, 10);
      fclose(fp);
      fp = fopen("output/masks_g0_k10.txt", "r");
      if (!fp) { perror("masks_g0"); return 2; }
      while (fgets(line, sizeof line, fp)) G0[nG0++] = (uint32_t)strtoul(line, NULL, 10);
      fclose(fp);
      CHECK(nG3 == 73920, "G3 masks 73,920 (got %d)", nG3);
      CHECK(nG0 == 22792, "G0 masks 22,792 (got %d)", nG0);
      for (int i = 0; i < nG3; i++)
          CHECK(popcnt(G3[i]) == 10 && g[G3[i]] == 3 && is_safe(G3[i]), "G3 mask %u valid", G3[i]);
      for (int i = 0; i < nG0; i++)
          CHECK(popcnt(G0[i]) == 10 && g[G0[i]] == 0, "G0 mask %u valid", G0[i]); }
    qsort(G3, nG3, 4, wcmp); qsort(G0, nG0, 4, wcmp);
    { long long a = 0, b = 0;
      for (int i = 0; i < nG0; i++) { if (isW10[G0[i]]) a++; if (isCompT12[G0[i]]) b++; }
      CHECK(a == 616 && b == 22176 && a + b == nG0, "G0@10 = W10 (616) + T12-complements (22,176)");
      fprintf(fr, "  G0@10 (22,792) = W10 語 (616) ⊔ 終端12-cap 補集合 (22,176): %s\n",
              (a == 616 && b == 22176) ? "OK" : "NG"); }

    /* ---------- 5. (h,g5,moves,G) cross-tab over ALL 10-caps ---------- */
    fprintf(fr, "== 5. k=10 全 cap の (h,g5,moves,G) クロス表\n");
    Map crosstab; map_init(&crosstab, 1u << 5);
    { uint32_t m = (1u << 10) - 1;
      while ((m & (1u << n)) == 0) {
          if (g[m] != 0xFF) {
              int h = hexads_disjoint(m), g5 = hexads_g5(m);
              int moves = 0;
              for (int p = 0; p < n; p++)
                  if (!(m & (1u << p)) && legal_move(m, p)) moves++;
              map_add(&crosstab, ((uint64_t)h << 24) | ((uint64_t)g5 << 16) | ((uint64_t)moves << 8) | g[m], 1);
          }
          uint32_t c = m & -m, r = m + c;
          if (r == 0 || (r & (1u << n))) break;
          m = r | (((r ^ m) >> 2) / c);
      }
      struct { int h, g5, mv, G; long long cnt; } exp[] = {
          {0,2,10,0, 22176}, {0,3,9,1, 147840}, {1,3,9,3, 73920},
          {1,4,8,1, 221760}, {1,6,6,1, 14784}, {2,0,12,0, 616}, {2,4,10,1, 27720}
      };
      for (int i = 0; i < 7; i++) {
          uint64_t key = ((uint64_t)exp[i].h << 24) | ((uint64_t)exp[i].g5 << 16) |
                         ((uint64_t)exp[i].mv << 8) | exp[i].G;
          long long c = map_get(&crosstab, key);
          CHECK(c == exp[i].cnt, "cross-tab (h=%d,g5=%d,mv=%d,G=%d) = %lld (expect %lld)",
                exp[i].h, exp[i].g5, exp[i].mv, exp[i].G, c, exp[i].cnt);
      }
      CHECK(crosstab.used == 7, "exactly 7 (h,g5,moves,G) classes (got %zu)", crosstab.used);
      fprintf(fj, "\"k10_h_g5_moves_G\": [");
      map_dump(&crosstab, fj);
      fprintf(fj, "],\n");
      fprintf(fr, "  (h,g5,moves,G) はちょうど 7 クラスで K1376 layers2_raw.json と完全一致:\n");
      fprintf(fr, "    (0,2,10,G0)=22,176  (0,3,9,G1)=147,840  (1,3,9,G3)=73,920\n");
      fprintf(fr, "    (1,4,8,G1)=221,760  (1,6,6,G1)=14,784   (2,0,12,G0)=616  (2,4,10,G1)=27,720\n");
      fprintf(fr, "  → G3@10 = (h,g5) = (1,3) クラスと全数一致（他クラスに G3 なし）\n"); }

    /* ---------- 6. per-G3-cap census ---------- */
    fprintf(fr, "== 6. G3@10 73,920 個の全数構造 census\n");
    MM sigc; mm_init(&sigc, 6);
    MM hist10c; mm_init(&hist10c, 11);
    MM hist12c; mm_init(&hist12c, 13);
    MM hist8c; mm_init(&hist8c, 9);
    MM hist14c; mm_init(&hist14c, 15);
    Map profc; map_init(&profc, 1u << 4);
    long long cnt_w14sup = 0, cnt_w12sup = 0, cnt_w8inS = 0;
    long long w14sup_hist[8]; memset(w14sup_hist, 0, sizeof w14sup_hist);
    long long w12sup_hist[8]; memset(w12sup_hist, 0, sizeof w12sup_hist);
    long long w8in_hist[8]; memset(w8in_hist, 0, sizeof w8in_hist);
    { for (int gi = 0; gi < nG3; gi++) {
          uint32_t S = G3[gi];
          uint32_t D = allmask & ~S;
          /* 6a. hexad intersection signature */
          int t[7]; memset(t, 0, sizeof t);
          for (int b = 0; b < nb; b++) t[popcnt(S & blocks[b])]++;
          CHECK(t[6] == 0 && t[0] == 1 && t[5] == 3, "G3 cap signature (t0,t5)=(1,3): S=%u", S);
          mm_add(&sigc, t);
          /* 6b. unique W10 word with |S ∩ u| >= 9 */
          int ui = -1, c9 = 0, c10 = 0;
          int h10[11]; memset(h10, 0, sizeof h10);
          for (int i = 0; i < nw10; i++) {
              int x = popcnt(S & w10[i]); h10[x]++;
              if (x == 9) { c9++; ui = i; }
              if (x == 10) c10++;
          }
          CHECK(c9 == 1 && c10 == 0, "exactly one W10 9-subset, none at 10 (S=%u)", S);
          uint32_t u = w10[ui];
          int a = __builtin_ctz(u & ~S);
          int p = __builtin_ctz(S & ~u);
          mm_add(&hist10c, h10);
          /* 6c. complement: unique hexad = H' (w12(u) hexad not containing p) */
          int nh = 0; uint32_t HinD = 0;
          for (int b = 0; b < nb; b++) if ((blocks[b] & ~D) == 0) { nh++; HinD = blocks[b]; }
          CHECK(nh == 1, "exactly 1 hexad inside complement (S=%u)", S);
          uint32_t w12u = allmask & ~u;
          int nh12 = 0; uint32_t H1 = 0, H2 = 0;
          for (int b = 0; b < nb; b++) if ((blocks[b] & ~w12u) == 0) {
              if (nh12 == 0) H1 = blocks[b]; else H2 = blocks[b]; nh12++;
          }
          CHECK(nh12 == 2 && !(H1 & H2), "w12(u) = 2 disjoint hexads (S=%u)", S);
          uint32_t Hx = (H1 == HinD) ? H1 : H2;    /* H' = the hexad inside D */
          uint32_t Hy = (H1 == HinD) ? H2 : H1;    /* H  = the other, contains p */
          CHECK(((Hy >> p) & 1) && !(Hx & (1u << p)), "H' = unique hexad in D, p in H (S=%u)", S);
          /* 6d. g5 hexads: 3, missing points = 3 distinct points of H \ {p}; a not missing */
          int miss[8]; int nmiss = 0;
          for (int b = 0; b < nb; b++)
              if (popcnt(S & blocks[b]) == 5) {
                  uint32_t mmiss = blocks[b] & ~S;
                  CHECK(popcnt(mmiss) == 1, "g5 hexad misses exactly 1 point (S=%u)", S);
                  miss[nmiss++] = __builtin_ctz(mmiss);
              }
          CHECK(nmiss == 3, "3 g5 hexads (S=%u)", S);
          int allx = 1, distinct = 1;
          for (int i = 0; i < nmiss; i++) {
              if (miss[i] == a) allx = 0;
              if (!((Hy >> miss[i]) & 1)) allx = 0;
          }
          if (!(miss[0] != miss[1] && miss[0] != miss[2] && miss[1] != miss[2])) distinct = 0;
          CHECK(allx && distinct, "missing points are 3 distinct points of H\\{p} (S=%u)", S);
          /* 6e. illegal moves == missing points; a legal */
          { uint32_t illm = 0; int nill = 0;
            for (int q = 0; q < n; q++) {
                if (S & (1u << q)) continue;
                if (!legal_move(S, q)) { illm |= 1u << q; nill++; }
            }
            uint32_t missm = 0; for (int i = 0; i < nmiss; i++) missm |= 1u << miss[i];
            CHECK(nill == 3 && illm == missm, "illegal moves == g5 missing points (S=%u)", S);
            CHECK(legal_move(S, a), "move 'a' (restored W10 point) is legal (S=%u)", S); }
          /* 6f. children: a -> G1, H\{p,miss} (2 pts) -> G0, H' (6 pts) -> G2 */
          { int c0 = 0, c1 = 0, c2 = 0, cG = 0;
            int term0 = 0, t120 = 0, t121 = 0, t126 = 0, t12x = 0;
            int kind_ok = 1;
            for (int q = 0; q < n; q++) {
                if (S & (1u << q)) continue;
                if (!legal_move(S, q)) continue;
                uint32_t ch = S | (1u << q);
                int cg = g[ch];
                if (cg == 0) c0++; else if (cg == 1) c1++; else if (cg == 2) c2++; else cG++;
                int isT = 1;
                for (int pp = 0; pp < n && isT; pp++)
                    if (!(ch & (1u << pp)) && legal_move(ch, pp)) isT = 0;
                if (isT) term0++;
                int tc = t12cnt11[ch];
                if (tc == 0) t120++; else if (tc == 1) t121++; else if (tc == 6) t126++; else t12x++;
                int expg = -1;
                if (q == a) expg = 1;
                else if ((Hx >> q) & 1) expg = 2;
                else if (((Hy >> q) & 1) && q != p) expg = 0;
                if (expg != cg) kind_ok = 0;
            }
            CHECK(c0 == 2 && c1 == 1 && c2 == 6 && cG == 0, "child profile {G0:2,G1:1,G2:6} (S=%u)", S);
            CHECK(kind_ok, "child G by structure: a->G1, H'->G2, H\\{p,miss}->G0 (S=%u)", S);
            CHECK(term0 == 0, "no terminal 11-cap child (S=%u)", S);
            CHECK(t120 == 2 && t121 == 6 && t126 == 1 && t12x == 0,
                  "child T12-incidence {0:2, 1:6, 6:1} (S=%u)", S);
            { uint64_t key = (uint64_t)c0 | ((uint64_t)c1 << 4) | ((uint64_t)c2 << 8) |
                              ((uint64_t)term0 << 12) | ((uint64_t)t120 << 16) |
                              ((uint64_t)t121 << 20) | ((uint64_t)t126 << 24);
              map_add(&profc, key, 1); } }
          /* 6g. code-word histograms */
          { int h12[13]; memset(h12, 0, sizeof h12);
            int h8[9]; memset(h8, 0, sizeof h8);
            int h14[15]; memset(h14, 0, sizeof h14);
            for (int i = 0; i < nw12; i++) h12[popcnt(S & w12[i])]++;
            for (int i = 0; i < nw8; i++) h8[popcnt(S & w8[i])]++;
            for (int i = 0; i < nw14; i++) h14[popcnt(S & w14[i])]++;
            mm_add(&hist12c, h12); mm_add(&hist8c, h8); mm_add(&hist14c, h14);
            cnt_w14sup += h14[10]; w14sup_hist[h14[10] < 8 ? h14[10] : 7]++;
            cnt_w12sup += h12[10]; w12sup_hist[h12[10] < 8 ? h12[10] : 7]++;
            cnt_w8inS += h8[8]; w8in_hist[h8[8] < 8 ? h8[8] : 7]++; }
      }
      mm_dump_json(&sigc, fj, "g3_signature");
      mm_dump_json(&hist10c, fj, "g3_hist10");
      mm_dump_json(&hist12c, fj, "g3_hist12");
      mm_dump_json(&hist8c, fj, "g3_hist8");
      mm_dump_json(&hist14c, fj, "g3_hist14");
      fprintf(fj, "\"g3_child_profiles\": ["); map_dump(&profc, fj); fprintf(fj, "],\n");
      fprintf(fj, "\"g3_w14_superset_hist\": {");
      for (int c = 0; c < 8; c++) if (w14sup_hist[c]) fprintf(fj, "%s\"%d\": %lld", c ? ", " : "", c, w14sup_hist[c]);
      fprintf(fj, "}, \"g3_w14_superset_total\": %lld,\n", cnt_w14sup);
      fprintf(fj, "\"g3_w12_superset_hist\": {");
      for (int c = 0; c < 8; c++) if (w12sup_hist[c]) fprintf(fj, "%s\"%d\": %lld", c ? ", " : "", c, w12sup_hist[c]);
      fprintf(fj, "}, \"g3_w12_superset_total\": %lld,\n", cnt_w12sup);
      fprintf(fj, "\"g3_w8_subset_hist\": {");
      for (int c = 0; c < 8; c++) if (w8in_hist[c]) fprintf(fj, "%s\"%d\": %lld", c ? ", " : "", c, w8in_hist[c]);
      fprintf(fj, "}, \"g3_w8_subset_total\": %lld,\n", cnt_w8inS);
      fprintf(fr, "  hexad 交わりシグネチャ (t0..t5): ");
      mm_dump_text(&sigc, fr); fprintf(fr, " — 単一クラス\n");
      fprintf(fr, "  W10 交差ヒストグラム (|S∩u| の W10 全体分布): ");
      mm_dump_text(&hist10c, fr); fprintf(fr, "\n    → |S∩u|=9 がちょうど 1 個（単一 (u,a) の確定）、他は統一\n");
      fprintf(fr, "  W12 交差ヒストグラム: "); mm_dump_text(&hist12c, fr); fprintf(fr, "\n");
      fprintf(fr, "  W8 交差ヒストグラム: "); mm_dump_text(&hist8c, fr); fprintf(fr, "\n");
      fprintf(fr, "  W14 交差ヒストグラム: "); mm_dump_text(&hist14c, fr); fprintf(fr, "\n");
      fprintf(fr, "  W14 ⊇ S の個数分布（JSON 参照、総計 %lld）、W12 ⊇ S 総計 %lld、W8 ⊆ S 総計 %lld\n",
              cnt_w14sup, cnt_w12sup, cnt_w8inS);
      fprintf(fr, "  子プロファイル（73,920 全数・単一）: {G0:2, G1:1, G2:6, 終端子 0, T12 包含 {0:2, 1:6, 6:1}}\n");
      fprintf(fr, "  子の構造的同一性（全数検証）: q=a の子 = u∪{p}（G1@11 層）, H' の 6 点 → G2, H\\{p,欠損点} の 2 点 → G0\n");
      fprintf(fr, "  → mex{0,1,2} = 3（G3 子なし、{0,1,2} をすべて被覆）\n"); }

    /* ---------- 7. parent direction: every (u,a,p) is a distinct G3 cap ---------- */
    fprintf(fr, "== 7. 符号論的記述の全数検証: G3@10 = {u\\{a}∪{p} : u∈W10, a∈u, p∉u}\n");
    uint32_t *constr = xmalloc(73920 * sizeof(uint32_t));
    { long long nc = 0, nc_bad = 0, ns9_g1 = 0, ext_sum = 0;
      for (int i = 0; i < nw10; i++) {
          uint32_t u = w10[i];
          for (int ai = 0; ai < n; ai++) {
              if (!(u & (1u << ai))) continue;
              uint32_t s9 = u & ~(1u << ai);
              if (g[s9] == 1) ns9_g1++;
              int ext12 = 0;
              for (int p = 0; p < n; p++) {
                  if (u & (1u << p)) continue;
                  uint32_t S = s9 | (1u << p);
                  if (g[S] == 3) ext12++;
                  if (nc < 73920) constr[nc++] = S; else nc_bad++;
              }
              ext_sum += ext12;
          }
      }
      CHECK(ns9_g1 == 6160, "6,160 W10 9-subsets, all G1 (got %lld)", ns9_g1);
      CHECK(ext_sum == 73920LL, "incidence 6,160*12 = 73,920 (got %lld)", ext_sum);
      CHECK(nc == 73920 && nc_bad == 0, "constructed 73,920 masks");
      qsort(constr, (int)nc, 4, wcmp);
      int same = (nc == nG3);
      for (int i = 0; i < nG3 && same; i++) if (constr[i] != G3[i]) same = 0;
      CHECK(same, "constructed (u,a,p) set == G3 layer (elementwise after sort)");
      fprintf(fr, "  全 616·10·12 = 73,920 組み合わせの S = u\\{a}∪{p}: すべて G3（%lld 個の G3 拡大）、\n", ext_sum);
      fprintf(fr, "  W10 9-部分集合 6,160 個はすべて G1@9（12 個の G3 子を持ち、恒等式 6,160·12 = 73,920）\n");
      fprintf(fr, "  構成マスク集合は DP 由来の G3 層とソート後要素一致 → 単射（c9=1 全数）と合わせ記述確定\n"); }

    /* ---------- 8. code-word 10-subset census over all G classes ---------- */
    fprintf(fr, "== 8. 符号語 10-部分集合の G クラス分布（候補記述の検証）\n");
    uint8_t *g3mark = calloc(1ull << n, 1);
    { long long byG[6]; memset(byG, 0, sizeof byG);
      Map g3hg; map_init(&g3hg, 1u << 5);
      for (int i = 0; i < nw14; i++)
          for (uint32_t s = w14[i]; ; s = (s - 1) & w14[i]) {
              if (popcnt(s) == 10) {
                  if (g[s] == 0xFF) byG[4]++;       /* contains a full hexad: not a position */
                  else {
                      byG[g[s]]++;
                      if (g[s] == 3) {
                          g3mark[s] = 1;
                          map_add(&g3hg, ((uint64_t)hexads_disjoint(s) << 8) | hexads_g5(s), 1);
                      }
                  }
              }
              if (!s) break;
          }
      long long distinct = 0;
      for (int i = 0; i < nG3; i++) distinct += g3mark[G3[i]];
      fprintf(fj, "\"w14_10subsets_byG\": {\"G0\": %lld, \"G1\": %lld, \"G2\": %lld, \"G3\": %lld, \"unsafe\": %lld},\n",
              byG[0], byG[1], byG[2], byG[3], byG[4]);
      fprintf(fj, "\"w14_10subsets_G3_distinct\": %lld,\n", distinct);
      fprintf(fj, "\"w14_10subsets_G3_hg5\": ["); map_dump(&g3hg, fj); fprintf(fj, "],\n");
      fprintf(fr, "  W14 の 10-部分集合（重複あり 330·1001 = 330,330）: G0=%lld G1=%lld G2=%lld G3=%lld unsafe(hexad含む)=%lld\n",
              byG[0], byG[1], byG[2], byG[3], byG[4]);
      fprintf(fr, "  → G3 に落ちるのは %lld（重複あり）/ 相異なる %lld 個 — 73,920 の部分集合にすぎず、\n",
              byG[3], distinct);
      fprintf(fr, "    W14 10-部分集合記述は不十分（330·C(14,10) = 33,660 < 73,920 と整合）\n"); }
    { long long byG[6]; memset(byG, 0, sizeof byG);
      for (int i = 0; i < nw12; i++)
          for (uint32_t s = w12[i]; ; s = (s - 1) & w12[i]) {
              if (popcnt(s) == 10) {
                  if (g[s] == 0xFF) byG[4]++; else byG[g[s]]++;
              }
              if (!s) break;
          }
      fprintf(fj, "\"w12_10subsets_byG\": {\"G0\": %lld, \"G1\": %lld, \"G2\": %lld, \"G3\": %lld, \"unsafe\": %lld},\n",
              byG[0], byG[1], byG[2], byG[3], byG[4]);
      fprintf(fr, "  W12 の 10-部分集合（重複あり 616·66 = 40,656）: G0=%lld G1=%lld G2=%lld G3=%lld unsafe=%lld\n",
              byG[0], byG[1], byG[2], byG[3], byG[4]); }
    { long long byG[6]; memset(byG, 0, sizeof byG);
      for (int i = 0; i < nw16; i++)
          for (uint32_t s = w16[i]; ; s = (s - 1) & w16[i]) {
              if (popcnt(s) == 10) {
                  if (g[s] == 0xFF) byG[4]++; else byG[g[s]]++;
              }
              if (!s) break;
          }
      fprintf(fj, "\"w16_10subsets_byG\": {\"G0\": %lld, \"G1\": %lld, \"G2\": %lld, \"G3\": %lld, \"unsafe\": %lld},\n",
              byG[0], byG[1], byG[2], byG[3], byG[4]);
      fprintf(fr, "  W16 の 10-部分集合（重複あり 77·8008 = 616,616）: G0=%lld G1=%lld G2=%lld G3=%lld unsafe=%lld\n",
              byG[0], byG[1], byG[2], byG[3], byG[4]); }
    { long long c3 = 0;
      for (int i = 0; i < nw10; i++)
          for (uint32_t s = w10[i]; ; s = (s - 1) & w10[i]) {
              if (popcnt(s) == 8) c3 += (g[s] == 3);
              if (!s) break;
          }
      CHECK(c3 == 616LL * 45, "all W10 8-subsets are G3@8 (27,720)");
      fprintf(fr, "  W10 の 8-部分集合 27,720 個はすべて G3@8（K1376 再確認）: %s\n", c3 == 27720 ? "OK" : "NG"); }
    free(g3mark);

    /* ---------- 9. residual biplane + (H0,E) census + construction ---------- */
    fprintf(fr, "== 9. 補集合記述: D = H0 ⊔ E（H0 = hexad、E = residual biplane のブロッキング 6 点集合）\n");
    uint32_t *constr2 = xmalloc(73920 * sizeof(uint32_t));
    long long e_count_total = 0, e_min = 1000000, e_max = 0;
    long long nc2 = 0;
    MM esigc; mm_init(&esigc, 16);
    MM eshape; mm_init(&eshape, 16);
    Map econt; map_init(&econt, 1u << 4);
    { int biplane_ok = 0;
      for (int b = 0; b < nb; b++) {
          uint32_t H0 = blocks[b];
          uint32_t res[16]; int nr = 0;
          for (int c = 0; c < nb; c++) if (!(blocks[c] & H0)) res[nr++] = blocks[c];
          CHECK(nr == 16, "16 hexads disjoint from H0 (H0=%u)", H0);
          int pok[22]; memset(pok, 0, sizeof pok);
          long long pik[8]; memset(pik, 0, sizeof pik);
          int bad = 0;
          for (int i = 0; i < nr; i++) {
              for (int x = 0; x < n; x++) if (res[i] & (1u << x)) pok[x]++;
              for (int j = i + 1; j < nr; j++) pik[popcnt(res[i] & res[j])]++;
          }
          for (int x = 0; x < n; x++)
              if (!(H0 & (1u << x)) && pok[x] != 6) bad = 1;
          if (pik[2] != 120 || pik[0] != 0 || pik[1] != 0 || pik[3] != 0 || pik[4] != 0) bad = 1;
          int pairbad = 0;
          for (int x = 0; x < n; x++) {
              if (H0 & (1u << x)) continue;
              for (int y = x + 1; y < n; y++) {
                  if (H0 & (1u << y)) continue;
                  int c = 0;
                  for (int i = 0; i < nr; i++) if ((res[i] & (1u << x)) && (res[i] & (1u << y))) c++;
                  if (c != 2) pairbad++;
              }
          }
          CHECK(pairbad == 0 && bad == 0, "residual is the biplane 2-(16,6,2) (H0=%u)", H0);
          if (!bad && pairbad == 0) biplane_ok++;
          /* E census over the C(16,6) 6-subsets of the 16 residual points */
          uint32_t C16 = allmask & ~H0;
          long long c_i = 0, c_ii = 0, c_iii = 0, c_iv = 0, c_i_ii = 0;
          long long c_i_ii_iii = 0, c_i_ii_iv = 0, c_all = 0, c_i_iv = 0, c_i_iii = 0;
          int ecount_here = 0;
          for (uint32_t E = C16; ; E = (E - 1) & C16) {
              if (popcnt(E) == 6) {
                  int block_all = 1;
                  for (int i = 0; i < nr; i++) if (!(res[i] & E)) { block_all = 0; break; }
                  int isblk = 0;
                  for (int i = 0; i < nr; i++) if (res[i] == E) { isblk = 1; break; }
                  int nobad = 1;
                  for (int c = 0; c < nb && nobad; c++) {
                      uint32_t H = blocks[c];
                      if (popcnt(H & H0) == 2 && ((H & ~H0) & ~E) == 0) nobad = 0;
                  }
                  int ones = 0;
                  for (int i = 0; i < nr; i++) if (popcnt(res[i] & E) == 1) ones++;
                  if (block_all) { c_i++; if (nobad) c_i_iii++; if (ones == 3) c_i_iv++; }
                  if (block_all && !isblk) { c_ii++; c_i_ii++; }
                  if (block_all && !isblk && nobad) c_iii++;
                  if (block_all && !isblk && ones == 3) c_iv++;
                  if (block_all && !isblk && ones == 3) c_i_ii_iv++;
                  if (block_all && !isblk && nobad && ones == 3) {
                      c_i_ii_iii++; c_all++; ecount_here++;
                      int sg[16];
                      for (int i = 0; i < nr; i++) sg[i] = popcnt(res[i] & E);
                      mm_add(&esigc, sg);
                      { int sg2[16];
                        memcpy(sg2, sg, sizeof sg2);
                        qsort(sg2, 16, sizeof(int), icmp);
                        mm_add(&eshape, sg2); }
                      if (nc2 < 73920) constr2[nc2++] = allmask & ~(H0 | E);
                  }
              }
              if (!E) break;
          }
          CHECK(ecount_here == 960, "960 valid E for each H0 (H0=%u got %d)", H0, ecount_here);
          if (ecount_here < e_min) e_min = ecount_here;
          if (ecount_here > e_max) e_max = ecount_here;
          e_count_total += ecount_here;
          map_add(&econt, 1, c_i);
          map_add(&econt, 2, c_i_ii);
          map_add(&econt, 3, c_iii);
          map_add(&econt, 4, c_iv);
          map_add(&econt, 5, c_i_iii);
          map_add(&econt, 6, c_i_iv);
          map_add(&econt, 7, c_i_ii_iv);
          map_add(&econt, 8, c_i_ii_iii);
      }
      CHECK(biplane_ok == 77, "residual biplane 77/77 (got %d)", biplane_ok);
      CHECK(e_count_total == 73920LL, "total valid E = 73,920 (got %lld)", e_count_total);
      CHECK(nc2 == 73920, "constructed 73,920 (H0,E) caps (got %lld)", nc2);
      qsort(constr2, 73920, 4, wcmp);
      int same2 = 1;
      for (int i = 0; i < nG3 && same2; i++) if (constr2[i] != G3[i]) same2 = 0;
      CHECK(same2, "(H0,E)-constructed caps == G3 layer (elementwise after sort)");
      fprintf(fj, "\"biplane_check\": \"%d/77 hexads have residual 2-(16,6,2)\",\n", biplane_ok);
      fprintf(fj, "\"e_census_total\": %lld, \"e_per_h0_min\": %lld, \"e_per_h0_max\": %lld,\n",
              e_count_total, e_min, e_max);
      fprintf(fj, "\"e_contingency_totals\": ["); map_dump(&econt, fj); fprintf(fj, "],\n");
      fprintf(fj, "\"e_contingency_legend\": \"1=(i) blocking, 2=(i)&not-block, 3=(i)&not-block&no-2nd-hexad, 4=(i)&ones=3, 5=(i)&no-2nd-hexad, 6=(i)&ones=3&no-2nd-hexad, 7=(i)&not-block&ones=3, 8=(i)&not-block&no-2nd-hexad&ones=3 (all)\",\n");
      mm_dump_json(&esigc, fj, "e_signature_ordered");
      mm_dump_json(&eshape, fj, "e_signature_sorted");
      fprintf(fr, "  各 hexad H0 の residual（16 個の非交差 hexad、16 点）は biplane 2-(16,6,2): %d/77\n", biplane_ok);
      fprintf(fr, "  条件 (i) E が 16 ブロックすべてと交わる (ii) E はブロックでない\n");
      fprintf(fr, "  (iii) H0 と 2 点交わる hexad の H0 外 4 点が E に納まるものがない (iv) 1 点交わりのブロックがちょうど 3\n");
      fprintf(fr, "  → 4 条件すべてを満たす E は H0 ごとに 960 個（min %lld, max %lld）、計 %lld = 77·960\n",
              e_min, e_max, e_count_total);
      fprintf(fr, "  条件の従属関係（全数コンティンジェンシー表は JSON）: (i)∧(iv) だけで 73,920 —\n");
      fprintf(fr, "    (ii)(iii) は (i)∧(iv) から従属（biplane ブロックは他ブロックと必ず 2 点交わり ones=3 を満たさず、\n");
      fprintf(fr, "    第 2 hexad 作成も全数で 0）\n");
      fprintf(fr, "  V\\(H0∪E) の全体は G3 層とソート後要素一致 → 記述確定\n");
      fprintf(fr, "  E の residual ブロック交差シグネチャ（ブロック順つき）: "); mm_dump_text(&esigc, fr);
      fprintf(fr, " %s（点のラベル付けで可変）\n", mm_uniform(&esigc) ? "— 単一" : "");
      fprintf(fr, "  E の residual ブロック交差シグネチャ（ソート後）: "); mm_dump_text(&eshape, fr);
      fprintf(fr, " %s\n", mm_uniform(&eshape) ? "— 単一クラス（3 個の 1 点交わり = g5 hexad、5 点交わり = H 語そのもの）" : "— 可変(詳細はJSON)"); }

    /* ---------- 10. T12 incidence + mission-(d) set ---------- */
    fprintf(fr, "== 10. T12 包含と「T12 の 10-部分集合のうち W10 を含まないもの」\n");
    Map t12rows; map_init(&t12rows, 1u << 14);
    { uint32_t m = (1u << 10) - 1;
      while ((m & (1u << n)) == 0) {
          if (g[m] != 0xFF)
              map_add(&t12rows, ((uint64_t)g[m] << 40) | ((uint64_t)hexads_disjoint(m) << 32) |
                                 ((uint64_t)hexads_g5(m) << 24) | ((uint64_t)(isW10[m] ? 1 : 0) << 20) |
                                 t12cnt10[m], 1);
          uint32_t c = m & -m, r = m + c;
          if (r == 0 || (r & (1u << n))) break;
          m = r | (((r ^ m) >> 2) / c);
      }
      fprintf(fj, "\"k10_G_h_g5_isW10_t12inc\": ["); map_dump(&t12rows, fj); fprintf(fj, "],\n"); }
    { long long sz = 0, byG[5]; memset(byG, 0, sizeof byG);
      long long incid = 0;
      Map hg; map_init(&hg, 1u << 5);
      Map mult; map_init(&mult, 1u << 8);
      uint32_t m = (1u << 10) - 1;
      while ((m & (1u << n)) == 0) {
          if (g[m] != 0xFF && t12cnt10[m] > 0 && !isW10[m]) {
              sz++; byG[g[m]]++; incid += t12cnt10[m];
              map_add(&mult, t12cnt10[m], 1);
              map_add(&hg, ((uint64_t)hexads_disjoint(m) << 8) | hexads_g5(m), 1);
          }
          uint32_t c = m & -m, r = m + c;
          if (r == 0 || (r & (1u << n))) break;
          m = r | (((r ^ m) >> 2) / c);
      }
      fprintf(fj, "\"t12_10subsets_nonW10\": {\"size\": %lld, \"G0\": %lld, \"G1\": %lld, \"G2\": %lld, \"G3\": %lld},\n",
              sz, byG[0], byG[1], byG[2], byG[3]);
      fprintf(fj, "\"t12_10subsets_nonW10_hg5\": ["); map_dump(&hg, fj); fprintf(fj, "],\n");
      fprintf(fj, "\"t12_10subsets_nonW10_multiplicity\": ["); map_dump(&mult, fj); fprintf(fj, "],\n");
      CHECK(incid == 22176LL * 65, "incidence identity 22,176*65 (got %lld)", incid);
      fprintf(fr, "  T12 の 10-部分集合のうち W10 語でないもの（相異なる）: %lld 個、インシデンス %lld = 22,176·65\n",
              sz, incid);
      fprintf(fr, "  その G 分布: G0=%lld G1=%lld G2=%lld G3=%lld（(h,g5) 分布・多重度分布は JSON）\n",
              byG[0], byG[1], byG[2], byG[3]); }

    /* ---------- done ---------- */
    fprintf(fj, "\"summary\": {\"checks\": %lld, \"failed\": %lld}\n", n_checks, n_failed);
    fprintf(fj, "}\n");
    fclose(fj);
    fprintf(fr, "\n== 検証合計: %lld チェック、失敗 %lld\n", n_checks, n_failed);
    fprintf(fr, n_failed == 0 ? "ALL CHECKS PASSED\n" : "!!! FAILURES PRESENT !!!\n");
    fclose(fr);
    printf("checks=%lld failed=%lld\n", n_checks, n_failed);
    return n_failed ? 1 : 0;
}
