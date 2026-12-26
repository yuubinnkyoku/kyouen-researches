// Exact integer lattice tools (task-66, scratch): row HNF with GMP, SNF invariants.
#include <gmpxx.h>
#include <algorithm>
#include <chrono>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using Matrix = vector<vector<mpz_class>>;
using Clock = chrono::steady_clock;

static double secs(Clock::time_point t0) {
    return chrono::duration<double>(Clock::now() - t0).count();
}

static Matrix read_matrix(const string& path) {
    ifstream f(path);
    Matrix M;
    string line;
    while (getline(f, line)) {
        if (line.empty()) continue;
        istringstream ss(line);
        vector<mpz_class> row;
        mpz_class x;
        while (ss >> x) row.push_back(x);
        if (!row.empty()) M.push_back(move(row));
    }
    return M;
}

static void write_matrix(const string& path, const Matrix& M, int maxrows = -1) {
    ofstream f(path);
    int R = (maxrows < 0) ? (int)M.size() : min(maxrows, (int)M.size());
    for (int i = 0; i < R; i++) {
        for (size_t j = 0; j < M[i].size(); j++) {
            if (j) f << ' ';
            f << M[i][j];
        }
        f << '\n';
    }
}

static void egcd(const mpz_class& a, const mpz_class& b, mpz_class& g, mpz_class& u, mpz_class& v) {
    mpz_t aa, bb, gg, uu, vv;
    mpz_inits(aa, bb, gg, uu, vv, NULL);
    mpz_set(aa, a.get_mpz_t());
    mpz_set(bb, b.get_mpz_t());
    mpz_gcdext(gg, uu, vv, aa, bb);
    g = mpz_class(gg);
    u = mpz_class(uu);
    v = mpz_class(vv);
    mpz_clears(aa, bb, gg, uu, vv, NULL);
}

// Row Hermite-style echelon basis: unimodular row ops only.
static int row_hnf(Matrix& M, Clock::time_point t0) {
    int R = (int)M.size(), C = (int)M[0].size();
    int r = 0;
    for (int c = 0; c < C && r < R; c++) {
        int piv = -1;
        for (int i = r; i < R; i++) if (M[i][c] != 0) { piv = i; break; }
        if (piv < 0) continue;
        if (piv != r) swap(M[r], M[piv]);
        // Euclidean reduction of entries below pivot in column c
        for (int i = r + 1; i < R; i++) {
            while (M[i][c] != 0) {
                mpz_class a = M[r][c], b = M[i][c];
                mpz_class q = b / a; // trunc toward zero
                if (q == 0) {
                    swap(M[r], M[i]);
                } else {
                    // row_i -= q * row_r from col c onward
                    for (int j = c; j < C; j++) M[i][j] -= q * M[r][j];
                    // safeguard tiny: if no progress due to weird sign, swap
                    if (M[i][c] == b && M[r][c] == a) swap(M[r], M[i]);
                }
            }
        }
        if (M[r][c] < 0) {
            for (int j = c; j < C; j++) M[r][j] = -M[r][j];
        }
        // reduce entries above pivot into [0, pivot)
        for (int i = 0; i < r; i++) {
            if (M[i][c] == 0) continue;
            mpz_class q;
            mpz_fdiv_q(q.get_mpz_t(), M[i][c].get_mpz_t(), M[r][c].get_mpz_t());
            if (q != 0)
                for (int j = c; j < C; j++) M[i][j] -= q * M[r][j];
        }
        r++;
        cerr << "row_hnf pivot " << r << " col " << c << " pivot=" << M[r - 1][c] << " elapsed=" << secs(t0) << "\n";
    }
    cerr << "row_hnf rank=" << r << " elapsed=" << secs(t0) << "\n";
    return r;
}

// Smith normal form diagonal invariants (no transforms).
static vector<mpz_class> snf_invariants(Matrix A, Clock::time_point t0) {
    int m = (int)A.size(), n = (int)A[0].size();
    int k = 0;
    vector<mpz_class> invs;
    while (k < m && k < n) {
        int pi = -1, pj = -1;
        for (int i = k; i < m && pi < 0; i++)
            for (int j = k; j < n; j++)
                if (A[i][j] != 0) { pi = i; pj = j; break; }
        if (pi < 0) break;
        if (pi != k) swap(A[k], A[pi]);
        if (pj != k) for (int i = k; i < m; i++) swap(A[i][k], A[i][pj]);
        bool changed = true;
        while (true) {
            // clear column k below row k using row gcd transforms
            for (int i = k + 1; i < m; i++) {
                if (A[i][k] == 0) continue;
                mpz_class a = A[k][k], b = A[i][k];
                if (b == 0) continue;
                mpz_class g, u, v;
                egcd(a, b, g, u, v);
                // new row_k = u*old_k + v*old_i ; new row_i = (-b/g)*old_k + (a/g)*old_i
                vector<mpz_class> rk(n), ri(n);
                for (int j = k; j < n; j++) rk[j] = A[k][j];
                for (int j = k; j < n; j++) ri[j] = A[i][j];
                mpz_class c1 = -(b / g), c2 = a / g;
                for (int j = k; j < n; j++) {
                    A[k][j] = u * rk[j] + v * ri[j];
                    A[i][j] = c1 * rk[j] + c2 * ri[j];
                }
            }
            // clear row k right of col k using column gcd transforms
            for (int j = k + 1; j < n; j++) {
                if (A[k][j] == 0) continue;
                mpz_class a = A[k][k], b = A[k][j];
                mpz_class g, u, v;
                egcd(a, b, g, u, v);
                vector<mpz_class> ck(m), cj(m);
                for (int i = k; i < m; i++) ck[i] = A[i][k];
                for (int i = k; i < m; i++) cj[i] = A[i][j];
                mpz_class c1 = -(b / g), c2 = a / g;
                for (int i = k; i < m; i++) {
                    A[i][k] = u * ck[i] + v * cj[i];
                    A[i][j] = c1 * ck[i] + c2 * cj[i];
                }
            }
            bool colclear = true, rowclear = true;
            for (int i = k + 1; i < m; i++) if (A[i][k] != 0) { colclear = false; break; }
            for (int j = k + 1; j < n; j++) if (A[k][j] != 0) { rowclear = false; break; }
            if (colclear && rowclear) break;
        }
        if (A[k][k] < 0) A[k][k] = -A[k][k];
        mpz_class piv = A[k][k];
        // if pivot does not divide some entry in remaining submatrix, add that row to row k and repeat
        int badi = -1;
        for (int i = k + 1; i < m && badi < 0; i++)
            for (int j = k + 1; j < n; j++)
                if (A[i][j] % piv != 0) { badi = i; break; }
        if (badi >= 0) {
            for (int j = k; j < n; j++) A[k][j] += A[badi][j];
            continue;
        }
        invs.push_back(piv);
        cerr << "snf k=" << k << " d=" << piv << " elapsed=" << secs(t0) << "\n";
        k++;
    }
    return invs;
}

int main(int argc, char** argv) {
    if (argc < 2) { cerr << "usage: tool hnf|snf in out\n"; return 1; }
    string mode = argv[1];
    auto t0 = Clock::now();
    if (mode == "hnf") {
        Matrix M = read_matrix(argv[2]);
        int r = row_hnf(M, t0);
        Matrix B(M.begin(), M.begin() + r);
        write_matrix(argv[3], B);
        cerr << "wrote " << argv[3] << " rows=" << r << "\n";
    } else if (mode == "snf") {
        Matrix M = read_matrix(argv[2]);
        auto invs = snf_invariants(M, t0);
        ofstream f(argv[3]);
        for (auto& d : invs) f << d << '\n';
        cerr << "wrote " << invs.size() << " invariants to " << argv[3] << "\n";
    } else if (mode == "rankmod") {
        // rank mod p of matrix given in argv[2], p argv[3]
        Matrix M = read_matrix(argv[2]);
        int64_t p = stoll(argv[3]);
        int R = (int)M.size(), C = (int)M[0].size();
        vector<vector<int64_t>> a(R, vector<int64_t>(C));
        for (int i = 0; i < R; i++) for (int j = 0; j < C; j++) {
            int64_t raw = (int64_t)M[i][j].get_si(); int64_t v = raw < 0 ? raw + p : raw; a[i][j] = v;
        }
        int r = 0;
        for (int c = 0; c < C && r < R; c++) {
            int piv = -1; for (int i = r; i < R; i++) if (a[i][c]) { piv = i; break; }
            if (piv < 0) continue;
            swap(a[r], a[piv]);
            // modular inverse via pow
            int64_t inv = 1, e = p - 2, base = a[r][c];
            while (e) { if (e & 1) inv = (int64_t)((__int128)inv * base % p); base = (int64_t)((__int128)base * base % p); e >>= 1; }
            for (int i = r + 1; i < R; i++) if (a[i][c]) {
                int64_t f = (int64_t)((__int128)a[i][c] * inv % p);
                for (int j = c; j < C; j++) {
                    int64_t v = a[i][j] - (int64_t)((__int128)f * a[r][j] % p);
                    if (v < 0) v += p;
                    a[i][j] = v;
                }
            }
            r++;
        }
        cout << r << "\n";
    }
    return 0;
}
