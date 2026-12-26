/* spwalk.c -- random walk of symplectic transvections on W(3,7) lines from
 * each found 2-cover; test membership against reconstructed known1428 set.
 * If a walk ever lands in known1428, the starting cover is an Sp-image of a
 * known1428 member => same Sp-orbit family (existing, not new).
 * No hit after N steps is NOT a proof of a new orbit (bounded evidence only).
 *
 * Usage: spwalk transvections.bin known1428_hex.txt covers_hex.txt max_steps seed0 [threads]
 * transvections.bin: raw little-endian uint16[2400][400].
 * Output TSV: COVER index hit_step(0=none) steps elapsed_ms mask? no
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#ifdef _OPENMP
#include <omp.h>
#endif

#define NL 400
#define NTR 2400
#define NW 7
#define HTS 32768
static uint16_t P[NTR][NL];
static uint64_t KW[HTS][NW];
static uint64_t klo[HTS], khi[HTS];

static double now_s(void) {
#ifdef _OPENMP
    return omp_get_wtime();
#else
    return (double)clock() / CLOCKS_PER_SEC;
#endif
}
static inline uint64_t rnd64(uint64_t *s) {
    uint64_t x = *s;
    x ^= x >> 12; x ^= x << 25; x ^= x >> 27;
    *s = x;
    return x * 2685821657736338717ULL;
}
static inline uint64_t mix64(uint64_t z) {
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31);
}
static uint64_t hashw(const uint64_t *w) {
    uint64_t h = 0x9e3779b97f4a7c15ULL;
    for (int i = 0; i < NW; i++) h = mix64(h ^ w[i]);
    return h;
}
static int mask_member(const uint64_t *w) {
    uint64_t h = hashw(w);
    int slot = (int)(h & (HTS - 1));
    for (int probe = 0; probe < HTS; probe++) {
        int j = (slot + probe) & (HTS - 1);
        int ok = 1;
        for (int i = 0; i < NW; i++) if (KW[j][i] != w[i]) { ok = 0; break; }
        if (ok) return 1;
        if (KW[j][0] == 0 && KW[j][1] == 0 && KW[j][2] == 0) return 0;
    }
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage: %s transvections.bin known_hex.txt covers_hex.txt max_steps seed0 [threads]\n", argv[0]); return 2; }
    FILE *f = fopen(argv[1], "rb");
    if (!f) { perror(argv[1]); return 2; }
    if (fread(P, sizeof(uint16_t), (size_t)NTR * NL, f) != (size_t)NTR * NL) { fprintf(stderr, "short transvection file\n"); return 2; }
    fclose(f);
    memset(KW, 0, sizeof(KW));
    f = fopen(argv[2], "r");
    if (!f) { perror(argv[2]); return 2; }
    char buf[4096]; int nk = 0;
    while (fgets(buf, sizeof(buf), f)) {
        char *p = buf;
        while (*p == ' ' || *p == '\t') p++;
        if (*p == '\n' || *p == '\r' || *p == '#' || *p == 0) continue;
        uint64_t w[NW]; memset(w, 0, sizeof(w));
        int L = 0; while (p[L] && p[L] != '\n' && p[L] != '\r' && p[L] != ' ' && p[L] != '\t') L++;
        for (int pos = 0; pos < L; pos++) {
            char c = p[L - 1 - pos]; int v;
            if (c >= '0' && c <= '9') v = c - '0';
            else if (c >= 'a' && c <= 'f') v = c - 'a' + 10;
            else if (c >= 'A' && c <= 'F') v = c - 'A' + 10;
            else { fprintf(stderr, "bad known hex char\n"); return 2; }
            for (int b = 0; b < 4; b++) if ((v >> b) & 1) { int idx = pos * 4 + b; if (idx < NL) w[idx >> 6] |= 1ULL << (idx & 63); }
        }
        { int pop = 0; for (int i = 0; i < NW; i++) pop += __builtin_popcountll(w[i]);
          if (pop != 100) { fprintf(stderr, "known mask popcount %d\n", pop); return 2; } }
        if (nk >= HTS) { fprintf(stderr, "too many known masks\n"); return 2; }
        int slot = (int)(hashw(w) & (HTS - 1));
        while (KW[slot][0] || KW[slot][1] || KW[slot][2]) slot = (slot + 1) & (HTS - 1);
        memcpy(KW[slot], w, sizeof(w));
        klo[slot] = w[0]; khi[slot] = w[1];
        nk++;
    }
    fclose(f);
    fprintf(stderr, "loaded known masks n=%d\n", nk);
    /* covers: one 100-hex-char mask per line (line i present iff hex digit i? no:
     * our mask convention is bit l => line l; hex string is format(mask,'0100x'),
     * i.e. most significant nibble first. Parse as big integer via nibbles. */
    /* scratch/bfixed-round17 adaptation: original tracked spwalk.c fixed
     * CW[2048]; enlarge to 200000 so every novel cover can be walked. */
    static uint64_t CW[200000][NW]; int nc = 0;
    f = fopen(argv[3], "r");
    if (!f) { perror(argv[3]); return 2; }
    while (fgets(buf, sizeof(buf), f)) {
        char *p = buf; while (*p == ' ' || *p == '\t') p++;
        if (*p == '\n' || *p == '\r' || *p == '#' || *p == 0) continue;
        int L = 0; while (p[L] && p[L] != '\n' && p[L] != '\r' && p[L] != ' ' && p[L] != '\t') L++;
        if (nc >= 200000) { fprintf(stderr, "too many covers\n"); return 2; }
        memset(CW[nc], 0, sizeof(CW[nc]));
        /* rightmost hex digit = line 0 */
        for (int pos = 0; pos < L; pos++) {
            char c = p[L - 1 - pos]; int v;
            if (c >= '0' && c <= '9') v = c - '0';
            else if (c >= 'a' && c <= 'f') v = c - 'a' + 10;
            else if (c >= 'A' && c <= 'F') v = c - 'A' + 10;
            else { fprintf(stderr, "bad cover hex\n"); return 2; }
            for (int b = 0; b < 4; b++) if ((v >> b) & 1) { int idx = pos * 4 + b; if (idx < NL) CW[nc][idx >> 6] |= 1ULL << (idx & 63); }
        }
        int pop = 0; for (int i = 0; i < NW; i++) pop += __builtin_popcountll(CW[nc][i]);
        if (pop != 100) { fprintf(stderr, "cover %d popcount %d\n", nc, pop); return 2; }
        nc++;
    }
    fclose(f);
    fprintf(stderr, "loaded covers n=%d\n", nc);
    long long max_steps = atoll(argv[4]);
    unsigned long long seed0 = strtoull(argv[5], NULL, 10);
    int threads = argc > 6 ? atoi(argv[6]) : 16;
#ifdef _OPENMP
    omp_set_num_threads(threads);
#endif
    double T0 = now_s();
    #pragma omp parallel for schedule(dynamic, 1)
    for (int ci = 0; ci < nc; ci++) {
        uint64_t rng = seed0 + 0x9E3779B97F4A7C15ULL * (uint64_t)(ci + 1);
        int cur[100]; int k = 0;
        for (int l = 0; l < NL && k < 100; l++) if ((CW[ci][l >> 6] >> (l & 63)) & 1) cur[k++] = l;
        double t0 = now_s();
        long long hit = 0;
        for (long long step = 1; step <= max_steps; step++) {
            int r = (int)((rnd64(&rng) >> 32) % NTR);
            const uint16_t *row = P[r];
            for (int i = 0; i < 100; i++) cur[i] = row[cur[i]];
            uint64_t w[NW]; memset(w, 0, sizeof(w));
            for (int i = 0; i < 100; i++) { int l = cur[i]; w[l >> 6] |= 1ULL << (l & 63); }
            if (mask_member(w)) { hit = step; break; }
        }
        double el = now_s() - t0;
        #pragma omp critical
        {
            printf("SPWALK\t%d\t%lld\t%lld\t%.1f\t", ci, hit, max_steps, el * 1000.0);
            for (int i = 0; i < 100; i++) printf("%s%d", i ? " " : "", cur[i]);
            printf("\n"); fflush(stdout);
        }
    }
    fprintf(stderr, "SPWALK_DONE covers=%d wall=%.3f\n", nc, now_s() - T0);
    return 0;
}
