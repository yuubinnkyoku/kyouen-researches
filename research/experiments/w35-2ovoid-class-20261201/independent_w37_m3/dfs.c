/* Exact DFS with propagation for an m-ovoid of W(3,7) (secondary strategy).
 *
 * Constraint: every line has exactly M selected points.
 * Propagation: ones[L]==M     -> all unknown on L are 0;
 *              zeros[L]==8-M  -> all unknown on L are 1.
 * Symmetry breaking: point 0 is put in S (Sp(4,7) is transitive on points,
 * so if any m-ovoid exists, one contains point 0).
 * Branching: on the line with the fewest completions, try all ways to place
 * the required number of 1s among its unknown points.
 *
 * usage: dfs <maxnodes> <seconds> [solfile] [M]
 * Prints nodes, backtracks, max depth, and writes solfile on success.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include "board_data_m3.h"

static int x[NPOINT];        /* -1 unknown, 0, 1 */
static int ones[NLINE], zeros[NLINE];
static int trail[NPOINT];
static int tlen;
static int q[NLINE * 16];
static int qh, qt;
static int M;

static long long nodes, backtracks;
static int maxdepth;
static long long cap_nodes;
static double cap_secs;
static clock_t t0;
static int aborted;
static int sol[NPOINT];
static int hint[NPOINT];
static int hint_mode;
static int debug = 0;

static int assign(int p, int v) {
    int i, L, bad = 0;
    if (x[p] == v) return 1;
    if (x[p] != -1) return 0;
    x[p] = v;
    trail[tlen++] = p;
    /* Increment ALL eight lines even if one overflows: restore() decrements
       all eight, so early return would corrupt the counters. */
    for (i = 0; i < 8; i++) {
        L = PL[p][i];
        if (v == 1) { if (++ones[L] > M) bad = 1; }
        else        { if (++zeros[L] > 8 - M) bad = 1; }
        q[qt++] = L;
    }
    return !bad;
}

static int propagate(void) {
    while (qh < qt) {
        int L = q[qh++];
        int i, p;
        if (ones[L] > M || zeros[L] > 8 - M) return 0;
        if (ones[L] == M) {
            for (i = 0; i < 8; i++) {
                p = LINE[L][i];
                if (x[p] == -1 && !assign(p, 0)) return 0;
            }
        } else if (zeros[L] == 8 - M) {
            for (i = 0; i < 8; i++) {
                p = LINE[L][i];
                if (x[p] == -1 && !assign(p, 1)) return 0;
            }
        }
    }
    return 1;
}

static void restore(int t0len) {
    while (tlen > t0len) {
        int p = trail[--tlen];
        int i, L;
        for (i = 0; i < 8; i++) {
            L = PL[p][i];
            if (x[p] == 1) ones[L]--;
            else zeros[L]--;
        }
        x[p] = -1;
    }
    qh = qt = 0;
}

static int binom(int n, int k) {
    static const int C[9][9] = {
        {1}, {1,1}, {1,2,1}, {1,3,3,1}, {1,4,6,4,1}, {1,5,10,10,5,1},
        {1,6,15,20,15,6,1}, {1,7,21,35,35,21,7,1}, {1,8,28,56,70,56,28,8,1}
    };
    if (k < 0 || k > n || n > 8) return 0;
    return C[n][k];
}

/* returns 1 = solution found, 0 = subtree exhausted, 2 = aborted */
static int dfs(int depth) {
    int bestL = -1, bestC = 1 << 30, bestNeed = 0, bestU = 0;
    int L, i, p;
    nodes++;
    if (depth > maxdepth) maxdepth = depth;
    if ((nodes & 0x3FFF) == 0) {
        if (nodes > cap_nodes ||
            (double)(clock() - t0) / CLOCKS_PER_SEC > cap_secs) {
            aborted = 1;
            return 2;
        }
    }
    for (L = 0; L < NLINE; L++) {
        int need, u, c;
        if (ones[L] > M || zeros[L] > 8 - M) return 0;
        need = M - ones[L];
        u = 8 - ones[L] - zeros[L];
        if (need < 0 || need > u) return 0;
        if (need == 0 || need == u) continue;   /* resolved by propagation */
        c = binom(u, need);
        if (c < bestC) { bestC = c; bestL = L; bestNeed = need; bestU = u; }
    }
    if (bestL == -1) {
        memcpy(sol, x, sizeof(sol));
        return 1;
    }
    if (hint_mode) {
        int unk[8], m = 0, mask = 0, bit, t0len, ok = 1;
        for (i = 0; i < 8; i++) {
            p = LINE[bestL][i];
            if (x[p] == -1) unk[m++] = p;
        }
        for (bit = 0; bit < m; bit++) if (hint[unk[bit]]) mask |= 1 << bit;
        printf("depth %d line %d need %d u %d mask %d\n", depth, bestL, bestNeed, bestU, mask);
        t0len = tlen;
        for (bit = 0; bit < m && ok; bit++)
            if (mask & (1 << bit)) ok = assign(unk[bit], 1);
        for (bit = 0; bit < m && ok; bit++)
            if (!(mask & (1 << bit))) ok = assign(unk[bit], 0);
        if (ok) ok = propagate();
        if (!ok) {
            printf("CONFLICT at depth %d\n", depth);
            restore(t0len);
            return 0;
        }
        {
            int r = dfs(depth + 1);
            restore(t0len);
            return r;
        }
    }
    {
        int unk[8], m = 0, mask, t0len;
        for (i = 0; i < 8; i++) {
            p = LINE[bestL][i];
            if (x[p] == -1) unk[m++] = p;
        }
        if (m != bestU || bestNeed < 0 || bestNeed > m) return 0;
        if (debug && depth <= 1) {
            printf("  enter depth %d line %d need %d u %d m %d ones0 %d zeros0 %d\n",
                   depth, bestL, bestNeed, bestU, m, ones[bestL], zeros[bestL]);
        }
        for (mask = 0; mask < (1 << m); mask++) {
            int bit, ok = 1, cnt = 0;
            for (bit = 0; bit < m; bit++) if (mask & (1 << bit)) cnt++;
            if (cnt != bestNeed) continue;
            t0len = tlen;
            for (bit = 0; bit < m && ok; bit++)
                if (mask & (1 << bit)) ok = assign(unk[bit], 1);
            for (bit = 0; bit < m && ok; bit++)
                if (!(mask & (1 << bit))) ok = assign(unk[bit], 0);
            if (ok) ok = propagate();
            if (debug && depth == 0) {
                printf("  depth0 mask %d ok %d\n", mask, ok);
            }
            if (ok) {
                int r = dfs(depth + 1);
                if (r == 1) return 1;
                if (r == 2) { restore(t0len); return 2; }
            }
            backtracks++;
            restore(t0len);
        }
    }
    return 0;
}

int main(int argc, char **argv) {
    int p, r;
    cap_nodes = argc > 1 ? atoll(argv[1]) : 20000000LL;
    cap_secs = argc > 2 ? atof(argv[2]) : 30.0;
    M = argc > 4 ? atoi(argv[4]) : 3;
    t0 = clock();
    for (p = 0; p < NPOINT; p++) x[p] = -1;
    for (p = 0; p < NLINE; p++) { ones[p] = zeros[p] = 0; }
    tlen = 0; qh = qt = 0; nodes = backtracks = 0; maxdepth = 0; aborted = 0;

    if (!assign(0, 1) || !propagate()) {
        printf("immediate contradiction\n");
        return 0;
    }
    if (argc > 5) {
        FILE *f = fopen(argv[5], "r");
        int v, k = 0;
        if (!f) { printf("cannot open hint\n"); return 2; }
        while (k < NPOINT && fscanf(f, "%d", &v) == 1) hint[k++] = v;
        fclose(f);
        if (k != NPOINT) { printf("hint length %d\n", k); return 2; }
        hint_mode = 1;
        {
            int q, cnt = 0;
            for (q = 0; q < NPOINT; q++) cnt += hint[q] ? 1 : 0;
            printf("hint mode: hint has %d ones\n", cnt);
        }
    }
    r = dfs(0);
    printf("M %d result %d nodes %lld backtracks %lld maxdepth %d aborted %d time %.2f\n",
           M, r, nodes, backtracks, maxdepth, aborted,
           (double)(clock() - t0) / CLOCKS_PER_SEC);
    if (r == 1) {
        int sz = 0;
        for (p = 0; p < NPOINT; p++) if (sol[p] == 1) sz++;
        printf("SOLUTION size %d\n", sz);
        if (argc > 3) {
            FILE *f = fopen(argv[3], "w");
            if (f) {
                for (p = 0; p < NPOINT; p++) fprintf(f, "%d\n", sol[p] == 1 ? 1 : 0);
                fclose(f);
            }
        }
    }
    return 0;
}
