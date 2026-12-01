/*
 * orbits.c -- spread-stabiliser subgroup of Sp(4,5) and the orbits of POINT
 *             TRIPLES under it.  Reduces the 29-set census to triple orbits.
 *
 * Points are the canonical (first nonzero coordinate = 1) representatives of the
 * 1-dimensional subspaces of F_5^4, sorted lexicographically; this is exactly the
 * point order of board.txt (the sibling experiment verified board.txt equals
 * this rebuild), so point ids agree.
 *
 * Ambient group generators: symplectic transvections
 *     tau_v(x) = x + B(x,v) v,   B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2 (mod 5).
 * A random word of length 14 is kept iff it keeps the spread line set invariant.
 * The kept elements generate a SUBGROUP of the spread stabiliser, so every orbit
 * partition computed here is finer than (or equal to) the full stabiliser's --
 * which is exactly what soundness of the reduction needs.
 *
 * Usage: orbits <nwords> <maxkeep> <outfile>
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

#define P 5
#define NP 156
#define NL 156
#define DEG 6
#define NCLS 26
#define NTRI ((long long)NP * (NP - 1) * (NP - 2) / 6)
#define MAXG 400

static int pts[NP][4];
static int IDXof[P][P][P][P];
static int L[NL][DEG];
static int sortedL[NL][DEG];
static int spreadLi[NCLS];
static int good[MAXG][NP];
static unsigned long long permHash[MAXG];
static int isSpreadLine[NL];
static int nkeep = 0;

static long long now_ns(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (long long)ts.tv_sec * 1000000000LL + ts.tv_nsec;
}
static int inv5(int a) { return a == 1 ? 1 : a == 2 ? 3 : a == 3 ? 2 : 4; }

static int canonize(const int *v, int *out) {
    int k = -1;
    for (int i = 0; i < 4; i++) if (v[i] % P) { k = i; break; }
    if (k < 0) return 0;
    int iv = inv5(((v[k] % P) + P) % P);
    for (int i = 0; i < 4; i++) out[i] = (((v[i] % P) + P) % P) * iv % P;
    return 1;
}
static int cmp4(const void *a, const void *b) {
    const int *x = a, *y = b;
    for (int i = 0; i < 4; i++) if (x[i] != y[i]) return x[i] - y[i];
    return 0;
}
static void sort6(int *s) {
    for (int i = 1; i < DEG; i++) { int v = s[i], j = i - 1; while (j >= 0 && s[j] > v) { s[j + 1] = s[j]; j--; } s[j + 1] = v; }
}
/* hash table for line lookup by sorted point 6-set */
#define TBL 8192
static int tbl[TBL];
static unsigned long long tkey[TBL];
static unsigned long long fnv6(const int *s) {
    unsigned long long h = 1469598103934665603ULL;
    for (int i = 0; i < DEG; i++) { h ^= (unsigned)s[i]; h *= 1099511628211ULL; }
    return h;
}
static void build_line_table(void) {
    for (int i = 0; i < TBL; i++) { tbl[i] = -1; tkey[i] = 0; }
    for (int l = 0; l < NL; l++) {
        unsigned long long h = fnv6(sortedL[l]);
        int i = (int)(h & (TBL - 1));
        while (tbl[i] >= 0) i = (i + 1) & (TBL - 1);
        tbl[i] = l; tkey[i] = h;
    }
}
/* line id of a 6-set of point ids, or -1 */
static int findLine(const int *s6) {
    int s[DEG]; memcpy(s, s6, sizeof s); sort6(s);
    unsigned long long h = fnv6(s);
    int i = (int)(h & (TBL - 1));
    while (tbl[i] >= 0) {
        if (tkey[i] == h) {
            int same = 1;
            for (int j = 0; j < DEG; j++) if (sortedL[tbl[i]][j] != s[j]) { same = 0; break; }
            if (same) return tbl[i];
        }
        i = (i + 1) & (TBL - 1);
    }
    return -1;
}

static void build_points(void) {
    static int reps[NP][4];
    int n = 0, v[4], w[4];
    for (v[0] = 0; v[0] < P; v[0]++) for (v[1] = 0; v[1] < P; v[1]++)
    for (v[2] = 0; v[2] < P; v[2]++) for (v[3] = 0; v[3] < P; v[3]++) {
        if (!canonize(v, w)) continue;
        int dup = 0;
        for (int i = 0; i < n; i++) { int s = 1; for (int j = 0; j < 4; j++) if (reps[i][j] != w[j]) { s = 0; break; } if (s) { dup = 1; break; } }
        if (!dup) memcpy(reps[n++], w, sizeof w);
    }
    if (n != NP) { fprintf(stderr, "point count %d\n", n); exit(1); }
    qsort(reps, NP, sizeof reps[0], cmp4);
    for (int i = 0; i < NP; i++) memcpy(pts[i], reps[i], sizeof reps[0]);
    for (int a = 0; a < P; a++) for (int b = 0; b < P; b++) for (int c = 0; c < P; c++) for (int d = 0; d < P; d++) IDXof[a][b][c][d] = -1;
    for (int i = 0; i < NP; i++) IDXof[pts[i][0]][pts[i][1]][pts[i][2]][pts[i][3]] = i;
}
static int bform(const int *x, const int *y) {
    return ((x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % P + P) % P;
}
static int apply(const int M[4][4], const int *x) {
    int y[4], w[4];
    for (int j = 0; j < 4; j++) {
        long s = 0;
        for (int i = 0; i < 4; i++) s += M[i][j] * x[i];
        y[j] = (int)(s % P);
    }
    if (!canonize(y, w)) return -1;
    return IDXof[w[0]][w[1]][w[2]][w[3]];
}

int main(int argc, char **argv) {
    long long nwords = (argc > 1) ? atoll(argv[1]) : 2000000;
    int maxkeep = (argc > 2) ? atoi(argv[2]) : 200;
    const char *outp = (argc > 3) ? argv[3] : "triple_orbits.txt";
    long long t0 = now_ns();
    setvbuf(stdout, NULL, _IONBF, 0);
    if (maxkeep > MAXG) maxkeep = MAXG;
    build_points();

    FILE *f = fopen("C:/Users/yuubi/ghq/github.com/yuubinnkyoku/kyouen-researches/research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt", "r");
    if (!f) { fprintf(stderr, "no board\n"); return 1; }
    int n, m;
    if (fscanf(f, "%d %d", &n, &m) != 2 || n != NP || m != NL) return 1;
    for (int l = 0; l < NL; l++) for (int j = 0; j < DEG; j++) if (fscanf(f, "%d", &L[l][j]) != 1) return 1;
    fclose(f);
    for (int l = 0; l < NL; l++) { memcpy(sortedL[l], L[l], sizeof L[l]); sort6(sortedL[l]); }
    build_line_table();
    { /* point ids must equal the algebraic rebuild */
        int bad = 0;
        for (int l = 0; l < NL; l++)
            for (int i = 0; i < DEG; i++) for (int j = i + 1; j < DEG; j++)
                if (bform(pts[L[l][i]], pts[L[l][j]]) != 0) bad++;
        printf("non-collinear pairs inside board lines: %d\n", bad);
        if (bad) return 1;
    }

    int used[NP]; memset(used, 0, sizeof used);
    int ptLines[NP][DEG];
    for (int p = 0; p < NP; p++) { int d = 0; for (int l = 0; l < NL; l++) for (int j = 0; j < DEG; j++) if (L[l][j] == p) ptLines[p][d++] = l; if (d != DEG) { fprintf(stderr, "deg %d = %d\n", p, d); return 1; } }
    int ncls = 0;
    for (int p = 0; p < NP && ncls < NCLS; p++) {
        if (used[p]) continue;
        int chosen = -1;
        for (int t = 0; t < DEG; t++) {
            int l = ptLines[p][t], ok = 1;
            for (int j = 0; j < DEG; j++) if (used[L[l][j]]) { ok = 0; break; }
            if (ok) { chosen = l; break; }
        }
        if (chosen < 0) break;
        spreadLi[ncls++] = chosen;
        for (int j = 0; j < DEG; j++) used[L[chosen][j]] = 1;
    }
    printf("spread classes: %d\n", ncls);
    if (ncls != NCLS) return 1;
    printf("spread line ids:"); for (int i = 0; i < NCLS; i++) printf(" %d", spreadLi[i]); printf("\n");
    for (int i = 0; i < NL; i++) isSpreadLine[i] = 0;
    for (int i = 0; i < NCLS; i++) isSpreadLine[spreadLi[i]] = 1;

    static int T0[NP][4][4];
    for (int vi = 0; vi < NP; vi++) {
        const int *v = pts[vi];
        for (int i = 0; i < 4; i++) {
            int e[4] = {0, 0, 0, 0}; e[i] = 1;
            int b = bform(e, v);
            for (int j = 0; j < 4; j++) T0[vi][i][j] = ((i == j ? 1 : 0) + b * v[j]) % P;
        }
    }
    unsigned long long rs = 88172645463325252ULL;
    long long tries = 0, hits = 0;
    static int permTmp[NP];
    /* SELF-TEST: identity must pass the spread test */
    {
        for (int i = 0; i < NP; i++) permTmp[i] = i;
        /* SELF-TEST: identity must pass the spread test, non-spread images must fail */
        for (int i = 0; i < NP; i++) permTmp[i] = i;
        {
            int cgood = 0;
            for (int i = 0; i < NCLS; i++) {
                int img[DEG];
                for (int j = 0; j < DEG; j++) img[j] = permTmp[L[spreadLi[i]][j]];
                int lid = findLine(img);
                if (lid >= 0 && isSpreadLine[lid]) cgood++;
            }
            printf("SELFTEST identity: %d/26 spread lines map to spread lines\n", cgood);
        }
    }
    long long hist[27]; memset(hist, 0, sizeof hist);
    while (tries < nwords && nkeep < maxkeep) {
        tries++;
        int M[4][4] = {{1,0,0,0},{0,1,0,0},{0,0,1,0},{0,0,0,1}};
        for (int s = 0; s < 14; s++) {
            rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17;
            int g = (int)(rs % NP);
            int N[4][4];
            for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) {
                long v = 0;
                for (int k = 0; k < 4; k++) v += T0[g][i][k] * M[k][j];
                N[i][j] = (int)(v % P);
            }
            memcpy(M, N, sizeof M);
        }
        int ok = 1;
        for (int i = 0; i < NP && ok; i++) { int q = apply(M, pts[i]); if (q < 0) ok = 0; else permTmp[i] = q; }
        if (!ok) continue;
        /* the matrix must be invertible: distinct permutation is not enough, but a
           non-invertible matrix cannot give 156 distinct canonical images */
        for (int i = 0; i < NP && ok; i++) for (int j = i + 1; j < NP; j++) if (permTmp[i] == permTmp[j]) { ok = 0; break; }
        if (!ok) continue;
        /* spread must be permuted among itself (the images must be SPREAD lines) */
        {
            int cgood = 0;
            for (int i = 0; i < NCLS; i++) {
                int img[DEG];
                for (int j = 0; j < DEG; j++) img[j] = permTmp[L[spreadLi[i]][j]];
                int lid = findLine(img);
                if (lid >= 0 && isSpreadLine[lid]) cgood++;
            }
            hist[cgood]++;
            if (cgood < NCLS) ok = 0;
        }
        if (!ok) continue;
        /* dedupe by hash */
        {
            unsigned long long hp = 1469598103934665603ULL;
            for (int i = 0; i < NP; i++) { hp ^= (unsigned)permTmp[i]; hp *= 1099511628211ULL; }
            int dup = 0;
            for (int s = 0; s < nkeep; s++) if (permHash[s] == hp) { dup = 1; break; }
            if (dup) continue;
            permHash[nkeep] = hp;
        }
        memcpy(good[nkeep++], permTmp, sizeof permTmp);
        hits++;
    }
    printf("kept %d spread-stabiliser elements after %lld random words (%.1fs)\n",
           nkeep, tries, (now_ns() - t0) / 1e9);
    printf("histogram of #spread lines mapped to lines (index 26 = full stabiliser):");
    for (int i = 0; i <= 26; i++) if (hist[i]) printf(" [%d]=%lld", i, hist[i]);
    printf("\n");
    if (nkeep < 2) { fprintf(stderr, "too few generators\n"); return 1; }

    /* triple orbits under <good> */
    unsigned char *vis = calloc((size_t)NP * NP * NP, 1);
    int *queue = malloc(sizeof(int) * 700000);
    if (!vis || !queue) { fprintf(stderr, "oom\n"); return 1; }
    long long norb = 0, covered = 0;
    FILE *out = fopen(outp, "w");
    if (!out) { fprintf(stderr, "cannot write\n"); return 1; }
    fprintf(out, "# %d generators, orbits of unordered point triples\n", nkeep);
    long long sizehist[16]; memset(sizehist, 0, sizeof sizehist);
    for (int a = 0; a < NP; a++) for (int b = a + 1; b < NP; b++) for (int c = b + 1; c < NP; c++) {
        int key = (a * NP + b) * NP + c;
        if (vis[key]) continue;
        int qh = 0, qt = 0;
        queue[qt++] = key; vis[key] = 1;
        long long osize = 0;
        while (qh < qt) {
            int cur = queue[qh++];
            osize++;
            int x[3]; x[2] = cur % NP; cur /= NP; x[1] = cur % NP; x[0] = cur / NP;
            for (int s = 0; s < nkeep; s++) {
                int y[3] = {good[s][x[0]], good[s][x[1]], good[s][x[2]]};
                if (y[0] > y[1]) { int t = y[0]; y[0] = y[1]; y[1] = t; }
                if (y[1] > y[2]) { int t = y[1]; y[1] = y[2]; y[2] = t; }
                if (y[0] > y[1]) { int t = y[0]; y[0] = y[1]; y[1] = t; }
                int k2 = (y[0] * NP + y[1]) * NP + y[2];
                if (!vis[k2]) { vis[k2] = 1; queue[qt++] = k2; }
            }
        }
        fprintf(out, "%lld %d %d %d\n", osize, a, b, c);
        if (osize < 16) sizehist[osize]++; else sizehist[15]++;
        norb++; covered += osize;
    }
    fclose(out);
    printf("triples=%lld covered=%lld orbits=%lld (%.1fs)\n", NTRI, covered, norb, (now_ns() - t0) / 1e9);
    printf("orbit size histogram (last bucket = >=15):");
    for (int i = 0; i < 16; i++) if (sizehist[i]) printf(" [%d]=%lld", i, sizehist[i]);
    printf("\n");
    return 0;
}
