// Dump F_64 geometry (xpts, lines, Eckardt points) for one/more reps (K2971).
// Reads the binary format of f64_profile_engine.cpp:
//   int32 npts; npts*4 uint8 coords; 20*4 uint8 mono;
//   64*64 MUL; 64*64 ADD; int32 nreps; nreps uint32 reps.
// Output text:  XP <global_idx> ... ; LINE <65 global indices> ... ; ECK <global_idx> ...
#include <cstdio>
#include <cstdint>
#include <vector>
#include <array>
#include <set>
using namespace std;

static uint8_t MUL[64][64], ADD[64][64];
static int npts;
static vector<array<uint8_t, 4>> pts;
static int mono[20][4];

static inline uint32_t pack4(int a, int b, int c, int d) {
    return (uint32_t)a | ((uint32_t)b << 6) | ((uint32_t)c << 12) | ((uint32_t)d << 18);
}
static inline uint32_t scale_pack(const uint8_t *coords, int s) {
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

    vector<uint32_t> ENC(npts), CENC(npts);
    for (int i = 0; i < npts; i++) {
        ENC[i] = pack4(pts[i][0], pts[i][1], pts[i][2], pts[i][3]);
        CENC[i] = pack4(MUL[2][pts[i][0]], MUL[2][pts[i][1]], MUL[2][pts[i][2]], MUL[2][pts[i][3]]);
    }
    vector<int32_t> NORM((size_t)1 << 24, -1);
    for (int i = 0; i < npts; i++)
        for (int s = 1; s < 64; s++)
            NORM[scale_pack(pts[i].data(), s)] = i;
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
    int nwg = (npts + 63) / 64;
    for (int ri = 0; ri < nreps; ri++) {
        uint32_t rep = reps[ri];
        vector<int> xidx;
        vector<uint8_t> zflag(npts, 0);
        for (int i = 0; i < npts; i++) {
            uint8_t s = 0;
            for (int j = 0; j < 20; j++) if ((rep >> j) & 1) s ^= mv[i][j];
            if (s == 0) { xidx.push_back(i); zflag[i] = 1; }
        }
        set<vector<uint64_t>> lset;
        int m = (int)xidx.size();
        for (int a = 0; a < m; a++) {
            int ia = xidx[a];
            uint32_t ea = ENC[ia];
            for (int b = a + 1; b < m; b++) {
                int ib = xidx[b];
                if (!zflag[NORM[ea ^ ENC[ib]]]) continue;
                if (!zflag[NORM[ea ^ CENC[ib]]]) continue;
                vector<uint64_t> bits(nwg, 0);
                for (int t = 0; t < 64; t++) {
                    uint32_t raw = ea ^ scale_pack(pts[ib].data(), t);
                    int idx = NORM[raw];
                    bits[idx >> 6] |= (uint64_t)1 << (idx & 63);
                }
                bits[ib >> 6] |= (uint64_t)1 << (ib & 63);
                lset.insert(bits);
            }
        }
        printf("REP %u %d %d\n", rep, m, (int)lset.size());
        for (int i = 0; i < m; i++) printf("XP %d\n", xidx[i]);
        vector<int> through(npts, 0);
        for (auto &bs : lset) {
            printf("LINE");
            for (int w = 0; w < nwg; w++) {
                uint64_t v = bs[w];
                while (v) { int bit = __builtin_ctzll(v); v &= v - 1; int gi = (w << 6) + bit; printf(" %d", gi); through[gi]++; }
            }
            printf("\n");
        }
        printf("ECK");
        for (int i = 0; i < npts; i++) if (through[i] == 3) printf(" %d", i);
        printf("\n");
        fflush(stdout);
    }
    return 0;
}
