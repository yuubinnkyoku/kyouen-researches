// treesize_ref.cpp — independent computation of the minimal winning-strategy tree size T(S) on B_n.
//
// Written by the orchestrator from the definition only (no shared code with treesize.cpp).  The LITERAL
// recurrence is evaluated (the inner sum runs over the opponent's replies):
//
//   T(S) = 0                                                       if S is terminal
//   T(S) = 1 + min over winning moves p of  sum over ALL legal replies q at S+{p} of T(S+{p,q})   if S is N
//   T(S) = sum over ALL legal moves p of T(S+{p})                  if S is P
//
// (N = the player to move wins, P = loses.)  All safe positions are enumerated by an ordered DFS and
// evaluated from the largest sets downwards; children are found by binary search on the sorted list.
//
// usage: treesize_ref <n>
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;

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

    vector<u64> all;
    all.reserve(n <= 5 ? 200000 : 5200000);
    function<void(u64, u64, int)> dfs = [&](u64 S, u64 blocked, int last) {
        all.push_back(S);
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
    auto find = [&](u64 m) -> long long {
        auto it = lower_bound(all.begin(), all.end(), m);
        return (it != all.end() && *it == m) ? (long long)(it - all.begin()) : -1;
    };

    int maxk = 0;
    vector<int> pop(total);
    for (size_t i = 0; i < total; i++) { pop[i] = __builtin_popcountll(all[i]); maxk = max(maxk, pop[i]); }
    vector<size_t> order(total);
    { vector<size_t> fill(total, 0);
      // counting sort by popcount descending
      vector<size_t> cnt(maxk + 2, 0);
      for (size_t i = 0; i < total; i++) cnt[pop[i]]++;
      vector<size_t> start(maxk + 2, 0);
      for (int k = maxk; k >= 0; k--) start[k] = start[k + 1] + cnt[k + 1];
      for (size_t i = 0; i < total; i++) order[start[pop[i]] + fill[pop[i]]++] = i; }

    vector<unsigned char> isN(total, 0);
    vector<u64> T(total, 0);
    vector<long long> layerN(maxk + 1, 0), layerP(maxk + 1, 0), layerCritical(maxk + 1, 0), layerMaxWin(maxk + 1, 0);
    vector<u64> layerMaxT(maxk + 1, 0);
    u64 maxT = 0;
    for (size_t oi = 0; oi < total; oi++) {
        size_t i = order[oi];
        u64 S = all[i];
        int k = pop[i];
        vector<long long> children; children.reserve(P - k);
        for (int p = 0; p < P; p++) {
            if (S >> p & 1) continue;
            long long c = find(S | 1ULL << p);
            if (c >= 0) children.push_back(c);
        }
        u64 t;
        int wins = 0;
        for (long long c : children) if (!isN[c]) wins++;
        if (children.empty()) {
            isN[i] = 0; t = 0;
        } else if (wins > 0) {
            isN[i] = 1;
            u64 best = ~0ULL;
            for (long long c : children) {
                if (isN[c]) continue;
                u64 S2 = all[c];
                u64 sum = 0;
                for (int q = 0; q < P; q++) {
                    if (S2 >> q & 1) continue;
                    long long g = find(S2 | 1ULL << q);
                    if (g >= 0) sum += T[g];
                }
                best = min(best, sum);
            }
            t = 1 + best;
        } else {
            isN[i] = 0;
            t = 0;
            for (long long c : children) t += T[c];
        }
        T[i] = t;
        if (isN[i]) layerN[k]++; else layerP[k]++;
        if (isN[i] && wins == 1) layerCritical[k]++;
        layerMaxWin[k] = max(layerMaxWin[k], (long long)wins);
        layerMaxT[k] = max(layerMaxT[k], t);
        maxT = max(maxT, t);
    }
    printf("n=%d F=%lld safe_positions=%zu empty_is_N=%d T_empty=%llu maxT_any_position=%llu\n", n, F, total, (int)isN[0], T[0], maxT);
    printf("k: N P critical_N maxWin maxT\n");
    for (int k = 0; k <= maxk; k++) printf("  %d: %lld %lld %lld %lld %llu\n", k, layerN[k], layerP[k], layerCritical[k], layerMaxWin[k], layerMaxT[k]);
    return 0;
}
