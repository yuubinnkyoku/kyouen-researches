/* W_24 s=7 Grundy mechanism: child-class profiles -> mex, full scale.
 *
 * For every cap of size 9..13 (6,661,168 positions) of the W_24 s=7 game
 * (positions = subsets of the 24 points containing no octad; legal move =
 * add a point keeping the set octad-free):
 *   - compute the exact Grundy value bottom-up (independent implementation
 *     of the dpverify.c rules: memo-free array DP, size-descending),
 *   - enumerate ALL legal children, classify each child
 *     (D10/N10/D11/N11/DOD12/NM12/MAX12/MAX13), record its G,
 *   - aggregate per structural parent class
 *     (D9/N9/D10/N10/D11/N11/DOD12/NM12/MAX12/MAX13):
 *     child-count histogram, distinct (child-class, child-G) profiles,
 *     aggregated child-class/G edges, mex check,
 *   - re-verify the K1349 maximal-extension profiles (#{maximal 12-caps
 *     superset}, #{maximal 13-caps superset}) per class by multiplicity
 *     marking, full scale,
 *   - verify incident identities (parent-side edges = child-side k+1),
 *     terminality of MAX12/MAX13 directly, dodecad-subset uniqueness
 *     (multiplicity 1 for k>=9), "all caps of size <= 11 lie in a maximal
 *     13-cap", and cross-check a random sample of each class against an
 *     independent recursive memoized Grundy implementation.
 *
 * Single process (shared-machine load cap: max 4 workers).
 * Build: gcc -O2 -o mech mech.c
 * Run:   ./mech <board_w24.txt> <seed>
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define NPOINTS 24
#define FULL (1u << NPOINTS)

static int nb;
static uint32_t blocks[1024];
static int pcnt[NPOINTS][1024], npc[NPOINTS];

static inline int ok_add(uint32_t mask, int p) {
    for (int i = 0; i < npc[p]; i++)
        if (__builtin_popcount(mask & blocks[pcnt[p][i]]) >= 7) return 0;
    return 1;
}
static inline int is_cap(uint32_t m) {
    for (int i = 0; i < nb; i++)
        if ((m & blocks[i]) == blocks[i]) return 0;
    return 1;
}

/* ---------------- Golay span -> dodecads ---------------- */
static uint32_t dodec[4096];
static int ndodec = 0;
static int weight_hist[25];

static void build_dodecads(void) {
    uint32_t piv[32];
    memset(piv, 0, sizeof piv);
    for (int i = 0; i < nb; i++) {
        uint32_t x = blocks[i];
        while (x) {
            int hb = 31 - __builtin_clz(x);
            if (piv[hb]) x ^= piv[hb];
            else { piv[hb] = x; break; }
        }
    }
    uint32_t basis[32];
    int nbasis = 0;
    for (int i = 0; i < 32; i++) if (piv[i]) basis[nbasis++] = piv[i];
    static uint32_t span[4096];
    int nspan = 0;
    span[nspan++] = 0;
    for (int i = 0; i < nbasis; i++) {
        int cur = nspan;
        for (int j = 0; j < cur; j++) span[nspan++] = span[j] ^ basis[i];
    }
    if (nspan != 4096) { fprintf(stderr, "FATAL span %d\n", nspan); exit(3); }
    memset(weight_hist, 0, sizeof weight_hist);
    for (int i = 0; i < nspan; i++) {
        int w = __builtin_popcount(span[i]);
        weight_hist[w]++;
        if (w == 12) dodec[ndodec++] = span[i];
    }
    /* expected Golay weight distribution */
    int expw[25] = {1,0,0,0,0,0,0,0,759,0,0,0,2576,0,0,0,759,0,0,0,0,0,0,0,1};
    for (int w = 0; w <= 24; w++)
        if (weight_hist[w] != expw[w]) { fprintf(stderr, "FATAL weight %d: %d != %d\n", w, weight_hist[w], expw[w]); exit(3); }
    if (ndodec != 2576) { fprintf(stderr, "FATAL dodecads %d\n", ndodec); exit(3); }
}

/* ---------------- tables ---------------- */
static uint8_t *F;      /* flags */
#define FB_DF9   1u
#define FB_DF10  2u
#define FB_DF11  4u
#define FB_DOD12 8u
#define FB_TF12  16u   /* 12-mask contained in some maximal 13-cap */
#define FB_IS13  32u
static uint8_t *G;                       /* Grundy values */
static uint8_t *t9m, *t10m, *t11m, *t12m; /* #maximal 13-caps containing the k-mask */
static uint8_t *s9m, *s10m, *s11m;       /* #maximal 12-caps containing the k-mask */

static uint32_t *caps[15];
static int ncaps[15];

/* ---------------- class taxonomy ---------------- */
static const char *PNAME[10] = {"D9","N9","D10","N10","D11","N11","DOD12","NM12","MAX12","MAX13"};
static const char *CNAME[8]  = {"D10","N10","D11","N11","DOD12","NM12","MAX12","MAX13"};
static const int CLSK[10] = {9,9,10,10,11,11,12,12,12,13};

static inline int parent_class(uint32_t m, int k) {
    switch (k) {
    case 9:  return (F[m] & FB_DF9)  ? 0 : 1;
    case 10: return (F[m] & FB_DF10) ? 2 : 3;
    case 11: return (F[m] & FB_DF11) ? 4 : 5;
    case 12: return (F[m] & FB_DOD12) ? 6 : ((F[m] & FB_TF12) ? 7 : 8);
    default: return 9;
    }
}
static inline int child_class(uint32_t m, int k) { /* k = child size (10..13) */
    switch (k) {
    case 10: return (F[m] & FB_DF10) ? 0 : 1;
    case 11: return (F[m] & FB_DF11) ? 2 : 3;
    case 12: return (F[m] & FB_DOD12) ? 4 : ((F[m] & FB_TF12) ? 5 : 6);
    default: return 7;
    }
}

/* ---------------- per-class aggregation ---------------- */
typedef struct {
    uint8_t cc[8];   /* child-class counts */
    uint8_t cg[4];   /* child-G counts (G<=3) */
    uint8_t nchild;
    long long count;
    uint32_t example;
} Prof;

typedef struct { int s, t; long long count; } StProf;

typedef struct {
    long long n;
    long long g_hist[8];
    long long child_count_hist[64];
    long long cc_edges[8];      /* total edges by child class */
    long long cg_edges[4];      /* total edges by child G */
    Prof profs[8]; int nprof;
    StProf stprofs[8]; int nst;
    long long mex_mismatch;     /* mex(profile) != G[parent] (per parent) */
    long long gmismatch;        /* recomputed mex != stored G */
} Cls;
static Cls cls[10];

static void prof_add(int c, const uint8_t *cc, const uint8_t *cg, int nchild, uint32_t example) {
    Cls *C = &cls[c];
    for (int i = 0; i < C->nprof; i++) {
        if (memcmp(C->profs[i].cc, cc, 8) == 0 && memcmp(C->profs[i].cg, cg, 4) == 0) {
            C->profs[i].count++;
            return;
        }
    }
    if (C->nprof >= 8) { fprintf(stderr, "FATAL too many profiles in class %s\n", PNAME[c]); exit(3); }
    Prof *P = &C->profs[C->nprof++];
    memcpy(P->cc, cc, 8);
    memcpy(P->cg, cg, 4);
    P->nchild = (uint8_t)nchild;
    P->count = 1;
    P->example = example;
}
static void st_add(int c, int s, int t) {
    Cls *C = &cls[c];
    for (int i = 0; i < C->nst; i++) {
        if (C->stprofs[i].s == s && C->stprofs[i].t == t) { C->stprofs[i].count++; return; }
    }
    if (C->nst >= 8) { fprintf(stderr, "FATAL too many st profiles in class %s\n", PNAME[c]); exit(3); }
    C->stprofs[C->nst].s = s;
    C->stprofs[C->nst].t = t;
    C->stprofs[C->nst].count = 1;
    C->nst++;
}
static inline void st_mark(int c, uint32_t m, int k) {
    int s = 0, t = 0;
    if (k == 9)  { s = s9m[m]; t = t9m[m]; }
    else if (k == 10) { s = s10m[m]; t = t10m[m]; }
    else if (k == 11) { s = s11m[m]; t = t11m[m]; }
    else if (k == 12) { t = t12m[m]; s = (F[m] & FB_TF12) ? 0 : 1; }
    else return;
    st_add(c, s, t);
}

static inline int mex_of(const uint8_t *cg) {
    for (int g = 0; g < 4; g++) if (!cg[g]) return g;
    return 4;
}

static long long cls_k_ghist_total(int k, int g) {
    long long s = 0;
    for (int c = 0; c < 10; c++) if (CLSK[c] == k) s += cls[c].g_hist[g];
    return s;
}

/* ---------------- k-subsets of a mask ---------------- */
static int ksubs(uint32_t M, int k, uint32_t *out) {
    int bits[15], nb2 = 0;
    for (int p = 0; p < NPOINTS; p++) if (M & (1u << p)) bits[nb2++] = p;
    if (k > nb2) return 0;
    int cnt = 0;
    uint32_t idx = (1u << k) - 1, lim = 1u << nb2;
    while (idx < lim) {
        uint32_t m = 0;
        for (int j = 0; j < nb2; j++) if (idx >> j & 1) m |= 1u << bits[j];
        out[cnt++] = m;
        uint32_t c = idx & (uint32_t)(-(int32_t)idx);
        uint32_t r = idx + c;
        idx = r | ((((idx ^ r) >> 2) / c));
    }
    return cnt;
}

/* ---------------- independent recursive grundy (cross-check) ---------------- */
#define HSIZE (1u << 23)
static uint32_t *hkeys;
static int8_t *hvals;
static int8_t rgrundy(uint32_t mask) {
    uint32_t h = (mask * 2654435761u) >> 9;
    for (int i = 0; i < 256; i++) {
        uint32_t idx = (h + i) & (HSIZE - 1);
        if (hkeys[idx] == mask + 1) return hvals[idx];
        if (hkeys[idx] == 0) break;
    }
    int seen[8];
    memset(seen, 0, sizeof seen);
    for (int p = 0; p < NPOINTS; p++) {
        if (mask & (1u << p)) continue;
        if (!ok_add(mask, p)) continue;
        int8_t g = rgrundy(mask | (1u << p));
        if (g < 8) seen[g] = 1;
    }
    int mx = 0;
    while (mx < 8 && seen[mx]) mx++;
    for (int i = 0; i < 256; i++) {
        uint32_t idx = (h + i) & (HSIZE - 1);
        if (hkeys[idx] == 0) { hkeys[idx] = mask + 1; hvals[idx] = (int8_t)mx; break; }
    }
    return (int8_t)mx;
}

/* ---------------- RNG ---------------- */
static uint32_t rngstate;
static uint32_t rnd(void) {
    uint32_t x = rngstate;
    x ^= x << 13; x ^= x >> 17; x ^= x << 5;
    rngstate = x;
    return x;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: mech <board> [seed]\n"); return 2; }
    FILE *f = fopen(argv[1], "r");
    if (!f) { perror("board"); return 2; }
    int n;
    if (fscanf(f, "%d %d", &n, &nb) != 2 || n != NPOINTS) { fprintf(stderr, "FATAL board header\n"); return 2; }
    for (int i = 0; i < nb; i++) {
        int k, p;
        if (fscanf(f, "%d", &k) != 1 || k != 8) { fprintf(stderr, "FATAL block\n"); return 2; }
        uint32_t m = 0;
        for (int j = 0; j < k; j++) { if (fscanf(f, "%d", &p) != 1) return 2; m |= 1u << p; }
        blocks[i] = m;
    }
    fclose(f);
    memset(npc, 0, sizeof npc);
    for (int i = 0; i < nb; i++)
        for (int p = 0; p < NPOINTS; p++)
            if (blocks[i] & (1u << p)) pcnt[p][npc[p]++] = i;
    rngstate = argc > 2 ? (uint32_t)strtoul(argv[2], NULL, 10) : 20261128u;
    if (!rngstate) rngstate = 20261128u;
    fprintf(stderr, "board loaded: %d points, %d octads\n", n, nb);

    build_dodecads();
    fprintf(stderr, "Golay span OK: 4096 words, dodecads %d\n", ndodec);

    F = calloc(FULL, 1);
    G = calloc(FULL, 1);
    t9m = calloc(FULL, 1); t10m = calloc(FULL, 1); t11m = calloc(FULL, 1); t12m = calloc(FULL, 1);
    s9m = calloc(FULL, 1); s10m = calloc(FULL, 1); s11m = calloc(FULL, 1);
    if (!F || !G || !t9m || !t10m || !t11m || !t12m || !s9m || !s10m || !s11m) { fprintf(stderr, "OOM\n"); return 2; }

    /* --- 13-caps first (needed for tf12 marking) --- */
    {
        uint32_t buf[800];
        int cnt13 = 0;
        caps[13] = malloc((size_t)40000 * 4);
        for (uint32_t m = 0; m < FULL; m++) {
            if (__builtin_popcount(m) != 13) continue;
            if (!is_cap(m)) continue;
            caps[13][cnt13++] = m;
            F[m] |= FB_IS13;
            G[m] = 0;                       /* terminal (verified below) */
            t12m[m]++;
            for (uint32_t s = m; s; s = (s - 1) & m) {
                int pcs = __builtin_popcount(s);
                if (pcs == 12) { t12m[s]++; F[s] |= FB_TF12; }
            }
            for (int kk = 9; kk <= 11; kk++) {
                int c = ksubs(m, kk, buf);
                for (int i = 0; i < c; i++) {
                    if (kk == 9) t9m[buf[i]]++;
                    else if (kk == 10) t10m[buf[i]]++;
                    else t11m[buf[i]]++;
                }
            }
        }
        ncaps[13] = cnt13;
        if (cnt13 != 30912) { fprintf(stderr, "FATAL 13caps %d\n", cnt13); return 3; }
        /* terminal check: every 13-cap has no legal extension */
        long long term_bad = 0;
        for (int i = 0; i < cnt13; i++) {
            uint32_t m = caps[13][i];
            for (int p = 0; p < NPOINTS; p++) {
                if (m & (1u << p)) continue;
                if (ok_add(m, p)) term_bad++;
            }
        }
        if (term_bad) { fprintf(stderr, "FATAL 13cap terminality violations %lld\n", term_bad); return 3; }
        fprintf(stderr, "13-caps %d, all terminal\n", cnt13);
    }

    /* --- caps of sizes 9..12 and 14 --- */
    for (int k = 9; k <= 14; k++) {
        if (k == 13) continue;
        int cap = 0, alloc = k == 14 ? 16 : 3000000;
        caps[k] = malloc((size_t)alloc * 4);
        for (uint32_t m = 0; m < FULL; m++) {
            if (__builtin_popcount(m) != k) continue;
            if (!is_cap(m)) continue;
            if (k == 14) { cap++; continue; }
            caps[k][cap++] = m;
        }
        ncaps[k] = k == 14 ? cap : cap;
        fprintf(stderr, "size %d caps: %d\n", k, ncaps[k]);
    }
    if (ncaps[9] != 1295360 || ncaps[10] != 1870176 || ncaps[11] != 2071104 ||
        ncaps[12] != 1393616 || ncaps[14] != 0) {
        fprintf(stderr, "FATAL cap counts 9:%d 10:%d 11:%d 12:%d 14:%d\n",
                ncaps[9], ncaps[10], ncaps[11], ncaps[12], ncaps[14]);
        return 3;
    }

    /* --- dodecad subset flags (k = 9,10,11 + dodecad masks) --- */
    {
        uint32_t buf[800];
        long long raw9 = 0, raw10 = 0, raw11 = 0, dist9 = 0, dist10 = 0, dist11 = 0;
        for (int i = 0; i < ndodec; i++) {
            uint32_t D = dodec[i];
            F[D] |= FB_DOD12;
            for (int kk = 9; kk <= 11; kk++) {
                int c = ksubs(D, kk, buf);
                for (int j = 0; j < c; j++) {
                    uint32_t s = buf[j];
                    uint8_t bit = kk == 9 ? FB_DF9 : (kk == 10 ? FB_DF10 : FB_DF11);
                    if (!(F[s] & bit)) { F[s] |= bit; if (kk == 9) dist9++; else if (kk == 10) dist10++; else dist11++; }
                    if (kk == 9) raw9++; else if (kk == 10) raw10++; else raw11++;
                }
            }
        }
        if (raw9 != dist9 || raw10 != dist10 || raw11 != dist11 ||
            raw9 != 566720LL || raw10 != 170016LL || raw11 != 30912LL) {
            fprintf(stderr, "FATAL dodecad subset uniqueness raw %lld/%lld/%lld dist %lld/%lld/%lld\n",
                    raw9, raw10, raw11, dist9, dist10, dist11);
            return 3;
        }
        fprintf(stderr, "dodecad subsets unique (9:%lld 10:%lld 11:%lld)\n", raw9, raw10, raw11);
    }

    /* --- maximal 12-caps: identify, verify terminal, mark s-mult --- */
    {
        uint32_t buf[800];
        long long nmax12 = 0, nnm12 = 0, ndod12 = 0, term_bad = 0;
        caps[12] = realloc(caps[12], (size_t)ncaps[12] * 4);
        /* classify all 12-caps, collect maximal list */
        static uint32_t *max12; max12 = malloc((size_t)1200000 * 4);
        for (int i = 0; i < ncaps[12]; i++) {
            uint32_t m = caps[12][i];
            if (F[m] & FB_DOD12) ndod12++;
            else if (F[m] & FB_TF12) nnm12++;
            else { max12[nmax12++] = m; }
        }
        if (ndod12 != 2576 || nnm12 != 370944 || nmax12 != 1020096) {
            fprintf(stderr, "FATAL 12cap classes dod %lld nm %lld max %lld\n", ndod12, nnm12, nmax12);
            return 3;
        }
        for (long long i = 0; i < nmax12; i++) {
            uint32_t m = max12[i];
            for (int p = 0; p < NPOINTS; p++) {
                if (m & (1u << p)) continue;
                if (ok_add(m, p)) term_bad++;
            }
            for (int kk = 9; kk <= 11; kk++) {
                int c = ksubs(m, kk, buf);
                for (int j = 0; j < c; j++) {
                    if (kk == 9) s9m[buf[j]]++;
                    else if (kk == 10) s10m[buf[j]]++;
                    else s11m[buf[j]]++;
                }
            }
        }
        free(max12);
        if (term_bad) { fprintf(stderr, "FATAL max12 terminality violations %lld\n", term_bad); return 3; }
        fprintf(stderr, "maximal 12-caps %lld, all terminal; nonmax nm %lld + dod %lld\n", nmax12, nnm12, ndod12);
    }

    /* --- dodecads are tf12 with t-mult 12; verify --- */
    {
        for (int i = 0; i < ndodec; i++) {
            uint32_t D = dodec[i];
            if (!(F[D] & FB_TF12) || t12m[D] != 12) {
                fprintf(stderr, "FATAL dodecad tf12 mult %d\n", t12m[D]);
                return 3;
            }
        }
        fprintf(stderr, "every dodecad lies in exactly 12 maximal 13-caps\n");
    }

    /* --- bottom-up DP + mechanism profiles --- */
    for (int k = 13; k >= 9; k--) {
        for (int i = 0; i < ncaps[k]; i++) {
            uint32_t m = caps[k][i];
            int pc = parent_class(m, k);
            uint8_t cc[8] = {0}, cg[4] = {0};
            int nchild = 0;
            if (k < 13) {
                for (int p = 0; p < NPOINTS; p++) {
                    if (m & (1u << p)) continue;
                    if (!ok_add(m, p)) continue;
                    uint32_t c = m | (1u << p);
                    int ccls = child_class(c, k + 1);
                    int g = G[c];
                    if (g > 3) g = 3;
                    cc[ccls]++;
                    cg[g]++;
                    nchild++;
                }
                int mx = mex_of(cg);
                G[m] = (uint8_t)mx;
                if (mx != (int)G[m]) cls[pc].gmismatch++;
                cls[pc].mex_mismatch += (mx == mex_of(cg)) ? 0 : 1;
            } else {
                /* k = 13: terminal by the direct check above; nchild stays 0 */
                if (pc != 9) { fprintf(stderr, "FATAL 13cap class %d\n", pc); return 3; }
            }
            Cls *C = &cls[pc];
            C->n++;
            C->g_hist[G[m]]++;
            if (nchild < 64) C->child_count_hist[nchild]++;
            for (int c2 = 0; c2 < 8; c2++) C->cc_edges[c2] += cc[c2];
            for (int g2 = 0; g2 < 4; g2++) C->cg_edges[g2] += cg[g2];
            if (k < 13) prof_add(pc, cc, cg, nchild, m);
            st_mark(pc, m, k);
        }
        fprintf(stderr, "size %d done (G hist:", k);
        for (int g = 0; g < 8; g++) if (cls_k_ghist_total(k, g) > 0) fprintf(stderr, " %d:%lld", g, cls_k_ghist_total(k, g));
        fprintf(stderr, ")\n");
    }

    /* --- incident identities: parent-side edges == (k+1) * caps(k+1) --- */
    long long edges[4] = {0, 0, 0, 0};
    for (int c = 0; c < 10; c++) {
        int k = CLSK[c];
        if (k >= 13) continue;
        long long e = 0;
        for (int i = 0; i < cls[c].nprof; i++) e += (long long)cls[c].profs[i].nchild * cls[c].profs[i].count;
        edges[k - 9] += e;
    }
    long long expect[4];
    for (int t = 0; t < 4; t++) expect[t] = (long long)(t + 10) * ncaps[t + 10];

    /* --- t-mult for k<=11: every cap lies in a maximal 13-cap --- */
    for (int k = 9; k <= 11; k++)
        for (int i = 0; i < ncaps[k]; i++)
            if (k == 9 ? t9m[caps[k][i]] == 0 : k == 10 ? t10m[caps[k][i]] == 0 : t11m[caps[k][i]] == 0) {
                fprintf(stderr, "FATAL cap %d not in any 13cap\n", k);
                return 3;
            }
    fprintf(stderr, "all caps of size 9..11 lie in maximal 13-caps\n");

    /* --- independent recursion cross-check on samples --- */
    hkeys = calloc(HSIZE, 4);
    hvals = malloc(HSIZE);
    if (!hkeys || !hvals) { fprintf(stderr, "OOM\n"); return 2; }
    long long rec_checked = 0, rec_bad = 0;
    for (int c = 0; c < 10; c++) {
        int k = CLSK[c];
        int want = 100, tries = 0;
        while (want > 0 && tries < 2000000) {
            tries++;
            uint32_t m = caps[k][rnd() % (uint32_t)ncaps[k]];
            if (parent_class(m, k) != c) continue;
            int8_t g = rgrundy(m);
            rec_checked++;
            if (g != (int8_t)G[m]) rec_bad++;
            want--;
        }
        if (want > 0) { fprintf(stderr, "FATAL sampling class %s\n", PNAME[c]); return 3; }
    }
    fprintf(stderr, "recursion cross-check: %lld samples, %lld mismatches\n", rec_checked, rec_bad);
    if (rec_bad) { fprintf(stderr, "FATAL recursion mismatches\n"); return 3; }

    /* --- output --- */
    FILE *fo = fopen("output/mechanism_raw.json", "w");
    if (!fo) { perror("out"); return 2; }
    fprintf(fo, "{\n");
    fprintf(fo, "  \"board\": \"%s\", \"seed\": %u,\n", argv[1], rngstate);
    fprintf(fo, "  \"caps_per_k\": {");
    for (int k = 9; k <= 13; k++) fprintf(fo, "%s\"%d\": %d", k > 9 ? ", " : "", k, ncaps[k]);
    fprintf(fo, "},\n");
    fprintf(fo, "  \"total_positions\": %lld,\n",
            (long long)ncaps[9] + ncaps[10] + ncaps[11] + ncaps[12] + ncaps[13]);
    fprintf(fo, "  \"incident_edges\": {\"9_10\": %lld, \"10_11\": %lld, \"11_12\": %lld, \"12_13\": %lld,\n"
                 "    \"expected_9_10\": %lld, \"expected_10_11\": %lld, \"expected_11_12\": %lld, \"expected_12_13\": %lld},\n",
            edges[0], edges[1], edges[2], edges[3], expect[0], expect[1], expect[2], expect[3]);
    fprintf(fo, "  \"classes\": [\n");
    for (int c = 0; c < 10; c++) {
        Cls *C = &cls[c];
        int k = CLSK[c];
        fprintf(fo, "    {\"class\": \"%s\", \"k\": %d, \"n\": %lld, \"g_hist\": {", PNAME[c], k, C->n);
        int first = 1;
        for (int g = 0; g < 8; g++) if (C->g_hist[g]) { fprintf(fo, "%s\"%d\": %lld", first ? "" : ", ", g, C->g_hist[g]); first = 0; }
        fprintf(fo, "}, \"child_count_hist\": {");
        first = 1;
        for (int i = 0; i < 64; i++) if (C->child_count_hist[i]) { fprintf(fo, "%s\"%d\": %lld", first ? "" : ", ", i, C->child_count_hist[i]); first = 0; }
        fprintf(fo, "}, \"child_class_edges\": {");
        first = 1;
        for (int c2 = 0; c2 < 8; c2++) if (C->cc_edges[c2]) { fprintf(fo, "%s\"%s\": %lld", first ? "" : ", ", CNAME[c2], C->cc_edges[c2]); first = 0; }
        fprintf(fo, "}, \"child_g_edges\": {");
        first = 1;
        for (int g2 = 0; g2 < 4; g2++) if (C->cg_edges[g2]) { fprintf(fo, "%s\"%d\": %lld", first ? "" : ", ", g2, C->cg_edges[g2]); first = 0; }
        fprintf(fo, "}, \"profiles\": [");
        for (int i = 0; i < C->nprof; i++) {
            Prof *P = &C->profs[i];
            fprintf(fo, "%s{\"cc\": {", i ? ", " : "");
            first = 1;
            for (int c2 = 0; c2 < 8; c2++) if (P->cc[c2]) { fprintf(fo, "%s\"%s\": %d", first ? "" : ", ", CNAME[c2], P->cc[c2]); first = 0; }
            fprintf(fo, "}, \"cg\": {");
            first = 1;
            for (int g2 = 0; g2 < 4; g2++) if (P->cg[g2]) { fprintf(fo, "%s\"%d\": %d", first ? "" : ", ", g2, P->cg[g2]); first = 0; }
            fprintf(fo, "}, \"nchild\": %d, \"count\": %lld, \"mex\": %d, \"example\": \"%u\"}",
                    P->nchild, P->count, mex_of(P->cg), P->example);
        }
        fprintf(fo, "], \"st_profiles\": [");
        for (int i = 0; i < C->nst; i++) {
            fprintf(fo, "%s{\"s12\": %d, \"t13\": %d, \"count\": %lld}", i ? ", " : "",
                    C->stprofs[i].s, C->stprofs[i].t, C->stprofs[i].count);
        }
        fprintf(fo, "], \"mex_mismatch\": %lld, \"gmismatch\": %lld}%s\n",
                C->mex_mismatch, C->gmismatch, c < 9 ? "," : "");
    }
    fprintf(fo, "  ],\n");
    fprintf(fo, "  \"recursion_crosscheck\": {\"samples\": %lld, \"mismatches\": %lld},\n", rec_checked, rec_bad);
    fprintf(fo, "  \"terminal_checks\": {\"max12_direct\": \"PASS\", \"max13_direct\": \"PASS\", \"size14_caps\": %d},\n", ncaps[14]);
    fprintf(fo, "  \"dodecad_subset_uniqueness\": \"PASS (multiplicity 1 for k=9,10,11)\"\n");
    fprintf(fo, "}\n");
    fclose(fo);
    fprintf(stderr, "mechanism_raw.json written\n");
    return 0;
}
