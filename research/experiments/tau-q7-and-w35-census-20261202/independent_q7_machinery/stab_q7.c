/*
 * stab_q7.c -- full stabiliser of a fixed spread of W(3,7), as point permutations.
 *
 * Geometry: points = 1-dim subspaces of F_7^4 (canonical rep: first nonzero = 1,
 * point ids = lexicographic order), form B(x,y) = x0y1-x1y0+x2y3-x3y2,
 * lines = totally isotropic 2-spaces.
 *
 * A symmetry is a linear g with  B(gx,gy) = lam * B(x,y)  (lam != 0)  and
 * g(S) = S for the fixed spread S.  g is determined by its values on a basis
 * (p0,q0,p1,q1) of two distinct spread lines L0, L1.  Enumerating
 *    (image line of L0, ordered basis of it) x (image line of L1, ordered basis)
 * gives 50*56*49*56 = 7,683,200 frames; every projective symmetry arises
 * exactly 6 times (scalar multiples), so with |PGSp(4,7)| = 138297600 and
 * #spreads = 9408 we expect 14700 projective symmetries / 88200 frames.
 *
 * Output: stab_q7.bin = int32 count, then count*400 uint16 permutations
 *         (perm[p] = image point of p).  Also prints the count.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define Q 7
#define NP 400
#define NL 400
#define DEG 8
#define NCLS 50

static int PTS[NP][4];
static int lineOf[NP][NP];
static int SP[NCLS];
static int clsOfPt[NP];
static int isSpread[NL];
static int L[NL][DEG];
static int tagOf[2401];      /* canonical tuple -> point id */

static int mod7(long long x) { x %= Q; if (x < 0) x += Q; return (int)x; }

static int Bf(const int *x, const int *y) {
    return mod7((long long)x[0]*y[1] - (long long)x[1]*y[0]
              + (long long)x[2]*y[3] - (long long)x[3]*y[2]);
}

static int canonId(int *v) {
    for (int i = 0; i < 4; i++) v[i] = mod7(v[i]);
    int f = -1;
    for (int i = 0; i < 4; i++) if (v[i]) { f = i; break; }
    if (f < 0) return -1;
    int inv = 1;
    for (int t = 1; t < Q; t++) if (mod7((long long)v[f] * t) == 1) { inv = t; break; }
    for (int i = 0; i < 4; i++) v[i] = mod7((long long)v[i] * inv);
    return tagOf[((v[0]*Q + v[1])*Q + v[2])*Q + v[3]];
}

static uint16_t *permsBuf = NULL;
static int nPerms = 0, capPerms = 0;

static void push_perm(const int *p) {
    if (nPerms == capPerms) {
        capPerms = capPerms ? capPerms * 2 : 2048;
        permsBuf = realloc(permsBuf, (size_t)capPerms * NP * sizeof(uint16_t));
        if (!permsBuf) { fprintf(stderr, "oom\n"); exit(1); }
    }
    for (int i = 0; i < NP; i++) permsBuf[(size_t)nPerms * NP + i] = (uint16_t)p[i];
    nPerms++;
}

static int cmp_perm(const void *a, const void *b) {
    return memcmp(a, b, NP * sizeof(uint16_t));
}

int main(void) {
    FILE *f = fopen("points_w37.txt", "r");
    if (!f) { fprintf(stderr, "points_w37.txt missing\n"); return 1; }
    for (int i = 0; i < NP; i++)
        if (fscanf(f, "%d %d %d %d", &PTS[i][0], &PTS[i][1], &PTS[i][2], &PTS[i][3]) != 4) return 1;
    fclose(f);
    for (int t = 0; t < 2401; t++) tagOf[t] = -1;
    for (int i = 0; i < NP; i++)
        tagOf[((PTS[i][0]*Q + PTS[i][1])*Q + PTS[i][2])*Q + PTS[i][3]] = i;

    f = fopen("board_w37.txt", "r");
    if (!f) { fprintf(stderr, "board_w37.txt missing\n"); return 1; }
    int n, m;
    if (fscanf(f, "%d %d", &n, &m) != 2 || n != NP || m != NL) return 1;
    for (int l = 0; l < NL; l++)
        for (int j = 0; j < DEG; j++)
            if (fscanf(f, "%d", &L[l][j]) != 1) return 1;
    fclose(f);

    for (int p = 0; p < NP; p++) for (int q = 0; q < NP; q++) lineOf[p][q] = -1;
    for (int l = 0; l < NL; l++)
        for (int a = 0; a < DEG; a++)
            for (int b = 0; b < DEG; b++)
                if (a != b) lineOf[L[l][a]][L[l][b]] = l;

    f = fopen("spread_w37.txt", "r");
    if (!f) { fprintf(stderr, "spread_w37.txt missing\n"); return 1; }
    for (int i = 0; i < NCLS; i++) if (fscanf(f, "%d", &SP[i]) != 1) return 1;
    fclose(f);
    for (int l = 0; l < NL; l++) isSpread[l] = 0;
    for (int i = 0; i < NCLS; i++) isSpread[SP[i]] = 1;
    for (int p = 0; p < NP; p++) clsOfPt[p] = -1;
    for (int i = 0; i < NCLS; i++) for (int j = 0; j < DEG; j++) clsOfPt[L[SP[i]][j]] = i;
    for (int p = 0; p < NP; p++) if (clsOfPt[p] < 0) { fprintf(stderr, "spread bad\n"); return 1; }

    int p0 = L[SP[0]][0], q0 = L[SP[0]][1];
    int p1 = -1, q1 = -1;
    for (int j = 0; j < DEG && p1 < 0; j++) {
        int cand = L[SP[1]][j];
        if (Bf(PTS[p0], PTS[cand]) != 0) p1 = cand;
    }
    if (p1 < 0) { fprintf(stderr, "degenerate pair of spread lines\n"); return 1; }
    for (int j = 0; j < DEG; j++) { int cand = L[SP[1]][j]; if (cand != p1) { q1 = cand; break; } }
    fprintf(stderr, "basis: p0=%d q0=%d p1=%d q1=%d  B(p0,p1)=%d\n",
            p0, q0, p1, q1, Bf(PTS[p0], PTS[p1]));

    int base[4] = {p0, q0, p1, q1};
    int b02 = Bf(PTS[p0], PTS[p1]), b03 = Bf(PTS[p0], PTS[q1]);
    int b12 = Bf(PTS[q0], PTS[p1]), b13 = Bf(PTS[q0], PTS[q1]);
    if (b02 == 0) { fprintf(stderr, "b02=0 unexpected\n"); return 1; }

    /* inverse of the basis matrix, computed once */
    int Ainv[4][4];
    {
        int A[4][8];
        for (int r = 0; r < 4; r++) {
            for (int c = 0; c < 4; c++) A[r][c] = PTS[base[c]][r];
            for (int c = 0; c < 4; c++) A[r][4 + c] = (r == c);
        }
        for (int c = 0; c < 4; c++) {
            int piv = -1;
            for (int r = c; r < 4; r++) if (A[r][c]) { piv = r; break; }
            if (piv < 0) { fprintf(stderr, "basis singular\n"); return 1; }
            if (piv != c) for (int t = 0; t < 8; t++) { int tmp = A[c][t]; A[c][t] = A[piv][t]; A[piv][t] = tmp; }
            int inv = 1;
            for (int t = 1; t < Q; t++) if (mod7((long long)A[c][c] * t) == 1) { inv = t; break; }
            for (int t = 0; t < 8; t++) A[c][t] = mod7((long long)A[c][t] * inv);
            for (int r = 0; r < 4; r++) {
                if (r == c || !A[r][c]) continue;
                int fac = A[r][c];
                for (int t = 0; t < 8; t++) A[r][t] = mod7(A[r][t] - (long long)fac * A[c][t]);
            }
        }
        for (int r = 0; r < 4; r++) for (int c = 0; c < 4; c++) Ainv[r][c] = A[r][4 + c];
    }

    long long frames = 0, passB = 0;
    int perm[NP];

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
                            if (b03 * bu != Bf(PTS[x], PTS[v]) * b02) continue;
                            if (b12 * bu != Bf(PTS[y], PTS[u]) * b02) continue;
                            if (b13 * bu != Bf(PTS[y], PTS[v]) * b02) continue;
                            if (bu == 0) continue;   /* lam=0 <=> singular: reject */
                            passB++;
                            /* G = Img * Ainv, Img[r][k] = coord r of k-th image */
                            int imgs[4] = {x, y, u, v};
                            int G[4][4];
                            for (int r = 0; r < 4; r++)
                                for (int c = 0; c < 4; c++) {
                                    long long s = 0;
                                    for (int k = 0; k < 4; k++) s += (long long)PTS[imgs[k]][r] * Ainv[k][c];
                                    G[r][c] = mod7(s);
                                }
                            int bad = 0;
                            for (int p = 0; p < NP; p++) {
                                int w[4];
                                for (int r = 0; r < 4; r++) {
                                    long long s = 0;
                                    for (int k = 0; k < 4; k++) s += (long long)G[r][k] * PTS[p][k];
                                    w[r] = mod7(s);
                                }
                                int id = canonId(w);
                                if (id < 0) { bad = 1; break; }
                                perm[p] = id;
                            }
                            if (bad) continue;
                            int spok = 1;
                            for (int i = 0; i < NCLS && spok; i++) {
                                int li = SP[i];
                                int i1 = perm[L[li][0]], i2 = perm[L[li][1]];
                                int img_line = lineOf[i1][i2];
                                if (img_line < 0 || !isSpread[img_line]) spok = 0;
                            }
                            if (!spok) continue;
                            push_perm(perm);
                        }
                    }
                }
            }
        }
    }
    fprintf(stderr, "frames=%lld  passB=%lld  raw perms=%d\n", frames, passB, nPerms);

    int cnt = nPerms;
    qsort(permsBuf, (size_t)cnt, NP * sizeof(uint16_t), cmp_perm);
    int uniq = 0;
    for (int i = 0; i < cnt; i++) {
        if (i > 0 && memcmp(permsBuf + (size_t)i * NP, permsBuf + (size_t)(i - 1) * NP, NP * sizeof(uint16_t)) == 0)
            continue;
        if (uniq != i) memmove(permsBuf + (size_t)uniq * NP, permsBuf + (size_t)i * NP, NP * sizeof(uint16_t));
        uniq++;
    }
    printf("STAB_SIZE %d  (frames %lld, passB %lld, raw %d)\n", uniq, frames, passB, cnt);
    printf("EXPECTED 14700 projective symmetries\n");

    /* identity must be present */
    int haveId = 0;
    uint16_t idperm[NP];
    for (int p = 0; p < NP; p++) idperm[p] = (uint16_t)p;
    for (int i = 0; i < uniq; i++)
        if (memcmp(permsBuf + (size_t)i * NP, idperm, NP * sizeof(uint16_t)) == 0) haveId = 1;
    printf("IDENTITY_PRESENT %d\n", haveId);

    f = fopen("stab_q7.bin", "wb");
    int32_t cc = uniq;
    fwrite(&cc, sizeof(int32_t), 1, f);
    fwrite(permsBuf, sizeof(uint16_t), (size_t)uniq * NP, f);
    fclose(f);
    printf("wrote stab_q7.bin\n");
    return 0;
}
