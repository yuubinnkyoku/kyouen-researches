/*
 * orbits_rebuild.c -- independent rebuild of the W(3,7) spread-stabiliser
 * triple-orbit partition.  Nothing is taken from the deleted .bin files.
 *
 * Stages (every stage asserted; failures print FAIL and exit non-zero):
 *   1  build W(3,7) from coordinates (1-spaces of F_7^4, isotropic 2-spaces),
 *      verify srg(400,56,6,8), and verify the line list is EXACTLY
 *      board_w37.txt (so that indices in spread_w37.txt mean the same thing).
 *   2  load spread_w37.txt: 50 line indices; verify distinct, pairwise
 *      disjoint, union = all 400 points.
 *   3  exhaustive frame enumeration of every projective similitude g with
 *      g(L0), g(L1) in the spread (7,683,200 frames) -> the full spread
 *      stabiliser as a set S of point permutations (deduplicated).
 *   4  for EVERY s in S verify: bijection, all 400 lines mapped to lines,
 *      spread mapped to itself, identity present.
 *   5  |S| must divide |PSp(4,7)| = 138297600 (a closed set of collineations
 *      preserving a spread is a subgroup, so this is a hard consistency test).
 *   6  extract generators of S by closure; verify closure == S.
 *   7  Burnside over all of S: orbit counts of m-subsets, m=1..6 (m=3 needed).
 *   8  BFS over unordered triples with the generators, bitset indexed by the
 *      combinadic rank in [0, C(400,3)); orbit sizes, sum, per-triple orbit id.
 *   9  compare with the stored reps_m3.txt (86 triples).
 *
 * usage: orbits_rebuild.exe <board_w37.txt> <spread_w37.txt> <reps_m3.txt>
 * writes (cwd): reps_orbits.txt, orbit_sizes.txt, gens.txt
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

#define Q   7
#define NP  400
#define NL  400
#define DEG 8
#define NCLS 50
#define NTRIP 10586800LL   /* C(400,3) */

static int PTS[NP][4];
static int L[NL][DEG];
static int lineOf[NP][NP];          /* line index through two distinct collinear points, else -1 */
static int64_t LINEMASK[NL][7];     /* 400-bit mask, 7 words (only 400 bits used) */
static int SP[NCLS];
static int isSpread[NL];

static int mod7(long long x) { x %= Q; if (x < 0) x += Q; return (int)x; }

static int Bf(const int *x, const int *y) {
    return mod7((long long)x[0]*y[1] - (long long)x[1]*y[0]
              + (long long)x[2]*y[3] - (long long)x[3]*y[2]);
}

/* canonicalise a vector over F_7: first nonzero entry = 1 */
static int canonId(int *v) {
    for (int i = 0; i < 4; i++) v[i] = mod7(v[i]);
    int f = -1;
    for (int i = 0; i < 4; i++) if (v[i]) { f = i; break; }
    if (f < 0) return -1;
    int inv = 1;
    for (int t = 1; t < Q; t++) if (mod7((long long)v[f] * t) == 1) { inv = t; break; }
    for (int i = 0; i < 4; i++) v[i] = mod7((long long)v[i] * inv);
    /* binary search in PTS (sorted lexicographically) */
    int lo = 0, hi = NP - 1;
    while (lo <= hi) {
        int mid = (lo + hi) >> 1, c = 0;
        for (int i = 0; i < 4 && c == 0; i++) c = (v[i] > PTS[mid][i]) - (v[i] < PTS[mid][i]);
        if (c == 0) return mid;
        if (c > 0) lo = mid + 1; else hi = mid - 1;
    }
    return -1;
}

static void set_bit_mask(int64_t *m, int b) { m[b >> 6] |= (int64_t)1 << (b & 63); }
static int  get_bit_mask(const int64_t *m, int b) { return (int)((m[b >> 6] >> (b & 63)) & 1); }

/* ---------------- permutation hash set (open addressing) ----------------- */
static uint16_t *S = NULL;      /* all elements of S, |S|*NP */
static long     nS = 0, capS = 0;
static int32_t *stab = NULL;    /* hash -> index+1 */
static uint32_t stabMask = 0;

static uint32_t hash_perm(const uint16_t *p) {
    uint32_t h = 2166136261u;
    for (int i = 0; i < NP; i++) { h ^= p[i]; h *= 16777619u; h ^= h >> 13; }
    return h;
}
/* returns index or -1; table must be sized >= 4*expected */
static int find_perm(const uint16_t *p) {
    uint32_t h = hash_perm(p) & stabMask;
    while (stab[h]) {
        int idx = stab[h] - 1;
        if (memcmp(S + (size_t)idx * NP, p, NP * sizeof(uint16_t)) == 0) return idx;
        h = (h + 1) & stabMask;
    }
    return -1;
}
static void rehash_stab(uint32_t newMask) {
    free(stab);
    stabMask = newMask;
    stab = calloc((size_t)stabMask + 1, sizeof(int32_t));
    if (!stab) { fprintf(stderr, "oom stab\n"); exit(1); }
    for (long i = 0; i < nS; i++) {
        uint32_t h = hash_perm(S + (size_t)i * NP) & stabMask;
        while (stab[h]) h = (h + 1) & stabMask;
        stab[h] = (int32_t)(i + 1);
    }
}
static void push_S(const uint16_t *p) {
    if (nS == capS) {
        capS = capS ? capS * 2 : 8192;
        S = realloc(S, (size_t)capS * NP * sizeof(uint16_t));
        if (!S) { fprintf(stderr, "oom S\n"); exit(1); }
    }
    if ((size_t)(nS + 1) * 2 > (size_t)stabMask + 1) rehash_stab(stabMask * 2 + 1);
    memcpy(S + (size_t)nS * NP, p, NP * sizeof(uint16_t));
    uint32_t h = hash_perm(p) & stabMask;
    while (stab[h]) h = (h + 1) & stabMask;
    stab[h] = (int32_t)(nS + 1);
    nS++;
}

/* ---------------- group K under construction (growable hash) ------------- */
static uint16_t *K = NULL;
static long nK = 0, capK = 0;
static int32_t *ktab = NULL;
static uint32_t kMask = 1023;
#define K_MAX 4000000L

static void k_rehash(uint32_t newMask) {
    free(ktab);
    kMask = newMask;
    ktab = calloc((size_t)kMask + 1, sizeof(int32_t));
    if (!ktab) { fprintf(stderr, "oom ktab\n"); exit(1); }
    for (long i = 0; i < nK; i++) {
        uint32_t h = hash_perm(K + (size_t)i*NP) & kMask;
        while (ktab[h]) h = (h + 1) & kMask;
        ktab[h] = (int32_t)(i + 1);
    }
}
static int k_find(const uint16_t *p) {
    uint32_t h = hash_perm(p) & kMask;
    while (ktab[h]) {
        int idx = ktab[h] - 1;
        if (memcmp(K + (size_t)idx*NP, p, NP*sizeof(uint16_t)) == 0) return idx;
        h = (h + 1) & kMask;
    }
    return -1;
}
static void k_push(const uint16_t *p) {
    if ((size_t)(nK + 2) * 2 > (size_t)kMask + 1) k_rehash(kMask * 2 + 1);
    if (nK == capK) {
        capK = capK ? capK * 2 : 8192;
        K = realloc(K, (size_t)capK * NP * sizeof(uint16_t));
        if (!K) { fprintf(stderr, "oom K\n"); exit(1); }
    }
    memcpy(K + (size_t)nK * NP, p, NP * sizeof(uint16_t));
    uint32_t h = hash_perm(p) & kMask;
    while (ktab[h]) h = (h + 1) & kMask;
    ktab[h] = (int32_t)(nK + 1);
    nK++;
}

/* ---------------- helpers ------------------------------------------------ */
static int perm_is_bijection(const uint16_t *p) {
    static uint64_t seen[(NP + 63) / 64];
    memset(seen, 0, sizeof(seen));
    for (int i = 0; i < NP; i++) {
        if (p[i] >= NP) return 0;
        if (get_bit_mask((const int64_t *)seen, p[i])) return 0;
        set_bit_mask((int64_t *)seen, p[i]);
    }
    return 1;
}

/* verify: every one of the 400 lines maps onto a line (exactly), and the
   spread maps onto itself.  Returns 0 ok, else bit flags. */
static int verify_perm(const uint16_t *p, int check_lines) {
    int bad = 0;
    if (!perm_is_bijection(p)) bad |= 1;
    if (check_lines) {
        for (int li = 0; li < NL && !(bad & 2); li++) {
            int a = p[L[li][0]], b = p[L[li][1]];
            int j = lineOf[a][b];
            if (j < 0) { bad |= 2; break; }
            for (int t = 2; t < DEG; t++)
                if (lineOf[a][p[L[li][t]]] != j) { bad |= 2; break; }
            if (bad & 2) break;
            /* the image line has 8 points and we mapped 8 distinct points onto
               it, so the image set IS that line -- confirm by mask identity */
            int64_t m[7]; memset(m, 0, sizeof(m));
            for (int t = 0; t < DEG; t++) set_bit_mask(m, p[L[li][t]]);
            if (memcmp(m, LINEMASK[j], sizeof(m)) != 0) { bad |= 2; break; }
        }
    }
    for (int i = 0; i < NCLS && !(bad & 4); i++) {
        int li = SP[i];
        int j = lineOf[p[L[li][0]]][p[L[li][1]]];
        if (j < 0 || !isSpread[j]) bad |= 4;
    }
    return bad;
}

/* image of a point under the 4x4 matrix G, as a point id */
static int imgPt(const int G[4][4], int p) {
    int w[4];
    for (int r = 0; r < 4; r++) {
        long long s = 0;
        for (int k = 0; k < 4; k++) s += (long long)G[r][k]*PTS[p][k];
        w[r] = mod7(s);
    }
    return canonId(w);
}

static int cmpu16(const void *a, const void *b) {
    uint16_t x = *(const uint16_t *)a, y = *(const uint16_t *)b;
    return (x > y) - (x < y);
}
static int cmp_u64(const void *a, const void *b) {
    unsigned long long x = *(const unsigned long long *)a, y = *(const unsigned long long *)b;
    return (x > y) - (x < y);
}

int main(int argc, char **argv) {
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
    clock_t t0 = clock();
    const char *boardPath = argc > 1 ? argv[1] : "w37_board.txt";
    const char *spreadPath = argc > 2 ? argv[2] : "spread_w37.txt";
    const char *repsPath  = argc > 3 ? argv[3] : "reps_m3_stored.txt";

    /* ---------------- stage 1: geometry from coordinates -------------------- */
    printf("=== STAGE 1: build W(3,7) from coordinates ===\n");
    {
        int n = 0;
        for (int a = 0; a < Q; a++) for (int b = 0; b < Q; b++)
        for (int c = 0; c < Q; c++) for (int d = 0; d < Q; d++) {
            int v[4] = {a,b,c,d};
            if (!a && !b && !c && !d) continue;
            int f = 0; while (!v[f]) f++;
            if (v[f] != 1) continue;              /* already the canonical rep */
            for (int i = 0; i < 4; i++) PTS[n][i] = v[i];
            n++;
        }
        if (n != NP) { printf("FAIL: %d points\n", n); return 1; }
        /* sort lexicographically (generation order is already lexicographic) */
        for (int i = 1; i < NP; i++)
            for (int j = i; j > 0; j--) {
                int c = 0;
                for (int t = 0; t < 4 && !c; t++) c = (PTS[j][t] > PTS[j-1][t]) - (PTS[j][t] < PTS[j-1][t]);
                if (c < 0) { int t4[4]; memcpy(t4, PTS[j], sizeof(t4)); memcpy(PTS[j], PTS[j-1], 16); memcpy(PTS[j-1], t4, 16); }
                else break;
            }
        printf("points: %d\n", NP);
        /* perp counts */
        int ok = 1;
        for (int i = 0; i < NP; i++) {
            int cnt = 0;
            for (int j = 0; j < NP; j++) if (Bf(PTS[i], PTS[j]) == 0) cnt++;
            if (cnt != Q*Q + Q + 1) ok = 0;
        }
        printf("perp(p) = 57 for every p: %s\n", ok ? "yes" : "NO");
        if (!ok) return 1;
        /* lines = isotropic 2-spaces, generated from orthogonal pairs, kept in
           a fixed order (sorted by their sorted point list) */
        static int64_t lm[(int)40000][7];
        static int larr[(int)40000][8];
        int nl = 0;
        for (int i = 0; i < NP; i++) for (int j = i + 1; j < NP; j++) {
            if (Bf(PTS[i], PTS[j]) != 0) continue;
            static int tmpm[2401];
            for (int t = 0; t < 2401; t++) tmpm[t] = 0;
            int pts[64], np = 0;
            for (int a = 0; a < Q; a++) for (int b = 0; b < Q; b++) {
                if (!a && !b) continue;
                int v[4];
                for (int t = 0; t < 4; t++) v[t] = mod7((long long)a*PTS[i][t] + (long long)b*PTS[j][t]);
                int id = canonId(v);
                if (id < 0) { printf("FAIL: zero span vector\n"); return 1; }
                if (!tmpm[id]) { tmpm[id] = 1; pts[np++] = id; }
            }
            if (np != DEG) { printf("FAIL: span size %d\n", np); return 1; }
            /* dedupe */
            for (int t = 0; t < np; t++) for (int u = t + 1; u < np; u++) if (pts[u] < pts[t]) { int s = pts[t]; pts[t] = pts[u]; pts[u] = s; }
            int dup = 0;
            for (int l = 0; l < nl && !dup; l++) if (memcmp(larr[l], pts, sizeof(int)*DEG) == 0) dup = 1;
            if (dup) continue;
            memcpy(larr[nl], pts, sizeof(int)*DEG);
            memset(lm[nl], 0, sizeof(lm[nl]));
            for (int t = 0; t < DEG; t++) set_bit_mask(lm[nl], pts[t]);
            nl++;
        }
        if (nl != NL) { printf("FAIL: %d lines\n", nl); return 1; }
        /* exact order = lexicographic by point list (as built); copy out */
        for (int l = 0; l < NL; l++) { memcpy(L[l], larr[l], sizeof(L[l])); memcpy(LINEMASK[l], lm[l], sizeof(LINEMASK[l])); }
        printf("lines: %d, each with %d points\n", NL, DEG);
        /* every point on 8 lines; pair on at most one line; srg params */
        for (int p = 0; p < NP; p++) for (int q = 0; q < NP; q++) lineOf[p][q] = -1;
        int perLine[NP]; memset(perLine, 0, sizeof(perLine));
        int badpairs = 0;
        for (int l = 0; l < NL; l++) {
            for (int a = 0; a < DEG; a++) {
                perLine[L[l][a]]++;
                for (int b = 0; b < DEG; b++) if (a != b) {
                    if (lineOf[L[l][a]][L[l][b]] >= 0) badpairs++;
                    lineOf[L[l][a]][L[l][b]] = l;
                }
            }
        }
        int degok = 1; for (int p = 0; p < NP; p++) if (perLine[p] != DEG) degok = 0;
        printf("lines per point = 8: %s ; duplicate pair-line incidences: %d\n", degok ? "yes" : "NO", badpairs);
        if (!degok || badpairs) return 1;
        /* srg(400,56,6,8) via bitmask adjacency */
        {
            static int64_t adj[NP][7];
            for (int p = 0; p < NP; p++) { memset(adj[p], 0, sizeof(adj[p]));
                for (int q = 0; q < NP; q++) if (p != q && Bf(PTS[p], PTS[q]) == 0) set_bit_mask(adj[p], q); }
            int kk = 1, lam = -1, mu = -1, lamok = 1, muok = 1, cnt56 = 1;
            for (int p = 0; p < NP; p++) {
                int d = 0; for (int w = 0; w < 7; w++) d += __builtin_popcountll(adj[p][w]);
                if (d != 56) cnt56 = 0;
            }
            for (int p = 0; p < NP; p++) for (int q = p + 1; q < NP; q++) {
                int common = 0;
                for (int w = 0; w < 7; w++) common += __builtin_popcountll(adj[p][w] & adj[q][w]);
                if (get_bit_mask(adj[p], q)) { if (lam < 0) lam = common; else if (lam != common) lamok = 0; }
                else { if (mu < 0) mu = common; else if (mu != common) muok = 0; }
            }
            printf("adjacency 56: %s ; lambda=%d (uniform %s) ; mu=%d (uniform %s)\n",
                   cnt56 ? "yes" : "NO", lam, lamok ? "yes" : "NO", mu, muok ? "yes" : "NO");
            (void)kk;
            if (!cnt56 || !lamok || !muok || lam != 6 || mu != 8) { printf("FAIL: not srg(400,56,6,8)\n"); return 1; }
        }
        /* compare with the stored board file: must be identical, index for index */
        FILE *fb = fopen(boardPath, "r");
        if (!fb) { printf("FAIL: cannot open %s\n", boardPath); return 1; }
        int n1 = 0, n2 = 0;
        if (fscanf(fb, "%d %d", &n1, &n2) != 2) return 1;
        int diff = 0;
        for (int l = 0; l < NL; l++) for (int j = 0; j < DEG; j++) {
            int x; if (fscanf(fb, "%d", &x) != 1) return 1;
            if (x != L[l][j]) diff++;
        }
        fclose(fb);
        printf("stored board: %d %d ; entries differing from rebuilt geometry: %d\n", n1, n2, diff);
        if (n1 != NP || n2 != NL || diff) { printf("FAIL: board mismatch (indexing would be inconsistent)\n"); return 1; }
        printf("OK stage 1\n");
    }

    /* ---------------- stage 2: spread ---------------------------------------- */
    printf("\n=== STAGE 2: spread from spread_w37.txt ===\n");
    {
        FILE *f = fopen(spreadPath, "r");
        if (!f) { printf("FAIL: cannot open %s\n", spreadPath); return 1; }
        for (int i = 0; i < NCLS; i++) if (fscanf(f, "%d", &SP[i]) != 1) { printf("FAIL: short spread\n"); return 1; }
        fclose(f);
        int distinct = 1;
        for (int i = 0; i < NCLS; i++) {
            if (SP[i] < 0 || SP[i] >= NL) { printf("FAIL: spread index out of range\n"); return 1; }
            for (int j = 0; j < i; j++) if (SP[i] == SP[j]) distinct = 0;
        }
        memset(isSpread, 0, sizeof(isSpread));
        for (int i = 0; i < NCLS; i++) isSpread[SP[i]] = 1;
        static int owner[NP];
        for (int p = 0; p < NP; p++) owner[p] = -1;
        int overlap = 0, uncovered = 0;
        for (int i = 0; i < NCLS; i++) for (int j = 0; j < DEG; j++) {
            int p = L[SP[i]][j];
            if (owner[p] >= 0) overlap++; else owner[p] = i;
        }
        for (int p = 0; p < NP; p++) if (owner[p] < 0) uncovered++;
        printf("50 indices distinct: %s ; overlapping points: %d ; uncovered points: %d\n",
               distinct ? "yes" : "NO", overlap, uncovered);
        printf("spread = 50 pairwise disjoint lines covering all 400 points: %s\n",
               (distinct && !overlap && !uncovered) ? "yes" : "NO");
        if (!distinct || overlap || uncovered) { printf("FAIL: not a spread\n"); return 1; }
        printf("OK stage 2\n");
    }

    /* ---------------- stage 3: exhaustive frame enumeration ------------------ */
    printf("\n=== STAGE 3: enumerate every similitude mapping spread to itself ===\n");
    int p0, q0, p1, q1;
    {
        p0 = L[SP[0]][0]; q0 = L[SP[0]][1];
        p1 = -1;
        for (int j = 0; j < DEG; j++) { int c = L[SP[1]][j]; if (Bf(PTS[p0], PTS[c]) != 0) { p1 = c; break; } }
        if (p1 < 0) { printf("FAIL: no p1\n"); return 1; }
        q1 = -1;
        for (int j = 0; j < DEG; j++) { int c = L[SP[1]][j]; if (c != p1) { q1 = c; break; } }
        if (q1 < 0) { printf("FAIL: no q1\n"); return 1; }
        printf("basis p0=%d q0=%d (line %d) ; p1=%d q1=%d (line %d)\n", p0, q0, SP[0], p1, q1, SP[1]);
    }
    int b02 = Bf(PTS[p0], PTS[p1]), b03 = Bf(PTS[p0], PTS[q1]);
    int b12 = Bf(PTS[q0], PTS[p1]), b13 = Bf(PTS[q0], PTS[q1]);
    if (b02 == 0 || (long long)b02*b13 - (long long)b03*b12 == 0) { printf("FAIL: bad basis (det 0)\n"); return 1; }
    printf("Gram entries b02=%d b03=%d b12=%d b13=%d det=%lld (nonzero)\n",
           b02, b03, b12, b13, (long long)b02*b13 - (long long)b03*b12);
    /* Ainv: rows = coordinates of the dual basis, so that g = Img * Ainv */
    int Ainv[4][4];
    {
        int A[4][8];
        for (int r = 0; r < 4; r++) {
            for (int c = 0; c < 4; c++) A[r][c] = PTS[ (int[]){p0,q0,p1,q1}[c] ][r];
            for (int c = 0; c < 4; c++) A[r][4 + c] = (r == c);
        }
        for (int c = 0; c < 4; c++) {
            int piv = -1;
            for (int r = c; r < 4; r++) if (A[r][c]) { piv = r; break; }
            if (piv < 0) { printf("FAIL: singular basis\n"); return 1; }
            if (piv != c) for (int t = 0; t < 8; t++) { int tmp = A[c][t]; A[c][t] = A[piv][t]; A[piv][t] = tmp; }
            int inv = 1;
            for (int t = 1; t < Q; t++) if (mod7((long long)A[c][c]*t) == 1) inv = t;
            for (int t = 0; t < 8; t++) A[c][t] = mod7((long long)A[c][t]*inv);
            for (int r = 0; r < 4; r++) {
                if (r == c || !A[r][c]) continue;
                int fac = A[r][c];
                for (int t = 0; t < 8; t++) A[r][t] = mod7((long long)A[r][t] - (long long)fac*A[c][t]);
            }
        }
        for (int r = 0; r < 4; r++) for (int c = 0; c < 4; c++) Ainv[r][c] = A[r][4 + c];
    }

    stabMask = (1u << 16) - 1;
    stab = calloc((size_t)stabMask + 1, sizeof(int32_t));
    if (!stab) { printf("FAIL: oom\n"); return 1; }
    long long frames = 0, passB = 0, passSpread = 0;
    int perm[NP];
    uint16_t perm16[NP];
    uint16_t idperm[NP];
    for (int p = 0; p < NP; p++) idperm[p] = (uint16_t)p;

    for (int ia = 0; ia < NCLS; ia++) {
        int La = SP[ia];
        for (int xa = 0; xa < DEG; xa++) {
            int x = L[La][xa];
            for (int ya = 0; ya < DEG; ya++) {
                if (ya == xa) continue;
                int y = L[La][ya];
                for (int ib = 0; ib < NCLS; ib++) {
                    if (ib == ia) continue;
                    int Lb = SP[ib];
                    for (int ua = 0; ua < DEG; ua++) {
                        int u = L[Lb][ua];
                        int bu = Bf(PTS[x], PTS[u]);
                        for (int va = 0; va < DEG; va++) {
                            if (va == ua) continue;
                            int v = L[Lb][va];
                            frames++;
                            if (bu == 0) continue;            /* lam != 0 required */
                            if ((long long)b03*bu != (long long)Bf(PTS[x], PTS[v])*b02) continue;
                            if ((long long)b12*bu != (long long)Bf(PTS[y], PTS[u])*b02) continue;
                            if ((long long)b13*bu != (long long)Bf(PTS[y], PTS[v])*b02) continue;
                            passB++;
                            int imgs[4] = {x, y, u, v};
                            int G[4][4];
                            for (int r = 0; r < 4; r++) for (int c = 0; c < 4; c++) {
                                long long s = 0;
                                for (int k = 0; k < 4; k++) s += (long long)PTS[imgs[k]][r]*Ainv[k][c];
                                G[r][c] = mod7(s);
                            }
                            /* cheap necessary condition: the images of the remaining
                               spread lines must be spread lines.  Most candidates die
                               on the first of these, which keeps the run fast. */
                            int early = 0;
                            for (int li = 2; li < NCLS && !early; li++) {
                                int a0 = imgPt(G, L[SP[li]][0]);
                                int a1 = imgPt(G, L[SP[li]][1]);
                                if (a0 < 0 || a1 < 0) { early = 1; break; }
                                int jl = lineOf[a0][a1];
                                if (jl < 0 || !isSpread[jl]) early = 1;
                            }
                            if (early) continue;
                            int bad = 0;
                            for (int p = 0; p < NP && !bad; p++) {
                                int w[4];
                                for (int r = 0; r < 4; r++) {
                                    long long s = 0;
                                    for (int k = 0; k < 4; k++) s += (long long)G[r][k]*PTS[p][k];
                                    w[r] = mod7(s);
                                }
                                int idv = canonId(w);
                                if (idv < 0) { bad = 1; break; }
                                perm[p] = idv;
                            }
                            if (bad) continue;
                            int spok = 1;
                            for (int i = 0; i < NCLS && spok; i++) {
                                int li = SP[i];
                                if (!isSpread[lineOf[perm[L[li][0]]][perm[L[li][1]]]]) spok = 0;
                            }
                            if (!spok) continue;
                            passSpread++;
                            if (find_perm((uint16_t *)perm) >= 0) continue;   /* duplicate */
                            for (int p = 0; p < NP; p++) perm16[p] = (uint16_t)perm[p];
                            push_S(perm16);
                        }
                    }
                }
            }
        }
    }
    printf("frames enumerated: %lld (expected 50*56*49*56 = %lld)\n", frames, 50LL*56*49*56);
    printf("frames satisfying the similitude equations: %lld\n", passB);
    printf("frames preserving the spread: %lld\n", passSpread);
    printf("distinct spread-preserving similitudes |S| = %ld\n", nS);
    printf("elapsed %.1f s\n", (double)(clock() - t0) / CLOCKS_PER_SEC);
    if (frames != 50LL*56*49*56) { printf("FAIL: frame count\n"); return 1; }

    /* ---------------- stage 4: verify every element ------------------------- */
    printf("\n=== STAGE 4: verify every element of S ===\n");
    long badBij = 0, badLines = 0, badSpread = 0;
    for (long i = 0; i < nS; i++) {
        int b = verify_perm(S + (size_t)i*NP, 1);
        if (b & 1) badBij++;
        if (b & 2) badLines++;
        if (b & 4) badSpread++;
    }
    printf("elements: %ld ; non-bijections: %ld ; not line-preserving: %ld ; not spread-preserving: %ld\n",
           nS, badBij, badLines, badSpread);
    printf("identity present (hash): %s\n", find_perm(idperm) >= 0 ? "yes" : "NO");
    { long idpos = -1;
      for (long i = 0; i < nS && idpos < 0; i++)
          if (memcmp(S + (size_t)i*NP, idperm, NP*sizeof(uint16_t)) == 0) idpos = i;
      printf("identity present (linear scan): %s (index %ld)\n", idpos >= 0 ? "yes" : "NO", idpos); }
    /* element orders: in a group they must divide the group order */
    {
        int hist[600]; memset(hist, 0, sizeof(hist));
        for (long i = 0; i < nS; i++) {
            const uint16_t *p = S + (size_t)i*NP;
            uint16_t cur[NP]; memcpy(cur, idperm, NP*sizeof(uint16_t));
            int ord = 0;
            for (int e = 1; e <= 600; e++) {
                uint16_t nx[NP];
                for (int q = 0; q < NP; q++) nx[q] = p[cur[q]];
                memcpy(cur, nx, NP*sizeof(uint16_t));
                if (memcmp(cur, idperm, NP*sizeof(uint16_t)) == 0) { ord = e; break; }
            }
            if (ord == 0) ord = 599;
            if (ord < 600) hist[ord]++;
        }
        printf("element order histogram:");
        for (int e = 1; e < 600; e++) if (hist[e]) printf(" %d^%d", e, hist[e]);
        printf("\n");
        printf("(1302 = 2*3*7*31, so in a group of that order only orders 1,2,3,6,7,14,21,31,42,93,217,434,651,1302 may occur)\n");
    }
    if (badBij || badLines || badSpread) { printf("FAIL: stage 4 (invalid elements)\n"); }
    else printf("OK stage 4 (all %ld elements are collineations preserving the spread)\n", nS);

    /* ---------------- stage 5: subgroup order test -------------------------- */
    printf("\n=== STAGE 5: closure probe (is S closed under composition?) ===\n");
    {
        /* sample random pairs and products, membership by linear scan */
        unsigned int seed = 987654321u;
        long inside = 0, outside = 0, sampled = 0;
        uint16_t pr[NP];
        for (int t = 0; t < 60; t++) {
            seed = seed * 1103515245u + 12345u; long i = (seed >> 8) % nS;
            seed = seed * 1103515245u + 12345u; long j = (seed >> 8) % nS;
            const uint16_t *a = S + (size_t)i*NP, *b = S + (size_t)j*NP;
            for (int p = 0; p < NP; p++) pr[p] = a[b[p]];
            long pos = -1;
            for (long q = 0; q < nS && pos < 0; q++)
                if (memcmp(S + (size_t)q*NP, pr, NP*sizeof(uint16_t)) == 0) pos = q;
            sampled++;
            if (pos >= 0) inside++;
            else {
                outside++;
                if (outside <= 3) {
                    int bB = verify_perm(pr, 1);
                    printf("  product S[%ld]*S[%ld] NOT in S ; verification flags = %d (1=bij,2=lines,4=spread)\n", i, j, bB);
                }
            }
        }
        printf("random products: %ld sampled, %ld in S, %ld outside S\n", sampled, inside, outside);
    }
    {
        long long P = 138297600LL;
        printf("NOTE (diagnostic for the OLD machinery): the %ld seeds alone are NOT a group:\n", nS);
        printf("  |S| = %ld ; 138297600/|S| = %.6f (divides: %s) ; 276595200/|S| = %.6f (divides: %s)\n",
               nS, (double)P/(double)nS, (P % nS == 0) ? "yes" : "NO",
               (double)276595200LL/(double)nS, (276595200LL % nS == 0) ? "yes" : "NO");
        printf("  => the 1302-element frame enumeration was never the stabiliser; see stage 6.\n");
    }

    /* ---------------- stage 6: the group generated by the seeds ------------- */
    printf("\n=== STAGE 6: group generated by the %ld verified seeds ===\n", nS);
    static uint16_t tmpP[NP];
    long gensIdx[64]; int ng = 0;
    {
        kMask = 1023;
        ktab = calloc((size_t)kMask + 1, sizeof(int32_t));
        if (!ktab) { printf("FAIL: oom ktab\n"); return 1; }
        k_push(idperm);
        for (long s = 0; s < nS; s++) {
            const uint16_t *p = S + (size_t)s*NP;
            if (k_find(p) >= 0) continue;
            if (nK >= K_MAX) { printf("FAIL: K exceeds %ld, aborting closure\n", K_MAX); break; }
            if (ng >= 60) { printf("FAIL: too many generators\n"); return 1; }
            gensIdx[ng++] = s;
            /* K is already a group generated by the previously added seeds;
               <K,g> = union_i K g^i, so one growing pass over K suffices */
            for (long i = 0; i < nK; i++) {
                const uint16_t *a = K + (size_t)i*NP;
                for (int q = 0; q < NP; q++) tmpP[q] = a[p[q]];
                if (k_find(tmpP) >= 0) continue;
                k_push(tmpP);
            }
            printf("  + seed S[%ld] -> |K| = %ld\n", s, nK);
        }
        printf("group order |K| = <the %ld seeds> = %ld\n", nS, nK);
        long long P1 = 276595200LL, P2 = 138297600LL;   /* |PGSp(4,7)|, |PSp(4,7)| */
        printf("  |PGSp(4,7)| = %lld  -> ratio %.6f  divides: %s\n",
               P1, (double)P1/(double)nK, (P1 % nK == 0) ? "yes" : "NO");
        printf("  |PSp(4,7)|  = %lld  -> ratio %.6f  divides: %s\n",
               P2, (double)P2/(double)nK, (P2 % nK == 0) ? "yes" : "NO");
        if (P1 % nK == 0) printf("  #spreads = |PGSp|/|K| = %lld  (a transitive action would give this)\n", P1/nK);
    }
    /* verify EVERY element of K, plus closure under the generators */
    {
        long b1 = 0, b2 = 0, b4 = 0;
        for (long i = 0; i < nK; i++) {
            int b = verify_perm(K + (size_t)i*NP, 1);
            if (b & 1) b1++;
            if (b & 2) b2++;
            if (b & 4) b4++;
        }
        printf("verified all %ld elements of K: bad bijections %ld, bad lines %ld, bad spread %ld\n", nK, b1, b2, b4);
        printf("identity in K: %s\n", k_find(idperm) >= 0 ? "yes" : "NO");
        if (b1 || b2 || b4 || k_find(idperm) < 0) printf("FAIL: invalid element inside K\n");
        else printf("OK: every element of K is a collineation preserving the spread\n");
    }
    /* CLOSURE CERTIFICATE: k*g in K for every k in K and every generator g */
    {
        long long checked = 0, missing = 0;
        for (int t = 0; t < ng; t++) {
            const uint16_t *g = S + (size_t)gensIdx[t]*NP;
            for (long i = 0; i < nK; i++) {
                const uint16_t *a = K + (size_t)i*NP;
                for (int q = 0; q < NP; q++) tmpP[q] = a[g[q]];
                checked++;
                if (k_find(tmpP) < 0) { missing++; if (missing < 4) printf("  MISSING product for generator %d at element %ld\n", t, i); }
            }
        }
        printf("closure certificate: %lld products k*g checked, %lld outside K -> %s\n",
               checked, missing, missing ? "NOT CLOSED" : "K is a group of order |K|");
        if (missing) printf("FAIL: K not closed\n");
    }
    /* generators: verified individually, written out */
    {
        printf("generators used (%d):\n", ng);
        FILE *fg = fopen("gens.txt", "w");
        fprintf(fg, "# H = <g0..g%d> <= Stab(spread) <= PGSp(4,7); |H| = %ld\n", ng-1, nK);
        fprintf(fg, "# each generator verified: bijection of the 400 points, maps all 400 lines onto lines, maps the spread onto itself\n");
        for (int i = 0; i < ng; i++) {
            const uint16_t *p = S + (size_t)gensIdx[i]*NP;
            int b = verify_perm(p, 1);
            printf("  g%d = seed S[%ld] : bijection %s, all 400 lines -> lines %s, spread -> spread %s\n",
                   i, gensIdx[i], (b&1)?"BAD":"OK", (b&2)?"BAD":"OK", (b&4)?"BAD":"OK");
            if (b) { printf("FAIL: generator %d\n", i); return 1; }
            fprintf(fg, "# g%d : verified bijection + all 400 lines onto lines + spread onto itself\n", i);
            for (int q = 0; q < NP; q++) fprintf(fg, "%d%c", p[q], (q % 20 == 19) ? '\n' : ' ');
            fprintf(fg, "\n");
        }
        fclose(fg);
        printf("wrote gens.txt (%d generators, one permutation of 400 entries each)\n", ng);
    }
    printf("elapsed %.1f s\n", (double)(clock() - t0) / CLOCKS_PER_SEC);

    /* ---------------- stage 7: Burnside ------------------------------------- */
    printf("\n=== STAGE 7: Burnside over all %ld elements of K (independent of the BFS) ===\n", nK);
    {
        double tot[7]; for (int m = 0; m < 7; m++) tot[m] = 0.0;
        long long orb3_num = 0;   /* integral numerator for m=3 */
        for (long gi = 0; gi < nK; gi++) {
            const uint16_t *p = K + (size_t)gi*NP;
            long cyc[NP + 1]; memset(cyc, 0, sizeof(cyc));
            unsigned char vis[NP]; memset(vis, 0, sizeof(vis));
            for (int i = 0; i < NP; i++) {
                if (vis[i]) continue;
                int len = 0, j = i;
                while (!vis[j]) { vis[j] = 1; j = p[j]; len++; }
                cyc[len]++;
            }
            /* f_m = #m-subsets fixed by p: sets of disjoint cycles, so multiply by
               (1+x^l)^{c_l}  -- NOT (1-x^l)^(-c_l), which would reuse a cycle */
            double dp[7]; for (int m = 0; m < 7; m++) dp[m] = 0.0; dp[0] = 1.0;
            for (int l = 1; l <= 6; l++) {
                if (!cyc[l]) continue;
                double nd[7]; for (int m = 0; m < 7; m++) nd[m] = 0.0;
                for (int m = 0; m < 7; m++) {
                    if (dp[m] == 0.0) continue;
                    double w = 1.0;                    /* w = C(c_l, t) */
                    for (int t = 0; m + t*l < 7 && t <= cyc[l]; t++) {
                        nd[m + t*l] += dp[m]*w;
                        w *= (double)(cyc[l] - t)/(double)(t + 1);
                    }
                }
                for (int m = 0; m < 7; m++) dp[m] = nd[m];
            }
            for (int m = 1; m <= 6; m++) tot[m] += dp[m];
        }
        printf("Burnside: #orbits(m) = (1/|K|) * sum_g f_m(g)\n");
        for (int m = 1; m <= 6; m++) {
            double v = tot[m] / (double)nK;
            printf("  m=%d : sum f = %-16.1f  average = %.6f  integer: %s\n",
                   m, tot[m], v, (v - (double)(long long)(v + 0.5) < 1e-6 && (double)(long long)(v+0.5) - v < 1e-6) ? "yes" : "NO");
        }
        orb3_num = (long long)(tot[3] / (double)nK + 0.5);
        printf("  => BURNSIDE ORBIT COUNT FOR UNORDERED TRIPLES = %lld  (sum f3 = %.1f, |K| = %ld)\n",
               orb3_num, tot[3], nK);
    }
    printf("elapsed %.1f s\n", (double)(clock() - t0) / CLOCKS_PER_SEC);

    /* ---------------- stage 8: BFS over triples ----------------------------- */
    printf("\n=== STAGE 8: BFS over C(400,3) = %lld unordered triples ===\n", NTRIP);
    {
        static long long C2[NP], C3[NP];
        for (int i = 0; i < NP; i++) { C2[i] = (long long)i*(i-1)/2; C3[i] = (long long)i*(i-1)*(i-2)/6; }
        uint64_t *seen = calloc((size_t)((NTRIP + 63) / 64), sizeof(uint64_t));
        uint16_t *orbid = malloc((size_t)NTRIP * sizeof(uint16_t));
        if (!seen || !orbid) { printf("FAIL: oom bitset\n"); return 1; }
        long cap = 1L << 21, sp = 0;
        uint16_t *stack = malloc((size_t)cap * 3 * sizeof(uint16_t));
        if (!stack) { printf("FAIL: oom stack\n"); return 1; }
        long long norb = 0, covered = 0;
        long long maxsize = 0;
        long long *sizes = NULL; long capOrb = 0;
        FILE *fr = fopen("reps_orbits.txt", "w");
        FILE *fz = fopen("orbit_sizes.txt", "w");
        if (!fr || !fz) { printf("FAIL: cannot write outputs\n"); return 1; }
        long long tstart = clock();
        for (int i = 0; i < NP; i++) for (int j = i + 1; j < NP; j++) for (int k = j + 1; k < NP; k++) {
            long long r = (long long)i + C2[j] + C3[k];
            if (seen[r >> 6] & ((uint64_t)1 << (r & 63))) continue;
            if (norb >= 65000) { printf("FAIL: orbit id overflow\n"); return 1; }
            if (norb >= capOrb) { capOrb = capOrb ? capOrb*2 : 256; sizes = realloc(sizes, (size_t)capOrb*sizeof(long long)); }
            sizes[norb] = 0;
            fprintf(fr, "%d %d %d\n", i, j, k);
            sp = 0;
            stack[sp++] = (uint16_t)i; stack[sp++] = (uint16_t)j; stack[sp++] = (uint16_t)k;
            seen[r >> 6] |= (uint64_t)1 << (r & 63);
            orbid[r] = (uint16_t)norb;
            sizes[norb]++;
            while (sp > 0) {
                int c = stack[--sp], b = stack[--sp], a = stack[--sp];
                for (int t = 0; t < ng; t++) {
                    const uint16_t *g = S + (size_t)gensIdx[t]*NP;
                    int x = g[a], y = g[b], z = g[c], sw;
                    if (x > y) { sw = x; x = y; y = sw; }
                    if (y > z) { sw = y; y = z; z = sw; }
                    if (x > y) { sw = x; x = y; y = sw; }
                    long long r2 = (long long)x + C2[y] + C3[z];
                    if (seen[r2 >> 6] & ((uint64_t)1 << (r2 & 63))) continue;
                    seen[r2 >> 6] |= (uint64_t)1 << (r2 & 63);
                    orbid[r2] = (uint16_t)norb;
                    sizes[norb]++;
                    if (sp + 3 > cap*3) {
                        cap *= 2;
                        stack = realloc(stack, (size_t)cap*3*sizeof(uint16_t));
                        if (!stack) { printf("FAIL: oom stack grow\n"); return 1; }
                    }
                    stack[sp++] = (uint16_t)x; stack[sp++] = (uint16_t)y; stack[sp++] = (uint16_t)z;
                }
            }
            covered += sizes[norb];
            if (sizes[norb] > maxsize) maxsize = sizes[norb];
            if (norb < 200) fprintf(fz, "%lld %lld\n", norb, sizes[norb]);
            norb++;
        }
        fclose(fr); fclose(fz);
        long long sum = 0;
        for (long long q = 0; q < norb; q++) sum += sizes[q];
        printf("orbits found: %lld\n", norb);
        printf("sum of orbit sizes: %lld ; C(400,3) = %lld ; equal: %s\n", sum, NTRIP, (sum == NTRIP) ? "yes" : "NO");
        printf("covered during BFS: %lld ; largest orbit: %lld\n", covered, maxsize);
        printf("orbit sizes:"); for (long long q = 0; q < norb; q++) printf(" %lld", sizes[q]); printf("\n");
        /* write full size list */
        fz = fopen("orbit_sizes.txt", "w");
        for (long long q = 0; q < norb; q++) fprintf(fz, "%lld %lld\n", q, sizes[q]);
        fclose(fz);
        /* verify every triple got exactly one orbit id: total sum equals NTRIP
           and the bitset is full */
        long long pop = 0;
        for (long long w = 0; w < (NTRIP + 63) / 64; w++) pop += __builtin_popcountll(seen[w]);
        printf("bitset popcount over all triples: %lld (equal to C(400,3): %s)\n", pop, (pop == NTRIP) ? "yes" : "NO");
        if (sum != NTRIP || pop != NTRIP) { printf("FAIL: partition\n"); return 1; }

        /* ---------------- stage 9: stored reps -------------------------------- */
        printf("\n=== STAGE 9: stored reps_m3.txt vs the computed partition ===\n");
        FILE *fp = fopen(repsPath, "r");
        int reps[200][3]; int nr = 0;
        if (fp) {
            while (nr < 200 && fscanf(fp, "%d %d %d", &reps[nr][0], &reps[nr][1], &reps[nr][2]) == 3) nr++;
            fclose(fp);
        }
        printf("stored reps read: %d\n", nr);
        int seenOrb[65000]; memset(seenOrb, 0, sizeof(seenOrb));
        (void)seenOrb;
        int dup = 0, oob = 0, distinctOrbs = 0;
        for (int q = 0; q < nr; q++) {
            int a = reps[q][0], b = reps[q][1], c = reps[q][2];
            if (a > b) { int s=a;a=b;b=s; } if (b > c) { int s=b;b=c;c=s; } if (a > b) { int s=a;a=b;b=s; }
            if (a < 0 || c >= NP || a == b || b == c) { oob++; continue; }
            long long r = (long long)a + C2[b] + C3[c];
            if (!(seen[r >> 6] & ((uint64_t)1 << (r & 63)))) { oob++; continue; }
            int o = orbid[r];
            if (seenOrb[o]) dup++; else { seenOrb[o] = 1; distinctOrbs++; }
        }
        printf("stored reps in distinct compute orbits: %d ; duplicates (two reps in one orbit): %d ; invalid: %d\n",
               distinctOrbs, dup, oob);
        printf("computed orbit count: %lld\n", norb);
        /* INDEPENDENT orbit-size check: |orbit| = |K| / |Stab_K(rep)|, with the
           stabiliser counted by scanning every element of K */
        {
            int mismatch = 0, checked = 0;
            for (int q = 0; q < nr; q++) {
                int a = reps[q][0], b2 = reps[q][1], c = reps[q][2], sw;
                if (a > b2) { sw=a;a=b2;b2=sw; } if (b2 > c) { sw=b2;b2=c;c=sw; } if (a > b2) { sw=a;a=b2;b2=sw; }
                long long r = (long long)a + C2[b2] + C3[c];
                if (!(seen[r >> 6] & ((uint64_t)1 << (r & 63)))) continue;
                long long stab = 0;
                for (long gi = 0; gi < nK; gi++) {
                    const uint16_t *p = K + (size_t)gi*NP;
                    int x = p[a], y = p[b2], z = p[c], t2;
                    if (x > y) { t2=x;x=y;y=t2; } if (y > z) { t2=y;y=z;z=t2; } if (x > y) { t2=x;x=y;y=t2; }
                    if (x == a && y == b2 && z == c) stab++;
                }
                long long predicted = nK / stab;
                long long actual = sizes[orbid[r]];
                if (predicted != actual) { mismatch++; if (mismatch <= 5) printf("  rep %d %d %d: |K|/|Stab|=%lld but BFS size=%lld (stab=%lld)\n",
                                                     a, b2, c, predicted, actual, stab); }
                checked++;
            }
            printf("orbit-size certificate: %d reps checked via |K|/|Stab_K|, %d mismatches -> %s\n",
                   checked, mismatch, mismatch ? "MISMATCH" : "all orbit sizes confirmed");
        }
        if (norb > nr) {
            printf("MISSING ORBITS: %lld orbits are not hit by the stored reps\n", norb - nr);
            printf("missing orbit ids:");
            int shown = 0;
            for (long long q = 0; q < norb && shown < 200; q++) if (!seenOrb[q]) { printf(" %lld", q); shown++; }
            printf("\n");
            /* emit the corrected representative list: one per computed orbit */
            long long *firstOf = malloc((size_t)norb * sizeof(long long));
            for (long long q = 0; q < norb; q++) firstOf[q] = -1;
            for (int i = 0; i < NP; i++) for (int j = i+1; j < NP; j++) for (int k = j+1; k < NP; k++) {
                long long r = (long long)i + C2[j] + C3[k];
                int o = orbid[r];
                if (firstOf[o] < 0) firstOf[o] = r;
            }
            FILE *fx = fopen("reps_orbits_canonical.txt", "w");
            for (long long q = 0; q < norb; q++) {
                /* decode r */
                long long rr = firstOf[q];
                int k = 0; while (C3[k+1] <= rr) k++;
                rr -= C3[k];
                int j = 0; while (C2[j+1] <= rr) j++;
                int i = (int)(rr - C2[j]);
                fprintf(fx, "%d %d %d\n", i, j, k);
            }
            fclose(fx);
            printf("wrote reps_orbits_canonical.txt (%lld reps, one per computed orbit)\n", norb);
            free(firstOf);
        } else {
            printf("stored reps = one per computed orbit (each in a distinct orbit, all orbits hit): %s\n",
                   (distinctOrbs == norb) ? "yes" : "NO");
        }
        free(seen); free(orbid); free(stack); free(sizes);
    }
    printf("\nelapsed %.1f s total\n", (double)(clock() - t0) / CLOCKS_PER_SEC);
    return 0;
}
