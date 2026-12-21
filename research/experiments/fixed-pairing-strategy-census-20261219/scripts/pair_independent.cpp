// pair_independent.cpp — count perfect matchings of B_n (minus a root stone) in which NO two matched pairs
// have a forbidden union (i.e. no forbidden 4-set {a, M(a), b, M(b)}).  Such "pair-independent" matchings are
// a NECESSARY condition for a zero-danger (winning) fixed pairing: if {a, M(a), b, M(b)} is forbidden, the
// opponent plays b, gets the forced M(b), then plays a, and the reply M(a) is illegal.
// Exhaustive DFS (smallest unmatched point first) with pruning as soon as a new pair completes a forbidden
// set with an existing pair.  usage: pair_independent <n> <cx> <cy>   (cx = cy = -1: no root stone)
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
static int n, P;
static vector<int> X, Y;
static inline bool forb(int i, int j, int k, int l) {
    long long M[4][4];
    int idx[4] = {i, j, k, l};
    for (int r = 0; r < 4; r++) {
        long long x = X[idx[r]], y = Y[idx[r]];
        M[r][0] = x * x + y * y; M[r][1] = x; M[r][2] = y; M[r][3] = 1;
    }
    long long det = 0, sign = 1;
    for (int c = 0; c < 4; c++) {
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
static vector<int> mate, inS0;
static long long nodes = 0, found = 0;
static void dfs() {
    int x = -1;
    for (int i = 0; i < P; i++) if (!inS0[i] && mate[i] < 0) { x = i; break; }
    if (x < 0) { found++; return; }
    for (int y = x + 1; y < P; y++) {
        if (inS0[y] || mate[y] >= 0) continue;
        nodes++;
        bool bad = false;
        for (int a = 0; a < P && !bad; a++)
            if (mate[a] > a) { bad = forb(x, y, a, mate[a]); }
        if (!bad) {
            mate[x] = y; mate[y] = x;
            dfs();
            mate[x] = -1; mate[y] = -1;
        }
    }
}
int main(int argc, char** argv) {
    n = atoi(argv[1]);
    int cx = argc > 2 ? atoi(argv[2]) : -1, cy = argc > 3 ? atoi(argv[3]) : -1;
    P = n * n; X.resize(P); Y.resize(P);
    for (int i = 0; i < P; i++) { X[i] = i % n; Y[i] = i / n; }
    inS0.assign(P, 0);
    if (cx >= 0) inS0[cy * n + cx] = 1;
    mate.assign(P, -1);
    auto t0 = chrono::steady_clock::now();
    dfs();
    double sec = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    printf("n=%d root=(%d,%d) pair-independent perfect matchings=%lld nodes=%lld seconds=%.2f\n", n, cx, cy, found, nodes, sec);
}
