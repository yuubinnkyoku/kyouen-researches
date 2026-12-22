// F_64 two-point tangent invariants for the F64 candidate groups (K2965).
// Reads the same binary data format as f64_profile_engine.cpp:
//   int32 npts; npts*4 uint8 coords; 20*4 uint8 mono; 64*64 MUL; 64*64 ADD;
//   int32 nreps; nreps uint32 reps.
// For each rep: xpts = zeros by Fval; gradient tangent masks; then
//   * global two-point histogram: multiset over unordered pairs {P,Q} of
//     |X(F64) cap T_P cap T_Q|  ("TWOPT rep v cnt");
//   * local two-point profile: for each P the multiset over Q != P of the
//     intersection size; then the multiset of these profiles
//     ("LOCALSIG rep cnt sig").
#include <cstdio>
#include <cstdint>
#include <vector>
#include <array>
#include <map>
#include <string>
#include <algorithm>
#include <cstring>
using namespace std;

static uint8_t MUL[64][64], ADD[64][64];
static int npts;
static vector<array<uint8_t, 4>> pts;
static int mono[20][4];

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: %s data.bin\n", argv[0]); return 1; }
    FILE *fp = fopen(argv[1], "rb");
    if (!fp) { perror("open"); return 1; }
    int32_t n; if (fread(&n, 4, 1, fp) != 1) return 1;
    npts = n;
    pts.resize(npts);
    {
        vector<uint8_t> buf((size_t)npts * 4);
        if (fread(buf.data(), 1, buf.size(), fp) != buf.size()) return 1;
        for (int i = 0; i < npts; i++)
            for (int k = 0; k < 4; k++) pts[i][k] = buf[(size_t)i * 4 + k];
    }
    for (int j = 0; j < 20; j++) for (int k = 0; k < 4; k++) {
        uint8_t x; if (fread(&x, 1, 1, fp) != 1) return 1; mono[j][k] = x;
    }
    if (fread(MUL, 1, 4096, fp) != 4096) return 1;
    if (fread(ADD, 1, 4096, fp) != 4096) return 1;
    int32_t nreps; if (fread(&nreps, 4, 1, fp) != 1) return 1;
    vector<uint32_t> reps(nreps);
    if (fread(reps.data(), 4, nreps, fp) != (size_t)nreps) return 1;
    fclose(fp);

    vector<array<uint8_t, 20>> mv(npts);
    for (int i = 0; i < npts; i++) {
        const uint8_t *x = pts[i].data();
        for (int j = 0; j < 20; j++) {
            uint8_t v = 1;
            for (int k = 0; k < 4; k++)
                for (int e = 0; e < mono[j][k]; e++) v = MUL[v][x[k]];
            mv[i][j] = v;
        }
    }
    for (int ri = 0; ri < nreps; ri++) {
        uint32_t rep = reps[ri];
        vector<int> xidx;
        for (int i = 0; i < npts; i++) {
            uint8_t s = 0;
            for (int j = 0; j < 20; j++) if ((rep >> j) & 1) s ^= mv[i][j];
            if (s == 0) xidx.push_back(i);
        }
        int m = (int)xidx.size();
        int nw = (m + 63) / 64;
        vector<uint64_t> masks((size_t)m * nw, 0);
        for (int ii = 0; ii < m; ii++) {
            const uint8_t *x = pts[xidx[ii]].data();
            uint8_t g[4];
            for (int d = 0; d < 4; d++) {
                uint8_t s = 0;
                for (int j = 0; j < 20; j++) {
                    if (!((rep >> j) & 1)) continue;
                    if (!(mono[j][d] & 1)) continue;
                    uint8_t v = 1;
                    for (int k = 0; k < 4; k++)
                        for (int e = 0; e < mono[j][k] - (k == d ? 1 : 0); e++) v = MUL[v][x[k]];
                    s ^= v;
                }
                g[d] = s;
            }
            uint64_t *mw = &masks[(size_t)ii * nw];
            for (int jj = 0; jj < m; jj++) {
                const uint8_t *q = pts[xidx[jj]].data();
                uint8_t v = 0;
                for (int k = 0; k < 4; k++) v ^= MUL[g[k]][q[k]];
                if (v == 0) mw[jj >> 6] |= (uint64_t)1 << (jj & 63);
            }
        }
        // global two-point histogram
        map<int, long long> gh;
        for (int i = 0; i < m; i++) {
            const uint64_t *mi = &masks[(size_t)i * nw];
            for (int j = i + 1; j < m; j++) {
                const uint64_t *mj = &masks[(size_t)j * nw];
                int c = 0;
                for (int w = 0; w < nw; w++) c += __builtin_popcountll(mi[w] & mj[w]);
                gh[c]++;
            }
        }
        printf("REP %u %d\n", rep, m);
        for (auto &kv : gh) printf("TWOPT %u %d %lld\n", rep, kv.first, kv.second);
        // local profiles
        map<string, int> sigcount;
        for (int i = 0; i < m; i++) {
            const uint64_t *mi = &masks[(size_t)i * nw];
            map<int, int> h;
            for (int j = 0; j < m; j++) {
                if (j == i) continue;
                const uint64_t *mj = &masks[(size_t)j * nw];
                int c = 0;
                for (int w = 0; w < nw; w++) c += __builtin_popcountll(mi[w] & mj[w]);
                h[c]++;
            }
            string sig;
            for (auto &kv : h) {
                char buf[32]; snprintf(buf, sizeof(buf), "%d:%d,", kv.first, kv.second);
                sig += buf;
            }
            sigcount[sig]++;
        }
        for (auto &kv : sigcount) printf("LOCALSIG %u %d %s\n", rep, kv.second, kv.first.c_str());
        fflush(stdout);
    }
    return 0;
}
