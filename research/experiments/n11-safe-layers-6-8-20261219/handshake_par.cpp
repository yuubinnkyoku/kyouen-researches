// handshake_par.cpp — orchestrator's parallel counter of safe k-subsets of B_n via the handshake identity
//     N_{k+1} = ( sum over safe k-sets S of L(S) ) / (k+1),    L(S) = #{ p not in S : S+{p} safe }.
// Same ordered DFS and 128-bit blocked board as layer_count_par.cpp, but the sets of size kmax are not
// enumerated: at depth kmax-1 the number of legal extensions L(S) = P - popcount(blocked) is accumulated.
// Direct counts are kept for the smaller layers, so the run cross-checks handshake against direct for
// layers 1..kmax and reports divisibility of every handshake sum.
//   usage: handshake_par <n> <kmax> <threads>      (reports N_0 .. N_kmax ; N_kmax comes from the handshake)
// Same ordered DFS as layer_count_ref.cpp (points in increasing index order, 128-bit "blocked" board
// maintained incrementally: blocked(S) = S | { p : {p,a,b,c} forbidden for some triple a<b<c in S }).
// The work is split by the two smallest points of a set (tasks (a,b), a<b); single-point sets and the
// empty set are counted directly.  Only the 4x4 determinant test on raw coordinates is used.
//   usage: layer_count_par <n> <kmax> <threads>
#include <bits/stdc++.h>
using namespace std;
typedef unsigned __int128 u128;

static int n, P, kmax;
static vector<vector<vector<u128>>> bad3;   // bad3[a][b][c] (a<b<c): bit p set iff {p,a,b,c} forbidden

static inline bool forbiddenQuad(int i, int j, int k, int l, const vector<int>& X, const vector<int>& Y) {
    long long M[4][4];
    int idx[4] = {i, j, k, l};
    for (int r = 0; r < 4; r++) {
        long long x = X[idx[r]], y = Y[idx[r]];
        M[r][0] = x * x + y * y; M[r][1] = x; M[r][2] = y; M[r][3] = 1;
    }
    long long det = 0, sign = 1;
    for (int c = 0; c < 4; c++) {          // expand along the first row
        long long m[3][3];
        for (int r = 1; r < 4; r++) {
            int cc = 0;
            for (int t = 0; t < 4; t++) if (t != c) m[r - 1][cc++] = M[r][t];
        }
        long long d3 = m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                     + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]);
        det += sign * M[0][c] * d3;
        sign = -sign;
    }
    return det == 0;
}

static inline int popcount128(u128 x) { return __builtin_popcountll((unsigned long long)x) + __builtin_popcountll((unsigned long long)(x >> 64)); }

struct Counter {
    vector<unsigned long long> layer;
    unsigned __int128 shake[64] = {};     // shake[k] = sum of L(S) over safe sets S with |S| = k (handshake numerator for N_{k+1})
    unsigned long long nodes = 0;
    vector<int> S;
    Counter(int kmax_) : layer(kmax_ + 1, 0) {}
    void dfs(int last, u128 blocked) {
        if ((int)S.size() == kmax) return;
        for (int p = last + 1; p < P; p++) {
            if ((blocked >> p) & 1) continue;
            nodes++;
            layer[S.size() + 1]++;

            S.push_back(p);
            u128 nb = blocked | ((u128)1 << p);
            for (int a = 0; a + 1 < (int)S.size(); a++)
                for (int b = a + 1; b + 1 < (int)S.size(); b++) nb |= bad3[S[a]][S[b]][p];
            // handshake: every legal extension of the new set S+p is counted here (S+p has size S.size()+1)
            shake[S.size()] += (unsigned __int128)(P - popcount128(nb));
            dfs(p, nb);
            S.pop_back();
        }
    }
};

int main(int argc, char** argv) {
    n = atoi(argv[1]); kmax = atoi(argv[2]);
    int threads = argc > 3 ? atoi(argv[3]) : thread::hardware_concurrency();
    P = n * n;
    vector<int> X(P), Y(P);
    for (int i = 0; i < P; i++) { X[i] = i % n; Y[i] = i / n; }
    bad3.assign(P, vector<vector<u128>>(P, vector<u128>(P, 0)));
    for (int a = 0; a < P; a++)
        for (int b = a + 1; b < P; b++)
            for (int c = b + 1; c < P; c++) {
                u128 m = 0;
                for (int p = 0; p < P; p++) {
                    if (p == a || p == b || p == c) continue;
                    if (forbiddenQuad(a, b, c, p, X, Y)) m |= (u128)1 << p;
                }
                bad3[a][b][c] = m;
                bad3[a][c][b] = m; bad3[b][a][c] = m; bad3[b][c][a] = m; bad3[c][a][b] = m; bad3[c][b][a] = m;
            }
    vector<pair<int, int>> tasks;
    for (int a = 0; a < P; a++)
        for (int b = a + 1; b < P; b++) tasks.push_back({a, b});
    auto t0 = chrono::steady_clock::now();
    atomic<size_t> next(0);
    vector<Counter> res(threads, Counter(kmax));
    vector<thread> ths;
    for (int t = 0; t < threads; t++) {
        ths.emplace_back([&, t]() {
            Counter& c = res[t];
            size_t i;
            while ((i = next.fetch_add(1, memory_order_relaxed)) < tasks.size()) {
                int a = tasks[i].first, b = tasks[i].second;
                if (kmax < 2) continue;
                c.nodes++; c.layer[2]++;                       // the 2-set {a,b} itself is always safe
                c.S = {a, b};
                // handshake numerators for the layers below 2: L(empty) = P, L({a}) = P - |bad-free| computed from bad3 is 0 triples -> all points free
                c.shake[0] += (unsigned __int128)P;           // each task contributes once per ... corrected below (see merge)
                u128 nb0 = ((u128)1 << a) | ((u128)1 << b);
                c.shake[2] += (unsigned __int128)(P - popcount128(nb0));
                c.dfs(b, nb0);                                // dfs counts every safe superset with > 2 points
            }
        });
    }
    for (auto& th : ths) th.join();
    double sec = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    vector<unsigned long long> layer(kmax + 1, 0);
    unsigned __int128 shake[64] = {};
    unsigned long long nodes = kmax >= 1 ? 1 + (unsigned long long)P : 1;   // empty set and the single-point sets
    if (kmax >= 1) { layer[0] = 1; layer[1] = (unsigned long long)P; }
    for (auto& c : res) { nodes += c.nodes; for (int k = 0; k <= kmax; k++) layer[k] += c.layer[k]; for (int k = 0; k < 64; k++) shake[k] += c.shake[k]; }
    // the root contributions of the tasks: each task added P to shake[0] (once per task) -> replace by the single empty set;
    // L({a}) for every point a: no triples yet, so every other point is legal: L({a}) = P - 1
    shake[0] = (unsigned __int128)P;
    shake[1] = (unsigned __int128)P * (P - 1);
    for (int k = 0; k + 1 <= kmax; k++) {          // handshake N_{k+1} against the direct count, layer by layer
        if (shake[k] % (k + 1)) { printf("FAIL: handshake sum of layer %d not divisible by %d\n", k, k + 1); return 1; }
        unsigned long long v = (unsigned long long)(shake[k] / (k + 1));
        if (v != layer[k + 1]) { printf("FAIL: handshake N_%d = %llu but direct count %llu\n", k + 1, v, layer[k + 1]); return 1; }
    }
    if (shake[kmax] % (kmax + 1)) { printf("FAIL: handshake sum of layer %d not divisible by %d\n", kmax, kmax + 1); return 1; }
    unsigned long long Nnext = (unsigned long long)(shake[kmax] / (kmax + 1));
    printf("n=%d kmax=%d threads=%d nodes=%llu seconds=%.2f\n", n, kmax, threads, nodes, sec);
    unsigned long long tot = 0;
    for (int k = 0; k <= kmax; k++) { printf("layer %d: %llu\n", k, layer[k]); tot += layer[k]; }
    printf("sum(0..%d) = %llu\n", kmax, tot);
    printf("handshake N_%d = %llu   (direct count of layers 1..%d equals the handshake values; all sums divisible)\n", kmax + 1, Nnext, kmax);
}
