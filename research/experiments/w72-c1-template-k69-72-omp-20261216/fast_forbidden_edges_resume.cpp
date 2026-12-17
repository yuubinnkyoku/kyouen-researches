// Fast equivalent of bin/forbidden_edges.exe (reverse-engineered predicate).
// Enumerates all 0<=a<b<c<d<p with a+b+c+d == 0 (mod p) and exact integer
// concyclicity determinant 0 of points (t, t*t mod p), in lexicographic order.
// Output is text-identical to forbidden_edges.exe.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <string>
#include <omp.h>

int main(int argc, char** argv) {
    if (argc != 3) return 2;
    long long p = strtoll(argv[1], nullptr, 10);
    long long a_start = strtoll(argv[2], nullptr, 10);
    std::vector<long long> w(p);
    for (long long i = 0; i < p; ++i) w[i] = (i * i) % p;

    #pragma omp parallel for ordered schedule(dynamic, 4)
    for (long long a = a_start; a <= p - 4; ++a) {
        std::string buf;
        buf.reserve(1 << 16);
        for (long long b = a + 1; b <= p - 3; ++b) {
            long long r = (-a - b) % p;
            if (r < 0) r += p;
            // c = b+1..p-2, d advances downward from r-? ; simply derive d mod p
            for (long long c = b + 1; c <= p - 2; ++c) {
                long long d = r - c;
                d %= p;
                if (d < 0) d += p;
                if (d <= c) continue;
                long long xa = a - d, ya = w[a] - w[d];
                long long xb = b - d, yb = w[b] - w[d];
                long long xc = c - d, yc = w[c] - w[d];
                long long za = xa * xa + ya * ya;
                long long zb = xb * xb + yb * yb;
                long long zc = xc * xc + yc * yc;
                __int128 det = (__int128)xa * ((__int128)yb * zc - (__int128)zb * yc)
                             - (__int128)ya * ((__int128)xb * zc - (__int128)zb * xc)
                             + (__int128)za * ((__int128)xb * yc - (__int128)yb * xc);
                if (det != 0) continue;
                char tmp[64];
                int n = snprintf(tmp, sizeof tmp, "%lld %lld %lld %lld\n", a, b, c, d);
                buf.append(tmp, n);
            }
        }
        #pragma omp ordered
        fwrite(buf.data(), 1, buf.size(), stdout);
    }
    return 0;
}
