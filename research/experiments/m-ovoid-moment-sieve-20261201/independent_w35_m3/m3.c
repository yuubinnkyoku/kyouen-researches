/* Exact enumeration of 3-ovoids of W(3,5) = GQ(5,5) through a fixed point.
 *
 * Board: points = 1-dim subspaces of F_5^4, B(x,y)=x0y1-x1y0+x2y3-x3y2.
 * Lines  = totally isotropic 2-spaces (6 points each).
 * 3-ovoid = point set S with |S ∩ L| = 3 for every line L.
 *
 * Collinearity: x ~ y  <=>  B(x,y)=0, x != y  (orthogonality graph of the symplectic form).
 *
 * Search: p = point index 0.  The 6 lines through p each need exactly 2 further
 * points -> 10^6 top-level configurations (10 = C(5,2) per line).  For each we run
 * unit propagation + DFS (branch on a free point of the most-constrained open line).
 *
 * Compile: gcc -O2 -o m3.exe m3.c
 * Run:     m3.exe <max_seconds> <do_invariants> <idx_limit>
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define Q 5
#define NB 156
#define NL 200
#define WORDS 3
#define NIDX 1000000

static int pts[NB][4];
static int npts = 0;
static int code2idx[625];
static int lines[NL][6];
static int nlines = 0;
static int ptlines[NB][6];
static int nptl[NB];
static uint64_t adjm[NB][WORDS];   /* neighbours only (self excluded) */
static uint64_t perm[NB][WORDS];   /* perp including self */
static int pthrough[6];            /* the 6 lines through point 0 */
static int pfree[6][5];            /* free (non-p) points on those lines, ascending */

static int mod5(int x) { x %= Q; if (x < 0) x += Q; return x; }
static int bil(const int *a, const int *b) {
    return mod5(a[0]*b[1] - a[1]*b[0] + a[2]*b[3] - a[3]*b[2]);
}
static int inv5(int a) { if (a==1) return 1; if (a==2) return 3; if (a==3) return 2; return 4; }
static int pcode(const int *v) { return v[0]*125 + v[1]*25 + v[2]*5 + v[3]; }

static int canon(int v[4]) {
    int i; for (i = 0; i < 4; i++) if (v[i]) break;
    if (i == 4) return -1;
    int s = inv5(v[i]);
    for (int j = 0; j < 4; j++) v[j] = mod5(v[j] * s);
    return 0;
}

/* ---------------- board --------------- */
static void build_board(void) {
    for (int c = 0; c < 625; c++) code2idx[c] = -1;
    int found[625][4]; int nf = 0; int fcodes[625];
    for (int c = 0; c < 625; c++) {
        int v[4], t = c;
        for (int j = 3; j >= 0; j--) { v[j] = t % 5; t /= 5; }
        /* pcode uses v0*125+... so digit j has weight 5^(3-j) */
        if (canon(v)) continue;
        int code = pcode(v);
        if (code2idx[code] == 0) continue;      /* marker: already have it */
        code2idx[code] = 0;                     /* mark */
        fcodes[nf] = code;
        for (int j = 0; j < 4; j++) found[nf][j] = v[j];
        nf++;
    }
    /* sort by code */
    for (int i = 1; i < nf; i++) {
        int c = fcodes[i]; int v[4]; memcpy(v, found[i], sizeof v);
        int j = i - 1;
        while (j >= 0 && fcodes[j] > c) {
            fcodes[j+1] = fcodes[j]; memcpy(found[j+1], found[j], sizeof v); j--;
        }
        fcodes[j+1] = c; memcpy(found[j+1], v, sizeof v);
    }
    npts = nf;
    for (int i = 0; i < npts; i++) for (int j = 0; j < 4; j++) pts[i][j] = found[i][j];
    /* point 0 := (1,0,0,0) */
    int target = pcode((int[]){1,0,0,0});
    int ti = -1;
    for (int i = 0; i < npts; i++) if (pcode(pts[i]) == target) ti = i;
    if (ti < 0) { fprintf(stderr, "FATAL: (1,0,0,0) not found\n"); exit(1); }
    if (ti != 0) {
        int tmp[4]; memcpy(tmp, pts[0], sizeof tmp); memcpy(pts[0], pts[ti], sizeof tmp); memcpy(pts[ti], tmp, sizeof tmp);
    }
    for (int c = 0; c < 625; c++) code2idx[c] = -1;
    for (int i = 0; i < npts; i++) code2idx[pcode(pts[i])] = i;

    /* lines */
    nlines = 0;
    for (int i = 0; i < npts; i++) for (int j = i+1; j < npts; j++) {
        if (bil(pts[i], pts[j]) != 0) continue;
        int set[6]; int ns = 0; int seen[625]; for (int c = 0; c < 625; c++) seen[c] = 0;
        for (int a = 0; a < Q; a++) for (int b = 0; b < Q; b++) {
            if (a == 0 && b == 0) continue;
            int w[4];
            for (int k = 0; k < 4; k++) w[k] = mod5(a*pts[i][k] + b*pts[j][k]);
            if (canon(w)) continue;
            int c = pcode(w);
            if (seen[c]) continue;
            seen[c] = 1;
            int idx = code2idx[c];
            if (idx < 0) { fprintf(stderr, "FATAL: span point missing\n"); exit(1); }
            set[ns++] = idx;
        }
        if (ns != 6) { fprintf(stderr, "FATAL: span size %d\n", ns); exit(1); }
        /* insertion sort set */
        for (int x = 1; x < 6; x++) { int v = set[x], y = x-1; while (y >= 0 && set[y] > v) { set[y+1] = set[y]; y--; } set[y+1] = v; }
        int dup = 0;
        for (int l = 0; l < nlines && !dup; l++) if (memcmp(lines[l], set, sizeof set) == 0) dup = 1;
        if (!dup) {
            if (nlines >= NL) { fprintf(stderr, "FATAL: too many lines\n"); exit(1); }
            memcpy(lines[nlines], set, sizeof set);
            nlines++;
        }
    }

    for (int i = 0; i < npts; i++) nptl[i] = 0;
    for (int l = 0; l < nlines; l++) for (int j = 0; j < 6; j++) {
        int x = lines[l][j];
        if (nptl[x] >= 6) { fprintf(stderr, "FATAL: point on >6 lines\n"); exit(1); }
        ptlines[x][nptl[x]++] = l;
    }

    for (int i = 0; i < npts; i++) for (int w = 0; w < WORDS; w++) { adjm[i][w] = 0; perm[i][w] = 0; }
    for (int i = 0; i < npts; i++) for (int j = 0; j < npts; j++) {
        if (bil(pts[i], pts[j]) != 0) continue;
        perm[i][j >> 6] |= (uint64_t)1 << (j & 63);
        if (i != j) adjm[i][j >> 6] |= (uint64_t)1 << (j & 63);
    }

    /* the 6 lines through point 0 */
    for (int k = 0; k < nptl[0]; k++) pthrough[k] = ptlines[0][k];
    for (int k = 0; k < 6; k++) {
        int m = 0;
        for (int j = 0; j < 6; j++) if (lines[pthrough[k]][j] != 0) pfree[k][m++] = lines[pthrough[k]][j];
        if (m != 5) { fprintf(stderr, "FATAL: pfree %d\n", m); exit(1); }
    }
}

static void verify_board(void) {
    printf("points=%d lines=%d\n", npts, nlines);
    int bad = 0;
    for (int i = 0; i < npts; i++) {
        if (nptl[i] != 6) { printf("BAD: point %d on %d lines\n", i, nptl[i]); bad = 1; }
        int pc = __builtin_popcountll(adjm[i][0]) + __builtin_popcountll(adjm[i][1]) + __builtin_popcountll(adjm[i][2]);
        int pp = __builtin_popcountll(perm[i][0]) + __builtin_popcountll(perm[i][1]) + __builtin_popcountll(perm[i][2]);
        if (pc != 30 || pp != 31) { printf("BAD: point %d deg=%d perp=%d\n", i, pc, pp); bad = 1; }
    }
    for (int l = 0; l < nlines; l++) {
        for (int a = 0; a < 6; a++) for (int b = a+1; b < 6; b++)
            if (bil(pts[lines[l][a]], pts[lines[l][b]]) != 0) { printf("BAD: line %d not isotropic\n", l); bad = 1; }
    }
    /* every pair of collinear points on exactly one common line */
    for (int i = 0; i < npts; i++) for (int j = i+1; j < npts; j++) {
        if (bil(pts[i], pts[j]) != 0) continue;
        int cnt = 0;
        for (int a = 0; a < nptl[i]; a++) if (lines[ptlines[i][a]][0]==j||lines[ptlines[i][a]][1]==j||lines[ptlines[i][a]][2]==j||lines[ptlines[i][a]][3]==j||lines[ptlines[i][a]][4]==j||lines[ptlines[i][a]][5]==j) cnt++;
        if (cnt != 1) { printf("BAD: collinear pair %d %d on %d lines\n", i, j, cnt); bad = 1; }
    }
    printf("verify: %s\n", bad ? "FAILED" : "OK");
    if (bad) exit(1);
}

/* ---------------- DFS engine --------------- */
static uint8_t st[NB];              /* 0 free, 1 in, 2 out */
static uint8_t cin_[NL], cfree_[NL];
static int trail[NB]; static int ntrail;
static int qbuf[4096]; static uint8_t inq_[NL]; static int qh, qt;
static long long nodes = 0, sols = 0;

static void push(int l) { if (!inq_[l]) { inq_[l] = 1; qbuf[qt++] = l; } }
static void setin(int i) {
    st[i] = 1; trail[ntrail++] = i;
    for (int k = 0; k < 6; k++) { int l = ptlines[i][k]; cin_[l]++; cfree_[l]--; push(l); }
}
static void setout(int i) {
    st[i] = 2; trail[ntrail++] = i;
    for (int k = 0; k < 6; k++) { int l = ptlines[i][k]; cfree_[l]--; push(l); }
}
static void undo(int mark) {
    for (int k = ntrail - 1; k >= mark; k--) {
        int i = trail[k];
        for (int t = 0; t < 6; t++) { int l = ptlines[i][t]; cfree_[l]++; if (st[i] == 1) cin_[l]--; }
        st[i] = 0;
    }
    ntrail = mark; qh = qt = 0; memset(inq_, 0, sizeof inq_);
}

static int propagate(void) {
    while (qh < qt) {
        int l = qbuf[qh++]; inq_[l] = 0;
        if (cin_[l] > 3) return 0;
        int s = cin_[l] + cfree_[l];
        if (s < 3) return 0;
        if (cfree_[l] == 0) continue;
        if (cin_[l] == 3) {
            for (int j = 0; j < 6; j++) { int x = lines[l][j]; if (st[x] == 0) { setout(x); if (cin_[l] > 3 || cin_[l] + cfree_[l] < 3) return 0; } }
        } else if (s == 3) {
            for (int j = 0; j < 6; j++) { int x = lines[l][j]; if (st[x] == 0) { setin(x); if (cin_[l] > 3 || cin_[l] + cfree_[l] < 3) return 0; } }
        }
    }
    return 1;
}

/* accumulated invariants of one solution (only used when do_inv) */
static uint64_t g_cyc4;
static uint32_t g_hist[16];
static int do_inv = 1;

static void solution_invariants(void) {
    uint64_t S[WORDS] = {0,0,0};
    int list[NB], ns = 0;
    for (int i = 0; i < npts; i++) if (st[i] == 1) { S[i >> 6] |= (uint64_t)1 << (i & 63); list[ns++] = i; }
    uint64_t hist[16]; memset(hist, 0, sizeof hist);
    uint64_t cyc = 0; long long E = 0;
    for (int a = 0; a < ns; a++) {
        int i = list[a];
        E += __builtin_popcountll(adjm[i][0] & S[0]) + __builtin_popcountll(adjm[i][1] & S[1]) + __builtin_popcountll(adjm[i][2] & S[2]);
        for (int b = a + 1; b < ns; b++) {
            int j = list[b];
            int c = __builtin_popcountll(adjm[i][0] & adjm[j][0] & S[0])
                  + __builtin_popcountll(adjm[i][1] & adjm[j][1] & S[1])
                  + __builtin_popcountll(adjm[i][2] & adjm[j][2] & S[2]);
            hist[c]++;
            cyc += (uint64_t)c * (c - 1) / 2;
        }
    }
    E /= 2;
    g_cyc4 = cyc / 2;
    for (int c = 0; c < 16; c++) g_hist[c] = (uint32_t)hist[c];
    /* E is implied: E = hist-sum? no; store separately via g_hist[15]? keep E in globals */
    extern long long g_E; g_E = E;
}
long long g_E;

/* signature table */
typedef struct { uint64_t key; uint64_t cyc4; long long E; uint32_t hist[16]; long long cnt; int used; } Sig;
#define SIGHASH 262144
static Sig sigtab[SIGHASH];
static long long sig_n = 0;

static uint64_t sighash(uint64_t cyc4, long long E, const uint32_t *h) {
    uint64_t x = cyc4 * 1000003ULL + (uint64_t)E * 31ULL;
    for (int c = 0; c < 16; c++) x = x * 1000003ULL + h[c];
    x ^= x >> 29; x *= 0xbf58476d1ce4e5b9ULL; x ^= x >> 32;
    return x;
}
static void record_sig(void) {
    uint64_t key = sighash(g_cyc4, g_E, g_hist);
    uint64_t h = key;
    for (;;) {
        Sig *s = &sigtab[h & (SIGHASH - 1)];
        if (!s->used) {
            s->used = 1; s->key = key; s->cyc4 = g_cyc4; s->E = g_E;
            memcpy(s->hist, g_hist, sizeof s->hist); s->cnt = 1; sig_n++; return;
        }
        if (s->key == key && s->cyc4 == g_cyc4 && s->E == g_E && memcmp(s->hist, g_hist, sizeof s->hist) == 0) { s->cnt++; return; }
        h++;
        if (h - key > (uint64_t)SIGHASH) { fprintf(stderr, "sig table full\n"); exit(1); }
    }
}

static long long dfs(void) {
    nodes++;
    int best = -1, bestf = 99;
    for (int l = 0; l < nlines; l++) {
        if (cfree_[l] > 0 && cfree_[l] < bestf) { bestf = cfree_[l]; best = l; if (bestf == 1) break; }
    }
    if (best < 0) {
        sols++;
        if (do_inv) { solution_invariants(); record_sig(); }
        return 1;
    }
    int p = -1;
    for (int j = 0; j < 6; j++) { int x = lines[best][j]; if (st[x] == 0) { p = x; break; } }
    if (p < 0) { fprintf(stderr, "FATAL: open line with no free point\n"); exit(1); }
    long long r = 0;
    int mark = ntrail;
    setin(p);
    if (propagate()) r += dfs();
    undo(mark);
    mark = ntrail;
    setout(p);
    if (propagate()) r += dfs();
    undo(mark);
    return r;
}

static const int pairtab[10][2] = {{0,1},{0,2},{1,2},{0,3},{1,3},{2,3},{0,4},{1,4},{2,4},{3,4}};

static void reset_state(void) {
    memset(st, 0, sizeof st);
    for (int l = 0; l < nlines; l++) { cin_[l] = 0; cfree_[l] = 6; }
    ntrail = 0; qh = qt = 0; memset(inq_, 0, sizeof inq_);
}

int main(int argc, char **argv) {
    double maxsec = (argc > 1) ? atof(argv[1]) : 540.0;
    do_inv = (argc > 2) ? (atoi(argv[2]) != 0) : 1;
    long long idxlimit = (argc > 3) ? atoll(argv[3]) : NIDX;

    build_board();
    verify_board();
    printf("p = point 0 = (%d,%d,%d,%d)\n", pts[0][0], pts[0][1], pts[0][2], pts[0][3]);
    printf("lines through p:");
    for (int k = 0; k < 6; k++) printf(" %d", pthrough[k]);
    printf("\n");

    uint32_t *idxc = (uint32_t *)calloc(NIDX, sizeof(uint32_t));
    if (!idxc) { fprintf(stderr, "alloc fail\n"); return 1; }

    clock_t t0 = clock();
    long long done = 0, total = 0;
    int complete = 1;
    for (long long idx = 0; idx < NIDX && idx < idxlimit; idx++) {
        reset_state();
        long long t = idx; int d[6];
        for (int k = 0; k < 6; k++) { d[k] = (int)(t % 10); t /= 10; }
        setin(0);
        int ok = 1;
        for (int k = 0; k < 6 && ok; k++) {
            int l = pthrough[k];
            int inmask = 0;
            inmask |= 1 << pairtab[d[k]][0];
            inmask |= 1 << pairtab[d[k]][1];
            for (int j = 0; j < 5 && ok; j++) {
                int x = pfree[k][j];
                int want = (inmask >> j) & 1;
                if (st[x] == 0) { if (want) setin(x); else setout(x); }
                else if ((st[x] == 1) != (want != 0)) ok = 0;   /* conflict with propagation */
            }
            if (ok && !propagate()) ok = 0;
        }
        long long c = 0;
        if (ok) c = dfs();
        idxc[idx] = (uint32_t)c;
        total += c;
        done++;
        if (((idx + 1) % 100000) == 0) {
            double el = (double)(clock() - t0) / CLOCKS_PER_SEC;
            fprintf(stderr, "[prog] idx=%lld sols=%lld nodes=%lld %.1fs\n", idx + 1, total, nodes, el);
        }
        if (((double)(clock() - t0) / CLOCKS_PER_SEC) > maxsec) { complete = 0; break; }
    }
    double el = (double)(clock() - t0) / CLOCKS_PER_SEC;

    printf("----\n");
    printf("fixed_point=%d\n", 0);
    printf("configs_done=%lld / %d\n", done, NIDX);
    printf("total_through_p=%lld\n", total);
    printf("nodes=%lld\n", nodes);
    printf("seconds=%.3f\n", el);
    printf("complete=%d\n", complete);
    printf("implied_total(2*k)=%lld\n", 2 * total);
    printf("requested(3*k)=%lld\n", 3 * total);

    FILE *f = fopen("idxcounts.bin", "wb");
    if (f) { fwrite(idxc, sizeof(uint32_t), NIDX, f); fclose(f); printf("wrote idxcounts.bin\n"); }

    if (do_inv) {
        printf("---- invariant signatures: %lld\n", sig_n);
        long long chk = 0;
        for (int i = 0; i < SIGHASH; i++) if (sigtab[i].used) {
            Sig *s = &sigtab[i];
            printf("SIG cnt=%lld cyc4=%llu E=%lld hist=", s->cnt, (unsigned long long)s->cyc4, s->E);
            for (int c = 0; c < 16; c++) printf("%u,", s->hist[c]);
            printf("\n");
            chk += s->cnt;
        }
        printf("sig_total=%lld (should equal total_through_p=%lld)\n", chk, total);
    }
    fflush(stdout);
    return 0;
}
