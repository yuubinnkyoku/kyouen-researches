// quad_pairs.cpp — check the "every pair of points lies in a common forbidden 4-set" lemma on B_n.
// For each n, enumerate all forbidden 4-subsets (4x4 determinant of rows [x^2+y^2, x, y, 1]) and mark
// every point pair they contain. Report the number of pairs covered by no forbidden 4-set (lemma: 0 for n >= 2).
#include <bits/stdc++.h>
using namespace std;
typedef unsigned __int128 u128;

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
    for (int ai = 1; ai < argc; ai++) {
        int n = atoi(argv[ai]), P = n * n;
        vector<int> X(P), Y(P);
        for (int i = 0; i < P; i++) { X[i] = i % n; Y[i] = i / n; }
        vector<vector<u128>> cov(P, vector<u128>(P, 0));
        long long quads = 0;
        for (int i = 0; i < P; i++) for (int j = i + 1; j < P; j++) for (int k = j + 1; k < P; k++) for (int l = k + 1; l < P; l++) {
            long long M[4][4];
            int idx[4] = {i, j, k, l};
            for (int r = 0; r < 4; r++) {
                long long x = X[idx[r]], y = Y[idx[r]];
                M[r][0] = x * x + y * y; M[r][1] = x; M[r][2] = y; M[r][3] = 1;
            }
            if (det4(M) != 0) continue;
            quads++;
            for (int a = 0; a < 4; a++) for (int b = a + 1; b < 4; b++) {
                cov[idx[a]][idx[b]] |= (u128)1;
            }
        }
        long long pairs = 0, uncovered = 0;
        for (int i = 0; i < P; i++) for (int j = i + 1; j < P; j++) { pairs++; if (!cov[i][j]) uncovered++; }
        printf("n=%d forbidden_quads=%lld point_pairs=%lld pairs_in_no_forbidden_quad=%lld\n", n, quads, pairs, uncovered);
    }
}
