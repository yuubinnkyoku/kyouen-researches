/* fibre_bb.c -- exact branch and bound for alpha(H(q)), H = chart x1 != 0 of
 * W(3,q): points (t,u2,u3) in F_q^3, adjacency t - s + w(u,v) = 0,
 * w(u,v) = u2 v3 - u3 v2.
 *
 * Independent set = family T_u subset F_q over q^2 fibres u, with
 *   (T_u + w(u,v)) cap T_v = empty  for u != v.
 *
 * Valid bounds (all proven, see SUMMARY.md):
 *  (B1) every fibre v != u has |T_v| <= q - |T_u|           (matching shift)
 *  (B2) a pencil (line through 0 in F_q^2, q-1 nonzero fibres) has pairwise
 *       disjoint T_u, so its total is <= q   (pencil capacity)
 *  (B3) pencil completion bound: given allowed masks A_f, the max number of
 *       points placeable in a pencil is the bipartite b-matching value
 *       min_{S subset fibres} [ sum_{f not in S} cap_f + |union_{f in S} A_f| ],
 *       cap_f = min(|A_f|, q - M),  M = max chosen fibre size.
 *  (B4) sum over the q+1 pencils of their totals = |S| + q*c0, c0=|T_0|.
 *  (SB) H is vertex transitive, so assume the identity e=(0,0,0) is in S:
 *       T_0 contains value 0; and if |T_0|>=2, contains value 1.
 *
 * usage: fibre_bb q node_max [seed_witness] [out_witness]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

static int Q, NFIB, FULL, NPEN;
static int ua[64], ub2[64];
static int Wm[64][64];
static int penof[64], order[64], penlist[16][16], penlen[16];
static long nodes = 0, nodecap = 0;
static int best = 0, bestset[64], curset[64];
static int c0 = 0;                     /* |T_0| once fibre 0 is chosen */
static int pcount[16];                 /* processed points in each pencil */
static int seed = 0;
static double wall_limit = 1e9, t_start = 0;
static int wall_hit = 0;

static inline int popc(unsigned x) { return __builtin_popcount(x); }

/* bipartite b-matching bound for one pencil: remaining fibres are order[i..] */
static int pencil_bound(int *fibs, int nf, const unsigned char *forbid, int M) {
    unsigned A[8];
    int cap[8];
    int nv = (1 << Q) - 1, full = nv;
    int capq = Q - M; if (capq < 0) capq = 0;
    for (int i = 0; i < nf; i++) {
        A[i] = full & ~forbid[fibs[i]];
        int pc = popc(A[i]); if (pc > capq) pc = capq;
        cap[i] = pc;
        if (cap[i] < 0) cap[i] = 0;
    }
    int bestflow = 1 << 30;
    for (int S = 0; S < (1 << nf); S++) {
        int cost = 0; unsigned uni = 0;
        for (int i = 0; i < nf; i++) {
            if (S >> i & 1) uni |= A[i];
            else cost += cap[i];
        }
        cost += popc(uni);
        if (cost < bestflow) bestflow = cost;
    }
    return bestflow;
}

static int bound(int pos, const unsigned char *forbid, int cur, int M) {
    int tot = cur;
    int seenpen[16]; memset(seenpen, 0, sizeof seenpen);
    for (int i = pos; i < NFIB; i++) {
        int f = order[i], p = penof[f];
        if (p < 0) continue;                     /* fibre 0 handled separately */
        seenpen[p] = 1;
    }
    for (int p = 0; p < NPEN; p++) {
        if (!seenpen[p]) continue;
        int fibs[8], nf = 0;
        for (int i = 0; i < NFIB; i++) if (penof[order[i]] == p && i >= pos) fibs[nf++] = order[i];
        /* also processed fibres of this pencil are not in order[i>=pos] */
        int mb = pencil_bound(fibs, nf, forbid, M);
        int room = Q - c0 - pcount[p];
        if (room < 0) room = 0;
        tot += (mb < room ? mb : room);
    }
    return tot;
}

static void dfs(int pos, unsigned char *forbid, int cur, int M) {
    if (++nodes > nodecap) return;
    if (wall_hit) return;
    if (!(nodes & 0xFFFFF)) {
        double el = (double)(clock() - t_start) / CLOCKS_PER_SEC;
        if (el > wall_limit) { wall_hit = 1; nodecap = nodes; return; }
        printf("{\"progress\":%ld,\"best\":%d,\"seconds\":%.1f}\n", nodes, best, el);
        fflush(stdout);
    }
    if (cur + 0 <= best && pos == NFIB) return;
    int bd = bound(pos, forbid, cur, M);
    if (bd <= best) return;
    if (pos == NFIB) {
        if (cur > best) { best = cur; memcpy(bestset, curset, sizeof bestset); }
        return;
    }
    int f = order[pos];
    unsigned av = FULL & ~forbid[f];
    int vals[8], nv = 0;
    for (int t = 0; t < Q; t++) if (av >> t & 1) vals[nv++] = t;
    int cap = Q - M; if (cap < 0) cap = 0;
    if (nv > cap) nv = cap;
    unsigned char nf[64];
    for (int r = nv; r >= 0; r--) {
        if (r == 0) {
            memcpy(nf, forbid, sizeof(unsigned char) * NFIB);
            curset[pos] = 0;
            dfs(pos + 1, nf, cur, M);
            break;
        }
        int c[8];
        for (int j = 0; j < r; j++) c[j] = j;
        while (1) {
            unsigned m = 0;
            for (int j = 0; j < r; j++) m |= 1u << vals[c[j]];
            memcpy(nf, forbid, sizeof(unsigned char) * NFIB);
            for (int i = pos + 1; i < NFIB; i++) {
                int g = order[i], ww = Wm[f][g];
                unsigned mm = 0;
                for (int j = 0; j < r; j++) mm |= 1u << ((vals[c[j]] + ww) % Q);
                nf[g] |= mm;
            }
            curset[pos] = m;
            int oldp = penof[f] >= 0 ? pcount[penof[f]] : 0;
            if (penof[f] >= 0) pcount[penof[f]] += r;
            int oldc0 = c0; if (f == 0) c0 = r;
            int nM = M > r ? M : r;
            dfs(pos + 1, nf, cur + r, nM);
            if (f == 0) c0 = oldc0;
            if (penof[f] >= 0) pcount[penof[f]] = oldp;
            if (nodes > nodecap) return;
            int j = r - 1;
            while (j >= 0 && c[j] == nv - r + j) j--;
            if (j < 0) break;
            c[j]++;
            for (int k = j + 1; k < r; k++) c[k] = c[k - 1] + 1;
        }
    }
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s q node_max [seed] [out]\n", argv[0]); return 2; }
    Q = atoi(argv[1]); nodecap = atol(argv[2]);
    if (argc >= 6) wall_limit = atof(argv[5]);
    t_start = clock();
    FULL = (1 << Q) - 1; NFIB = Q * Q;
    int i = 0;
    for (int a = 0; a < Q; a++) for (int b = 0; b < Q; b++) { ua[i] = a; ub2[i] = b; i++; }
    for (int x = 0; x < NFIB; x++) for (int y = 0; y < NFIB; y++) {
        int ww = (ua[x] * ub2[y] - ub2[x] * ua[y]) % Q; if (ww < 0) ww += Q;
        Wm[x][y] = ww;
    }
    /* pencils: q+1 lines through 0, q-1 nonzero fibres each */
    NPEN = 0; int seen[64] = {0};
    for (int f = 1; f < NFIB; f++) {
        if (seen[f]) continue;
        penlen[NPEN] = 0;
        for (int lam = 1; lam < Q; lam++) {
            int g = ((lam * ua[f]) % Q) * Q + ((lam * ub2[f]) % Q);
            penlist[NPEN][penlen[NPEN]++] = g; seen[g] = 1;
        }
        NPEN++;
    }
    for (int f = 0; f < NFIB; f++) penof[f] = -1;
    for (int p = 0; p < NPEN; p++) for (int j = 0; j < penlen[p]; j++) penof[penlist[p][j]] = p;
    int k = 0; order[k++] = 0;
    for (int p = 0; p < NPEN; p++) for (int j = 0; j < penlen[p]; j++) order[k++] = penlist[p][j];
    if (k != NFIB) { fprintf(stderr, "order bug\n"); return 3; }

    /* optional seed witness (chart coords t u2 u3 per line) */
    if (argc >= 4) {
        FILE *fp = fopen(argv[3], "r");
        if (fp) {
            char line[256];
            unsigned masks[64]; memset(masks, 0, sizeof masks);
            while (fgets(line, sizeof line, fp)) {
                int t, a, b;
                if (sscanf(line, "%d %d %d", &t, &a, &b) == 3) masks[a * Q + b] |= 1u << t;
                else if (sscanf(line, "(%d,%d,%d)", &t, &a, &b) == 3) masks[a * Q + b] |= 1u << t;
            }
            fclose(fp);
            int tot = 0, ok = 1;
            for (int f = 0; f < NFIB; f++) {
                tot += popc(masks[f]);
                if (f == 0) { for (int t = 0; t < Q; t++) if (masks[0] >> t & 1) {} }
            }
            for (int f = 0; f < NFIB && ok; f++) for (int g = f + 1; g < NFIB && ok; g++) {
                for (int t = 0; t < Q; t++) if (masks[f] >> t & 1)
                    for (int s = 0; s < Q; s++) if (masks[g] >> s & 1)
                        if ((t - s + Wm[f][g]) % Q == 0) { ok = 0; break; }
            }
            if (ok && tot > 0) {
                best = tot; seed = tot;
                for (int j = 0; j < NFIB; j++) curset[j] = 0;
                for (int f = 0; f < NFIB; f++) {
                    int p = -1; for (int j = 0; j < NFIB; j++) if (order[j] == f) { p = j; break; }
                    curset[p] = masks[f];
                }
                memcpy(bestset, curset, sizeof bestset);
            }
        }
    }
    if (best == 0) { /* trivial seed: a full fibre gives q, one per fibre in a pencil... */
        best = 0;
    }
    clock_t t0 = clock();
    unsigned char forbid[64]; memset(forbid, 0, sizeof forbid);
    /* branch over fibre 0 first: subsets containing 0, and 1 if size>=2 */
    {
        int vals[8]; for (int t = 0; t < Q; t++) vals[t] = t;
        for (int r = Q; r >= 1; r--) {
            int other[8], no = 0;
            for (int t = 1; t < Q; t++) other[no++] = t;
            if (r - 1 > no) continue;
            int c[8];
            for (int j = 0; j < r - 1; j++) c[j] = j;
            while (1) {
                unsigned m = 1u;
                for (int j = 0; j < r - 1; j++) m |= 1u << other[c[j]];
                if (r >= 2 && !(m & 2u)) { /* symmetry: must contain value 1 */ }
                else {
                    memset(forbid, 0, sizeof forbid);
                    for (int i = 1; i < NFIB; i++) {
                        int g = order[i], ww = Wm[0][g];
                        unsigned mm = 0;
                        for (int t = 0; t < Q; t++) if (m >> t & 1) mm |= 1u << ((t + ww) % Q);
                        forbid[g] |= mm;
                    }
                    memset(pcount, 0, sizeof pcount);
                    memset(curset, 0, sizeof curset);
                    curset[0] = m; c0 = r;
                    dfs(1, forbid, r, r);
                    if (nodes > nodecap) break;
                }
                int j = r - 2;
                while (j >= 0 && c[j] == no - (r - 1) + j) j--;
                if (j < 0) break;
                c[j]++;
                for (int kk = j + 1; kk < r - 1; kk++) c[kk] = c[kk - 1] + 1;
            }
            if (nodes > nodecap) break;
        }
    }
    double dt = (double)(clock() - t0) / CLOCKS_PER_SEC;
    printf("{\"q\":%d,\"alpha_ge\":%d,\"seed\":%d,\"nodes\":%ld,\"node_cap\":%ld,"
           "\"exhausted\":%s,\"wall_hit\":%s,\"seconds\":%.2f}\n",
           Q, best, seed, nodes, nodecap, (nodes <= nodecap && !wall_hit) ? "true" : "false",
           wall_hit ? "true" : "false", dt);
    if (argc >= 5) {
        FILE *fp = fopen(argv[4], "w");
        if (fp) {
            for (int p = 0; p < NFIB; p++) {
                int f = order[p], m = bestset[p];
                if (!m) continue;
                for (int t = 0; t < Q; t++) if (m >> t & 1)
                    fprintf(fp, "%d %d %d\n", t, ua[f], ub2[f]);
            }
            fclose(fp);
        }
    }
    return 0;
}
