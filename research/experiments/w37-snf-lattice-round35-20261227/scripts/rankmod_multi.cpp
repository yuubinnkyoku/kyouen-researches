// Exact Gaussian rank over F_q for q prime < 2^63 using unsigned __int128 products.
// usage: rankmod_multi matrix.txt q1 q2 ...
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using u64 = unsigned long long;
using u128 = unsigned __int128;
static u64 mulmod(u64 a, u64 b, u64 q) { return (u64)((u128)a * b % q); }
static u64 powmod(u64 a, u64 e, u64 q) {
    u64 r = 1;
    while (e) {
        if (e & 1) r = mulmod(r, a, q);
        a = mulmod(a, a, q);
        e >>= 1;
    }
    return r;
}
int main(int argc, char** argv) {
    if (argc < 3) { cerr << "usage: rankmod_multi matrix.txt q1 ...\n"; return 2; }
    ifstream f(argv[1]);
    vector<vector<long long>> raw;
    string line;
    while (getline(f, line)) {
        if (line.empty()) continue;
        istringstream ss(line);
        vector<long long> row; long long x;
        while (ss >> x) row.push_back(x);
        if (!row.empty()) raw.push_back(move(row));
    }
    int R = (int)raw.size(), C = (int)raw[0].size();
    for (int arg = 2; arg < argc; arg++) {
        u64 q = stoull(argv[arg]);
        vector<vector<u64>> a(R, vector<u64>(C));
        for (int i = 0; i < R; i++) for (int j = 0; j < C; j++) {
            long long v = raw[i][j] % (long long)q;
            if (v < 0) v += (long long)q;
            a[i][j] = (u64)v;
        }
        int r = 0;
        for (int c = 0; c < C && r < R; c++) {
            int piv = -1;
            for (int i = r; i < R; i++) if (a[i][c]) { piv = i; break; }
            if (piv < 0) continue;
            if (piv != r) swap(a[r], a[piv]);
            // q is prime: Fermat inverse
            u64 inv;
            if (q == 2) inv = 1; else inv = powmod(a[r][c], q - 2, q);
            for (int i = r + 1; i < R; i++) if (a[i][c]) {
                u64 fac = mulmod(a[i][c], inv, q);
                for (int j = c; j < C; j++) {
                    u64 sub = mulmod(fac, a[r][j], q);
                    u64 v = a[i][j];
                    a[i][j] = (v >= sub) ? (v - sub) : (v + q - sub);
                }
            }
            r++;
        }
        cout << q << " " << r << " " << C << "\n";
        cerr << "q=" << q << " rank=" << r << " elapsed? done\n";
    }
    return 0;
}
