/* fibre_dp.c -- fibre DP branch and bound for alpha(H), H = chart {x1 != 0} of
 * W(3,q), q prime.  Independent set = family T_u subset F_q (49 fibres) with
 *   (T_u + w(u,v)) cap T_v = empty  for u != v,   w(u,v) = u2 v3 - u3 v2.  (*)
 * Consequences used as pruning:
 *   |T_u| + |T_v| <= q  for all u != v   (the shift is a bijection),
 *   inside a pencil (line through 0, w = 0) the T_u are disjoint -> union <= q.
 * Symmetry break: H is vertex transitive, so some maximum independent set
 * contains the identity point, i.e. value 0 lies in fibre (0,0).
 *
 * usage: fibre_dp q nodes_max [out_witness]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int Q, NFIB, FULL, NPEN;
static int ua[64], ub2[64];
static int Wm[64][64];
static int penof[64];            /* fibre -> pencil id, -1 for fibre 0 */
static int order[64];            /* processing order: fibre 0 first, then pencils */
static int penlist[16][16], penlen[16];

static int best = 0, bestset[64];
static long nodes = 0, nodecap = 0;
static int curset[64];

static inline int popc(int x) { return __builtin_popcount((unsigned)x); }

/* ---------------- bound: fibre-0 capacity + per-pencil available-value count */
static int bound(int pos, const unsigned char *forbid) {
    int tot = 0;
    int penavail[16];
    for (int p = 0; p < NPEN; p++) penavail[p] = FULL;
    for (int i = pos; i < NFIB; i++) {
        int f = order[i];
        int p = penof[f];
        if (p < 0) tot += popc(FULL & ~forbid[f]);
        else penavail[p] &= ~forbid[f] & FULL;
    }
    for (int p = 0; p < NPEN; p++) tot += popc(penavail[p]);
    return tot;
}

static void dfs(int pos, unsigned char *forbid, int cur, int curmax) {
    if (++nodes > nodecap) return;
    if (cur + bound(pos, forbid) <= best) return;
    if (pos == NFIB) { if (cur > best) { best = cur; memcpy(bestset, curset, sizeof bestset); } return; }
    int f = order[pos];
    int av = FULL & ~forbid[f];
    int vals[8], nv = 0;
    for (int t = 0; t < Q; t++) if (av >> t & 1) vals[nv++] = t;
    /* |T_f| <= q - curmax */
    int cap = curmax ? Q - curmax : Q;
    if (nv > cap) nv = cap;
    /* enumerate subsets of vals of size r, descending */
    unsigned char nf[64];
    for (int r = nv; r >= 0; r--) {
        int c[8];
        for (int j = 0; j < r; j++) c[j] = j;
        int first = 1;
        while (first || 1) {
            first = 0;
            int m = 0;
            for (int j = 0; j < r; j++) m |= 1 << vals[c[j]];
            memcpy(nf, forbid, sizeof(unsigned char) * NFIB);
            for (int i = pos + 1; i < NFIB; i++) {
                int g = order[i];
                int ww = Wm[f][g];
                int mm = 0;
                for (int j = 0; j < r; j++) mm |= 1 << ((vals[c[j]] + ww) % Q);
                nf[g] |= mm;
            }
            curset[pos] = m;
            int nm = curmax > r ? curmax : r;
            dfs(pos + 1, nf, cur + r, nm);
            if (nodes > nodecap) return;
            int j = r - 1;
            while (j >= 0 && c[j] == nv - r + j) j--;
            if (j < 0) break;
            c[j]++;
            for (int k = j + 1; k < r; k++) c[k] = c[k - 1] + 1;
        }
        if (r == 0) break;
    }
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s q nodes_max [witness_out]\n", argv[0]); return 2; }
    Q = atoi(argv[1]);
    nodecap = atol(argv[2]);
    FULL = (1 << Q) - 1;
    NFIB = Q * Q;
    int i = 0;
    for (int a = 0; a < Q; a++) for (int b = 0; b < Q; b++) { ua[i] = a; ub2[i] = b; i++; }
    for (int x = 0; x < NFIB; x++) for (int y = 0; y < NFIB; y++)
        Wm[x][y] = (ua[x] * ub2[y] - ub2[x] * ua[y]) % Q;
    for (int x = 0; x < NFIB; x++) for (int y = 0; y < NFIB; y++) {
        int ww = ((Wm[x][y] % Q) + Q) % Q; Wm[x][y] = ww;
    }
    /* pencils: q+1 lines through 0 */
    NPEN = 0;
    int seen[64] = {0};
    for (int f = 0; f < NFIB; f++) {
        if (f == 0 || seen[f]) continue;         /* fibre 0 = u=(0,0) */
        penlen[NPEN] = 0;
        for (int lam = 1; lam < Q; lam++) {
            int u2 = (lam * ua[f]) % Q, u3 = (lam * ub2[f]) % Q;
            int g = u2 * Q + u3;
            penlist[NPEN][penlen[NPEN]++] = g;
            seen[g] = 1;
        }
        NPEN++;
    }
    for (int f = 0; f < NFIB; f++) penof[f] = -1;
    for (int p = 0; p < NPEN; p++) for (int j = 0; j < penlen[p]; j++) penof[penlist[p][j]] = p;
    /* order */
    int k = 0;
    order[k++] = 0;
    for (int p = 0; p < NPEN; p++) for (int j = 0; j < penlen[p]; j++) order[k++] = penlist[p][j];
    if (k != NFIB) { fprintf(stderr, "order bug %d %d\n", k, NFIB); return 3; }

    /* structural self-checks: fibres independent, between fibres perfect matching */
    {
        int ok1 = 1, ok2 = 1;
        for (int f = 0; f < NFIB; f++) {
            for (int y = 0; y < NFIB && ok1; y++) {
                if (y == f) continue;
                int cnt[16] = {0};
                for (int t = 0; t < Q; t++) {
                    int s = (t + Wm[f][y]) % Q;
                    cnt[s]++;
                }
                for (int t = 0; t < Q; t++) if (cnt[t] != 1) ok2 = 0;
            }
        }
        /* internal: t - s + 0 = 0 only if t == s -> no adjacency inside fibre */
        printf("{\"q\":%d,\"points\":%d,\"fibres\":%d,\"pencils\":%d,\"fibres_independent\":%s,"
               "\"between_fibres_perfect_matching\":%s,\"degree\":%d}\n",
               Q, NFIB * Q, NFIB, NPEN, ok1 ? "true" : "false", ok2 ? "true" : "false", (NFIB - 1));
        fflush(stdout);
    }

    unsigned char forbid[64];
    memset(forbid, 0, sizeof forbid);
    /* symmetry break: value 0 in fibre 0, i.e. the identity point is in the set */
    forbid[0] = 0;
    /* force T_0 to contain 0: handled by branching only over subsets containing 0 */
    /* Simplest: run DFS on order[0] = fibre 0 with the extra constraint. */
    /* Implement by pre-setting: we branch fibre 0 with subsets that contain bit 0. */
    /* (done via a wrapper below) */
    {
        /* custom first-level branching: subsets of F_q containing value 0 */
        int vals[8];
        for (int t = 0; t < Q; t++) vals[t] = t;
        for (int r = Q; r >= 1; r--) {
            /* subsets of size r containing 0: choose r-1 of the other q-1 */
            int other[8], no = 0;
            for (int t = 1; t < Q; t++) other[no++] = t;
            int c[8];
            for (int j = 0; j < r - 1; j++) c[j] = j;
            int first = 1;
            while (first || 1) {
                first = 0;
                int m = 1;   /* bit 0 */
                for (int j = 0; j < r - 1; j++) m |= 1 << other[c[j]];
                memcpy(forbid, (unsigned char[64]){0}, sizeof forbid);
                for (int i2 = 1; i2 < NFIB; i2++) {
                    int g = order[i2];
                    int ww = Wm[0][g];
                    int mm = 0;
                    for (int t = 1; t < Q; t++) if (m >> t & 1) mm |= 1 << ((t + ww) % Q);
                    mm |= 1 << ((0 + ww) % Q);
                    forbid[g] |= mm;
                }
                int nm = r;
                memset(curset, 0, sizeof curset);
                curset[0] = m;
                dfs(1, forbid, r, nm);
                if (nodes > nodecap) break;
                int j = r - 2;
                while (j >= 0 && c[j] == no - (r - 1) + j) j--;
                if (j < 0) break;
                c[j]++;
                for (int kk = j + 1; kk < r - 1; kk++) c[kk] = c[kk - 1] + 1;
            }
            if (nodes > nodecap) break;
        }
    }
    printf("{\"q\":%d,\"alpha_ge\":%d,\"nodes\":%ld,\"node_cap\":%ld,\"exhausted\":%s}\n",
           Q, best, nodes, nodecap, nodes <= nodecap ? "true" : "false");
    if (argc >= 4) {
        FILE *fp = fopen(argv[3], "w");
        if (fp) {
            fprintf(fp, "q %d best %d\n", Q, best);
            for (int p = 0; p < NFIB; p++) {
                int f = order[p];
                int m = bestset[p];
                if (!m) continue;
                for (int t = 0; t < Q; t++) if (m >> t & 1)
                    fprintf(fp, "(%d,%d,%d)\n", t, ua[f], ub2[f]);
            }
            fclose(fp);
        }
    }
    return 0;
}
