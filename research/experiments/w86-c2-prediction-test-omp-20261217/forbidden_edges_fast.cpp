// W86: forbidden-edge enumerator, logically identical to
// w81-c2-mod4-omp-20261217/forbidden_edges.cpp (W62 generator):
//   i<j<k, l = -(i+j+k) mod p, output iff l>k and det4==0 (integer exact).
// Performance changes only: OpenMP over i, 64-bit intermediates (safe for
// p <= 20000: |det| < 3*max|x|*max|z|*max|n| < 3*p*(p)*(2p^2) = 6 p^4),
// and a per-thread output buffer.  Output rows are sorted by the caller.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#ifdef _OPENMP
#include <omp.h>
#endif
using I = long long;
static inline I det(const int* q, const I* y) {
    I x[3], z[3], n[3];
    for (int k = 0; k < 3; ++k) {
        x[k] = q[k] - q[3];
        z[k] = y[q[k]] - y[q[3]];
        n[k] = x[k] * x[k] + z[k] * z[k];
    }
    return x[0] * (z[1] * n[2] - n[1] * z[2])
         - z[0] * (x[1] * n[2] - n[1] * x[2])
         + n[0] * (x[1] * z[2] - z[1] * x[2]);
}
int main(int argc, char** argv) {
    if (argc != 2) return 2;
    int p = std::atoi(argv[1]);
    if (p < 3 || p > 20000) return 2;
    std::vector<I> y(p);
    for (int i = 0; i < p; ++i) y[i] = (I)i * i % p;
    int nthreads = 1;
#ifdef _OPENMP
    nthreads = omp_get_max_threads();
#endif
    // Each thread writes its own temporary file; caller merges and sorts.
    std::vector<FILE*> fs(nthreads);
    std::vector<std::vector<char>> bufs(nthreads);
    char path[64];
    for (int t = 0; t < nthreads; ++t) {
        snprintf(path, sizeof(path), "edges/.tmp_%d_%d", p, t);
        fs[t] = fopen(path, "wb");
        if (!fs[t]) return 3;
        bufs[t].resize(1 << 20);
    }
#pragma omp parallel
    {
        int t = 0;
#ifdef _OPENMP
        t = omp_get_thread_num();
#endif
        std::vector<char>& b = bufs[t];
        size_t n = 0;
        auto emit = [&](int i, int j, int k, int l) {
            char tmp[48];
            int len = snprintf(tmp, sizeof(tmp), "%d %d %d %d\n", i, j, k, l);
            if (n + (size_t)len > b.size()) { fwrite(b.data(), 1, n, fs[t]); n = 0; }
            memcpy(b.data() + n, tmp, len);
            n += (size_t)len;
        };
#pragma omp for schedule(dynamic, 4)
        for (int i = 0; i < p; ++i) {
            const int s0 = i;
            for (int j = i + 1; j < p; ++j) {
                const int s1 = s0 + j;
                for (int k = j + 1; k < p; ++k) {
                    int r = s1 + k;
                    if (r >= p) r -= p;
                    if (r >= p) r -= p;
                    int l = r ? p - r : 0;
                    if (l <= k) continue;
                    int q[4] = {i, j, k, l};
                    if (det(q, y.data()) == 0) emit(i, j, k, l);
                }
            }
        }
        if (n) fwrite(b.data(), 1, n, fs[t]);
    }
    for (int t = 0; t < nthreads; ++t) fclose(fs[t]);
    return 0;
}
