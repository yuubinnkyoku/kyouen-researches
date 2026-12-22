// F_256 point-count engine (K2966).  Same design as f128_point_engine.cpp with
// 8-bit coordinates and 256x256 field tables.
// Data: int32 npts; npts*4 uint8 coords; 20*4 uint8 mono;
//       256*256 uint8 MUL; 256*256 uint8 ADD; int32 nreps; nreps uint32 reps.
// Prints "REP rep npoints" for each rep.
#include <cstdio>
#include <cstdint>
#include <vector>
using namespace std;

static uint8_t MUL[256][256], ADD[256][256];

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: %s data.bin\n", argv[0]); return 1; }
    FILE *fp = fopen(argv[1], "rb");
    if (!fp) { perror("open"); return 1; }
    int32_t n; if (fread(&n, 4, 1, fp) != 1) return 1;
    vector<uint8_t> coords((size_t)n * 4);
    if (fread(coords.data(), 1, coords.size(), fp) != coords.size()) return 1;
    int mono[20][4];
    for (int j = 0; j < 20; j++) for (int k = 0; k < 4; k++) {
        uint8_t x; if (fread(&x, 1, 1, fp) != 1) return 1; mono[j][k] = x;
    }
    if (fread(MUL, 1, 65536, fp) != 65536) return 1;
    if (fread(ADD, 1, 65536, fp) != 65536) return 1;
    int32_t nreps; if (fread(&nreps, 4, 1, fp) != 1) return 1;
    vector<uint32_t> reps(nreps);
    if (fread(reps.data(), 4, nreps, fp) != (size_t)nreps) return 1;
    fclose(fp);
    fprintf(stderr, "read n=%d nreps=%d\n", n, nreps);

    vector<uint8_t> mv((size_t)n * 20);
    for (int i = 0; i < n; i++) {
        const uint8_t *x = &coords[(size_t)i * 4];
        for (int j = 0; j < 20; j++) {
            uint8_t v = 1;
            for (int k = 0; k < 4; k++)
                for (int e = 0; e < mono[j][k]; e++) v = MUL[v][x[k]];
            mv[(size_t)i * 20 + j] = v;
        }
    }
    fprintf(stderr, "monomial values done\n");
    fflush(stderr);
    for (int ri = 0; ri < nreps; ri++) {
        uint32_t rep = reps[ri];
        int cnt = 0;
        for (int i = 0; i < n; i++) {
            const uint8_t *m = &mv[(size_t)i * 20];
            uint8_t s = 0;
            for (int j = 0; j < 20; j++) if ((rep >> j) & 1) s ^= m[j];
            if (s == 0) cnt++;
        }
        printf("REP %u %d\n", rep, cnt);
        fflush(stdout);
    }
    return 0;
}
