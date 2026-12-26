// Exact Bareiss determinant via GMP (task-66): det_tool.exe matrix.txt -> prints det
#include <gmpxx.h>
#include <algorithm>
#include <chrono>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using Clock = chrono::steady_clock;

int main(int argc, char** argv) {
    if (argc < 2) { cerr << "usage: det_tool matrix.txt\n"; return 1; }
    auto t0 = Clock::now();
    ifstream f(argv[1]);
    vector<vector<mpz_class>> A;
    string line;
    while (getline(f, line)) {
        if (line.empty()) continue;
        istringstream ss(line);
        vector<mpz_class> row; mpz_class x;
        while (ss >> x) row.push_back(x);
        if (!row.empty()) A.push_back(move(row));
    }
    int n = (int)A.size();
    if (n == 0 || (int)A[0].size() != n) { cerr << "not square\n"; return 2; }
    int sign = 1;
    mpz_class prev = 1;
    for (int k = 0; k < n - 1; k++) {
        if (A[k][k] == 0) {
            int piv = -1;
            for (int i = k + 1; i < n; i++) if (A[i][k] != 0) { piv = i; break; }
            if (piv < 0) { cout << "0\n"; cerr << "singular k=" << k << "\n"; return 0; }
            swap(A[k], A[piv]); sign = -sign;
        }
        mpz_class pivot = A[k][k];
        for (int i = k + 1; i < n; i++) {
            mpz_class aik = A[i][k];
            for (int j = k + 1; j < n; j++) {
                mpz_class v = A[i][j] * pivot - aik * A[k][j];
                mpz_class q;
                mpz_divexact(q.get_mpz_t(), v.get_mpz_t(), prev.get_mpz_t());
                A[i][j] = q;
            }
            A[i][k] = 0;
        }
        prev = pivot;
        if (k % 20 == 0 || k == n - 2)
            cerr << "k=" << k << " elapsed=" << chrono::duration<double>(Clock::now() - t0).count() << " digits=" << mpz_sizeinbase(A[k + 1][k + 1].get_mpz_t(), 10) << "\n";
    }
    mpz_class det = A[n - 1][n - 1];
    if (sign < 0) det = -det;
    cout << det << "\n";
    cerr << "det digits=" << (det == 0 ? 0 : (long)mpz_sizeinbase(det.get_mpz_t(), 10)) << " elapsed=" << chrono::duration<double>(Clock::now() - t0).count() << "\n";
    return 0;
}
