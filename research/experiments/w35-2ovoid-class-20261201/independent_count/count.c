/*
 * Exact enumeration of 2-ovoids of W(3,5) = GQ(5,5) through a fixed point p.
 *
 * Board: points = canonical 1-space representatives (first nonzero coord = 1)
 * in lexicographic order; B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 5);
 * lines = totally isotropic 2-spaces (6 points).
 *
 * Method: fix p and choose exactly one further point on each of the 6 lines
 * through p (5^6 = 15625 starts).  Then exact DFS with unit propagation:
 *   - line count > 2, or count + free < 2  -> prune
 *   - count == 2                -> all free points of the line are OUT
 *   - count + free == 2         -> all free points of the line are IN
 *   - branch on the unresolved line with the fewest completions.
 * Solutions are 52-point sets meeting every line in exactly 2 points.
 *
 * The invariant computed per solution is the multiset of
 * |N_S(a) cap N_S(b)| over ALL unordered pairs {a,b} of S, where N_S(a) is
 * the set of points of S collinear with a (induced collinearity graph).
 *
 * Usage: count.exe [p] [start_limit] [dumpfile]
 *   p           fixed point (default 0)
 *   start_limit number of starting configurations to run (0 = all 15625)
 *   dumpfile    if given and start_limit > 0, write one 48-hex-digit
 *               192-bit mask per line for the enumerated solutions
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <windows.h>

#define NP 156
#define NLMAX 156
#define P 5

static int pts[NP][4];
static int idxOf[625];
static int lines[NLMAX][6];
static int nlines = 0;
static int ptLines[NP][6];
static int ptDeg[NP];
static uint64_t adj[NP][3];

static int state[NP];
static int cntLine[NLMAX], freeLine[NLMAX];

#define QMAX 65536
static int qpt[QMAX], qval[QMAX];
static int qtop = 0;

static long long nodes = 0;
static long long nsol = 0;
static FILE *g_dump = NULL;

/* ---------- invariant histogram table ---------- */
#define MAXHIST 4096
typedef struct { int h[8]; long long count; } HistEntry;
static HistEntry histTab[MAXHIST];
static int nHist = 0;

/* ---------- helpers ---------- */
static int inv5(int a) {
    switch (a % 5) {
        case 1: return 1;
        case 2: return 3;
        case 3: return 2;
        case 4: return 4;
    }
    return 0;
}

static int Bform(const int *u, const int *v) {
    int t = u[0]*v[1] - u[1]*v[0] + u[2]*v[3] - u[3]*v[2];
    return ((t % P) + P) % P;
}

static int vec_index(const int *v) {
    int w[4];
    int f = -1;
    for (int k = 0; k < 4; k++) if (v[k] % P) { f = k; break; }
    if (f < 0) { fprintf(stderr, "zero vector\n"); exit(1); }
    int iv = inv5(v[f]);
    for (int k = 0; k < 4; k++) w[k] = (v[k] * iv) % P;
    int code = w[0] + 5*w[1] + 25*w[2] + 125*w[3];
    int id = idxOf[code];
    if (id < 0) { fprintf(stderr, "no point for code %d\n", code); exit(1); }
    return id;
}

static int cmp_int(const void *a, const void *b) {
    return *(const int *)a - *(const int *)b;
}

static int cmp_line(const void *a, const void *b) {
    return memcmp(a, b, 6 * sizeof(int));
}

static void build_board(void) {
    /* points in lexicographic order, first nonzero coordinate = 1 */
    int n = 0;
    for (int x0 = 0; x0 < 5; x0++)
    for (int x1 = 0; x1 < 5; x1++)
    for (int x2 = 0; x2 < 5; x2++)
    for (int x3 = 0; x3 < 5; x3++) {
        int v[4] = {x0, x1, x2, x3};
        int first = -1;
        for (int k = 0; k < 4; k++) if (v[k]) { first = k; break; }
        if (first < 0) continue;
        if (v[first] != 1) continue;
        if (n >= NP) { fprintf(stderr, "too many points\n"); exit(1); }
        for (int k = 0; k < 4; k++) pts[n][k] = v[k];
        n++;
    }
    if (n != NP) { fprintf(stderr, "point count %d != %d\n", n, NP); exit(1); }
    memset(idxOf, 0xff, sizeof(idxOf));
    for (int i = 0; i < NP; i++) {
        int code = pts[i][0] + 5*pts[i][1] + 25*pts[i][2] + 125*pts[i][3];
        idxOf[code] = i;
    }

    /* lines: for each orthogonal pair, the 6 points of its 2-space */
    nlines = 0;
    for (int i = 0; i < NP; i++) {
        for (int j = i + 1; j < NP; j++) {
            if (Bform(pts[i], pts[j]) != 0) continue;
            int vecs[6][4];
            for (int k = 0; k < 4; k++) { vecs[0][k] = pts[i][k]; vecs[1][k] = pts[j][k]; }
            for (int t = 1; t < 5; t++)
                for (int k = 0; k < 4; k++)
                    vecs[1+t][k] = (pts[i][k] + t * pts[j][k]) % P;
            int ids[6];
            for (int a = 0; a < 6; a++) ids[a] = vec_index(vecs[a]);
            qsort(ids, 6, sizeof(int), cmp_int);
            int dup = 0;
            for (int a = 1; a < 6; a++) if (ids[a] == ids[a-1]) dup = 1;
            if (dup) { fprintf(stderr, "duplicate point on a line\n"); exit(1); }
            int found = 0;
            for (int L = 0; L < nlines; L++)
                if (memcmp(lines[L], ids, 6 * sizeof(int)) == 0) { found = 1; break; }
            if (!found) {
                if (nlines >= NLMAX) { fprintf(stderr, "too many lines\n"); exit(1); }
                memcpy(lines[nlines], ids, 6 * sizeof(int));
                nlines++;
            }
        }
    }
    qsort(lines, nlines, 6 * sizeof(int), cmp_line);
    if (nlines != NLMAX) { fprintf(stderr, "line count %d != %d\n", nlines, NLMAX); exit(1); }

    memset(ptDeg, 0, sizeof(ptDeg));
    for (int L = 0; L < nlines; L++) {
        for (int a = 0; a < 6; a++) {
            int p = lines[L][a];
            if (ptDeg[p] >= 6) { fprintf(stderr, "point on too many lines\n"); exit(1); }
            ptLines[p][ptDeg[p]++] = L;
        }
    }
    for (int p = 0; p < NP; p++)
        if (ptDeg[p] != 6) { fprintf(stderr, "point %d on %d lines\n", p, ptDeg[p]); exit(1); }

    memset(adj, 0, sizeof(adj));
    for (int L = 0; L < nlines; L++) {
        for (int a = 0; a < 6; a++) {
            int p = lines[L][a];
            for (int b = 0; b < 6; b++) {
                int q = lines[L][b];
                if (q != p) adj[p][q >> 6] |= (uint64_t)1 << (q & 63);
            }
        }
    }
    for (int p = 0; p < NP; p++) {
        int d = __builtin_popcountll(adj[p][0]) + __builtin_popcountll(adj[p][1])
              + __builtin_popcountll(adj[p][2]);
        if (d != 30) { fprintf(stderr, "degree(%d)=%d\n", p, d); exit(1); }
    }
}

/* ---------- DFS with unit propagation ---------- */
static void push(int pt, int val) {
    if (qtop >= QMAX) { fprintf(stderr, "queue overflow\n"); exit(1); }
    qpt[qtop] = pt; qval[qtop] = val; qtop++;
}

static int set_point(int pt, int val) {
    if (state[pt]) return state[pt] == val;
    state[pt] = val;
    for (int k = 0; k < ptDeg[pt]; k++) {
        int L = ptLines[pt][k];
        freeLine[L]--;
        if (val == 1) {
            cntLine[L]++;
            if (cntLine[L] > 2) return 0;
            if (cntLine[L] == 2) {
                for (int a = 0; a < 6; a++) {
                    int q = lines[L][a];
                    if (state[q] == 0) push(q, -1);
                }
            }
        } else {
            if (cntLine[L] + freeLine[L] < 2) return 0;
            if (cntLine[L] + freeLine[L] == 2) {
                for (int a = 0; a < 6; a++) {
                    int q = lines[L][a];
                    if (state[q] == 0) push(q, 1);
                }
            }
        }
    }
    return 1;
}

static int propagate(void) {
    while (qtop > 0) {
        qtop--;
        int pt = qpt[qtop], val = qval[qtop];
        if (state[pt]) {
            if (state[pt] != val) return 0;
            continue;
        }
        if (!set_point(pt, val)) return 0;
    }
    return 1;
}

static void add_solution(void) {
    nsol++;
    int S[52];
    int ns = 0;
    uint64_t M[3] = {0, 0, 0};
    for (int p = 0; p < NP; p++) {
        if (state[p] == 1) {
            if (ns >= 52) { fprintf(stderr, "solution too large\n"); exit(1); }
            S[ns++] = p;
            M[p >> 6] |= (uint64_t)1 << (p & 63);
        }
    }
    if (ns != 52) { fprintf(stderr, "solution size %d\n", ns); exit(1); }
    if (g_dump) {
        fprintf(g_dump, "%016llx%016llx%016llx\n",
                (unsigned long long)M[2], (unsigned long long)M[1],
                (unsigned long long)M[0]);
    }

    uint64_t NS[52][3];
    for (int i = 0; i < 52; i++) {
        int a = S[i];
        NS[i][0] = adj[a][0] & M[0];
        NS[i][1] = adj[a][1] & M[1];
        NS[i][2] = adj[a][2] & M[2];
    }
    int h[8];
    memset(h, 0, sizeof(h));
    for (int i = 0; i < 52; i++) {
        for (int j = i + 1; j < 52; j++) {
            int c = __builtin_popcountll(NS[i][0] & NS[j][0])
                  + __builtin_popcountll(NS[i][1] & NS[j][1])
                  + __builtin_popcountll(NS[i][2] & NS[j][2]);
            if (c >= 0 && c < 8) h[c]++;
            else { fprintf(stderr, "common count %d\n", c); exit(1); }
        }
    }
    for (int k = 0; k < nHist; k++) {
        if (memcmp(histTab[k].h, h, sizeof(h)) == 0) { histTab[k].count++; return; }
    }
    if (nHist >= MAXHIST) { fprintf(stderr, "too many histogram classes\n"); exit(1); }
    memcpy(histTab[nHist].h, h, sizeof(h));
    histTab[nHist].count = 1;
    nHist++;
}

static void dfs(void) {
    nodes++;
    int best = -1, bestOps = 1000000000, bestNeed = 0;
    for (int L = 0; L < nlines; L++) {
        if (cntLine[L] >= 2) continue;
        int need = 2 - cntLine[L];
        int f = freeLine[L];
        if (f < need) return;   /* should be impossible after propagation */
        int ops = (need == 1) ? f : (f * (f - 1)) / 2;
        if (ops < bestOps) {
            bestOps = ops; best = L; bestNeed = need;
            if (ops == 2) break;
        }
    }
    if (best < 0) { add_solution(); return; }

    int fp[6], nf = 0;
    for (int a = 0; a < 6; a++) {
        int q = lines[best][a];
        if (state[q] == 0) fp[nf++] = q;
    }
    if (nf < bestNeed) return;

    int saveState[NP], saveCnt[NLMAX], saveFree[NLMAX];
    memcpy(saveState, state, sizeof(state));
    memcpy(saveCnt, cntLine, sizeof(cntLine));
    memcpy(saveFree, freeLine, sizeof(freeLine));

    if (bestNeed == 1) {
        for (int a = 0; a < nf; a++) {
            qtop = 0;
            for (int j = 0; j < nf; j++) push(fp[j], j == a ? 1 : -1);
            if (propagate()) dfs();
            memcpy(state, saveState, sizeof(state));
            memcpy(cntLine, saveCnt, sizeof(cntLine));
            memcpy(freeLine, saveFree, sizeof(freeLine));
        }
    } else {
        for (int a = 0; a < nf; a++) {
            for (int b = a + 1; b < nf; b++) {
                qtop = 0;
                for (int j = 0; j < nf; j++)
                    push(fp[j], (j == a || j == b) ? 1 : -1);
                if (propagate()) dfs();
                memcpy(state, saveState, sizeof(state));
                memcpy(cntLine, saveCnt, sizeof(cntLine));
                memcpy(freeLine, saveFree, sizeof(freeLine));
            }
        }
    }
}

int main(int argc, char **argv) {
    int p = 0;
    int startLimit = 0;
    const char *dumpfile = NULL;
    if (argc > 1) p = atoi(argv[1]);
    if (argc > 2) startLimit = atoi(argv[2]);
    if (argc > 3) dumpfile = argv[3];
    if (p < 0 || p >= NP) { fprintf(stderr, "bad p\n"); return 1; }
    if (startLimit <= 0 || startLimit > 15625) startLimit = 15625;

    build_board();
    printf("board points=%d lines=%d points_per_line=6 lines_per_point=6 degree=30\n",
           NP, nlines);
    printf("fixed_point=%d\n", p);

    FILE *dump = NULL;
    if (dumpfile) {
        dump = fopen(dumpfile, "w");
        if (!dump) { fprintf(stderr, "cannot open %s\n", dumpfile); return 1; }
        g_dump = dump;
    }

    ULONGLONG t0 = GetTickCount64();

    for (int start = 0; start < startLimit; start++) {
        memset(state, 0, sizeof(state));
        memset(cntLine, 0, sizeof(cntLine));
        for (int L = 0; L < nlines; L++) freeLine[L] = 6;
        qtop = 0;

        push(p, 1);
        int s = start;
        for (int k = 0; k < 6; k++) {
            int c = s % 5;
            s /= 5;
            int L = ptLines[p][k];
            int others[5], no = 0;
            for (int a = 0; a < 6; a++) {
                int q = lines[L][a];
                if (q != p) others[no++] = q;
            }
            if (no != 5) { fprintf(stderr, "line through p bad\n"); return 1; }
            push(others[c], 1);
            for (int j = 0; j < 5; j++) if (j != c) push(others[j], -1);
        }
        if (propagate()) dfs();
    }

    ULONGLONG t1 = GetTickCount64();
    double secs = (double)(t1 - t0) / 1000.0;

    printf("starts=%d\n", startLimit);
    printf("solutions=%lld\n", nsol);
    printf("nodes=%lld\n", nodes);
    printf("seconds=%.3f\n", secs);
    int maxc = 0;
    for (int k = 0; k < nHist; k++) {
        int last = -1;
        for (int c = 0; c < 8; c++) if (histTab[k].h[c]) last = c;
        if (last > maxc) maxc = last;
    }
    printf("max_common_neighbour_count=%d\n", maxc);
    for (int k = 0; k < nHist; k++) {
        long long triples = 0, fcnum = 0;
        printf("hist ");
        int first = 1;
        for (int c = 0; c < 8; c++) {
            if (histTab[k].h[c]) {
                printf("%s%d:%d", first ? "" : ",", c, histTab[k].h[c]);
                first = 0;
            }
            triples += histTab[k].h[c] * (long long)c * (c - 1) / 2;
        }
        fcnum = triples; /* 2 * number of 4-cycles */
        printf(" count=%lld four_cycles=%lld\n", histTab[k].count, fcnum / 2);
    }
    if (dump) fclose(dump);
    return 0;
}
