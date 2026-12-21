// score_ref.cpp — independent small-board census for the normal game, the misere game and the
// Max-Min score game on B_n (standard Kyouen, q = 4).
//
// Written by the orchestrator from the task definition only (no shared code with the worker's census.cpp).
//
//   safe(S)        : S contains no collinear/cocircular 4-subset (det[x*x+y*y, x, y, 1] == 0)
//   terminal(S)    : no legal move (no p outside S with S+{p} safe)
//   g(S)           : normal-play Grundy number, g = mex{ g(S+p) : p legal }, g(terminal) = 0
//   mis(S)         : misere outcome, true iff the player to move wins when having no move wins:
//                    terminal -> true, otherwise some child with mis == false
//   V(S)           : Max-Min score, MAX = the player who moves at the empty board:
//                    |S| if terminal; max_p V(S+p) if |S| even; min_p V(S+p) if |S| odd
//   W(S)           : same with the roles swapped (MIN moves first):
//                    |S| if terminal; min_p W(S+p) if |S| even; max_p W(S+p) if |S| odd
//   R(S)           : win probability of the player to move under uniformly random legal play:
//                    0 if terminal, else 1 - average_p R(S+p).  Exact mod 2^61-1 and as a double.
//
// usage: score_ref <n>
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;

static const u64 MOD = (1ULL << 61) - 1;

static u64 mulmod(u64 a, u64 b) { return (u64)((__uint128_t)a * b % MOD); }
static u64 powmod(u64 a, u64 e) { u64 r = 1; for (; e; e >>= 1, a = mulmod(a, a)) if (e & 1) r = mulmod(r, a); return r; }
static u64 invmod(u64 a) { return powmod(a, MOD - 2); }

static long long det4(const long long a[4][4]) {
    long long s = 0, sign = 1;
    for (int j = 0; j < 4; j++) {
        long long m[3][3];
        for (int i = 1; i < 4; i++) {
            int jj = 0;
            for (int k = 0; k < 4; k++) if (k != j) m[i - 1][jj++] = a[i][k];
        }
        long long d3 = m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                     + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]);
        s += sign * a[0][j] * d3;
        sign = -sign;
    }
    return s;
}

int main(int argc, char** argv) {
    int n = atoi(argv[1]), P = n * n;
    vector<int> X(P), Y(P);
    for (int i = 0; i < P; i++) { X[i] = i % n; Y[i] = i / n; }

    // bad[a][b][c] (a < b < c) = bitmask of q with {a,b,c,q} forbidden
    vector<vector<vector<u64>>> bad(P, vector<vector<u64>>(P, vector<u64>(P, 0)));
    long long F = 0;
    for (int i = 0; i < P; i++) for (int j = i + 1; j < P; j++) for (int k = j + 1; k < P; k++) for (int l = k + 1; l < P; l++) {
        long long M[4][4];
        int idx[4] = {i, j, k, l};
        for (int r = 0; r < 4; r++) {
            long long x = X[idx[r]], y = Y[idx[r]];
            M[r][0] = x * x + y * y; M[r][1] = x; M[r][2] = y; M[r][3] = 1;
        }
        if (det4(M) != 0) continue;
        F++;
        bad[i][j][k] |= 1ULL << l; bad[i][j][l] |= 1ULL << k; bad[i][k][l] |= 1ULL << j; bad[j][k][l] |= 1ULL << i;
    }

    // enumerate all safe sets (DFS, increasing point index); blocked = points q with S+{q} unsafe
    vector<u64> all;
    all.reserve(n <= 5 ? 200000 : 5200000);
    size_t nodes = 0;
    function<void(u64, u64, int)> dfs = [&](u64 S, u64 blocked, int last) {
        all.push_back(S);
        nodes++;
        for (int q = last + 1; q < P; q++) {
            if ((S >> q & 1) || (blocked >> q & 1)) continue;
            u64 add = 0;
            for (int a = 0; a < q; a++) if (S >> a & 1)
                for (int b = a + 1; b < q; b++) if (S >> b & 1) add |= bad[a][b][q];
            dfs(S | 1ULL << q, blocked | add, q);
        }
    };
    dfs(0, 0, -1);
    size_t total = all.size();
    sort(all.begin(), all.end());

    // process by decreasing stone count; children are looked up by binary search
    int maxk = 0;
    vector<int> pop(total);
    for (size_t i = 0; i < total; i++) { pop[i] = __builtin_popcountll(all[i]); maxk = max(maxk, pop[i]); }
    vector<size_t> cnt(maxk + 2, 0);
    for (size_t i = 0; i < total; i++) cnt[pop[i]]++;
    vector<size_t> start(maxk + 2, 0);
    for (int k = maxk; k >= 0; k--) start[k] = start[k + 1] + cnt[k + 1];   // descending order
    vector<size_t> order(total);
    { vector<size_t> fill = start; for (size_t i = 0; i < total; i++) order[fill[pop[i]]++] = i; }

    vector<unsigned char> g(total, 0), mis(total, 0), V(total, 0), W(total, 0);
    vector<u64> Rmod(total, 0);
    vector<double> Rdbl(total, 0);
    vector<long long> layerTotal(maxk + 1, 0), layerTerm(maxk + 1, 0), layerP(maxk + 1, 0);
    vector<long long> termHist(maxk + 2, 0);
    long long maxG = 0;
    vector<vector<long long>> gHist(maxk + 1);
    for (size_t oi = 0; oi < total; oi++) {
        size_t i = order[oi];
        u64 S = all[i];
        int k = pop[i];
        layerTotal[k]++;
        int deg = 0, mxV = -1, mnV = 999, mxW = -1, mnW = 999, gmex = 0;
        bool anyMisLose = false;
        u64 sumR = 0; double sumD = 0;
        bool seen[64] = {};
        for (int p = 0; p < P; p++) {
            if (S >> p & 1) continue;
            auto it = lower_bound(all.begin(), all.end(), S | 1ULL << p);
            if (it == all.end() || *it != (S | 1ULL << p)) continue;   // S+p is not safe: illegal move
            size_t c = it - all.begin();
            deg++;
            seen[g[c]] = true; maxG = max(maxG, (long long)g[c]);
            if (!mis[c]) anyMisLose = true;
            mxV = max(mxV, (int)V[c]); mnV = min(mnV, (int)V[c]);
            mxW = max(mxW, (int)W[c]); mnW = min(mnW, (int)W[c]);
            sumR = (sumR + Rmod[c]) % MOD; sumD += Rdbl[c];
        }
        while (seen[gmex]) gmex++;
        g[i] = (unsigned char)gmex;
        if ((int)gHist[k].size() <= gmex) gHist[k].resize(gmex + 1, 0);
        gHist[k][gmex]++;
        mis[i] = deg ? anyMisLose : true;
        if (gmex == 0) layerP[k]++;
        if (deg == 0) {
            layerTerm[k]++; termHist[k]++;
            V[i] = W[i] = (unsigned char)k;
        } else {
            if (k % 2 == 0) { V[i] = (unsigned char)mxV; W[i] = (unsigned char)mnW; }
            else            { V[i] = (unsigned char)mnV; W[i] = (unsigned char)mxW; }
            Rmod[i] = (MOD + 1 - mulmod(sumR, invmod(deg % MOD))) % MOD;
            Rdbl[i] = 1.0 - sumD / deg;
        }
    }

    // one-stone histograms of V and W
    map<int, long long> v1, w1;
    for (int p = 0; p < P; p++) {
        size_t i = lower_bound(all.begin(), all.end(), 1ULL << p) - all.begin();
        v1[V[i]]++; w1[W[i]]++;
    }
    int s_n = -1, K_n = -1;
    for (int k = 0; k <= maxk; k++) if (termHist[k]) { if (s_n < 0) s_n = k; K_n = k; }

    printf("n=%d P=%d F=%lld safe_positions=%zu dfs_nodes=%zu maxK=%d maxGrundy=%lld\n", n, P, F, total, nodes, maxk, maxG);
    printf("layer_positions:"); for (int k = 0; k <= maxk; k++) printf(" %lld", layerTotal[k]); printf("\n");
    printf("layer_terminals:"); for (int k = 0; k <= maxk; k++) printf(" %lld", layerTerm[k]); printf("\n");
    printf("layer_p_positions:"); for (int k = 0; k <= maxk; k++) printf(" %lld", layerP[k]); printf("\n");
    printf("terminal_size_histogram:"); for (int k = 0; k <= maxk; k++) if (termHist[k]) printf(" %d:%lld", k, termHist[k]); printf("\n");
    printf("s_n=%d K_n=%d\n", s_n, K_n);
    printf("grundy_histogram_per_layer (k: g=count ...):\n");
    for (int k = 0; k <= maxk; k++) { printf("  k=%d:", k); for (size_t t = 0; t < gHist[k].size(); t++) if (gHist[k][t]) printf(" %zu:%lld", t, gHist[k][t]); printf("\n"); }
    printf("g_empty=%d misere_empty=%s V_empty=%d W_empty=%d\n", (int)g[0], mis[0] ? "wins" : "loses", (int)V[0], (int)W[0]);
    printf("R_empty_mod=%llu R_empty_double=%.17f\n", Rmod[0], Rdbl[0]);
    printf("V_1stone_histogram:"); for (auto& kv : v1) printf(" %d:%lld", kv.first, kv.second); printf("\n");
    printf("W_1stone_histogram:"); for (auto& kv : w1) printf(" %d:%lld", kv.first, kv.second); printf("\n");
    // sanity: V >= W layer by layer is not generally true away from the root, so only the roots are compared
    printf("check: V_empty>=W_empty %s, s_n<=V_empty<=K_n %s, s_n<=W_empty<=K_n %s\n",
           V[0] >= W[0] ? "PASS" : "FAIL", s_n <= V[0] && V[0] <= K_n ? "PASS" : "FAIL", s_n <= W[0] && W[0] <= K_n ? "PASS" : "FAIL");
    return 0;
}
