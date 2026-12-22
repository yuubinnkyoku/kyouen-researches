// F_64 tangent-plane profile engine (K2963).
// Reads a binary data file produced by f64_tangent_profiles.py:
//   int32 npts; npts*4 uint8 coords; 20*4 uint8 monomial exponents;
//   64*64 uint8 MUL; 64*64 uint8 ADD; int32 nreps; nreps uint32 reps.
// For each rep: X(F64) = zeros of F at all 266305 points, F64-lines by the
// packed 24-bit 4-point pair test (P,Q,P+Q,P+2Q), gradient masks, tangent
// profile (a = #lines in T_P, b = #points in T_P).  Prints text.
#include <cstdio>
#include <cstdint>
#include <vector>
#include <array>
#include <set>
#include <map>
#include <algorithm>
#include <string>
using namespace std;

static uint8_t MUL[64][64], ADD[64][64];
static int npts;
static vector<array<uint8_t, 4>> pts;
static int mono[20][4];

static inline uint32_t pack4(int a, int b, int c, int d) {
    return (uint32_t)a | ((uint32_t)b << 6) | ((uint32_t)c << 12) | ((uint32_t)d << 18);
}
static inline uint32_t scale_pack(uint32_t enc, int s, const uint8_t *coords) {
    return pack4(MUL[s][coords[0]], MUL[s][coords[1]], MUL[s][coords[2]], MUL[s][coords[3]]);
}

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

    // packed encodings
    vector<uint32_t> ENC(npts), CENC(npts);
    for (int i = 0; i < npts; i++) {
        ENC[i] = pack4(pts[i][0], pts[i][1], pts[i][2], pts[i][3]);
        CENC[i] = pack4(MUL[2][pts[i][0]], MUL[2][pts[i][1]], MUL[2][pts[i][2]], MUL[2][pts[i][3]]);
    }
    // NORM lookup: raw packed nonzero vector -> point index
    vector<int32_t> NORM((size_t)1 << 24, -1);
    {
        vector<uint32_t> scaled(npts * 64);
        for (int i = 0; i < npts; i++)
            for (int s = 1; s < 64; s++)
                scaled[(size_t)i * 64 + s] = scale_pack(0, s, pts[i].data());
        for (int i = 0; i < npts; i++)
            for (int s = 1; s < 64; s++)
                NORM[scaled[(size_t)i * 64 + s]] = i;
    }
    // monomial values at every point (independent of rep)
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
    auto Fval = [&](int i, uint32_t mask) -> uint8_t {
        uint8_t s = 0;
        for (int j = 0; j < 20; j++) if ((mask >> j) & 1) s ^= mv[i][j];
        return s;
    };

    for (int ri = 0; ri < nreps; ri++) {
        uint32_t rep = reps[ri];
        vector<int> xidx;
        xidx.reserve(5000);
        vector<uint8_t> zflag(npts, 0);
        for (int i = 0; i < npts; i++) if (Fval(i, rep) == 0) { xidx.push_back(i); zflag[i] = 1; }
        int m = (int)xidx.size();
        int nw = (m + 63) / 64;
        // F64 lines: packed 24-bit 4-point pair test
        set<vector<uint64_t>> lset;
        for (int a = 0; a < m; a++) {
            uint32_t ea = ENC[xidx[a]];
            for (int b = a + 1; b < m; b++) {
                int ib = xidx[b];
                uint32_t eb = ENC[ib];
                if (!zflag[NORM[ea ^ eb]]) continue;
                if (!zflag[NORM[ea ^ CENC[ib]]]) continue;
                // passing pair: build line point set
                vector<uint64_t> bits((npts + 63) / 64, 0);
                const uint8_t *qb = pts[ib].data();
                for (int t = 0; t < 64; t++) {
                    uint32_t raw = ea ^ pack4(MUL[t][qb[0]], MUL[t][qb[1]],
                                              MUL[t][qb[2]], MUL[t][qb[3]]);
                    int idx = NORM[raw];
                    if (idx < 0) { fprintf(stderr, "bad raw\n"); return 2; }
                    bits[idx >> 6] |= (uint64_t)1 << (idx & 63);
                }
                bits[ib >> 6] |= (uint64_t)1 << (ib & 63);
                lset.insert(bits);
            }
        }
        // lines above are stored as global-index bitsets; convert to local
        vector<int> g2l(npts, -1);
        for (int i = 0; i < m; i++) g2l[xidx[i]] = i;
        vector<vector<uint64_t>> lines;
        for (auto &gb : lset) {
            vector<uint64_t> lb(nw, 0);
            for (int w = 0; w < (npts + 63) / 64; w++) {
                uint64_t v = gb[w];
                while (v) {
                    int bit = __builtin_ctzll(v);
                    v &= v - 1;
                    int gi = (w << 6) + bit;
                    int li = g2l[gi];
                    lb[li >> 6] |= (uint64_t)1 << (li & 63);
                }
            }
            lines.push_back(move(lb));
        }
        int nl = (int)lines.size();

        // gradients at xpts
        vector<array<uint8_t, 4>> grads(m);
        for (int ii = 0; ii < m; ii++) {
            const uint8_t *x = pts[xidx[ii]].data();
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
                grads[ii][d] = s;
            }
        }
        // masks & profile
        map<pair<int, int>, int> prof;
        vector<uint64_t> masks((size_t)m * nw);
        for (int ii = 0; ii < m; ii++) {
            uint64_t *mw = &masks[(size_t)ii * nw];
            int bcount = 0;
            const uint8_t *g = grads[ii].data();
            for (int jj = 0; jj < m; jj++) {
                const uint8_t *q = pts[xidx[jj]].data();
                uint8_t v = 0;
                for (int k = 0; k < 4; k++) v ^= MUL[g[k]][q[k]];
                if (v == 0) { mw[jj >> 6] |= (uint64_t)1 << (jj & 63); bcount++; }
            }
            int acount = 0;
            for (int li = 0; li < nl; li++) {
                const uint64_t *lw = lines[li].data();
                bool sub = true;
                for (int w = 0; w < nw; w++) {
                    if (lw[w] & ~mw[w]) { sub = false; break; }
                }
                if (sub) acount++;
            }
            prof[{acount, bcount}]++;
        }
        int eck = 0;
        { auto it = prof.find({3, 193}); if (it != prof.end()) eck = it->second; }
        printf("REP %u %d %d %d\n", rep, m, nl, eck);
        for (auto &kv : prof) printf("P %u %d %d %d\n", rep, kv.first.first, kv.first.second, kv.second);
        fflush(stdout);
    }
    return 0;
}
