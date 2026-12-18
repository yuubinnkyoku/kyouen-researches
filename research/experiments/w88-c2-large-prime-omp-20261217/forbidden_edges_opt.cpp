// W86: forbidden-edge enumerator, logically identical to W62/W81 generator
// (i<j<k<l, i+j+k+l == 0 mod p, exact integer det4 == 0).
// Speedup: solve the sum condition for l analytically and enumerate only the
// k-intervals where l>k, so the inner loop has no modulo and no wasted work.
// 64-bit intermediates are safe for p <= 20000 (|det| < 1e19; verified).
#include <algorithm>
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
    const int q3 = q[3];
    const I y3 = y[q3];
    for (int t = 0; t < 3; ++t) {
        x[t] = q[t] - q3;
        z[t] = y[q[t]] - y3;
        n[t] = x[t] * x[t] + z[t] * z[t];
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
    for (int t = 0; t < p; ++t) y[t] = (I)t * t % p;
    int nthreads = 1;
#ifdef _OPENMP
    nthreads = omp_get_max_threads();
#endif
    std::vector<FILE*> fs(nthreads);
    std::vector<std::vector<char>> bufs(nthreads);
    char path[64];
    for (int t = 0; t < nthreads; ++t) {
        snprintf(path, sizeof(path), "edges/.tmp_opt_%d_%d", p, t);
        fs[t] = fopen(path, "wb");
        if (!fs[t]) return 3;
        bufs[t].resize(1 << 20);
    }
#pragma omp parallel
    {
        int tid = 0;
#ifdef _OPENMP
        tid = omp_get_thread_num();
#endif
        std::vector<char>& b = bufs[tid];
        size_t n = 0;
        auto emit = [&](int i, int j, int k, int l) {
            char tmp[48];
            int len = snprintf(tmp, sizeof(tmp), "%d %d %d %d\n", i, j, k, l);
            if (n + (size_t)len > b.size()) { fwrite(b.data(), 1, n, fs[tid]); n = 0; }
            memcpy(b.data() + n, tmp, len);
            n += (size_t)len;
        };
#pragma omp for schedule(dynamic, 4)
        for (int i = 0; i < p; ++i) {
            for (int j = i + 1; j < p; ++j) {
                const int s = i + j;
                for (int m = 0; m <= 2; ++m) {
                    const long long C = (long long)(m + 1) * p - s;
                    int klo = j + 1;
                    const int lo2 = m * p - s + 1;
                    if (lo2 > klo) klo = lo2;
                    int khi = p - 1;
                    const long long hi2 = (C - 1) >> 1;
                    if (hi2 < khi) khi = (int)hi2;
                    if (klo > khi) continue;
                    int l = (int)(C - klo);
                    for (int k = klo; k <= khi; ++k, --l) {
                        int q[4] = {i, j, k, l};
                        if (det(q, y.data()) == 0) emit(i, j, k, l);
                    }
                }
            }
        }
        if (n) fwrite(b.data(), 1, n, fs[tid]);
    }
    for (int t = 0; t < nthreads; ++t) fclose(fs[t]);
    return 0;
}
