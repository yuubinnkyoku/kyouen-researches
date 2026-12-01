/* Spread-based constraint search for m-ovoids of W(3,q).
 *
 * Idea: fix a spread (q^2+1 pairwise disjoint lines covering all points).  An
 * m-ovoid meets every line in exactly m points, hence every SPREAD line in
 * exactly m points.  So an m-ovoid is a choice of an m-subset on each spread
 * line such that every other line collects exactly m chosen points (it meets
 * exactly q+1 of the spread lines, one point each).
 *
 * Search: min-conflicts over the q^2+1 variables (domains = C(q+1,m) subsets),
 * objective E = sum over non-spread lines of (c_L - m)^2.  A move rewrites one
 * spread line and only touches the 7 lines through each of the <=2m changed
 * points, so a move costs O(m*q).
 *
 * Build: gcc -O2 -o csp.exe csp.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXP 400
#define MAXL 400
#define MAXW 16
#define MAXDOM 128

static int NP, NL, W, T;                 /* T = m */
static int LIN[MAXL][MAXW];
static int PL[MAXP][MAXW];               /* lines through point, -1 terminated */
static int SP[MAXL];                     /* SP[line] = spread index or -1 */
static int SPID[MAXP];                   /* spread index of point */
static int SPDOM[MAXL][MAXDOM][MAXW];    /* pairs/subsets per spread line */
static int SPNDOM[MAXL];
static int SPCH[MAXL];
static int allow[MAXP];                   /* chosen domain index */
static int cnt[MAXL];                    /* chosen points on line */
static int SPPTS[MAXL][MAXW];            /* points of spread line */
static long long E;

static unsigned long long rs = 88172645463325252ULL;
static unsigned long long rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static int rndi(int n) { return (int)(rnd() % (unsigned)n); }

static void read_all(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) { fprintf(stderr, "cannot open board %s\n", path); exit(2); }
    int cap = 1 << 16, n = 0, x;
    int *tok = malloc(sizeof(int) * cap);
    while (fscanf(f, "%d", &x) == 1) {
        if (n == cap) { cap *= 2; tok = realloc(tok, sizeof(int) * cap); }
        tok[n++] = x;
    }
    fclose(f);
    NP = tok[0]; NL = tok[1];
    W = (n - 2) / NL;
    for (int i = 0; i < NL; i++)
        for (int k = 0; k < W; k++) LIN[i][k] = tok[2 + i * W + k];
    free(tok);
    static int deg[MAXP];
    for (int p = 0; p < NP; p++) deg[p] = 0;
    for (int i = 0; i < NL; i++)
        for (int k = 0; k < W; k++) { int p = LIN[i][k]; PL[p][deg[p]++] = i; }
    for (int p = 0; p < NP; p++) PL[p][deg[p]] = -1;
}

/* read a spread (list of line indices) produced by spread_find.py */
static int read_spread(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) { fprintf(stderr, "cannot open spread %s\n", path); return -1; }
    int L, got = 0;
    static int used[MAXP];
    for (int p = 0; p < NP; p++) used[p] = 0;
    for (int i = 0; i < NL; i++) SP[i] = -1;
    while (fscanf(f, "%d", &L) == 1) {
        if (L < 0 || L >= NL) return -1;
        SP[L] = got;
        for (int k = 0; k < W; k++) {
            int p = LIN[L][k];
            if (used[p]) { fprintf(stderr, "spread lines overlap\n"); return -1; }
            used[p] = 1; SPID[p] = got; SPPTS[got][k] = p;
        }
        got++;
    }
    fclose(f);
    return got;
}

/* greedy spread: accept a line when all its points are still free */
static int build_spread(void) {
    static int order[MAXL], freept[MAXP];
    for (int p = 0; p < NP; p++) freept[p] = 1;
    for (int i = 0; i < NL; i++) { order[i] = i; SP[i] = -1; }
    for (int i = NL - 1; i > 0; i--) { int j = rndi(i + 1); int t = order[i]; order[i] = order[j]; order[j] = t; }
    int got = 0;
    for (int z = 0; z < NL; z++) {
        int L = order[z], ok = 1;
        for (int k = 0; k < W; k++) if (!freept[LIN[L][k]]) { ok = 0; break; }
        if (!ok) continue;
        SP[L] = got;
        for (int k = 0; k < W; k++) {
            int p = LIN[L][k];
            freept[p] = 0; SPID[p] = got; SPPTS[got][k] = p;
        }
        got++;
        if (got == NL / W) break;
    }
    return got;
}

/* all T-subsets of {0..W-1}, enumerated once into SPDOM */
static void build_domains(void) {
    int idx[MAXW];
    for (int i = 0; i < W; i++) idx[i] = i;
    for (int s = 0; s < NL / W; s++) {
        int nd = 0;
        /* simple nested enumeration via bitmask over W <= 16 bits, W = q+1 < 16 */
        int limit = 1 << W;
        for (int mask = 0; mask < limit; mask++) {
            int pc = 0;
            for (int b = 0; b < W; b++) pc += (mask >> b) & 1;
            if (pc != T || nd >= MAXDOM) continue;
            int ok = 1;
            for (int b = 0; b < W; b++) if (((mask >> b) & 1) && !allow[SPPTS[s][b]]) ok = 0;
            if (!ok) continue;
            int k = 0;
            for (int b = 0; b < W; b++) if ((mask >> b) & 1) SPDOM[s][nd][k++] = SPPTS[s][b];
            nd++;
        }
        SPNDOM[s] = nd;
    }
}

static int stamp[MAXL], dl[MAXL], stampval = 0;
static int touched[MAXL], ntouched;

static long long move_delta(int s, int nd) {
    stampval++;
    ntouched = 0;
    for (int k = 0; k < T; k++) {
        int p = SPDOM[s][SPCH[s]][k];
        for (int i = 0; PL[p][i] >= 0; i++) {
            int L = PL[p][i]; if (L == -1) continue;
            if (SP[L] == s) continue;
            if (stamp[L] != stampval) { stamp[L] = stampval; dl[L] = 0; touched[ntouched++] = L; }
            dl[L] -= 1;
        }
    }
    for (int k = 0; k < T; k++) {
        int p = SPDOM[s][nd][k];
        for (int i = 0; PL[p][i] >= 0; i++) {
            int L = PL[p][i]; if (L == -1) continue;
            if (SP[L] == s) continue;
            if (stamp[L] != stampval) { stamp[L] = stampval; dl[L] = 0; touched[ntouched++] = L; }
            dl[L] += 1;
        }
    }
    long long d = 0;
    for (int i = 0; i < ntouched; i++) {
        int L = touched[i], c = cnt[L], x = c + dl[L];
        d += (long long)(x - T) * (x - T) - (long long)(c - T) * (c - T);
    }
    return d;
}

static void apply_move(int s, int nd) {
    for (int k = 0; k < T; k++) {
        int p = SPDOM[s][SPCH[s]][k];
        for (int i = 0; PL[p][i] >= 0; i++) { int L = PL[p][i]; if (SP[L] != s) cnt[L]--; }
    }
    for (int k = 0; k < T; k++) {
        int p = SPDOM[s][nd][k];
        for (int i = 0; PL[p][i] >= 0; i++) { int L = PL[p][i]; if (SP[L] != s) cnt[L]++; }
    }
    SPCH[s] = nd;
}

int main(int argc, char **argv) {
    const char *board = NULL, *out = NULL, *spreadfile = NULL, *allowfile = NULL;
    int seed = 1;
    long long iters = 2000000;
    int m = 2;
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--board")) board = argv[++i];
        else if (!strcmp(argv[i], "--out")) out = argv[++i];
        else if (!strcmp(argv[i], "--m")) m = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--seed")) seed = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--iters")) iters = atoll(argv[++i]);
        else if (!strcmp(argv[i], "--spread")) spreadfile = argv[++i];
        else if (!strcmp(argv[i], "--allowed")) allowfile = argv[++i];
    }
    if (!board || !out) { fprintf(stderr, "need --board --out\n"); return 2; }
    rs ^= (unsigned long long)(seed * 2654435761u + 12345);
    for (int i = 0; i < 8; i++) rnd();
    T = m;
    read_all(board);
    for (int p = 0; p < NP; p++) allow[p] = 1;
    if (allowfile) {
        for (int p = 0; p < NP; p++) allow[p] = 0;
        FILE *fa = fopen(allowfile, "r");
        if (!fa) { fprintf(stderr, "cannot open allowed %s\n", allowfile); return 2; }
        int x; while (fscanf(fa, "%d", &x) == 1) if (x >= 0 && x < NP) allow[x] = 1;
        fclose(fa);
    }
    int got = spreadfile ? read_spread(spreadfile) : build_spread();
    if (got != NL / W) { fprintf(stderr, "spread failed %d/%d\n", got, NL / W); return 3; }
    build_domains();
    for (int i = 0; i < NL; i++) cnt[i] = 0;
    for (int s = 0; s < NL / W; s++) {
        SPCH[s] = rndi(SPNDOM[s]);
        for (int k = 0; k < T; k++) {
            int p = SPDOM[s][SPCH[s]][k];
            for (int i = 0; PL[p][i] >= 0; i++) cnt[PL[p][i]]++;
        }
    }
    E = 0;
    for (int i = 0; i < NL; i++) E += (long long)(cnt[i] - T) * (cnt[i] - T);
    long long best = E;
    static int bad[MAXL];
    for (long long it = 0; it < iters && E > 0; it++) {
        /* collect violated non-spread lines */
        int nb = 0;
        for (int L = 0; L < NL; L++) if (SP[L] < 0 && cnt[L] != T) bad[nb++] = L;
        if (nb == 0) break;
        if ((it % 200000) == 0) fprintf(stderr, "it=%lld E=%lld\n", it, E);
        int L = bad[rndi(nb)];
        /* the q+1 spread slots of L */
        int slots[MAXW];
        for (int k = 0; k < W; k++) slots[k] = SPID[LIN[L][k]];
        long long bestD = (1LL << 60); int bs = -1, bd = -1, ties = 0;
        int sample = 48;
        for (int z = 0; z < sample; z++) {
            int k = rndi(W);
            int s = slots[k];
            int nd = rndi(SPNDOM[s]);
            if (nd == SPCH[s]) continue;
            long long d = move_delta(s, nd);
            if (d < bestD) { bestD = d; bs = s; bd = nd; ties = 1; }
            else if (d == bestD) { ties++; if (rndi(ties) == 0) { bs = s; bd = nd; } }
        }
        if (bs >= 0 && (bestD <= 0 || rndi(100) < 3)) {
            apply_move(bs, bd);
            E += bestD;
            if (E < best) best = E;
        } else if (bs >= 0) {
            apply_move(bs, bd);
            E += bestD;
        }
    }
    /* output */
    FILE *f = fopen(out, "w");
    int size = 0;
    for (int L = 0; L < NL; L++) if (SP[L] >= 0) size += cnt[L];
    fprintf(f, "{\"mode\": \"csp\", \"m\": %d, \"size\": %d, \"energy\": %lld, \"points\": [", T, size, E);
    int first = 1;
    for (int s = 0; s < NL / W; s++)
        for (int k = 0; k < T; k++) {
            fprintf(f, "%s%d", first ? "" : ", ", SPDOM[s][SPCH[s]][k]);
            first = 0;
        }
    fprintf(f, "]}\n");
    fclose(f);
    fprintf(stderr, "csp m=%d energy=%lld best=%lld size=%d\n", T, E, best, size);
    return 0;
}
