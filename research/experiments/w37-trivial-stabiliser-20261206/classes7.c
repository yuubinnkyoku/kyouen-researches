/* Exact Sp(4,7) conjugacy classes of the prime-order representatives.
 *
 * Generators: every symplectic transvection t_u(x) = x + <x,u>u over the 400
 * projective points u.  Transvections generate Sp(4,q), so a BFS with all of
 * them returns the FULL Sp-conjugacy class, not a subgroup orbit.  That is what
 * makes the "are these two representatives conjugate?" answer exact.
 *
 * Matrices are 16 entries in 0..6, packed 3 bits each into a 48-bit key; the
 * hash table also stores a class id so a later representative is recognised as
 * conjugate to an earlier class.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define Q 7
#define NV 400
typedef uint64_t key_t;

static inline uint64_t enc(const int *m) {
    uint64_t k = 0;
    for (int i = 0; i < 16; i++) k |= ((uint64_t)m[i]) << (3 * i);
    return k;
}
static inline void dec(key_t k, int *m) {
    for (int i = 0; i < 16; i++) m[i] = (int)((k >> (3 * i)) & 7u);
}
static inline void mmul(const int *a, const int *b, int *c) {
    for (int i = 0; i < 4; i++)
        for (int j = 0; j < 4; j++) {
            int s = 0;
            for (int k = 0; k < 4; k++) s += a[4 * i + k] * b[4 * k + j];
            c[4 * i + j] = s % Q;
        }
}
static void minv(const int *a, int *out) {
    int m[4][8];
    for (int i = 0; i < 4; i++) {
        for (int j = 0; j < 4; j++) m[i][j] = a[4 * i + j];
        for (int j = 0; j < 4; j++) m[i][4 + j] = (i == j);
    }
    for (int c = 0; c < 4; c++) {
        int p = -1;
        for (int r = c; r < 4; r++) if (m[r][c]) { p = r; break; }
        if (p < 0) { printf("singular generator\n"); exit(1); }
        for (int j = 0; j < 8; j++) { int t = m[c][j]; m[c][j] = m[p][j]; m[p][j] = t; }
        int ip = 1; while ((m[c][c] * ip) % Q != 1) ip++;
        for (int j = 0; j < 8; j++) m[c][j] = (m[c][j] * ip) % Q;
        for (int r = 0; r < 4; r++) if (r != c && m[r][c]) {
            int f = m[r][c];
            for (int j = 0; j < 8; j++) m[r][j] = ((m[r][j] - f * m[c][j]) % Q + Q) % Q;
        }
    }
    for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) out[4 * i + j] = m[i][4 + j];
}

/* hash table; key 0 is the empty sentinel (no invertible matrix packs to 0) */
#ifndef HBITS
#define HBITS 25
#endif
#define HSIZE (1u << HBITS)
static key_t *keys;
static uint8_t *cid;

static inline size_t hpos(key_t k) {
    k ^= k >> 33; k *= 0xff51afd7ed558ccdULL; k ^= k >> 33;
    return (size_t)(k & (HSIZE - 1));
}
static int ht_find(key_t k) {
    size_t h = hpos(k);
    while (keys[h]) { if (keys[h] == k) return cid[h]; h = (h + 1) & (HSIZE - 1); }
    return 0;
}
static int ht_put(key_t k, uint8_t c) {         /* 1 if newly inserted */
    size_t h = hpos(k);
    while (keys[h]) {
        if (keys[h] == k) { return 0; }
        h = (h + 1) & (HSIZE - 1);
    }
    keys[h] = k; cid[h] = c; return 1;
}

static int pts[NV][4];
static int gens[NV][16], ginv[NV][16];

static int bilin(const int *x, const int *y) {
    return ((x[0]*y[2] - x[2]*y[0] + x[1]*y[3] - x[3]*y[1]) % Q + Q) % Q;
}

int main(int argc, char **argv) {
    int np = 0;
    for (int a = 0; a < 2401 && np < NV; a++) {
        int v[4] = {a % 7, (a / 7) % 7, (a / 49) % 7, (a / 343) % 7};
        int first = -1;
        for (int i = 0; i < 4; i++) if (v[i]) { first = i; break; }
        if (first < 0 || v[first] != 1) continue;
        for (int i = 0; i < 4; i++) pts[np][i] = v[i];
        np++;
    }
    if (np != NV) { printf("point count %d != %d\n", np, NV); return 1; }

    for (int u = 0; u < NV; u++) {
        for (int j = 0; j < 4; j++) {
            int e[4] = {0,0,0,0}; e[j] = 1;
            int c = bilin(e, pts[u]);
            for (int i = 0; i < 4; i++)
                gens[u][4 * i + j] = ((e[i] + c * pts[u][i]) % Q + Q) % Q;
        }
        for (int j = 0; j < 4; j++)
            for (int k = j; k < 4; k++) {
                int ej[4] = {0,0,0,0}, ek[4] = {0,0,0,0}, x[4], y[4];
                ej[j] = 1; ek[k] = 1;
                for (int i = 0; i < 4; i++) {
                    x[i] = 0; y[i] = 0;
                    for (int t = 0; t < 4; t++) {
                        x[i] += gens[u][4*i+t] * ej[t];
                        y[i] += gens[u][4*i+t] * ek[t];
                    }
                    x[i] %= Q; y[i] %= Q;
                }
                if (bilin(x, y) != bilin(ej, ek)) { printf("gen %d fails\n", u); return 1; }
            }
        minv(gens[u], ginv[u]);
    }
    printf("400 transvections built, form-preserving, inverted\n"); fflush(stdout);

    keys = calloc(HSIZE, sizeof(key_t));
    cid  = calloc(HSIZE, sizeof(uint8_t));
    if (!keys || !cid) { printf("alloc failed\n"); return 1; }

    int stride = 1;
    int argbase = 1;
    if (argc > 1 && !strcmp(argv[1], "--stride")) { stride = atoi(argv[2]); argbase = 3; }
    int nrep = (argc - argbase) / 18;
    int ng = 0;
    int *gsel = malloc(NV * sizeof(int));
    for (int u = 0; u < NV; u += stride) gsel[ng++] = u;
    printf("using %d of %d transvections as generators\n", ng, NV); fflush(stdout);
    int nclass = 0;
    long long sizes[64] = {0};
    char names[64][64];
    for (int r = 0; r < nrep; r++) {
        const char *name = argv[argbase + 18 * r];
        int ord = atoi(argv[argbase + 1 + 18 * r]);
        int m[16];
        for (int i = 0; i < 16; i++) m[i] = atoi(argv[argbase + 2 + 18 * r + i]);
        key_t g = enc(m);
        int prev = ht_find(g);
        if (prev) {
            printf("%-9s order=%d CONJUGATE to class %d (%s) size=%lld\n",
                   name, ord, prev, names[prev], sizes[prev]);
            fflush(stdout); continue;
        }
        nclass++;
        snprintf(names[nclass], 64, "%s", name);
        uint8_t me = (uint8_t)nclass;
        ht_put(g, me);
        size_t cap = 1024, n = 1;
        key_t *cur = malloc(cap * sizeof(key_t));
        cur[0] = g;
        long long count = 1, lastreport = 0;
        int h[16], t1[16], t2[16];
        while (n) {
            size_t nextn = 0, nextcap = cap, newn = 0;
            key_t *nxt = malloc(nextcap * sizeof(key_t));
            for (size_t idx = 0; idx < n; idx++) {
                dec(cur[idx], h);
                for (int gi = 0; gi < ng; gi++) {
                    int u = gsel[gi];
                    mmul(gens[u], h, t1);
                    mmul(t1, ginv[u], t2);
                    key_t k = enc(t2);
                    if (ht_put(k, me)) {
                        if (newn == nextcap) { nextcap *= 2; nxt = realloc(nxt, nextcap * sizeof(key_t)); }
                        nxt[newn++] = k;
                        count++;
                    }
                }
            }
            free(cur); cur = nxt; n = newn; cap = nextcap;
            if (count - lastreport >= 200000) {
                lastreport = count;
                printf("    ... %s: %lld\n", name, count); fflush(stdout);
            }
            (void)nextn;
        }
        free(cur);
        sizes[nclass] = count;
        printf("%-9s order=%d class=%d size=%lld\n", name, ord, nclass, count);
        fflush(stdout);
    }
    printf("\n%d distinct classes among the representatives\n", nclass);
    long long tot7 = 0, tot3 = 0, tot5 = 0;
    for (int c = 1; c <= nclass; c++) {
        printf("  class %d (%s) size %lld\n", c, names[c], sizes[c]);
    }
    return 0;
}
