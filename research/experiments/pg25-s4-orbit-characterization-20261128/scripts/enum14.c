// Enumerate pencil families for PG(2,5) s=4 orbits 14 and 15-2.
// Model identical to the published kits: canonical points over GF(5).
// Family A (orbit 14): v; one pencil line m with 4-of-5 points (excluded e);
//   5 pencil lines with a 2-of-5 pair each. |S| = 4 + 10 = 14.
//   Safety: every line L not through v: [t_m != e] + #{pair hits} <= 4.
// Family B (orbit 15-2): v; 4-line (excl e); 3-line (3-of-5 chosen, excl 2);
//   4 pair-lines. |S| = 4+3+8 = 15.
//   Safety: [t4 != e] + [t3 in chosen3] + #{pair hits} <= 4.
// Output: one line per SAFE+MAXIMAL config: "<maskhex> <A|B>"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int Q = 5;
int pts[31][3]; int npts = 0;
int pidx[5][5][5];
unsigned linemask[31]; int nlines = 0;
int linepts[31][6];
int through[31][6]; // line indices through each point
int pl[31][6][5];   // pencil: point ids of the 5 non-v points per pencil line
int ntrans[31][25][6]; // transversal slot indices
int ntranscount[31];

static int mmod(int a) { a %= 5; return a < 0 ? a + 5 : a; }

void build(void) {
    for (int a = 0; a < 5; a++) for (int b = 0; b < 5; b++) for (int c = 0; c < 5; c++) {
        int canon = (a == 1) || (a == 0 && b == 1) || (a == 0 && b == 0 && c == 1);
        if (!canon) continue;
        pts[npts][0] = a; pts[npts][1] = b; pts[npts][2] = c;
        pidx[a][b][c] = npts; npts++;
    }
    if (npts != 31) { fprintf(stderr, "npts %d\n", npts); exit(1); }
    for (int a = 0; a < 5; a++) for (int b = 0; b < 5; b++) for (int c = 0; c < 5; c++) {
        int nz = (a || b || c); if (!nz) continue;
        int canon = (a == 1) || (a == 0 && b == 1) || (a == 0 && b == 0 && c == 1);
        if (!canon) continue;
        unsigned m = 0; int cnt = 0; int lp[6];
        for (int p = 0; p < 31; p++) {
            int s = mmod(a*pts[p][0] + b*pts[p][1] + c*pts[p][2]);
            if (!s) { m |= 1u << p; lp[cnt++] = p; }
        }
        if (cnt != 6) { fprintf(stderr, "line size %d\n", cnt); exit(1); }
        // dedup
        int dup = 0;
        for (int i = 0; i < nlines; i++) if (linemask[i] == m) dup = 1;
        if (!dup) { linemask[nlines] = m; memcpy(linepts[nlines], lp, sizeof(lp)); nlines++; }
    }
    if (nlines != 31) { fprintf(stderr, "nlines %d\n", nlines); exit(1); }
    for (int p = 0; p < 31; p++) {
        int c = 0;
        for (int L = 0; L < 31; L++)
            if (linemask[L] & (1u << p)) through[p][c++] = L;
        if (c != 6) { fprintf(stderr, "through %d\n", c); exit(1); }
    }
    // pencil structures
    for (int v = 0; v < 31; v++) {
        for (int k = 0; k < 6; k++) {
            int L = through[v][k]; int c = 0;
            for (int j = 0; j < 6; j++) {
                int p = linepts[L][j];
                if (p != v) pl[v][k][c++] = p;
            }
            if (c != 5) { fprintf(stderr, "pencil %d\n", c); exit(1); }
        }
        // transversals
        int tc = 0;
        for (int L = 0; L < 31; L++) {
            if (linemask[L] & (1u << v)) continue;
            for (int k = 0; k < 6; k++) {
                // find slot on pencil line k that lies on L
                int slot = -1;
                for (int s = 0; s < 5; s++)
                    if (linemask[L] & (1u << pl[v][k][s])) { slot = s; break; }
                if (slot < 0) { fprintf(stderr, "slot fail\n"); exit(1); }
                ntrans[v][tc][k] = slot;
            }
            tc++;
        }
        ntranscount[v] = tc;
        if (tc != 25) { fprintf(stderr, "trans %d\n", tc); exit(1); }
    }
}

static int S_mask_of(int v, int *slots /* which pencil line, slot bitmask per line */) { return 0; }

int maximal(unsigned S) {
    for (int p = 0; p < 31; p++) {
        if (S & (1u << p)) continue;
        int ok = 1;
        for (int k = 0; k < 6; k++) {
            int L = through[p][k];
            if (__builtin_popcount(linemask[L] & S) > 3) { ok = 0; break; }
        }
        if (ok) return 0;
    }
    return 1;
}

long long nsafe = 0, nmax = 0;
int main(int argc, char **argv) {
    build();
    if (argc > 1 && argv[1][0] == 'P') {
        for (int i = 0; i < 31; i++) printf("%x\n", linemask[i]);
        return 0;
    }
    int famA = (argc > 1 && argv[1][0] == 'A');
    static int pairmasks[10] = {3,5,6,9,10,12,17,18,20,24}; // 2-of-5 slot masks
    static int trip[10][3]; // 3-of-5 chosen slot lists
    {
        int c = 0;
        for (int a = 0; a < 5; a++) for (int b = a+1; b < 5; b++) for (int d = b+1; d < 5; d++) {
            trip[c][0]=a; trip[c][1]=b; trip[c][2]=d; c++;
        }
    }
    for (int v = 0; v < 31; v++) {
        int (*tr)[6] = ntrans[v];
        if (famA) {
            for (int m = 0; m < 6; m++) {
                for (int e = 0; e < 5; e++) {
                    // base: m-line chosen = all slots except e
                    // iterate 5 pair-lines' pair masks
                    int np = 5;
                    int pairlines[5]; int pc = 0;
                    for (int k = 0; k < 6; k++) if (k != m) pairlines[pc++] = k;
                    int pm[5];
                    for (int i0 = 0; i0 < 10; i0++) { pm[0] = pairmasks[i0];
                    for (int i1 = 0; i1 < 10; i1++) { pm[1] = pairmasks[i1];
                    for (int i2 = 0; i2 < 10; i2++) { pm[2] = pairmasks[i2];
                    for (int i3 = 0; i3 < 10; i3++) { pm[3] = pairmasks[i3];
                    for (int i4 = 0; i4 < 10; i4++) { pm[4] = pairmasks[i4];
                        int safe = 1;
                        for (int L = 0; L < 25; L++) {
                            int hits = (tr[L][m] != e) ? 1 : 0;
                            for (int q = 0; q < 5; q++)
                                if (pm[q] & (1 << tr[L][pairlines[q]])) hits++;
                            if (hits > 4) { safe = 0; break; }
                        }
                        if (!safe) continue; nsafe++;
                        unsigned S = 0;
                        for (int s = 0; s < 5; s++) if (s != e) S |= 1u << pl[v][m][s];
                        for (int q = 0; q < 5; q++)
                            for (int s = 0; s < 5; s++)
                                if (pm[q] & (1 << s)) S |= 1u << pl[v][pairlines[q]][s];
                        if (maximal(S)) { nmax++; printf("%x A\n", S); }
                    }}}}}
                }
            }
        } else {
            for (int m4 = 0; m4 < 6; m4++) {
                for (int e = 0; e < 5; e++) {
                    for (int m3 = 0; m3 < 6; m3++) {
                        if (m3 == m4) continue;
                        int pairlines[4]; int pc = 0;
                        for (int k = 0; k < 6; k++) if (k != m4 && k != m3) pairlines[pc++] = k;
                        for (int c3 = 0; c3 < 10; c3++) {
                            int cm3 = (1<<trip[c3][0]) | (1<<trip[c3][1]) | (1<<trip[c3][2]);
                            int ex3 = 31 & ~cm3; // 2 excluded slots on m3
                            int pm[4];
                            for (int i0 = 0; i0 < 10; i0++) { pm[0] = pairmasks[i0];
                            for (int i1 = 0; i1 < 10; i1++) { pm[1] = pairmasks[i1];
                            for (int i2 = 0; i2 < 10; i2++) { pm[2] = pairmasks[i2];
                            for (int i3 = 0; i3 < 10; i3++) { pm[3] = pairmasks[i3];
                                int safe = 1;
                                for (int L = 0; L < 25; L++) {
                                    int hits = (tr[L][m4] != e) ? 1 : 0;
                                    if (cm3 & (1 << tr[L][m3])) hits++;
                                    for (int q = 0; q < 4; q++)
                                        if (pm[q] & (1 << tr[L][pairlines[q]])) hits++;
                                    if (hits > 4) { safe = 0; break; }
                                }
                                if (!safe) continue; nsafe++;
                                unsigned S = 0;
                                for (int s = 0; s < 5; s++) if (s != e) S |= 1u << pl[v][m4][s];
                                for (int s = 0; s < 5; s++)
                                    if (cm3 & (1 << s)) S |= 1u << pl[v][m3][s];
                                for (int q = 0; q < 4; q++)
                                    for (int s = 0; s < 5; s++)
                                        if (pm[q] & (1 << s)) S |= 1u << pl[v][pairlines[q]][s];
                                if (maximal(S)) { nmax++; printf("%x B\n", S); }
                            }}}}
                        }
                    }
                }
            }
        }
    }
    fprintf(stderr, "nsafe=%lld nmax=%lld\n", nsafe, nmax);
    return 0;
}
