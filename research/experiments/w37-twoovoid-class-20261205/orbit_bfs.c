/* Capped / closure BFS of a 100-point subset of a 400-point set under a list
 * of permutations.  Used as an INDEPENDENT cross-check of the group-theoretic
 * orbit size |G|/|G_S| (which is the exact number; this program is exact only
 * when it reaches closure).
 *
 * usage:  orbit_bfs <gens.txt> <seed.txt> <cap> <hashlog>
 *   gens.txt : first line "k n"; then k lines of n ints (permutation p, p[x]=image)
 *   seed.txt : n ints, 0/1
 *   cap      : stop after cap distinct members (report capped=1)
 *   hashlog  : log2 of the hash table size
 * prints:  lines "depth d total t +new" and a final line
 *          "RESULT total=<t> closed=<0|1> depth=<d>"
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define NBITS 400
#define NW ((NBITS + 63) / 64)

static int npoints;
static int ngens;
static int (*gens)[NBITS];

typedef struct { uint64_t w[NW]; } mask_t;

static mask_t *table;
static uint64_t tabsize;
static uint64_t tabmask;

static inline uint64_t hash_mask(const mask_t *m) {
    uint64_t h = 0x9E3779B97F4A7C15ULL;
    for (int i = 0; i < NW; i++) {
        uint64_t x = m->w[i] + 0x9E3779B97F4A7C15ULL + (h << 6) + (h >> 2);
        x *= 0xff51afd7ed558ccdULL;
        x ^= x >> 33;
        h ^= x;
        h *= 0xc4ceb9fe1a85ec53ULL;
        h ^= h >> 29;
    }
    return h;
}

static inline int mask_eq(const mask_t *a, const mask_t *b) {
    for (int i = 0; i < NW; i++) if (a->w[i] != b->w[i]) return 0;
    return 1;
}

/* returns 1 if newly inserted */
static int insert(mask_t m) {
    uint64_t h = hash_mask(&m) & tabmask;
    for (;;) {
        if (table[h].w[0] == 0 && table[h].w[1] == 0 && table[h].w[2] == 0 &&
            table[h].w[3] == 0 && table[h].w[4] == 0 && table[h].w[5] == 0 &&
            table[h].w[6] == 0) {
            table[h] = m;
            return 1;
        }
        if (mask_eq(&table[h], &m)) return 0;
        h = (h + 1) & tabmask;
    }
}

static void apply(const mask_t *src, const int *p, mask_t *dst) {
    memset(dst, 0, sizeof(*dst));
    for (int w = 0; w < NW; w++) {
        uint64_t x = src->w[w];
        while (x) {
            int b = __builtin_ctzll(x);
            x &= x - 1;
            int i = w * 64 + b;
            if (i >= npoints) break;
            int y = p[i];
            dst->w[y >> 6] |= 1ULL << (y & 63);
        }
    }
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: %s gens seed cap hashlog\n", argv[0]); return 2; }
    FILE *fg = fopen(argv[1], "r");
    if (!fg) { perror("gens"); return 2; }
    if (fscanf(fg, "%d %d", &ngens, &npoints) != 2) { fprintf(stderr, "bad gens header\n"); return 2; }
    gens = malloc(sizeof(int[NBITS]) * ngens);
    for (int g = 0; g < ngens; g++)
        for (int i = 0; i < npoints; i++)
            if (fscanf(fg, "%d", &gens[g][i]) != 1) { fprintf(stderr, "bad gen data\n"); return 2; }
    fclose(fg);

    FILE *fs = fopen(argv[2], "r");
    if (!fs) { perror("seed"); return 2; }
    mask_t seed;
    memset(&seed, 0, sizeof(seed));
    for (int i = 0; i < npoints; i++) {
        int v;
        if (fscanf(fs, "%d", &v) != 1) { fprintf(stderr, "bad seed\n"); return 2; }
        if (v) seed.w[i >> 6] |= 1ULL << (i & 63);
    }
    fclose(fs);

    uint64_t cap = strtoull(argv[3], NULL, 10);
    int hashlog = atoi(argv[4]);
    tabsize = 1ULL << hashlog;
    tabmask = tabsize - 1;
    table = calloc(tabsize, sizeof(mask_t));
    if (!table) { fprintf(stderr, "alloc failed\n"); return 2; }

    insert(seed);
    uint64_t total = 1;
    mask_t *front = malloc(sizeof(mask_t) * 1024);
    mask_t *next = malloc(sizeof(mask_t) * 1024);
    uint64_t fcap = 1024, ncap = 1024;
    front[0] = seed;
    uint64_t fsz = 1;
    int depth = 0;
    printf("depth %d total %llu +1\n", depth, (unsigned long long)total);
    while (fsz) {
        uint64_t nsz = 0;
        depth++;
        for (uint64_t i = 0; i < fsz; i++) {
            for (int g = 0; g < ngens; g++) {
                mask_t out;
                apply(&front[i], gens[g], &out);
                if (insert(out)) {
                    if (nsz == ncap) { ncap *= 2; next = realloc(next, sizeof(mask_t) * ncap); }
                    next[nsz++] = out;
                    total++;
                    if (total >= cap) {
                        printf("RESULT total=%llu closed=0 depth=%d\n", (unsigned long long)total, depth);
                        return 0;
                    }
                }
            }
        }
        printf("depth %d total %llu +%llu\n", depth, (unsigned long long)total, (unsigned long long)nsz);
        mask_t *tmp = front; front = next; next = tmp;
        uint64_t tc = fcap; fcap = ncap; ncap = tc;
        fsz = nsz;
        fflush(stdout);
    }
    printf("RESULT total=%llu closed=1 depth=%d\n", (unsigned long long)total, depth);
    return 0;
}
