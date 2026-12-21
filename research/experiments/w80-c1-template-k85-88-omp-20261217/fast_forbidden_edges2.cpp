// Optimized equivalent of forbidden_edges.exe for p up to ~10000 where the
// integer concyclicity determinant fits in int64_t (max term < 2e16 << 9e18).
// Enumerates all 0<=a<b<c<d<p with a+b+c+d == 0 (mod p) and exact integer
// determinant 0 of points (t, t*t mod p), in lexicographic order.
// Output is text-identical to forbidden_edges.exe.
// usage: fast_forbidden_edges2 <p> [a_start [a_end]]
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <string>
#include <algorithm>
#include <omp.h>

int main(int argc, char** argv) {
    if (argc < 2) return 2;
    long long p = strtoll(argv[1], nullptr, 10);
    long long a_start = (argc > 2) ? strtoll(argv[2], nullptr, 10) : 0;
    long long a_end = (argc > 3) ? strtoll(argv[3], nullptr, 10) : p - 4;
    if (a_end > p - 4) a_end = p - 4;
    std::vector<long long> w(p);
    for (long long i = 0; i < p; ++i) w[i] = (i * i) % p;

    #pragma omp parallel for ordered schedule(dynamic, 2)
    for (long long a = a_start; a <= a_end; ++a) {
        std::string buf;
        buf.reserve(1 << 16);
        const long long wa = w[a];
        const long long a2 = a * a;
        for (long long b = a + 1; b <= p - 3; ++b) {
            const long long wb = w[b];
            const long long dxb = b - a;
            const long long dyb = wb - wa;
            const long long dzb = (b * b - a2) + (wb * wb - wa * wa);
            long long R = (p - ((a + b) % p)) % p;
            for (int which = 0; which < 2; ++which) {
                const long long T = R + (which ? p : 0);
                long long lo = b + 1;
                long long tl = T - (p - 1);
                if (tl > lo) lo = tl;
                long long hi = (T - 1) / 2;
                if (hi > p - 2) hi = p - 2;
                for (long long c = lo; c <= hi; ++c) {
                    const long long d = T - c;
                    const long long wc = w[c];
                    const long long wd = w[d];
                    const long long dxc = c - a;
                    const long long dyc = wc - wa;
                    const long long dzc = (c * c - a2) + (wc * wc - wa * wa);
                    const long long dxd = d - a;
                    const long long dyd = wd - wa;
                    const long long dzd = (d * d - a2) + (wd * wd - wa * wa);
                    long long det =
                        dxb * (dyc * dzd - dzc * dyd)
                      - dyb * (dxc * dzd - dzc * dxd)
                      + dzb * (dxc * dyd - dyc * dxd);
                    if (det != 0) continue;
                    char tmp[64];
                    int n = snprintf(tmp, sizeof tmp, "%lld %lld %lld %lld\n", a, b, c, d);
                    buf.append(tmp, n);
                }
            }
        }
        #pragma omp ordered
        fwrite(buf.data(), 1, buf.size(), stdout);
    }
    return 0;
}
