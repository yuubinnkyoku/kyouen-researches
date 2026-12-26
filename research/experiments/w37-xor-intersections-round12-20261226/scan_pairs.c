/* Round12 exhaustive pairwise intersection-size scan over the deduplicated
 * m4 cover universe built by build_pools.py.
 *
 * Input : masks.bin  = uint32 N, then N records of 7 little-endian uint64
 *         (a 400-bit line-set mask; bit l = line l selected).
 * Output: stdout global histogram s=0..200 and counts s>=150.
 *         pairs_sge150.bin = uint64 count, then records
 *           { uint32 i, uint32 j, uint16 s, uint16 reserved } (12 bytes).
 *
 * Pure scratch tool; no tracked files touched.
 * Build: gcc -O3 -march=native -fopenmp -o scan_pairs.exe scan_pairs.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#ifdef _OPENMP
#include <omp.h>
#endif

#define W 7
#define S_MIN 150

typedef struct {
    uint32_t i, j;
    uint16_t s;
    uint16_t pad;
} Pair;

int main(int argc, char **argv) {
    const char *path = argc > 1 ? argv[1] : "output/masks.bin";
    const char *outpath = argc > 2 ? argv[2] : "output/pairs_sge150.bin";
    FILE *f = fopen(path, "rb");
    if (!f) { perror("open masks.bin"); return 1; }
    uint32_t n = 0;
    if (fread(&n, 4, 1, f) != 1) { fprintf(stderr, "header read failed\n"); return 1; }
    uint64_t *a = (uint64_t *)malloc((size_t)n * W * sizeof(uint64_t));
    if (!a) { fprintf(stderr, "alloc failed\n"); return 1; }
    if (fread(a, sizeof(uint64_t), (size_t)n * W, f) != (size_t)n * W) {
        fprintf(stderr, "body read failed\n"); return 1;
    }
    fclose(f);
    fprintf(stderr, "loaded %u masks\n", n);

    int nthreads = 1;
#ifdef _OPENMP
    nthreads = omp_get_max_threads();
#endif
    uint64_t *hists = (uint64_t *)calloc((size_t)nthreads * 201, sizeof(uint64_t));
    Pair **thread_pairs = (Pair **)calloc((size_t)nthreads, sizeof(Pair *));
    size_t *thread_cnt = (size_t *)calloc((size_t)nthreads, sizeof(size_t));
    size_t *thread_cap = (size_t *)calloc((size_t)nthreads, sizeof(size_t));
    if (!hists || !thread_pairs || !thread_cnt || !thread_cap) { fprintf(stderr, "alloc2 failed\n"); return 1; }

    double t0 = 0;
#ifdef _OPENMP
    t0 = omp_get_wtime();
#endif
    long long total = 0;
#pragma omp parallel reduction(+:total)
    {
#ifdef _OPENMP
        int tid = omp_get_thread_num();
#else
        int tid = 0;
#endif
        uint64_t *h = hists + (size_t)tid * 201;
        size_t cnt = 0, cap = 0;
        Pair *buf = NULL;
#pragma omp for schedule(dynamic, 8)
        for (uint32_t i = 0; i < n; i++) {
            const uint64_t *ai = a + (size_t)i * W;
            uint64_t a0 = ai[0], a1 = ai[1], a2 = ai[2], a3 = ai[3], a4 = ai[4], a5 = ai[5], a6 = ai[6];
            for (uint32_t j = i + 1; j < n; j++) {
                const uint64_t *aj = a + (size_t)j * W;
                unsigned s;
                s  = (unsigned)__builtin_popcountll(a0 & aj[0]);
                s += (unsigned)__builtin_popcountll(a1 & aj[1]);
                s += (unsigned)__builtin_popcountll(a2 & aj[2]);
                s += (unsigned)__builtin_popcountll(a3 & aj[3]);
                s += (unsigned)__builtin_popcountll(a4 & aj[4]);
                s += (unsigned)__builtin_popcountll(a5 & aj[5]);
                s += (unsigned)__builtin_popcountll(a6 & aj[6]);
                h[s]++;
                total++;
                if (s >= S_MIN) {
                    if (cnt == cap) {
                        cap = cap ? cap * 2 : 1024;
                        Pair *nb = (Pair *)realloc(buf, cap * sizeof(Pair));
                        if (!nb) { fprintf(stderr, "realloc failed\n"); exit(2); }
                        buf = nb;
                    }
                    buf[cnt].i = i; buf[cnt].j = j; buf[cnt].s = (uint16_t)s; buf[cnt].pad = 0;
                    cnt++;
                }
            }
        }
        thread_pairs[tid] = buf;
        thread_cnt[tid] = cnt;
    }
    double t1 = 0;
#ifdef _OPENMP
    t1 = omp_get_wtime();
#endif
    uint64_t hist[201];
    memset(hist, 0, sizeof(hist));
    for (int t = 0; t < nthreads; t++)
        for (int s = 0; s <= 200; s++) hist[s] += hists[(size_t)t * 201 + s];
    size_t total_ge = 0;
    for (int t = 0; t < nthreads; t++) total_ge += thread_cnt[t];
    fprintf(stdout, "{\n");
    fprintf(stdout, "  \"n\": %u, \"threads\": %d, \"pairs_total\": %lld, \"pairs_ge150\": %zu,\n", n, nthreads, total, total_ge);
    fprintf(stdout, "  \"hist\": {");
    int first = 1;
    for (int s = 0; s <= 200; s++) {
        if (hist[s]) {
            fprintf(stdout, "%s\"%d\": %llu", first ? "" : ", ", s, (unsigned long long)hist[s]);
            first = 0;
        }
    }
    fprintf(stdout, "}\n}\n");
    FILE *fo = fopen(outpath, "wb");
    if (!fo) { perror("open out"); return 1; }
    uint64_t cnt64 = (uint64_t)total_ge;
    fwrite(&cnt64, sizeof(cnt64), 1, fo);
    for (int t = 0; t < nthreads; t++) {
        if (thread_cnt[t]) fwrite(thread_pairs[t], sizeof(Pair), thread_cnt[t], fo);
        free(thread_pairs[t]);
    }
    fclose(fo);
    fprintf(stderr, "elapsed %.2fs, wrote %zu pairs to %s\n", t1 - t0, total_ge, outpath);
    free(hists); free(thread_pairs); free(thread_cnt); free(thread_cap); free(a);
    return 0;
}
