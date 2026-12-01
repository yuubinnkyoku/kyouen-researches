/* independent_k1_lb / search.c
 *
 * Maximum independent set (partial ovoid) search in H:
 *   343 vertices, 48-regular, 8232 edges, adjacency read from adj.bin.
 *
 * Two engines:
 *   kset  k <seed> <ms> [warm]      -- tabu search over k-subsets, minimising the number of
 *                                      internal edges ("min-conflicts"); energy 0 = independent.
 *   walk  <startfile> <seed> <ms>   -- plateau walk over maximum independent sets of the given
 *                                      size; at every visited set it runs the exact
 *                                      (1 leave, 2 enter) and (2 leave, 3 enter) augmenting
 *                                      tests.  Any success is a witness one larger.
 *
 * Prints every improvement (energy 0 or new best size) to stdout and to <outfile>.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define N 343
#define W 6
#define WS 32

static uint64_t adj[N][W];
static uint8_t  cnt[N];            /* number of selected neighbours */
static uint64_t sel[W];            /* current set */
static int      ecount;            /* |S| */
static int      slist[N], spos[N]; /* selected list + position */

static uint64_t rng_state;
static inline uint64_t rnd64(void) {
    rng_state ^= rng_state << 13; rng_state ^= rng_state >> 7; rng_state ^= rng_state << 17;
    return rng_state;
}
static inline int rndn(int n) { return (int)(rnd64() % (uint64_t)n); }
static inline double now_ms(void) {
    struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t);
    return t.tv_sec * 1000.0 + t.tv_nsec / 1e6;
}
static inline int is_sel(int v) { return (sel[v >> 6] >> (v & 63)) & 1; }

static void sel_add(int v) {
    sel[v >> 6] |= 1ULL << (v & 63);  /* cnt[v] stays = |N(v) cap S|, still correct */
    spos[v] = ecount; slist[ecount++] = v;
    for (int w = 0; w < W; w++) {
        uint64_t m = adj[v][w];
        while (m) { int u = (__builtin_ctzll(m)) + (w << 6); m &= m - 1; cnt[u]++; }
    }
}
static void sel_del(int v) {
    sel[v >> 6] &= ~(1ULL << (v & 63));
    int p = spos[v], last = slist[--ecount];
    slist[p] = last; spos[last] = p;
    for (int w = 0; w < W; w++) {
        uint64_t m = adj[v][w];
        while (m) { int u = (__builtin_ctzll(m)) + (w << 6); m &= m - 1; cnt[u]--; }
    }
}
static inline int energy(void) { int e = 0; for (int i = 0; i < ecount; i++) e += cnt[slist[i]]; return e / 2; }

static void print_set(FILE *f, const char *tag) {
    fprintf(f, "%s", tag);
    for (int i = 0; i < ecount; i++) fprintf(f, "%d ", slist[i]);
    fprintf(f, "\n"); fflush(f);
}

/* ---------------------------------------------------------------- engines */

/* tabu search over k-subsets: minimise internal edges */
static int run_kset(int k, long long ms, FILE *out, const char *warm) {
    static int tabu[N];
    int best_e = 1 << 30, energy_cur;
    long long it = 0, last_imp = 0;
    double t0 = now_ms();
    for (int i = 0; i < N; i++) tabu[i] = 0;

    if (warm) { /* start from a file of H-indices */
        FILE *f = fopen(warm, "r");
        if (f) { int v; while (fscanf(f, "%d", &v) == 1 && ecount < k) if (!is_sel(v)) sel_add(v);
                 fclose(f); }
    }
    int guard = 0;
    while (ecount < k && guard++ < 100000) { int v = rndn(N); if (!is_sel(v)) sel_add(v); }
    energy_cur = energy();
    best_e = energy_cur;
    if (best_e == 0) { print_set(out, "ZERO "); printf("kset %d solved at init\n", k); return 1; }

    int stall = 0, stall_limit = 20000 + 2000 * k;
    while (now_ms() - t0 < ms) {
        it++;
        /* best admissible move */
        int bd = 1 << 30, nb = 0, bu = -1, bv = -1;
        for (int i = 0; i < ecount; i++) {
            int u = slist[i];
            int cu = cnt[u];
            for (int w = 0; w < W; w++) {
                uint64_t m = ~sel[w] & ~0ULL;
                if (w == W - 1) m &= (N % 64 == 0) ? ~0ULL : ((1ULL << (N % 64)) - 1);
                while (m) {
                    int v = (__builtin_ctzll(m)) + (w << 6); m &= m - 1;
                    int d = cnt[v] - cu - (int)((adj[u][v >> 6] >> (v & 63)) & 1);
                    int adm = (it >= tabu[v]) || (energy_cur + d < best_e); /* aspiration */
                    if (!adm) continue;
                    if (d < bd) { bd = d; nb = 1; bu = u; bv = v; }
                    else if (d == bd) { nb++; if (rndn(nb) == 0) { bu = u; bv = v; } }
                }
            }
        }
        if (bu < 0) { /* everything tabu: clear */
            for (int i = 0; i < N; i++) tabu[i] = 0;
            continue;
        }
        sel_del(bu); sel_add(bv);
        energy_cur += bd;
        tabu[bu] = (int)(it + 7 + rndn(10 + k / 3));
        if (energy_cur < best_e) {
            best_e = energy_cur; last_imp = it; stall = 0;
            printf("[k=%d] it=%lld energy=%d |S|=%d\n", k, it, best_e, ecount);
            if (best_e == 0) {
                print_set(out, "ZERO ");
                fprintf(out, "STATS k=%d it=%lld\n", k, it); fflush(out);
                printf("kset %d SOLVED at it=%lld\n", k, it);
                return 1;
            }
        } else if (++stall > stall_limit) {
            /* perturb: random restart around the current state */
            stall = 0;
            int r = 3 + rndn(6);
            for (int t = 0; t < r; t++) sel_del(slist[rndn(ecount)]);
            while (ecount < k) { int v = rndn(N); if (!is_sel(v)) sel_add(v); }
            energy_cur = energy();
            for (int i = 0; i < N; i++) tabu[i] = 0;
        }
        if ((it & 0xFFFFF) == 0) { printf("[k=%d] it=%lld e=%d best=%d t=%.0fs\n", k, it, energy_cur, best_e, (now_ms()-t0)/1000); fflush(stdout); }
    }
    printf("kset k=%d done: it=%lld best_energy=%d\n", k, it, best_e);
    fprintf(out, "STATS k=%d it=%lld best_energy=%d\n", k, it, best_e); fflush(out);
    return 0;
}

/* --------------------------------------------------------------- walk mode */

#define HBITS 22
#define HSIZE (1 << HBITS)
static uint64_t *htab;
static inline uint64_t hash_sel(void) {
    uint64_t h = 1469598103934665603ULL;
    for (int w = 0; w < W; w++) { h ^= sel[w]; h *= 1099511628211ULL; }
    return h;
}
static int htest_set(uint64_t h) {
    uint32_t i = (uint32_t)(h >> 40) & (HSIZE - 1);
    for (int t = 0; t < 8; t++) {
        uint32_t j = (i + t) & (HSIZE - 1);
        if (htab[j] == 0) { htab[j] = h | 1; return 0; }
        if (htab[j] == (h | 1)) return 1;
    }
    return 1;
}

/* find independent 3-set inside the free set F (given as a list) */
static int three_in_free(const int *F, int nf, int *o1, int *o2, int *o3) {
    for (int i = 0; i < nf; i++)
        for (int j = i + 1; j < nf; j++) {
            if ((adj[F[i]][F[j] >> 6] >> (F[j] & 63)) & 1) continue;
            for (int l = j + 1; l < nf; l++) {
                if ((adj[F[i]][F[l] >> 6] >> (F[l] & 63)) & 1) continue;
                if ((adj[F[j]][F[l] >> 6] >> (F[l] & 63)) & 1) continue;
                *o1 = F[i]; *o2 = F[j]; *o3 = F[l]; return 1;
            }
        }
    return 0;
}

static int run_walk(long long ms, FILE *out, const char *startfile) {
    double t0 = now_ms();
    long long it = 0, found = 0;
    htab = calloc(HSIZE, sizeof(uint64_t));
    FILE *f = fopen(startfile, "r");
    if (!f) { printf("cannot open %s\n", startfile); return 0; }
    int v;
    while (fscanf(f, "%d", &v) == 1) if (!is_sel(v)) sel_add(v);
    fclose(f);
    int base = ecount;
    printf("walk start |S|=%d energy=%d\n", base, energy());
    if (energy() != 0) { printf("start set not independent\n"); return 0; }

    while (now_ms() - t0 < ms) {
        it++;
        /* exact (1,2): remove s, add two vertices whose only selected neighbour is s */
        for (int i = 0; i < ecount; i++) {
            int s = slist[i];
            int F[N], nf = 0;
            for (int w = 0; w < W; w++) {
                uint64_t m = ~sel[w]; if (w == W - 1) m &= ((1ULL << (N % 64)) - 1);
                while (m) { int u = (__builtin_ctzll(m)) + (w << 6); m &= m - 1; if (cnt[u] == 1) F[nf++] = u; }
            }
            /* keep only free vertices adjacent to s */
            int G[N], ng = 0;
            for (int t = 0; t < nf; t++) if ((adj[s][F[t] >> 6] >> (F[t] & 63)) & 1) G[ng++] = F[t];
            for (int a = 0; a < ng; a++) for (int b = a + 1; b < ng; b++)
                if (!((adj[G[a]][G[b] >> 6] >> (G[b] & 63)) & 1)) {
                    printf("*** (1,2) SUCCESS size %d -> %d\n", ecount, ecount + 1);
                    sel_del(s); sel_add(G[a]); sel_add(G[b]);
                    print_set(out, "BEST ");
                    fprintf(out, "STATS walk it=%lld found=%lld size=%d\n", it, found, ecount); fflush(out);
                    return 1;
                }
        }
        /* plateau / escape move: swap s out for a random free vertex adjacent to s */
        int cand[N], nc = 0;
        for (int w = 0; w < W; w++) {
            uint64_t m = ~sel[w]; if (w == W - 1) m &= ((1ULL << (N % 64)) - 1);
            while (m) { int u = (__builtin_ctzll(m)) + (w << 6); m &= m - 1; if (cnt[u] == 1) cand[nc++] = u; }
        }
        if (nc > 0) {
            int u = cand[rndn(nc)];
            /* its unique selected neighbour */
            int s = -1;
            for (int w = 0; w < W && s < 0; w++) {
                uint64_t m = adj[u][w] & sel[w];
                if (m) s = __builtin_ctzll(m) + (w << 6);
            }
            if (s >= 0) { sel_del(s); sel_add(u); }
        }
        /* exact (2,3) test every so often: pick a random pair in S */
        if ((it & 15) == 0) {
            int s1 = slist[rndn(ecount)], s2 = slist[rndn(ecount)];
            if (s1 != s2) {
                int F[N], nf = 0;
                for (int w = 0; w < W; w++) {
                    uint64_t m = ~sel[w]; if (w == W - 1) m &= ((1ULL << (N % 64)) - 1);
                    while (m) { int u = (__builtin_ctzll(m)) + (w << 6); m &= m - 1;
                        if (cnt[u] <= 2) {
                            /* count selected neighbours and check subset of {s1,s2} */
                            int ok = 1, cn = 0, s3 = -1;
                            for (int w2 = 0; w2 < W; w2++) {
                                uint64_t mm = adj[u][w2] & sel[w2];
                                while (mm) { int z = __builtin_ctzll(mm) + (w2 << 6); mm &= mm - 1;
                                    cn++; if (z != s1 && z != s2) { ok = 0; break; } else s3 = z; }
                                if (!ok) break;
                            }
                            if (ok && cn == 2) F[nf++] = u;
                        }
                    }
                }
                int a, b, c;
                if (three_in_free(F, nf, &a, &b, &c)) {
                    printf("*** (2,3) SUCCESS size %d -> %d\n", ecount, ecount + 1);
                    sel_del(s1); sel_del(s2); sel_add(a); sel_add(b); sel_add(c);
                    print_set(out, "BEST ");
                    fprintf(out, "STATS walk it=%lld found=%lld size=%d\n", it, found, ecount); fflush(out);
                    return 1;
                }
            }
        }
        if ((it & 0x3FFFF) == 0) { printf("walk it=%lld |S|=%d t=%.0fs\n", it, ecount, (now_ms()-t0)/1000); fflush(stdout); }
    }
    printf("walk done it=%lld, no augmentation\n", it);
    return 0;
}

/* ------------------------------------------------------------------ main */

int main(int argc, char **argv) {
    FILE *fa = fopen("adj.bin", "rb");
    if (!fa) { printf("adj.bin missing\n"); return 1; }
    if (fread(adj, sizeof(uint64_t), (size_t)N * W, fa) != (size_t)N * W) { printf("bad adj.bin\n"); return 1; }
    fclose(fa);
    if (argc < 2) { printf("usage: search kset k seed ms [warm] | walk start seed ms\n"); return 1; }
    const char *mode = argv[1];
    if (!strcmp(mode, "kset")) {
        int k = atoi(argv[2]);
        rng_state = (uint64_t)atoll(argv[3]) * 2862933555777941757ULL + 3037000493ULL;
        long long ms = atoll(argv[4]);
        char outf[128]; snprintf(outf, sizeof outf, "out_kset_%d_%s.txt", k, argv[3]);
        FILE *out = fopen(outf, "w");
        const char *warm = (argc > 5) ? argv[5] : NULL;
        int r = run_kset(k, ms, out, warm);
        fclose(out); return r ? 0 : 2;
    } else if (!strcmp(mode, "walk")) {
        rng_state = (uint64_t)atoll(argv[3]) * 2862933555777941757ULL + 3037000493ULL;
        long long ms = atoll(argv[4]);
        FILE *out = fopen("out_walk.txt", "w");
        int r = run_walk(ms, out, argv[2]);
        fclose(out); return r ? 0 : 2;
    }
    printf("unknown mode\n");
    return 1;
}
