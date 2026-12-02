/* Complete decision procedure: for a fixed 4-ovoid S, enumerate ALL projective
 * symplectic similitudes g in PSp(4,7) = Aut(W(3,7)) and list every one that
 * maps S onto one of the six known 4-ovoids (or onto S itself).
 *
 * Enumeration (a bijection onto Sp(4,7), hence 2-to-1 onto PSp(4,7)):
 *   E1 := canonical representative of the point g(p*), p* a fixed point of S
 *         (400 points)                       -> B(E1,F1) = lam is forced
 *   F1 := g(f1), any of the 2058 vectors with B(E1,F1) != 0
 *   E2 := g(e2), any of the 48 nonzero vectors in W = <E1,F1>^perp
 *   F2 := g(f2), one of the 7 vectors in W with B(E2,F2) = lam
 * Each 4-tuple gives M = [E1|F1|E2|F2] (columns = images of a fixed symplectic
 * basis), a similitude of factor lam, i.e. a collineation of W(3,7).
 * 400*2058*48*7 = 276595200 = |Sp(4,7)| exactly.
 *
 * Two fingerprint points of S are checked first; a full 200-point check of
 * g(S) = T follows only on a fingerprint match.
 *
 * usage: frame_search.exe targets.txt out.txt
 *   targets.txt: 7 lines x 400 flags: six sets, then S.
 *   out.txt: one line per hit: target_id E1 F1 E2 F2 (24 ints), plus counts.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define NP 400
static int pts[NP][4];
static int pidx[2401];
static int T[7][NP];
static const int *fpp[2];
static int base_e1[4], base_f1[4], base_e2[4], base_f2[4];

static int mod7(int x) { x %= 7; if (x < 0) x += 7; return x; }
static int bf(const int *x, const int *y) {
    return mod7(x[0]*y[1] - x[1]*y[0] + x[2]*y[3] - x[3]*y[2]);
}
static int key(const int *v) { return ((v[0]*7 + v[1])*7 + v[2])*7 + v[3]; }

/* canonical representative of the line spanned by v; returns 0 on success */
static int canon(const int *v, int *out) {
    int i, c, inv = 0;
    for (i = 0; i < 4; i++) if (v[i]) break;
    if (i == 4) return -1;
    c = v[i];
    switch (c) { case 1: inv=1; break; case 2: inv=4; break; case 3: inv=5; break;
                 case 4: inv=2; break; case 5: inv=3; break; default: inv=6; }
    for (int j = 0; j < 4; j++) out[j] = (v[j]*inv) % 7;
    return 0;
}

/* basis of {v : B(u,v) = 0 and B(w,v) = 0} (dim 2), returned as g1,g2 */
static void orth_basis(const int *u, const int *w, int *g1, int *g2) {
    /* rows of the 2x4 system: a_i = (u1,-u0,u3,-u2), b_i = (w1,-w0,w3,-w2) */
    int A[2][4];
    A[0][0]=u[1]; A[0][1]=mod7(-u[0]); A[0][2]=u[3]; A[0][3]=mod7(-u[2]);
    A[1][0]=w[1]; A[1][1]=mod7(-w[0]); A[1][2]=w[3]; A[1][3]=mod7(-w[2]);
    /* gaussian elimination, find 2 free columns */
    int piv[2] = {-1,-1}, r = 0;
    for (int c = 0; c < 4 && r < 2; c++) {
        int p = -1;
        for (int i = r; i < 2; i++) if (A[i][c]) { p = i; break; }
        if (p < 0) continue;
        for (int j = 0; j < 4; j++) { int t = A[r][j]; A[r][j] = A[p][j]; A[p][j] = t; }
        int inv = 1; while ((A[r][c]*inv) % 7 != 1) inv++;
        for (int j = 0; j < 4; j++) A[r][j] = (A[r][j]*inv) % 7;
        for (int i = 0; i < 2; i++) if (i != r && A[i][c]) {
            int f = A[i][c];
            for (int j = 0; j < 4; j++) A[i][j] = mod7(A[i][j] - f*A[r][j]);
        }
        piv[r] = c; r++;
    }
    int freec[2], nf = 0;
    for (int c = 0; c < 4; c++) if (c != piv[0] && c != piv[1]) freec[nf++] = c;
    for (int j = 0; j < 4; j++) { g1[j] = 0; g2[j] = 0; }
    g1[freec[0]] = 1; g2[freec[1]] = 1;
    for (int i = 0; i < 2; i++) {
        g1[piv[i]] = mod7(-A[i][freec[0]]);
        g2[piv[i]] = mod7(-A[i][freec[1]]);
    }
}

int main(int argc, char **argv) {
    FILE *f, *out;
    int i, j, k, a, b, c, d, t;
    int v[4], w[4], u[4], m[4];
    int E1[4], F1[4], E2[4], F2[4];
    int Wv[48][4], nW;
    int F2v[7][4], nF2;
    long long total = 0, hits[7] = {0};
    int nfp = 0;

    /* ---- points */
    memset(pidx, -1, sizeof pidx);
    {
        static int all[2401][4];
        int n = 0;
        for (a=0;a<7;a++) for (b=0;b<7;b++) for (c=0;c<7;c++) for (d=0;d<7;d++) {
            v[0]=a;v[1]=b;v[2]=c;v[3]=d;
            if (!(a|b|c|d)) continue;
            canon(v,w);
            memcpy(all[key(w)], w, sizeof w);
        }
        for (k=0;k<2401;k++) if (all[k][0]|all[k][1]|all[k][2]|all[k][3]) {
            memcpy(pts[n], all[k], sizeof w); pidx[k]=n; n++;
        }
        if (n != NP) { fprintf(stderr,"points %d\n", n); return 1; }
    }
    if (!(f = fopen(argv[1], "r"))) { perror("targets"); return 1; }
    for (i = 0; i < 7; i++) for (j = 0; j < NP; j++)
        if (fscanf(f, "%d", &T[i][j]) != 1) { fprintf(stderr,"bad targets\n"); return 1; }
    fclose(f);

    /* ---- a fixed symplectic basis e1..f2 with <e1> a point of S (= set 6) */
    {
        int found = 0;
        for (j = 0; j < NP && !found; j++) if (T[6][j]) {
            memcpy(base_e1, pts[j], sizeof v);
            /* find f1 with B(e1,f1)=1 */
            for (k = 0; k < NP && !found; k++) {
                memcpy(v, pts[k], sizeof v);
                if (bf(base_e1, v) != 1) continue;
                memcpy(base_f1, v, sizeof v);
                /* find e2: B(e1,e2)=B(f1,e2)=0 */
                for (int k2 = 0; k2 < NP; k2++) {
                    memcpy(w, pts[k2], sizeof w);
                    if (bf(base_e1,w) || bf(base_f1,w)) continue;
                    memcpy(base_e2, w, sizeof w);
                    /* find f2 with B(e1,f2)=B(f1,f2)=0, B(e2,f2)=1 */
                    for (int k3 = 0; k3 < NP; k3++) {
                        memcpy(u, pts[k3], sizeof u);
                        if (bf(base_e1,u) || bf(base_f1,u)) continue;
                        if (bf(base_e2,u) != 1) continue;
                        memcpy(base_f2, u, sizeof u);
                        found = 1; k2 = NP; break;
                    }
                    if (found) break;
                }
            }
        }
        if (!found) { fprintf(stderr,"no symplectic basis\n"); return 1; }
    }
    /* fingerprints: two points of S with all four coordinates nonzero */
    for (j = 0; j < NP && nfp < 2; j++) {
        if (!T[6][j]) continue;
        int nz = 0;
        for (i = 0; i < 4; i++) if (pts[j][i]) nz++;
        if (nz >= 3) fpp[nfp++] = pts[j];
    }
    if (!nfp) { fprintf(stderr,"no fingerprint point\n"); return 1; }

    out = fopen(argv[2], "w");
    for (int i1 = 0; i1 < NP; i1++) {          /* E1: image point of p* */
        memcpy(E1, pts[i1], sizeof v);
        for (int i2 = 0; i2 < NP; i2++) {      /* F1: 2058 vectors off E1^perp */
            memcpy(F1, pts[i2], sizeof v);
            /* F1 is a canonical point; scale it so that lam = B(E1,F1) is the
               actual value.  We need all 2058 nonzero-lam vectors: 6 scalings
               of each of the 343 points with B != 0. */
            int lam0 = bf(E1, F1);
            if (!lam0) continue;
            for (int sc = 1; sc < 7; sc++) {   /* F1 *= sc */
                int FF1[4];
                for (i = 0; i < 4; i++) FF1[i] = (F1[i]*sc) % 7;
                int lam = mod7(lam0*sc);
                orth_basis(E1, FF1, Wv[0], Wv[1]);
                int g1[4], g2[4];
                memcpy(g1, Wv[0], sizeof v); memcpy(g2, Wv[1], sizeof w);
                nW = 0;
                for (a = 0; a < 7; a++) for (b = 0; b < 7; b++) {
                    if (!a && !b) continue;
                    for (i = 0; i < 4; i++) Wv[nW][i] = (a*g1[i] + b*g2[i]) % 7;
                    nW++;
                }
                for (int ie = 0; ie < 48; ie++) {          /* E2 in W */
                    memcpy(E2, Wv[ie], sizeof v);
                    /* solve B(E2,F2) = lam inside W */
                    nF2 = 0;
                    for (a = 0; a < 7; a++) for (b = 0; b < 7; b++) {
                        if (!a && !b) continue;
                        for (i = 0; i < 4; i++) m[i] = (a*g1[i] + b*g2[i]) % 7;
                        if (bf(E2, m) == lam) { memcpy(F2v[nF2], m, sizeof v); nF2++; }
                    }
                    for (int if2 = 0; if2 < nF2; if2++) {
                        memcpy(F2, F2v[if2], sizeof v);
                        total++;
                        /* fingerprint check */
                        int ok = 1;
                        for (int q = 0; q < nfp && ok; q++) {
                            const int *Q = fpp[q];
                            int img[4], cn[4];
                            for (i = 0; i < 4; i++)
                                img[i] = (Q[0]*E1[i] + Q[1]*FF1[i] + Q[2]*E2[i] + Q[3]*F2[i]) % 7;
                            canon(img, cn);
                            int pid = pidx[key(cn)];
                            if (pid < 0) { ok = 0; break; }
                            for (t = 0; t < 7; t++) if (T[t][pid]) break;
                            /* remember which targets contain it: cheap filter
                               requires it to be in the union of all targets */
                            if (t == 7) ok = 0;
                        }
                        if (!ok) continue;
                        /* full check for every target */
                        for (t = 0; t < 7; t++) {
                            int good = 1;
                            for (j = 0; j < NP && good; j++) {
                                if (!T[6][j]) continue;    /* j in S */
                                int img[4], cn[4];
                                for (i = 0; i < 4; i++)
                                    img[i] = (pts[j][0]*E1[i] + pts[j][1]*FF1[i]
                                              + pts[j][2]*E2[i] + pts[j][3]*F2[i]) % 7;
                                canon(img, cn);
                                int pid = pidx[key(cn)];
                                if (pid < 0 || !T[t][pid]) good = 0;
                            }
                            if (good) {
                                hits[t]++;
                                fprintf(out, "%d", t);
                                for (i = 0; i < 4; i++) fprintf(out, " %d", E1[i]);
                                for (i = 0; i < 4; i++) fprintf(out, " %d", FF1[i]);
                                for (i = 0; i < 4; i++) fprintf(out, " %d", E2[i]);
                                for (i = 0; i < 4; i++) fprintf(out, " %d", F2[i]);
                                fprintf(out, "\n");
                                fflush(out);
                            }
                        }
                    }
                }
            }
        }
    }
    fprintf(stderr, "frames enumerated: %lld\n", total);
    for (t = 0; t < 7; t++) fprintf(stderr, "hits[%d] = %lld\n", t, hits[t]);
    fclose(out);
    return 0;
}
