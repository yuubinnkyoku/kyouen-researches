/*
 * Exact orbit census for W(3,5) 2-ovoids through a fixed pair.
 *
 * Given an explicit 2-ovoid B, BFS its full Sp(4,5)-orbit under a generating
 * set (the 10 generators used in independent_struct, which include six
 * symplectic transvections).  The orbit of the stored 2-ovoid is known to be
 * 1,170,000 and that of a second representative 780,000.  During the BFS we
 * count how many orbit members contain each fixed pair:
 *     p = <e0> = (1,0,0,0),  q_col = <e2> = (0,0,1,0)   (collinear)
 *                            q_non = <e1> = (0,1,0,0)   (non-collinear)
 * Because every orbit member is an explicit point set, this is an exact
 * count for that orbit, with no transitivity assumption beyond the orbit
 * being the full Sp(4,5)-orbit.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define Q 5
#define NP 156
#define NL 156

static const int inv5[5] = {0,1,3,2,4};
static int points[NP][4];
static int npoints = 0;
static int code2idx[625];
static int lines[NL][6];
static int nlines = 0;
static int gen[10][NP];

static int Bform(const int *a, const int *b)
{
    long long v = (long long)a[0]*b[1] - (long long)a[1]*b[0]
                + (long long)a[2]*b[3] - (long long)a[3]*b[2];
    v %= Q; if (v < 0) v += Q;
    return (int)v;
}
static void canon_vec(const int *v, int *out)
{
    int f = 0;
    for (int i = 0; i < 4; i++) {
        int x = ((v[i] % Q) + Q) % Q;
        if (x) { f = x; break; }
    }
    if (!f) { fprintf(stderr, "zero canon\n"); exit(1); }
    int iv = inv5[f];
    for (int i = 0; i < 4; i++)
        out[i] = ((((v[i] % Q) + Q) % Q) * iv) % Q;
}
static int code_of(const int *v)
{
    return v[0] + 5*v[1] + 25*v[2] + 125*v[3];
}
static int cmp_vec(const void *pa, const void *pb)
{
    const int *a = (const int*)pa, *b = (const int*)pb;
    for (int i = 0; i < 4; i++) if (a[i] != b[i]) return a[i]-b[i];
    return 0;
}
static void build_points(void)
{
    static int all[625][4];
    int n = 0;
    for (int c = 0; c < 625; c++) {
        int v[4] = {c%5, (c/5)%5, (c/25)%5, (c/125)%5};
        if (!v[0] && !v[1] && !v[2] && !v[3]) continue;
        canon_vec(v, all[n]); n++;
    }
    qsort(all, (size_t)n, sizeof(all[0]), cmp_vec);
    npoints = 0;
    for (int i = 0; i < n; i++) {
        if (npoints == 0 || cmp_vec(all[i], points[npoints-1]) != 0) {
            memcpy(points[npoints], all[i], sizeof(all[i])); npoints++;
        }
    }
    memset(code2idx, -1, sizeof(code2idx));
    for (int i = 0; i < npoints; i++) code2idx[code_of(points[i])] = i;
}
static void build_lines(void)
{
    nlines = 0;
    for (int i = 0; i < npoints; i++) {
        for (int j = i+1; j < npoints; j++) {
            if (Bform(points[i], points[j]) != 0) continue;
            int idxs[6], sn = 0;
            for (int a = 0; a < Q; a++) {
                for (int b = 0; b < Q; b++) {
                    if (!a && !b) continue;
                    int v[4], cv[4];
                    for (int t = 0; t < 4; t++)
                        v[t] = (a*points[i][t] + b*points[j][t]) % Q;
                    canon_vec(v, cv);
                    int k = code2idx[code_of(cv)];
                    int dup = 0;
                    for (int s = 0; s < sn; s++) if (idxs[s] == k) { dup = 1; break; }
                    if (!dup) idxs[sn++] = k;
                }
            }
            if (sn != 6) { fprintf(stderr, "span %d\n", sn); exit(1); }
            for (int x = 0; x < 6; x++)
                for (int y = x+1; y < 6; y++)
                    if (idxs[y] < idxs[x]) { int t = idxs[x]; idxs[x] = idxs[y]; idxs[y] = t; }
            int dup = 0;
            for (int l = 0; l < nlines; l++)
                if (memcmp(lines[l], idxs, sizeof(idxs)) == 0) { dup = 1; break; }
            if (!dup) { memcpy(lines[nlines], idxs, sizeof(idxs)); nlines++; }
        }
    }
}

/* matrix generators (rows = images of the standard basis) */
static void make_transvection(const int u[4], int M[4][4])
{
    int w[4] = {u[1], (Q-u[0])%Q, u[3], (Q-u[2])%Q};
    for (int i = 0; i < 4; i++)
        for (int j = 0; j < 4; j++)
            M[i][j] = (((i==j)?1:0) + u[i]*w[j]) % Q;
}
static void build_generators(void)
{
    int e0[4]={1,0,0,0}, e1[4]={0,1,0,0}, e2[4]={0,0,1,0}, e3[4]={0,0,0,1};
    int mix1[4]={1,0,1,0}, mix2[4]={0,1,0,1};
    int mats[10][4][4];
    make_transvection(e0, mats[0]);
    make_transvection(e1, mats[1]);
    make_transvection(e2, mats[2]);
    make_transvection(e3, mats[3]);
    make_transvection(mix1, mats[4]);
    make_transvection(mix2, mats[5]);
    for (int i=0;i<4;i++) for (int j=0;j<4;j++) mats[6][i][j] = (i==j) ? ((i==0)?2:(i==1)?3:1) : 0;
    for (int i=0;i<4;i++) for (int j=0;j<4;j++) mats[7][i][j] = (i==j) ? ((i==2)?2:(i==3)?3:1) : 0;
    int S[4][4] = {{0,0,1,0},{0,0,0,1},{1,0,0,0},{0,1,0,0}};
    memcpy(mats[8], S, sizeof(S));
    int W[4][4] = {{0,4,0,0},{1,0,0,0},{0,0,1,0},{0,0,0,1}};
    memcpy(mats[9], W, sizeof(W));
    for (int g = 0; g < 10; g++) {
        for (int p = 0; p < NP; p++) {
            int v[4], w[4];
            for (int i = 0; i < 4; i++) {
                int s = 0;
                for (int j = 0; j < 4; j++) s += mats[g][i][j] * points[p][j];
                v[i] = s % Q;
            }
            canon_vec(v, w);
            int k = code2idx[code_of(w)];
            if (k < 0) { fprintf(stderr, "gen image missing\n"); exit(1); }
            gen[g][p] = k;
        }
    }
}

/* ---------------- hash table for 156-bit masks ---------------- */
typedef struct { uint64_t w[3]; } Mask;
static Mask *ht = NULL;
static size_t htsize = 0, htmaskv = 0;

static inline uint64_t mix64(uint64_t x)
{
    x ^= x >> 30; x *= 0xbf58476d1ce4e5b9ULL;
    x ^= x >> 27; x *= 0x94d049bb133111ebULL;
    x ^= x >> 31; return x;
}
static inline size_t hash_mask(const Mask *m)
{
    return (size_t)(mix64(m->w[0] ^ mix64(m->w[1] ^ mix64(m->w[2]))) & htmaskv);
}
static int insert_mask(const Mask *m)
{
    size_t i = hash_mask(m);
    for (;;) {
        Mask *e = &ht[i];
        if (e->w[0] == 0 && e->w[1] == 0 && e->w[2] == 0) { *e = *m; return 1; }
        if (e->w[0] == m->w[0] && e->w[1] == m->w[1] && e->w[2] == m->w[2]) return 0;
        i = (i + 1) & htmaskv;
    }
}
static inline int mask_has(const Mask *m, int p)
{
    return (int)((m->w[p >> 6] >> (p & 63)) & 1ULL);
}

typedef struct {
    long long orbit;
    long long m_collinear;
    long long m_noncollinear;
    double seconds;
} OrbitResult;

static OrbitResult orbit_census(const int *rep_pts, int nrep,
                                long long expected, int verbose)
{
    OrbitResult res; memset(&res, 0, sizeof(res));
    Mask start = {{0,0,0}};
    for (int i = 0; i < nrep; i++) {
        int p = rep_pts[i];
        start.w[p >> 6] |= (uint64_t)1 << (p & 63);
    }
    if (start.w[0] == 0 && start.w[1] == 0 && start.w[2] == 0) {
        fprintf(stderr, "empty representative\n"); exit(1);
    }
    /* verify 2-ovoid */
    for (int li = 0; li < NL; li++) {
        int c = 0;
        for (int k = 0; k < 6; k++) if (mask_has(&start, lines[li][k])) c++;
        if (c != 2) { fprintf(stderr, "rep is not a 2-ovoid (line %d has %d)\n", li, c); exit(1); }
    }
    int p = code2idx[code_of((int[]){1,0,0,0})];
    int qcol = code2idx[code_of((int[]){0,0,1,0})];
    int qnon = code2idx[code_of((int[]){0,1,0,0})];

    memset(ht, 0, htsize * sizeof(Mask));
    Mask *queue = (Mask*)malloc((size_t)(expected + 1000) * sizeof(Mask));
    if (!queue) { fprintf(stderr, "oom queue\n"); exit(1); }
    double t0 = (double)clock() / CLOCKS_PER_SEC;
    size_t head = 0, tail = 1;
    queue[0] = start;
    if (!insert_mask(&start)) { fprintf(stderr, "insert start failed\n"); exit(1); }
    while (head < tail) {
        Mask cur = queue[head++];
        if (mask_has(&cur, p)) {
            if (mask_has(&cur, qcol)) res.m_collinear++;
            if (mask_has(&cur, qnon)) res.m_noncollinear++;
        }
        for (int g = 0; g < 10; g++) {
            Mask nxt = {{0,0,0}};
            for (int w = 0; w < 3; w++) {
                uint64_t mm = cur.w[w];
                while (mm) {
                    int bit = __builtin_ctzll(mm);
                    mm &= mm - 1;
                    int pt = w * 64 + bit;
                    int im = gen[g][pt];
                    nxt.w[im >> 6] |= (uint64_t)1 << (im & 63);
                }
            }
            if (insert_mask(&nxt)) {
                if (tail >= (size_t)(expected + 1000)) {
                    fprintf(stderr, "orbit overflow: expected %lld\n", expected);
                    exit(1);
                }
                queue[tail++] = nxt;
            }
        }
        if (verbose && (head & ((1u<<20)-1)) == 0) {
            fprintf(stderr, "  ... %zu / %lld (%.1fs)\n", head, expected,
                    (double)clock()/CLOCKS_PER_SEC - t0);
            fflush(stderr);
        }
    }
    double t1 = (double)clock() / CLOCKS_PER_SEC;
    res.orbit = (long long)tail;
    res.seconds = t1 - t0;
    free(queue);
    if (res.orbit != expected) {
        fprintf(stderr, "WARNING: orbit size %lld != expected %lld\n", res.orbit, expected);
    }
    return res;
}

static int read_rep(const char *path, int *out, int maxn)
{
    FILE *f = fopen(path, "r");
    if (!f) { fprintf(stderr, "cannot open %s\n", path); exit(1); }
    int n = 0, x;
    while (n < maxn && fscanf(f, "%d", &x) == 1) out[n++] = x;
    fclose(f);
    return n;
}

int main(int argc, char **argv)
{
    build_points();
    build_lines();
    build_generators();
    if (npoints != NP || nlines != NL) {
        fprintf(stderr, "bad board %d %d\n", npoints, nlines); return 1;
    }
    htsize = (size_t)1 << 22;
    htmaskv = htsize - 1;
    ht = (Mask*)calloc(htsize, sizeof(Mask));
    if (!ht) { fprintf(stderr, "oom hash\n"); return 1; }

    int repA[52], repB[52];
    int na = read_rep(argc > 1 ? argv[1] : "known_solution.txt", repA, 52);
    int nb = read_rep(argc > 2 ? argv[2] : "repB.txt", repB, 52);
    if (na != 52 || nb != 52) { fprintf(stderr, "bad reps %d %d\n", na, nb); return 1; }

    fprintf(stderr, "orbit A BFS (expected 1170000)\n");
    OrbitResult A = orbit_census(repA, 52, 1170000LL, 1);
    fprintf(stderr, "orbit A: size=%lld collinear=%lld noncollinear=%lld %.2fs\n",
            A.orbit, A.m_collinear, A.m_noncollinear, A.seconds);

    fprintf(stderr, "orbit B BFS (expected 780000)\n");
    OrbitResult B = orbit_census(repB, 52, 780000LL, 1);
    fprintf(stderr, "orbit B: size=%lld collinear=%lld noncollinear=%lld %.2fs\n",
            B.orbit, B.m_collinear, B.m_noncollinear, B.seconds);

    FILE *f = fopen("orbit_counts.json", "w");
    if (!f) return 1;
    fprintf(f, "{\n");
    fprintf(f, " \"orbitA\": {\"orbit\": %lld, \"m_collinear\": %lld, \"m_noncollinear\": %lld, \"seconds\": %.3f},\n",
            A.orbit, A.m_collinear, A.m_noncollinear, A.seconds);
    fprintf(f, " \"orbitB\": {\"orbit\": %lld, \"m_collinear\": %lld, \"m_noncollinear\": %lld, \"seconds\": %.3f},\n",
            B.orbit, B.m_collinear, B.m_noncollinear, B.seconds);
    fprintf(f, " \"sum\": {\"m_collinear\": %lld, \"m_noncollinear\": %lld}\n",
            A.m_collinear + B.m_collinear, A.m_noncollinear + B.m_noncollinear);
    fprintf(f, "}\n");
    fclose(f);
    printf("orbitA %lld %lld %lld\n", A.orbit, A.m_collinear, A.m_noncollinear);
    printf("orbitB %lld %lld %lld\n", B.orbit, B.m_collinear, B.m_noncollinear);
    printf("sum %lld %lld\n", A.m_collinear + B.m_collinear, A.m_noncollinear + B.m_noncollinear);
    return 0;
}
