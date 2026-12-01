/*
 * group_closure.c -- close the spread-preserving symplectic permutations found by
 * stab_q7.c under composition (incremental closure from a small generating set).
 *
 * Reads stab_q7.bin, writes group_q7.bin (int32 count, then count*400 uint16
 * permutations).  NOTE: the order this program reports (235200) is larger than a
 * genuine spread stabiliser can be if there are 1176 spreads (which would give
 * 117600), so the reported order is flagged as an open discrepancy in README.md.
 * The orbit computation in orbits_q7.c only uses the four generating permutations
 * (indices 1, 7, 14, 56 of stab_q7.bin), each of which was independently verified
 * to be a collinearity-preserving, spread-preserving bijection of the 400 points.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define NP 400

static int32_t nCand = 0;
static uint16_t *cand = NULL;

static uint16_t *G = NULL;
static int nG = 0, capG = 0;

#define TSIZE (1 << 22)
static int32_t *tab = NULL;
static uint32_t tmask = TSIZE - 1;

static uint32_t hash_perm(const uint16_t *p) {
    uint32_t h = 2166136261u;
    for (int i = 0; i < NP; i++) { h ^= (uint32_t)p[i]; h *= 16777619u; }
    h ^= h >> 15;
    return h & tmask;
}

static int find_perm(const uint16_t *p) {
    uint32_t h = hash_perm(p);
    while (tab[h]) {
        int idx = tab[h] - 1;
        if (memcmp(G + (size_t)idx * NP, p, NP * sizeof(uint16_t)) == 0) return idx;
        h = (h + 1) & tmask;
    }
    return -1;
}

static void add_perm(const uint16_t *p) {
    if (nG == capG) {
        capG = capG ? capG * 2 : 4096;
        G = realloc(G, (size_t)capG * NP * sizeof(uint16_t));
        if (!G) { fprintf(stderr, "oom\n"); exit(1); }
    }
    memcpy(G + (size_t)nG * NP, p, NP * sizeof(uint16_t));
    uint32_t h = hash_perm(p);
    while (tab[h]) h = (h + 1) & tmask;
    tab[h] = nG + 1;
    nG++;
}

static uint16_t tmp[NP];

static void closure(const int *gens, int ng) {
    for (int i = 0; i < nG; i++) {
        for (int t = 0; t < ng; t++) {
            const uint16_t *g = G + (size_t)gens[t] * NP;
            const uint16_t *a = G + (size_t)i * NP;
            for (int p = 0; p < NP; p++) tmp[p] = a[g[p]];
            if (find_perm(tmp) < 0) add_perm(tmp);
        }
    }
}

int main(void) {
    FILE *f = fopen("stab_q7.bin", "rb");
    if (!f) { fprintf(stderr, "stab_q7.bin missing\n"); return 1; }
    if (fread(&nCand, sizeof(int32_t), 1, f) != 1) return 1;
    cand = malloc((size_t)nCand * NP * sizeof(uint16_t));
    if (fread(cand, NP * sizeof(uint16_t), (size_t)nCand, f) != (size_t)nCand) return 1;
    fclose(f);
    printf("candidate symmetries: %d\n", nCand);

    tab = calloc(TSIZE, sizeof(int32_t));
    if (!tab) { fprintf(stderr, "oom tab\n"); return 1; }

    uint16_t id[NP];
    for (int p = 0; p < NP; p++) id[p] = (uint16_t)p;
    add_perm(id);

    int gens[64];
    int ng = 0;
    gens[ng++] = 0;
    for (int c = 0; c < nCand; c++) {
        const uint16_t *p = cand + (size_t)c * NP;
        if (find_perm(p) >= 0) continue;
        add_perm(p);
        gens[ng++] = nG - 1;
        closure(gens, ng);
        printf("  + generator %d -> |G| = %d\n", c, nG);
        if (ng >= 60) { fprintf(stderr, "too many generators\n"); break; }
    }
    printf("GROUP_ORDER %d (flagged: see README on the spread-count discrepancy)\n", nG);
    printf("PSp(4,7) order = 138297600 ; quotient = %.6f\n", 138297600.0 / nG);

    f = fopen("group_q7.bin", "wb");
    int32_t cc = nG;
    fwrite(&cc, sizeof(int32_t), 1, f);
    fwrite(G, NP * sizeof(uint16_t), (size_t)nG, f);
    fclose(f);
    printf("wrote group_q7.bin (%d elements, %d generators)\n", nG, ng - 1);
    return 0;
}
