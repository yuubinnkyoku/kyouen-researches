// pair_ref.cpp — orchestrator's reference implementation of the fixed-pairing static test (scratch).
//
// Setting: safe root stones S0 on B_n; M = perfect matching on the free points B_n \ S0; the opponent
// moves first from S0, the pairing player answers x with M(x).
//
// Lemma (static test).  The pairing strategy wins  <=>  there is no DANGER, where a danger is a forbidden
// 4-set T and a reply point y in T \ S0 such that, with x := M(y),
//     U := S0  U  (pairs(r) for r in T \ {y}, r <> x)        pairs(p) = {p, M(p)} for free p
// is safe and U + {x} is safe.   (When x in T this is S0 + pairs(a) + pairs(b), {a,b} = T \ {x,y}.)
//
// Modes:
//   ref n exh  cx cy        exhaustive census (DFS with pruning): counts zero-danger matchings for S0 = {(cx,cy)}
//                               (cx=cy=-1 means S0 = empty)
//   ref n self cx cy        lemma self-test: static vs literal criterion on ALL perfect matchings
//   ref n sample cx cy N seed   static vs literal on N random matchings
#include <bits/stdc++.h>
using namespace std;
using u32 = uint32_t;

static int n, P;
static vector<array<u32, 4>> quads;
static vector<uint64_t> qbits;
static vector<vector<u32>> through;        // indices of quads containing p
static vector<int> mate;
static vector<char> inS0;

static inline u32 qkey(u32 a, u32 b, u32 c, u32 d) { return a | (b << 7) | (c << 14) | (d << 21); }
static inline bool forb(u32 a, u32 b, u32 c, u32 d) {
    u32 v[4] = {a, b, c, d};
    sort(v, v + 4);
    u32 k = qkey(v[0], v[1], v[2], v[3]);
    return (qbits[k >> 6] >> (k & 63)) & 1ull;
}
static long long det4(const long long a[4][4]) {
    auto d3 = [](long long a11, long long a12, long long a13, long long a21, long long a22, long long a23,
                 long long a31, long long a32, long long a33) {
        return a11 * (a22 * a33 - a23 * a32) - a12 * (a21 * a33 - a23 * a31) + a13 * (a21 * a32 - a22 * a31);
    };
    long long s = 0, sign = 1;
    for (int j = 0; j < 4; j++) {
        long long m[3][3];
        for (int i = 1; i < 4; i++) {
            int jj = 0;
            for (int k = 0; k < 4; k++)
                if (k != j) m[i - 1][jj++] = a[i][k];
        }
        s += sign * a[0][j] * d3(m[0][0], m[0][1], m[0][2], m[1][0], m[1][1], m[1][2], m[2][0], m[2][1], m[2][2]);
        sign = -sign;
    }
    return s;
}
static void build() {
    P = n * n;
    quads.clear();
    vector<int> X(P), Y(P);
    for (int i = 0; i < P; i++) { X[i] = i % n; Y[i] = i / n; }
    for (u32 i = 0; i < (u32)P; i++)
        for (u32 j = i + 1; j < (u32)P; j++)
            for (u32 k = j + 1; k < (u32)P; k++)
                for (u32 l = k + 1; l < (u32)P; l++) {
                    long long M[4][4];
                    u32 idx[4] = {i, j, k, l};
                    for (int r = 0; r < 4; r++) {
                        long long x = X[idx[r]], y = Y[idx[r]];
                        M[r][0] = x * x + y * y; M[r][1] = x; M[r][2] = y; M[r][3] = 1;
                    }
                    if (det4(M) == 0) quads.push_back({i, j, k, l});
                }
    qbits.assign((size_t)1 << 22, 0ull);
    for (auto& q : quads) { u32 k = qkey(q[0], q[1], q[2], q[3]); qbits[k >> 6] |= 1ull << (k & 63); }
    through.assign(P, {});
    for (size_t t = 0; t < quads.size(); t++) for (int e = 0; e < 4; e++) through[quads[t][e]].push_back((u32)t);
}
static bool safeVec(const vector<u32>& v) {
    int m = (int)v.size();
    for (int i = 0; i < m; i++)
        for (int j = i + 1; j < m; j++)
            for (int k = j + 1; k < m; k++)
                for (int l = k + 1; l < m; l++)
                    if (forb(v[i], v[j], v[k], v[l])) return false;
    return true;
}
// returns 1 = danger, 0 = no danger, -1 = not yet determined
static int danger(u32 t, int yi) {
    const array<u32, 4>& T = quads[t];
    u32 y = T[yi];
    if (inS0[y] || mate[y] < 0) return -1;
    u32 x = (u32)mate[y];
    for (int i = 0; i < 4; i++) {
        u32 r = T[i];
        if (i == yi || r == x) continue;
        if (!inS0[r] && mate[r] < 0) return -1;
    }
    vector<u32> U;
    for (int i = 0; i < P; i++) if (inS0[i]) U.push_back((u32)i);
    for (int i = 0; i < 4; i++) {
        if (i == yi) continue;
        u32 r = T[i];
        if (r == x) continue;
        U.push_back(r);
        if (!inS0[r]) U.push_back((u32)mate[r]);
    }
    sort(U.begin(), U.end());
    U.erase(unique(U.begin(), U.end()), U.end());
    if (!safeVec(U)) return 0;
    U.push_back(x);
    sort(U.begin(), U.end());
    if (adjacent_find(U.begin(), U.end()) != U.end()) { fprintf(stderr, "ASSERT: x in U\n"); exit(1); }
    return safeVec(U) ? 1 : 0;
}
static long long energyDetermined() {  // number of dangers over all (T, yi)
    long long e = 0;
    for (size_t t = 0; t < quads.size(); t++)
        for (int yi = 0; yi < 4; yi++)
            if (danger((u32)t, yi) == 1) e++;
    return e;
}
static bool literalWin() {  // literal criterion; pairs fixed completely
    vector<u32> freePts;
    for (int i = 0; i < P; i++) if (!inS0[i]) freePts.push_back((u32)i);
    vector<u32> reps;
    for (u32 p : freePts) if (mate[p] > (int)p) reps.push_back(p);
    int m = (int)reps.size();
    for (int mask = 0; mask < (1 << m); mask++) {
        vector<u32> S;
        for (int i = 0; i < P; i++) if (inS0[i]) S.push_back((u32)i);
        for (int i = 0; i < m; i++)
            if (mask >> i & 1) { S.push_back(reps[i]); S.push_back((u32)mate[reps[i]]); }
        if (!safeVec(S)) continue;
        for (u32 x : freePts) {
            if (binary_search(S.begin(), S.end(), x)) continue;
            vector<u32> A = S; A.push_back(x);
            if (!safeVec(A)) continue;
            A.push_back((u32)mate[x]);
            if (!safeVec(A)) return false;
        }
    }
    return true;
}
static long long nodes = 0, found = 0;
static vector<vector<pair<int, int>>> sol;   // first (at most 64) zero-danger matchings found
static bool anyNewDanger(int x, int y);
static void dfs() {
    int x = -1;
    for (int i = 0; i < P; i++)
        if (!inS0[i] && mate[i] < 0) { x = i; break; }
    if (x < 0) {
        found++;
        if (sol.size() < 64) {
            vector<pair<int, int>> cur;
            for (int i = 0; i < P; i++) if (!inS0[i] && mate[i] > i) cur.push_back({i, mate[i]});
            sol.push_back(cur);
        }
        return;
    }
    for (int y = x + 1; y < P; y++)
        if (!inS0[y] && mate[y] < 0) {
            nodes++;
            mate[x] = y; mate[y] = x;
            if (!anyNewDanger(x, y)) dfs();
            mate[x] = -1; mate[y] = -1;
        }
}
static bool anyNewDanger(int x, int y) {
    for (int t = 0; t < 2; t++) {
        int p = t ? y : x;
        for (u32 qi : through[p])
            for (int yi = 0; yi < 4; yi++)
                if (danger(qi, yi) == 1) return true;
    }
    return false;
}
int main(int argc, char** argv) {
    n = atoi(argv[1]);
    string mode = argv[2];
    int cx = argc > 3 ? atoi(argv[3]) : -1, cy = argc > 4 ? atoi(argv[4]) : -1;
    build();
    inS0.assign(P, 0);
    if (cx >= 0) inS0[cy * n + cx] = 1;
    mate.assign(P, -1);
    vector<int> freePts;
    for (int i = 0; i < P; i++) if (!inS0[i]) freePts.push_back(i);
    printf("n=%d F=%zu |S0|=%zu free=%zu\n", n, quads.size(), count(inS0.begin(), inS0.end(), 1), freePts.size());
    auto t0 = chrono::steady_clock::now();
    if (mode == "exh") {
        dfs();
        double sec = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
        printf("exhaustive: nodes=%lld zero_danger_matchings=%lld seconds=%.2f\n", nodes, found, sec);
        // verify each recorded solution with the full determined-energy test and the literal test (n<=5)
        for (size_t i = 0; i < sol.size(); i++) {
            mate.assign(P, -1);
            for (auto& pr : sol[i]) { mate[pr.first] = pr.second; mate[pr.second] = pr.first; }
            printf("  solution energy=%lld literal_win=%d :", energyDetermined(), (n <= 5) ? (int)literalWin() : -1);
            for (auto& pr : sol[i]) printf(" (%d,%d)", pr.first, pr.second);
            printf("\n");
        }
    } else if (mode == "adhoc") {
        // depth-1 adaptive pairing check.  Opening stone (cx,cy) or none; for every opponent move x and
        // every reply r, exhaustively search zero-danger matchings of the remaining free points with root
        // S0 = {opening, x, r}.  x is "covered" if at least one r admits such a matching.
        int c = (cx >= 0) ? cy * n + cx : -1;
        int covered = 0, total = 0;
        for (int x = 0; x < P; x++) {
            if (x == c) continue;
            int nr = 0;
            for (int r = 0; r < P; r++) {
                if (r == c || r == x) continue;
                fill(inS0.begin(), inS0.end(), 0);
                if (c >= 0) inS0[c] = 1;
                inS0[x] = 1; inS0[r] = 1;
                vector<u32> R;
                for (int i = 0; i < P; i++) if (inS0[i]) R.push_back((u32)i);
                if (!safeVec(R)) continue;
                mate.assign(P, -1); nodes = 0; found = 0; sol.clear();
                dfs();
                if (found > 0) nr++;
            }
            total++;
            if (nr > 0) covered++;
            printf("  x=%d replies_with_zero_danger_matching=%d\n", x, nr);
        }
        printf("adhoc: n=%d opening=%d opponent_moves=%d covered=%d\n", n, c, total, covered);
    } else if (mode == "samplecount") {
        // print N random complete matchings (seeded) with their number of dangers, for cross-checking
        // against the independent Python implementation (scripts/py/xcheck_energy.py)
        int N = argc > 5 ? atoi(argv[5]) : 10;
        mt19937 rng(argc > 6 ? (unsigned)atoi(argv[6]) : 20261219u);
        vector<int> idx = freePts;
        for (int r = 0; r < N; r++) {
            shuffle(idx.begin(), idx.end(), rng);
            mate.assign(P, -1);
            for (size_t k = 0; k + 1 < idx.size(); k += 2) { mate[idx[k]] = idx[k + 1]; mate[idx[k + 1]] = idx[k]; }
            printf("n=%d seed=%u r=%d dangers=%lld pairs:", n, (unsigned)atoi(argv[6]), r, energyDetermined());
            for (size_t k = 0; k + 1 < idx.size(); k += 2) printf(" %d-%d", idx[k], idx[k + 1]);
            printf("\n");
        }
    } else if (mode == "self" || mode == "sample") {
        int N = argc > 5 ? atoi(argv[5]) : 100;
        mt19937 rng(argc > 6 ? (unsigned)atoi(argv[6]) : 12345u);
        long long agree = 0, total = 0, zero = 0, litwin = 0;
        auto test = [&]() {
            total++;
            bool s = (energyDetermined() == 0), l = literalWin();
            zero += s; litwin += l;
            if (s == l) agree++; else if (total - agree <= 5) fprintf(stderr, "MISMATCH static=%d literal=%d\n", (int)s, (int)l);
        };
        if (mode == "self") {
            // enumerate all perfect matchings of freePts by recursion
            vector<int> idx = freePts;
            function<void(int)> rec = [&](int k) {
                if (k == (int)idx.size()) { test(); return; }
                if (mate[idx[k]] >= 0) { rec(k + 1); return; }
                for (int j = k + 1; j < (int)idx.size(); j++)
                    if (mate[idx[j]] < 0) {
                        mate[idx[k]] = idx[j]; mate[idx[j]] = idx[k];
                        rec(k + 1);
                        mate[idx[k]] = -1; mate[idx[j]] = -1;
                    }
            };
            rec(0);
        } else {
            vector<int> idx = freePts;
            for (int r = 0; r < N; r++) {
                shuffle(idx.begin(), idx.end(), rng);
                mate.assign(P, -1);
                for (size_t k = 0; k + 1 < idx.size(); k += 2) { mate[idx[k]] = idx[k + 1]; mate[idx[k + 1]] = idx[k]; }
                test();
            }
        }
        double sec = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
        printf("%s: total=%lld agree=%lld static_zero=%lld literal_win=%lld seconds=%.2f\n", mode.c_str(), total, agree, zero, litwin, sec);
    }
}
