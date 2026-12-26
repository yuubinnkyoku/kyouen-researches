/* Exact exhaustive cross-screen: every asymmetric/trivial-stabilizer m4 cover
 * (first n_asym rows) against every other explicit m4 cover (remaining rows).
 * r_p = popcount(a[p] & b[p]) must lie in {1,2,3} for all 400 points.
 * Early exit at the first point with r=0 or r=4; records first-failure reason. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: cross_screen patterns.bin n_asym N eligible.txt summary.txt\n"); return 2; }
    const char *patpath = argv[1];
    long n_asym = atol(argv[2]), N = atol(argv[3]);
    const char *outpath = argv[4], *sumpath = argv[5];
    FILE *f = fopen(patpath, "rb");
    if (!f) { perror("open patterns"); return 1; }
    size_t bytes = (size_t)N * 400;
    uint8_t *m = (uint8_t *)malloc(bytes);
    if (!m || fread(m, 1, bytes, f) != bytes) { fprintf(stderr, "read failed\n"); return 1; }
    fclose(f);
    FILE *out = fopen(outpath, "w");
    if (!out) { perror("open out"); return 1; }
    long long total = 0, eligible = 0, first0 = 0, first4 = 0;
    long long histp[400]; memset(histp, 0, sizeof(histp));
    uint8_t rbuf[400];
    clock_t t0 = clock();
    for (long i = 0; i < n_asym; i++) {
        const uint8_t *a = m + (size_t)i * 400;
        for (long j = n_asym; j < N; j++) {
            const uint8_t *b = m + (size_t)j * 400;
            total++;
            int bad = 0, reason = 0, pbad = -1;
            for (int p = 0; p < 400; p++) {
                int r = __builtin_popcount((unsigned)(a[p] & b[p]));
                if (r == 0 || r == 4) { bad = 1; reason = r; pbad = p; break; }
            }
            if (bad) {
                if (reason == 0) first0++; else first4++;
                histp[pbad]++;
                continue;
            }
            eligible++;
            for (int p = 0; p < 400; p++) rbuf[p] = (uint8_t)__builtin_popcount((unsigned)(a[p] & b[p]));
            fprintf(out, "%ld %ld ", i, j - n_asym);
            for (int p = 0; p < 400; p++) fprintf(out, "%d%c", rbuf[p], p == 399 ? '\n' : ',');
        }
    }
    fclose(out);
    double secs = (double)(clock() - t0) / CLOCKS_PER_SEC;
    FILE *s = fopen(sumpath, "w");
    fprintf(s, "{\n \"n_asym\": %ld,\n \"n_other\": %ld,\n \"pairs_total\": %lld,\n \"eligible\": %lld,\n \"invalid\": %lld,\n \"invalid_first_bad_r0\": %lld,\n \"invalid_first_bad_r4\": %lld,\n \"first_bad_point_hist\": {", n_asym, N - n_asym, total, eligible, total - eligible, first0, first4);
    int first = 1;
    for (int p = 0; p < 400; p++) if (histp[p]) { fprintf(s, "%s\"%d\": %lld", first ? "" : ", ", p, histp[p]); first = 0; }
    fprintf(s, "},\n \"cpu_screen_s\": %.3f,\n \"note\": \"eligible output columns: asym index i, other index o (sorted-by-int other list starts at catalog row n_asym), r_p for p=0..399\"\n}\n");
    fclose(s);
    printf("pairs_total=%lld eligible=%lld invalid=%lld first_bad_r0=%lld first_bad_r4=%lld cpu_s=%.3f\n", total, eligible, total - eligible, first0, first4, secs);
    free(m);
    return 0;
}
