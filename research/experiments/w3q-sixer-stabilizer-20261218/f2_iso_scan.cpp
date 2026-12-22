// f2_iso_scan.cpp -- enumerate all 2^20 cubic forms over F_2 and find the smooth ones.
//
// A form c (20 coefficients in census.MONO order, bit j = coefficient of MONO[j])
// defines a cubic surface over F_2.  We compute #X(F_{2^k}) for k=1..4 (projective
// zeros over F_2, F_4, F_8, F_16) and the trace vector
//     t_k = (#X(F_{2^k}) - 1 - 2^{2k}) / 2^k.
// If (t1,t2,t3,t4) is not one of the 25 W(E6) class keys (output/f2_class_keys.txt)
// the form is not a smooth surface (K2591, K2900).
//
// CAUTION: the count-key match alone is NOT a smoothness test: singular forms can
// mimic a class key (K2900's 8 "inconsistent" partial-smooth forms, and ~48% of
// all forms match a key vs 30.8% smooth; measured 2026-12-22).  So for every
// candidate we test whether the four partial derivatives have a common projective
// zero over F_2, F_4, F_8, F_16 (in characteristic 2, sum x_i d_i F = 3F = F, so a
// common zero of the partials is a singular point of X).  Forms with a singular
// point over one of these fields are rejected.  Forms that pass are the "smooth
// up to F_16" set; its cardinality is compared with the exact-formula value
// 322,560 = |GL4(F2)| * 2^4 (K2912).
//
// Field arithmetic: addition is XOR (polynomial basis); multiplication tables are
// built from irreducible polynomials x^2+x+1, x^3+x+1, x^4+x+1 for F_4, F_8, F_16.
// The point count of a form over F_{2^k} does not depend on the chosen irreducible
// polynomial, so any irreducible polynomial is fine.
//
// Fast evaluation: for each point p and each of the five functions
// (F, dF/dx0, ..., dF/dx3) we precompute a 20-bit-weight table split into two
// 10-bit halves: value = lo[c & 1023] ^ hi[c >> 10].
//
// Build (from this directory, in a shell with g++):
//     g++ -O3 -std=c++17 f2_iso_scan.cpp -o f2_iso_scan.exe
//     ./f2_iso_scan.exe
// Outputs:
//     output/f2_smooth_forms.txt     "form short_label" per smooth form
//     output/f2_iso_scan_stats.txt   key=value statistics
//
#include <bits/stdc++.h>
using namespace std;

static const int NM = 20;
static const int MONO[NM][4] = {
    {0, 0, 0, 3}, {0, 0, 1, 2}, {0, 0, 2, 1}, {0, 0, 3, 0},
    {0, 1, 0, 2}, {0, 1, 1, 1}, {0, 1, 2, 0},
    {0, 2, 0, 1}, {0, 2, 1, 0}, {0, 3, 0, 0},
    {1, 0, 0, 2}, {1, 0, 1, 1}, {1, 0, 2, 0},
    {1, 1, 0, 1}, {1, 1, 1, 0}, {1, 2, 0, 0},
    {2, 0, 0, 1}, {2, 0, 1, 0}, {2, 1, 0, 0}, {3, 0, 0, 0}};

struct GF {
    int k, q;
    uint8_t mul[16][16];
    uint8_t inv[16];
};

static GF make_gf(int k) {
    GF F;
    F.k = k;
    F.q = 1 << k;
    memset(F.mul, 0, sizeof(F.mul));
    memset(F.inv, 0, sizeof(F.inv));
    if (k == 1) {
        for (int a = 0; a < 2; a++)
            for (int b = 0; b < 2; b++) F.mul[a][b] = (uint8_t)(a & b);
        F.inv[1] = 1;
        return F;
    }
    unsigned poly = (k == 2) ? 0x7u : (k == 3 ? 0xBu : 0x13u);  // x^k + ... + 1
    for (int a = 0; a < F.q; a++) {
        for (int b = 0; b < F.q; b++) {
            unsigned r = 0;
            for (int i = 0; i < k; i++)
                if ((b >> i) & 1) r ^= (unsigned)a << i;
            for (int d = 2 * k - 2; d >= k; d--)
                if ((r >> d) & 1) r ^= poly << (d - k);
            F.mul[a][b] = (uint8_t)(r & (F.q - 1));
        }
    }
    for (int a = 1; a < F.q; a++)
        for (int b = 1; b < F.q; b++)
            if (F.mul[a][b] == 1) F.inv[a] = (uint8_t)b;
    return F;
}

struct Level {
    int k, q, P;
    GF F;
    vector<array<uint8_t, 4>> pts;
    // (p*5 + fn)*1024 + t, fn 0..3 = partials, fn 4 = F
    vector<uint8_t> lo, hi;

    void build() {
        F = make_gf(k);
        q = F.q;
        pts.clear();
        // normalized projective points: first nonzero coordinate = 1
        for (int b = 0; b < q; b++)
            for (int c = 0; c < q; c++)
                for (int d = 0; d < q; d++) pts.push_back({1, (uint8_t)b, (uint8_t)c, (uint8_t)d});
        for (int c = 0; c < q; c++)
            for (int d = 0; d < q; d++) pts.push_back({0, 1, (uint8_t)c, (uint8_t)d});
        for (int d = 0; d < q; d++) pts.push_back({0, 0, 1, (uint8_t)d});
        pts.push_back({0, 0, 0, 1});
        P = (int)pts.size();
        assert(P == q * q * q + q * q + q + 1);
        lo.assign((size_t)P * 5 * 1024, 0);
        hi.assign((size_t)P * 5 * 1024, 0);
        uint8_t pw[4][4];
        for (int p = 0; p < P; p++) {
            const auto &pt = pts[p];
            for (int i = 0; i < 4; i++) {
                pw[i][0] = 1;
                for (int e = 1; e <= 3; e++) pw[i][e] = F.mul[pw[i][e - 1]][pt[i]];
            }
            uint8_t w[5][20];
            memset(w, 0, sizeof(w));
            for (int j = 0; j < NM; j++) {
                int e[4] = {MONO[j][0], MONO[j][1], MONO[j][2], MONO[j][3]};
                uint8_t prod = 1;
                for (int i = 0; i < 4; i++) prod = F.mul[prod][pw[i][e[i]]];
                w[4][j] = prod;  // F value
                for (int i = 0; i < 4; i++) {
                    if (e[i] & 1) {
                        // e_i in {1,3}: d/dx_i = (e_i mod 2) x_i^{e_i-1} * prod_{k!=i} x_k^{e_k}
                        uint8_t v = pw[i][e[i] - 1];
                        for (int t = 0; t < 4; t++)
                            if (t != i) v = F.mul[v][pw[t][e[t]]];
                        w[i][j] = v;
                    }
                }
            }
            for (int fn = 0; fn < 5; fn++) {
                size_t base = ((size_t)p * 5 + fn) * 1024;
                uint8_t *L = &lo[base], *H = &hi[base];
                L[0] = 0;
                H[0] = 0;
                for (int t = 1; t < 1024; t++) {
                    int b = __builtin_ctz(t);
                    L[t] = L[t ^ (1 << b)] ^ w[fn][b];
                    H[t] = H[t ^ (1 << b)] ^ w[fn][10 + b];
                }
            }
        }
    }

    inline uint8_t evalF(int p, uint32_t c) const {
        size_t base = ((size_t)p * 5 + 4) * 1024;
        return lo[base + (c & 1023)] ^ hi[base + (c >> 10)];
    }

    // a common projective zero of the four partials over this field?
    bool has_singular(uint32_t c) const {
        uint32_t c0 = c & 1023, c1 = c >> 10;
        for (int p = 0; p < P; p++) {
            size_t base = (size_t)p * 5 * 1024;
            if ((lo[base + c0] ^ hi[base + c1]) == 0 &&
                (lo[base + 1024 + c0] ^ hi[base + 1024 + c1]) == 0 &&
                (lo[base + 2048 + c0] ^ hi[base + 2048 + c1]) == 0 &&
                (lo[base + 3072 + c0] ^ hi[base + 3072 + c1]) == 0)
                return true;
        }
        return false;
    }
};

static int count_zero(const Level &T, uint32_t c) {
    int n = 0;
    uint32_t c0 = c & 1023, c1 = c >> 10;
    for (int p = 0; p < T.P; p++) {
        size_t base = ((size_t)p * 5 + 4) * 1024;
        if ((T.lo[base + c0] ^ T.hi[base + c1]) == 0) n++;
    }
    return n;
}

static long long enc4(int t1, int t2, int t3, int t4) {
    return (((long long)(t1 + 8) * 20 + (t2 + 8)) * 20 + (t3 + 8)) * 20 + (t4 + 8);
}

int main(int argc, char **argv) {
    string here = ".";
    if (argc > 1) here = argv[1];
    string outf = here + "/output/f2_class_keys.txt";
    ifstream kin(outf);
    if (!kin) {
        cerr << "cannot open " << outf << "\n";
        return 1;
    }
    struct Key {
        int t[4];
        string label;
    };
    vector<Key> keys;
    string line;
    while (getline(kin, line)) {
        if (line.empty()) continue;
        istringstream ss(line);
        Key k;
        ss >> k.t[0] >> k.t[1] >> k.t[2] >> k.t[3] >> k.label;
        keys.push_back(k);
    }
    assert(keys.size() == 25);

    set<int> ok1;
    set<pair<int, int>> ok2;
    set<array<int, 3>> ok3;
    map<long long, string> keymap;
    for (auto &k : keys) {
        ok1.insert(k.t[0]);
        ok2.insert({k.t[0], k.t[1]});
        ok3.insert({k.t[0], k.t[1], k.t[2]});
        keymap[enc4(k.t[0], k.t[1], k.t[2], k.t[3])] = k.label;
    }

    cerr << "building tables..." << endl;
    vector<Level> lev(5);
    for (int k = 1; k <= 4; k++) {
        lev[k].k = k;
        lev[k].build();
        cerr << "  F_" << (1 << k) << ": " << lev[k].P << " points" << endl;
    }

    const uint32_t LIMIT = 1u << 20;
    map<string, int> cand_cls, smooth_cls;
    long long candidates = 0, smooth = 0;
    long long sing_lvl[5] = {0, 0, 0, 0, 0};
    vector<pair<uint32_t, string>> smooth_list;
    smooth_list.reserve(330000);

    cerr << "scanning " << LIMIT << " forms..." << endl;
    for (uint32_t c = 1; c < LIMIT; c++) {
        int N2 = count_zero(lev[1], c);
        if ((N2 - 5) % 2) continue;
        int t1 = (N2 - 5) / 2;
        if (!ok1.count(t1)) continue;
        int N4 = count_zero(lev[2], c);
        if ((N4 - 17) % 4) continue;
        int t2 = (N4 - 17) / 4;
        if (!ok2.count({t1, t2})) continue;
        int N8 = count_zero(lev[3], c);
        if ((N8 - 65) % 8) continue;
        int t3 = (N8 - 65) / 8;
        if (!ok3.count({t1, t2, t3})) continue;
        int N16 = count_zero(lev[4], c);
        if ((N16 - 257) % 16) continue;
        int t4 = (N16 - 257) / 16;
        auto it = keymap.find(enc4(t1, t2, t3, t4));
        if (it == keymap.end()) continue;
        candidates++;
        cand_cls[it->second]++;
        int lvl = 0;
        if (lev[1].has_singular(c)) lvl = 1;
        else if (lev[2].has_singular(c)) lvl = 2;
        else if (lev[3].has_singular(c)) lvl = 3;
        else if (lev[4].has_singular(c)) lvl = 4;
        if (lvl) {
            sing_lvl[lvl]++;
            continue;
        }
        smooth++;
        smooth_cls[it->second]++;
        smooth_list.push_back({c, it->second});
    }

    cerr << "candidates " << candidates << " smooth " << smooth << endl;

    ofstream so(here + "/output/f2_smooth_forms.txt");
    for (auto &pr : smooth_list) so << pr.first << " " << pr.second << "\n";
    so.close();

    ofstream st(here + "/output/f2_iso_scan_stats.txt");
    st << "total_forms " << (LIMIT - 1) << "\n";
    st << "candidates " << candidates << "\n";
    st << "smooth " << smooth << "\n";
    for (int k = 1; k <= 4; k++) st << "singular_at_F" << (1 << k) << " " << sing_lvl[k] << "\n";
    st << "singular_total " << (candidates - smooth) << "\n";
    for (auto &k : keys) {
        st << "cand_" << k.label << " " << cand_cls[k.label] << "\n";
        st << "smooth_" << k.label << " " << smooth_cls[k.label] << "\n";
    }
    st.close();
    cout << "smooth=" << smooth << " candidates=" << candidates << "\n";
    return 0;
}
