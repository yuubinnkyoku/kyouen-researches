/* Fast multithreaded simulated annealing for split defect of 200-line m4 covers.
 *
 * fixed100 mode: H subset C, |H|=100; E = sum_p max(load_p-2,0), D = 2E
 * (total deviation from 2 is zero at size 100, so D=2E exactly).
 * free mode: H any subset of C; energy D = sum_p |load_p-2| (single-line flips).
 *
 * Every reported value is recomputed exactly from the best selected set:
 * these are heuristic UPPER BOUNDS on D(C), never optimality claims.
 *
 * Usage:
 *   sa_defect geom.txt masks.txt out.bin mode steps restarts T0 T1 seed threads [vary]
 *   mode = fixed | free
 * out.bin: sequence of packed Rec records, one per input mask, in file order.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>
#ifdef _OPENMP
#include <omp.h>
#endif

#define NL 400
#define NP 400
#define K 8
#define MAXM 12000

static int lines[NL][K];
static int16_t inter[NL][NL]; /* shared point or -1 */

static inline uint64_t rng_next(uint64_t *s) {
    uint64_t x = *s;
    x ^= x >> 12; x ^= x << 25; x ^= x >> 27;
    *s = x;
    return x * 2685821657736338717ULL;
}
static inline double rng_d(uint64_t *s) {
    return (rng_next(s) >> 11) * (1.0 / 9007199254740992.0);
}
static inline int rng_i(uint64_t *s, int n) {
    return (int)((rng_next(s) >> 32) % (uint64_t)n);
}

typedef struct __attribute__((packed)) {
    uint32_t idx;
    int32_t E;
    int32_t D;
    uint32_t hist[5];
    uint16_t nsel;
    uint16_t pad;
    uint16_t H[200];
} Rec;

typedef struct {
    int idx;
    int Ebest;
    int Dbest;
} Res;

/* fixed |H|=100 swap SA. Returns E of best, fills bestGlobal (sorted). */
static int anneal_fixed(const int *C, uint64_t seed, long long steps, double T0, double T1, int *bestGlobal, int *bestEout) {
    int perm[200];
    for (int i = 0; i < 200; i++) perm[i] = i;
    for (int i = 0; i < 100; i++) {
        int j = i + rng_i(&seed, 200 - i);
        int t = perm[i]; perm[i] = perm[j]; perm[j] = t;
    }
    int S[100], NS[100];
    for (int i = 0; i < 100; i++) { S[i] = C[perm[i]]; NS[i] = C[perm[100 + i]]; }
    uint8_t loads[400];
    memset(loads, 0, sizeof(loads));
    for (int i = 0; i < 100; i++) {
        const int *L = lines[S[i]];
        for (int k = 0; k < K; k++) loads[L[k]]++;
    }
    int E = 0;
    for (int p = 0; p < 400; p++) if (loads[p] > 2) E += loads[p] - 2;
    int bestE = E;
    int bestS[100];
    memcpy(bestS, S, sizeof(S));
    double T = T0;
    double ratio_per = (steps > 1) ? pow(T1 / T0, 1.0 / (double)steps) : 1.0;
    double ap[9];
    int recompute = 1, counter = 0;
    for (long long it = 0; it < steps; it++) {
        if (recompute) {
            for (int d = 1; d <= 8; d++) ap[d] = exp(-d / T);
            recompute = 0;
        }
        int ia = rng_i(&seed, 100), ib = rng_i(&seed, 100);
        int a = S[ia], b = NS[ib];
        int q = inter[a][b];
        int d = 0;
        const int *la = lines[a];
        for (int k = 0; k < K; k++) { int p = la[k]; if (p != q && loads[p] >= 3) d--; }
        const int *lb = lines[b];
        for (int k = 0; k < K; k++) { int p = lb[k]; if (p != q && loads[p] >= 2) d++; }
        int accept = 0;
        if (d <= 0) accept = 1;
        else if (rng_d(&seed) < ap[d]) accept = 1;
        if (accept) {
            for (int k = 0; k < K; k++) { int p = la[k]; if (p != q) loads[p]--; }
            for (int k = 0; k < K; k++) { int p = lb[k]; if (p != q) loads[p]++; }
            E += d;
            S[ia] = b; NS[ib] = a;
#ifdef SA_CHECK
            { int Ee = 0; for (int p = 0; p < 400; p++) if (loads[p] > 2) Ee += loads[p] - 2;
              if (Ee != E) { fprintf(stderr, "DRIFT step %lld a=%d b=%d q=%d d=%d E=%d Ee=%d\n", it, a, b, q, d, E, Ee); exit(9); } }
#endif
            if (E < bestE) {
                bestE = E;
                memcpy(bestS, S, sizeof(S));
                if (bestE == 0) break;
            }
        }
        T *= ratio_per;
        if (++counter >= 128) { counter = 0; recompute = 1; }
    }
    for (int i = 0; i < 100; i++) bestGlobal[i] = bestS[i];
    /* sort ascending */
    for (int i = 1; i < 100; i++) {
        int v = bestGlobal[i], j = i - 1;
        while (j >= 0 && bestGlobal[j] > v) { bestGlobal[j + 1] = bestGlobal[j]; j--; }
        bestGlobal[j + 1] = v;
    }
    *bestEout = bestE;
    return bestE;
}

/* free-size flip SA over the 200 lines of C. Energy D=sum |load-2|. */
static int anneal_free(const int *C, uint64_t seed, long long steps, double T0, double T1, int *bestGlobal, int *bestDout, int *nselOut) {
    int perm[200];
    for (int i = 0; i < 200; i++) perm[i] = i;
    for (int i = 0; i < 100; i++) {
        int j = i + rng_i(&seed, 200 - i);
        int t = perm[i]; perm[i] = perm[j]; perm[j] = t;
    }
    uint8_t sel[200];
    memset(sel, 0, sizeof(sel));
    uint8_t loads[400];
    memset(loads, 0, sizeof(loads));
    for (int i = 0; i < 100; i++) {
        int l = perm[i];
        sel[l] = 1;
        const int *L = lines[C[l]];
        for (int k = 0; k < K; k++) loads[L[k]]++;
    }
    int D = 0;
    for (int p = 0; p < 400; p++) D += abs((int)loads[p] - 2);
    int bestD = D;
    uint8_t bestSel[200];
    memcpy(bestSel, sel, sizeof(sel));
    double T = T0;
    double ratio_per = (steps > 1) ? pow(T1 / T0, 1.0 / (double)steps) : 1.0;
    double ap[9];
    int recompute = 1, counter = 0;
    for (long long it = 0; it < steps; it++) {
        if (recompute) {
            for (int d = 1; d <= 8; d++) ap[d] = exp(-d / T);
            recompute = 0;
        }
        int l = rng_i(&seed, 200);
        const int *L = lines[C[l]];
        int d = 0;
        if (sel[l]) {
            for (int k = 0; k < K; k++) { int p = L[k]; int lp = loads[p]; d += (lp <= 2) ? 1 : -1; }
        } else {
            for (int k = 0; k < K; k++) { int p = L[k]; int lp = loads[p]; d += (lp >= 2) ? 1 : -1; }
        }
        int accept = 0;
        if (d <= 0) accept = 1;
        else if (rng_d(&seed) < ap[d]) accept = 1;
        if (accept) {
            if (sel[l]) {
                sel[l] = 0;
                for (int k = 0; k < K; k++) loads[L[k]]--;
            } else {
                sel[l] = 1;
                for (int k = 0; k < K; k++) loads[L[k]]++;
            }
            D += d;
            if (D < bestD) {
                bestD = D;
                memcpy(bestSel, sel, sizeof(sel));
                if (bestD == 0) break;
            }
        }
        T *= ratio_per;
        if (++counter >= 128) { counter = 0; recompute = 1; }
    }
    int ns = 0;
    for (int l = 0; l < 200; l++) if (bestSel[l]) bestGlobal[ns++] = C[l];
    /* C already ascending, so global ids ascending */
    *bestDout = bestD;
    *nselOut = ns;
    return bestD;
}

static void usage(void) {
    fprintf(stderr, "usage: sa_defect geom.txt masks.txt out.bin fixed|free steps restarts T0 T1 seed threads [vary]\n");
}

int main(int argc, char **argv) {
    if (argc < 10) { usage(); return 2; }
    const char *geof = argv[1], *maskf = argv[2], *outf = argv[3];
    const char *mode = argv[4];
    long long steps = atoll(argv[5]);
    int restarts = atoi(argv[6]);
    double T0 = atof(argv[7]), T1 = atof(argv[8]);
    uint64_t baseSeed = strtoull(argv[9], NULL, 10);
    int threads = argc > 10 ? atoi(argv[10]) : 1;
    int vary = argc > 11 ? atoi(argv[11]) : 0;
    FILE *fg = fopen(geof, "r");
    if (!fg) { perror("geom"); return 2; }
    for (int l = 0; l < NL; l++) for (int k = 0; k < K; k++) { if (fscanf(fg, "%d", &lines[l][k]) != 1) { fprintf(stderr, "bad geom\n"); return 2; } }
    fclose(fg);
    for (int i = 0; i < NL; i++) for (int j = 0; j < NL; j++) inter[i][j] = -1;
    for (int p = 0; p < NP; p++) {
        int ls[8], n = 0;
        for (int l = 0; l < NL; l++) for (int k = 0; k < K; k++) if (lines[l][k] == p) { if (n < 8) ls[n] = l; n++; }
        if (n != 8) { fprintf(stderr, "point %d on %d lines\n", p, n); return 2; }
        for (int i = 0; i < 8; i++) for (int j = 0; j < 8; j++) if (i != j) {
            if (inter[ls[i]][ls[j]] != -1 && inter[ls[i]][ls[j]] != p) { fprintf(stderr, "two shared pts\n"); return 2; }
            inter[ls[i]][ls[j]] = p;
        }
    }
    static char hexes[MAXM][104];
    int M = 0;
    FILE *fm = fopen(maskf, "r");
    if (!fm) { perror("masks"); return 2; }
    while (fgets(hexes[M], sizeof(hexes[M]), fm)) {
        char *t = hexes[M]; while (*t == ' ' || *t == '\t') t++;
        char *e = t + strlen(t); while (e > t && (e[-1] == '\n' || e[-1] == '\r' || e[-1] == ' ')) *--e = 0;
        if (!*t) continue;
        if (t != hexes[M]) memmove(hexes[M], t, strlen(t) + 1);
        M++;
        if (M > MAXM) { fprintf(stderr, "too many masks\n"); return 2; }
    }
    fclose(fm);
    static uint64_t bits[MAXM][7];
    for (int i = 0; i < M; i++) {
        int len = (int)strlen(hexes[i]);
        for (int w = 0; w < 7; w++) bits[i][w] = 0;
        for (int d = 0; d < len; d++) {
            char ch = hexes[i][len - 1 - d];
            int v;
            if (ch >= '0' && ch <= '9') v = ch - '0';
            else if (ch >= 'a' && ch <= 'f') v = ch - 'a' + 10;
            else if (ch >= 'A' && ch <= 'F') v = ch - 'A' + 10;
            else { fprintf(stderr, "bad hex char mask %d\n", i); return 2; }
            for (int b = 0; b < 4; b++) if ((v >> b) & 1) {
                int l = d * 4 + b;
                if (l < NL) bits[i][l >> 6] |= 1ULL << (l & 63);
            }
        }
    }
    static Rec recs[MAXM];
    int isfixed = strcmp(mode, "fixed") == 0;
    if (!isfixed && strcmp(mode, "free") != 0) { usage(); return 2; }
    double wall0 = omp_get_wtime();
    long long totalsteps = 0;
    #pragma omp parallel for schedule(dynamic, 1) num_threads(threads) reduction(+:totalsteps)
    for (int idx = 0; idx < M; idx++) {
        int C[200], n = 0;
        for (int l = 0; l < NL; l++) if ((bits[idx][l >> 6] >> (l & 63)) & 1) C[n++] = l;
        if (n != 200) { fprintf(stderr, "mask %d has %d lines\n", idx, n); continue; }
        /* quick point load validation =4 */
        uint8_t ld[400]; memset(ld, 0, sizeof(ld));
        for (int i = 0; i < 200; i++) for (int k = 0; k < K; k++) ld[lines[C[i]][k]]++;
        int bad = 0; for (int p = 0; p < 400; p++) if (ld[p] != 4) bad++;
        if (bad) { fprintf(stderr, "mask %d not m4 (%d bad pts)\n", idx, bad); continue; }
        int bestH[200]; memset(bestH, 0, sizeof(bestH));
        int bestVal = 1 << 30, bestN = 0;
        for (int r = 0; r < restarts; r++) {
            uint64_t seed = baseSeed ^ ((uint64_t)(idx + 1) * 0x9E3779B97F4A7C15ULL) ^ ((uint64_t)(r + 1) * 0xD1B54A32D192ED03ULL);
            if (seed == 0) seed = 0x1234567;
            rng_next(&seed); rng_next(&seed);
            int H[200]; memset(H, 0, sizeof(H));
            int val;
            double t0 = T0, t1 = T1;
            if (vary) {
                /* spread initial temperatures across restarts, same endpoint */
                double f = (restarts > 1) ? (double)r / (double)(restarts - 1) : 0.5;
                t0 = T0 * (0.55 + 0.9 * f);
                t1 = T1 * (0.7 + 0.6 * f);
            }
            if (isfixed) {
                anneal_fixed(C, seed, steps, t0, t1, H, &val);
                if (val < bestVal) { bestVal = val; memcpy(bestH, H, sizeof(H)); bestN = 100; }
            } else {
                int ns = 0;
                anneal_free(C, seed, steps, t0, t1, H, &val, &ns);
                if (val < bestVal) { bestVal = val; memcpy(bestH, H, sizeof(H)); bestN = ns; }
            }
            totalsteps += steps;
            if (bestVal == 0) break;
        }
        /* exact recompute */
        uint8_t ld2[400]; memset(ld2, 0, sizeof(ld2));
        int nsel = 0;
        int nlim = isfixed ? 100 : bestN;
        for (int i = 0; i < nlim; i++) { nsel++; for (int k = 0; k < K; k++) ld2[lines[bestH[i]][k]]++; }
        int Ee = 0, De = 0; uint32_t hist[5] = {0, 0, 0, 0, 0};
        for (int p = 0; p < 400; p++) {
            int v = ld2[p];
            if (v > 2) Ee += v - 2;
            De += abs(v - 2);
            if (v < 0 || v > 4) { fprintf(stderr, "bad load\n"); }
            hist[v]++;
        }
        Rec *R = &recs[idx];
        R->idx = idx;
        R->E = Ee; R->D = De;
        memcpy(R->hist, hist, sizeof(hist));
        R->nsel = nsel;
        R->pad = 0;
        memset(R->H, 0, 200);
        for (int i = 0; i < nsel; i++) R->H[i] = (uint16_t)bestH[i];
        if (isfixed && bestVal != Ee) { fprintf(stderr, "internal mismatch idx %d bestVal %d Ee %d\n", idx, bestVal, Ee); }
        if (!isfixed && bestVal != De) { fprintf(stderr, "internal mismatch free idx %d bestVal %d De %d\n", idx, bestVal, De); }
        if (isfixed && bestN != 100) { fprintf(stderr, "bad nsel\n"); }
    }
    double wall = omp_get_wtime() - wall0;
    FILE *fo = fopen(outf, "wb");
    if (!fo) { perror("out"); return 2; }
    fwrite(recs, sizeof(Rec), M, fo);
    fclose(fo);
    /* summary */
    int histE[201]; memset(histE, 0, sizeof(histE));
    int minVal = 1 << 30; int cntMin = 0, cntLE = 0;
    for (int i = 0; i < M; i++) {
        int v = isfixed ? recs[i].E : recs[i].D;
        if (v >= 0 && v <= 200) histE[v]++;
        if (v < minVal) { minVal = v; cntMin = 1; }
        else if (v == minVal) cntMin++;
    }
    fprintf(stderr, "mode=%s masks=%d restarts=%d steps/restart=%lld threads=%d wall=%.2fs total_steps=%lld rate=%.1fM/s\n",
            mode, M, restarts, steps, threads, wall, totalsteps, totalsteps / wall / 1e6);
    fprintf(stderr, "min %s = %d (count %d)\n", isfixed ? "E" : "D", minVal, cntMin);
    fprintf(stderr, "distribution:");
    for (int v = 0; v <= 200; v++) if (histE[v]) fprintf(stderr, " %d:%d", v, histE[v]);
    fprintf(stderr, "\n");
    return 0;
}
