// Independent C implementation of the full-subset Grundy DP for the
// small-q geometry boards. Reads a board file "n L\nmask\n..." and a
// safety parameter s, prints a JSON result object.
// Build: zig cc -O2 -o grundy_c grundy.c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int popcount32(uint32_t x) { int c = 0; while (x) { x &= x - 1; c++; } return c; }

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: grundy_c board.txt s\n"); return 2; }
    FILE *f = fopen(argv[1], "r");
    if (!f) { perror("open"); return 2; }
    int n, L;
    if (fscanf(f, "%d %d", &n, &L) != 2) { fprintf(stderr, "bad header\n"); return 2; }
    if (n < 1 || n > 25 || L < 1) { fprintf(stderr, "bad dims\n"); return 2; }
    uint32_t *lines = malloc(sizeof(uint32_t) * L);
    for (int i = 0; i < L; i++) {
        unsigned long long m;
        if (fscanf(f, "%llu", &m) != 1) { fprintf(stderr, "bad line %d\n", i); return 2; }
        if (m >= (1ULL << n)) { fprintf(stderr, "line %d out of range\n", i); return 2; }
        lines[i] = (uint32_t)m;
    }
    fclose(f);
    int s = atoi(argv[2]);

    // design checks: line sizes q+1 (PG) or q (AG) inferred; every pair on exactly one line
    int linesz = popcount32(lines[0]);
    for (int i = 0; i < L; i++) {
        if (popcount32(lines[i]) != linesz) { fprintf(stderr, "DESIGN-FAIL line size\n"); return 3; }
    }
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) {
        int c = 0;
        for (int k = 0; k < L; k++) if (((lines[k] >> i) & 1) && ((lines[k] >> j) & 1)) c++;
        if (c != 1) { fprintf(stderr, "DESIGN-FAIL pair (%d,%d) on %d lines\n", i, j, c); return 3; }
    }

    // lines through each point
    int *ltCnt = calloc(n, sizeof(int));
    int **lt = malloc(sizeof(int *) * n);
    for (int p = 0; p < n; p++) {
        lt[p] = malloc(sizeof(int) * L);
        for (int k = 0; k < L; k++) if ((lines[k] >> p) & 1) lt[p][ltCnt[p]++] = k;
    }

    uint32_t size = 1u << n;
    uint8_t *safe = calloc(size, 1);
    uint8_t *g = calloc(size, 1);
    safe[0] = 1;
    for (uint32_t m = 1; m < size; m++) {
        int p = __builtin_ctz(m & (-m));
        uint32_t m2 = m & (m - 1);
        if (!safe[m2]) continue;
        int ok = 1;
        for (int k = 0; k < ltCnt[p]; k++) {
            if (popcount32(m & lines[lt[p][k]]) > s) { ok = 0; break; }
        }
        safe[m] = (uint8_t)ok;
    }
    int maxG = 0;
    uint64_t totalSafe = 0;
    uint64_t gHist[64] = {0};
    uint64_t termBySize[32] = {0};
    uint64_t sizeG[32][64] = {0};
    for (int64_t mm = (int64_t)size - 1; mm >= 0; mm--) {
        uint32_t m = (uint32_t)mm;
        if (!safe[m]) continue;
        uint8_t seen[64] = {0};
        int anyChild = 0;
        for (int p = 0; p < n; p++) {
            if ((m >> p) & 1) continue;
            uint32_t c = m | (1u << p);
            if (!safe[c]) continue;
            anyChild = 1;
            seen[g[c]] = 1;
        }
        int gm = 0;
        if (anyChild) { while (seen[gm]) gm++; }
        if (gm > 63) { fprintf(stderr, "grundy overflow\n"); return 4; }
        g[m] = (uint8_t)gm;
        if (gm > maxG) maxG = gm;
        int sz = popcount32(m);
        totalSafe++;
        gHist[gm]++;
        if (!anyChild) termBySize[sz]++;
        sizeG[sz][gm]++;
    }

    printf("{\"boardfile\": \"%s\", \"n\": %d, \"numLines\": %d, \"s\": %d, \"totalSafe\": %llu, \"gEmpty\": %u, \"maxG\": %d, \"gHistogram\": {",
           argv[1], n, L, s, (unsigned long long)totalSafe, g[0], maxG);
    int first = 1;
    for (int v = 0; v <= maxG; v++) {
        if (!gHist[v]) continue;
        printf("%s\"%d\": %llu", first ? "" : ", ", v, (unsigned long long)gHist[v]);
        first = 0;
    }
    printf("}, \"terminalsBySize\": [");
    first = 1;
    for (int sz = 0; sz < 32; sz++) {
        if (termBySize[sz]) { printf("%s[%d, %llu]", first ? "" : ", ", sz, (unsigned long long)termBySize[sz]); first = 0; }
    }
    printf("], \"sizeGTable\": [");
    first = 1;
    for (int sz = 0; sz < 32; sz++) {
        int any = 0;
        for (int v = 0; v <= maxG; v++) if (sizeG[sz][v]) any = 1;
        if (!any) continue;
        printf("%s{\"size\": %d, \"g\": {", first ? "" : ", ", sz);
        int f2 = 1;
        for (int v = 0; v <= maxG; v++) {
            if (!sizeG[sz][v]) continue;
            printf("%s\"%d\": %llu", f2 ? "" : ", ", v, (unsigned long long)sizeG[sz][v]);
            f2 = 0;
        }
        printf("}}");
        first = 0;
    }
    printf("]}\n");
    return 0;
}
