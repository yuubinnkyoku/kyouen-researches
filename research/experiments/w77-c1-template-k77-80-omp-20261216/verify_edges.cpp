// Audit every line of an edge file for the forbidden-quadruple predicate.
// Checks: exactly 4 integers, 0<=a<b<c<d<p, a+b+c+d == 0 (mod p),
// integer 4x4 concyclicity determinant of (t, t*t mod p) == 0, and
// non-decreasing lexicographic (first-coordinate) order.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>

int main(int argc, char** argv) {
    if (argc != 3) { fprintf(stderr, "usage: verify_edges <p> <file>\n"); return 2; }
    long long p = strtoll(argv[1], nullptr, 10);
    FILE* f = fopen(argv[2], "r");
    if (!f) { perror("fopen"); return 2; }
    std::vector<long long> w(p);
    for (long long i = 0; i < p; ++i) w[i] = (i * i) % p;

    long long lines = 0, bad_format = 0, bad_range = 0, bad_order = 0;
    long long bad_sum = 0, bad_det = 0, disorder = 0;
    long long prev = -1;
    long long a, b, c, d;
    while (fscanf(f, "%lld %lld %lld %lld", &a, &b, &c, &d) == 4) {
        // consume rest of line; detect extra tokens
        char buf[64];
        int extra = 0;
        while (fgets(buf, sizeof buf, f) && buf[0] != '\n') {
            for (char* q = buf; *q; ++q)
                if (*q != ' ' && *q != '\t' && *q != '\r' && *q != '\n') { extra = 1; break; }
            if (extra) break;
        }
        ++lines;
        if (extra) ++bad_format;
        if (!(0 <= a && a < b && b < c && c < d && d < p)) ++bad_range;
        else {
            if (a < prev) ++disorder;
            prev = a;
            if ((a + b + c + d) % p != 0) ++bad_sum;
            long long xa = a - d, ya = w[a] - w[d];
            long long xb = b - d, yb = w[b] - w[d];
            long long xc = c - d, yc = w[c] - w[d];
            long long za = xa * xa + ya * ya;
            long long zb = xb * xb + yb * yb;
            long long zc = xc * xc + yc * yc;
            __int128 det = (__int128)xa * ((__int128)yb * zc - (__int128)zb * yc)
                         - (__int128)ya * ((__int128)xb * zc - (__int128)zb * xc)
                         + (__int128)za * ((__int128)xb * yc - (__int128)yb * xc);
            if (det != 0) ++bad_det;
        }
    }
    fclose(f);
    printf("{\n");
    printf(" \"p\": %lld,\n", p);
    printf(" \"lines\": %lld,\n", lines);
    printf(" \"bad_format\": %lld,\n", bad_format);
    printf(" \"bad_range\": %lld,\n", bad_range);
    printf(" \"bad_sum_mod_p\": %lld,\n", bad_sum);
    printf(" \"bad_det\": %lld,\n", bad_det);
    printf(" \"t1_disorder\": %lld\n", disorder);
    printf("}\n");
    return (bad_format || bad_range || bad_sum || bad_det || disorder) ? 1 : 0;
}
