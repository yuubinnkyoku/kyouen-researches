/* Local search for K(s) witnesses on a generalised quadrangle board.
 *
 * Modes
 *   exact  m  : find S with |S| = m*(q^2+1) and |S cap L| = m for every line
 *               (an m-ovoid).  Objective E = sum_L (c_L - m)^2, target 0.
 *   max    s  : find a large S with |S cap L| <= s for every line
 *               (a partial s-ovoid).  Objective G = |S| - PEN*sum max(0,c_L-s)^2.
 *
 * Options: --board FILE  --out FILE  --mode exact|max  --m M  --s S
 *          --allowed FILE (point indices allowed in S)  --init FILE
 *          --seed N  --iters N
 *
 * Build: gcc -O2 -o ls.exe ls.c -lm
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#define MAXP 400
#define MAXL 400
#define MAXW 16
#define PEN 100000.0

static int NP, NL, W;
static int LIN[MAXL][MAXW];
static int PL[MAXP][MAXW];       /* PL[p] = -1 terminated list of lines through p */
static int inS[MAXP], cnt[MAXL];
static int allow[MAXP];
static int memb[MAXP], nmemb;

static unsigned long long rs = 88172645463325252ULL;
static unsigned long long rnd(void) {
    rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs;
}
static int rndi(int n) { return (int)(rnd() % (unsigned)n); }
static double rnd01(void) { return (double)rnd() / 18446744073709551616.0; }

static void read_all(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) { fprintf(stderr, "cannot open board %s\n", path); exit(2); }
    int cap = 1 << 16, n = 0, x;
    int *tok = malloc(sizeof(int) * cap);
    while (fscanf(f, "%d", &x) == 1) {
        if (n == cap) { cap *= 2; tok = realloc(tok, sizeof(int) * cap); }
        tok[n++] = x;
    }
    fclose(f);
    NP = tok[0]; NL = tok[1];
    W = (n - 2) / NL;
    for (int i = 0; i < NL; i++)
        for (int k = 0; k < W; k++) LIN[i][k] = tok[2 + i * W + k];
    free(tok);
    static int deg[MAXP];
    for (int p = 0; p < NP; p++) deg[p] = 0;
    for (int i = 0; i < NL; i++)
        for (int k = 0; k < W; k++) { int p = LIN[i][k]; PL[p][deg[p]++] = i; }
    for (int p = 0; p < NP; p++) PL[p][deg[p]] = -1;
}

static void recompute(void) {
    for (int i = 0; i < NL; i++) cnt[i] = 0;
    nmemb = 0;
    for (int p = 0; p < NP; p++) {
        if (!inS[p]) continue;
        memb[nmemb++] = p;
        for (int k = 0; PL[p][k] >= 0; k++) cnt[PL[p][k]]++;
    }
}

static long long exact_energy(int m) {
    long long e = 0;
    for (int i = 0; i < NL; i++) { long long d = cnt[i] - m; e += d * d; }
    return e;
}

static long long maxpen(int s) {
    long long p = 0;
    for (int i = 0; i < NL; i++) if (cnt[i] > s) { long long d = cnt[i] - s; p += d * d; }
    return p;
}

static int shared_line(int a, int b) {
    for (int i = 0; PL[a][i] >= 0; i++)
        for (int j = 0; PL[b][j] >= 0; j++)
            if (PL[a][i] == PL[b][j]) return PL[a][i];
    return -1;
}

static long long delta_pairsq(int a, int b, int m) {
    int sh = shared_line(a, b);
    long long d = 0;
    for (int i = 0; PL[a][i] >= 0; i++) {
        int L = PL[a][i]; if (L == sh) continue;
        long long c = cnt[L];
        d += (c - 1 - m) * (c - 1 - m) - (c - m) * (c - m);
    }
    for (int i = 0; PL[b][i] >= 0; i++) {
        int L = PL[b][i]; if (L == sh) continue;
        long long c = cnt[L];
        d += (c + 1 - m) * (c + 1 - m) - (c - m) * (c - m);
    }
    return d;
}

static long long dpen(int p, int s) {
    long long d = 0;
    if (inS[p]) {
        for (int i = 0; PL[p][i] >= 0; i++) {
            int c = cnt[PL[p][i]];
            long long a = c > s ? (long long)(c - s) * (c - s) : 0;
            long long b = c - 1 > s ? (long long)(c - 1 - s) * (c - 1 - s) : 0;
            d += b - a;
        }
    } else {
        for (int i = 0; PL[p][i] >= 0; i++) {
            int c = cnt[PL[p][i]];
            long long a = c > s ? (long long)(c - s) * (c - s) : 0;
            long long b = c + 1 > s ? (long long)(c + 1 - s) * (c + 1 - s) : 0;
            d += b - a;
        }
    }
    return d;
}

static void apply_flip(int p) {
    if (inS[p]) {
        inS[p] = 0;
        for (int i = 0; PL[p][i] >= 0; i++) cnt[PL[p][i]]--;
    } else {
        inS[p] = 1;
        for (int i = 0; PL[p][i] >= 0; i++) cnt[PL[p][i]]++;
    }
}

static void dump(const char *path, int s, int m, const char *mode, long long extra) {
    FILE *f = fopen(path, "w");
    recompute();
    int maxc = 0;
    for (int i = 0; i < NL; i++) if (cnt[i] > maxc) maxc = cnt[i];
    fprintf(f, "{\"mode\": \"%s\", \"s\": %d, \"m\": %d, \"size\": %d, \"max_line_count\": %d, \"extra\": %lld, \"points\": [",
            mode, s, m, nmemb, maxc, extra);
    for (int i = 0; i < nmemb; i++) fprintf(f, "%s%d", i ? ", " : "", memb[i]);
    fprintf(f, "]}\n");
    fclose(f);
}

int main(int argc, char **argv) {
    const char *mode = NULL, *board = NULL, *out = NULL, *allowed = NULL, *init = NULL;
    int s = -1, m = -1, seed = 1;
    long long iters = 2000000;
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--mode")) mode = argv[++i];
        else if (!strcmp(argv[i], "--board")) board = argv[++i];
        else if (!strcmp(argv[i], "--s")) s = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--m")) m = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--seed")) seed = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--iters")) iters = atoll(argv[++i]);
        else if (!strcmp(argv[i], "--out")) out = argv[++i];
        else if (!strcmp(argv[i], "--allowed")) allowed = argv[++i];
        else if (!strcmp(argv[i], "--init")) init = argv[++i];
        else { fprintf(stderr, "unknown arg %s\n", argv[i]); return 2; }
    }
    if (!mode || !board || !out) { fprintf(stderr, "need --mode --board --out\n"); return 2; }
    rs = 88172645463325252ULL ^ (unsigned long long)(seed * 2654435761u + 1);
    for (int i = 0; i < 8; i++) rnd();

    read_all(board);
    for (int p = 0; p < NP; p++) { allow[p] = 1; inS[p] = 0; }
    if (allowed) {
        for (int p = 0; p < NP; p++) allow[p] = 0;
        FILE *f = fopen(allowed, "r");
        if (!f) { fprintf(stderr, "cannot open allowed %s\n", allowed); return 2; }
        int x;
        while (fscanf(f, "%d", &x) == 1) if (x >= 0 && x < NP) allow[x] = 1;
        fclose(f);
    }

    if (!strcmp(mode, "exact")) {
        if (m < 1) { fprintf(stderr, "need --m\n"); return 2; }
        int target = m * NP / W;          /* m * (q^2+1) */
        int placed = 0;
        while (placed < target) {
            int p = rndi(NP);
            if (inS[p] || !allow[p]) continue;
            inS[p] = 1; placed++;
        }
        recompute();
        long long E = exact_energy(m), best = E;
        double T;
        for (long long it = 0; it < iters; it++) {
            if (E == 0) break;
            T = 2.0 * (1.0 - (double)it / (double)iters) + 0.15;
            int a = memb[rndi(nmemb > 0 ? nmemb : 1)];
            int b = rndi(NP);
            if (inS[b] || !allow[b] || b == a) continue;
            long long d = delta_pairsq(a, b, m);
            if (d <= 0 || rnd01() < exp(-(double)d / T)) {
                int sh = shared_line(a, b);
                inS[a] = 0; inS[b] = 1;
                for (int i = 0; PL[a][i] >= 0; i++) if (PL[a][i] != sh) cnt[PL[a][i]]--;
                for (int i = 0; PL[b][i] >= 0; i++) if (PL[b][i] != sh) cnt[PL[b][i]]++;
                for (int i = 0; i < nmemb; i++) if (memb[i] == a) { memb[i] = b; break; }
                E += d;
                if (E < best) best = E;
            }
        }
        recompute();
        dump(out, -1, m, "exact", exact_energy(m));
        fprintf(stderr, "mode=exact m=%d E=%lld best_seen=%lld target_size=%d\n",
                m, exact_energy(m), best, target);
        return 0;
    }

    if (!strcmp(mode, "max")) {
        if (s < 1) { fprintf(stderr, "need --s\n"); return 2; }
        if (init) {
            FILE *f = fopen(init, "r");
            if (f) { int x; while (fscanf(f, "%d", &x) == 1) if (x >= 0 && x < NP) inS[x] = 1; fclose(f); }
        }
        recompute();
        int size = nmemb;
        double G = size - PEN * (double)maxpen(s);
        int bestSize = (maxpen(s) == 0) ? size : -1;
        static int bestSet[MAXP];
        for (int p = 0; p < NP; p++) bestSet[p] = inS[p];
        double T;
        long long stall = 0;
        for (long long it = 0; it < iters; it++) {
            T = 1.0 * (1.0 - (double)it / (double)iters) + 0.05;
            int p = rndi(NP);
            if (!allow[p]) continue;
            long long dp = dpen(p, s);
            int ds = inS[p] ? -1 : 1;
            double dG = (double)ds - PEN * (double)dp;
            if (dG >= 0 || rnd01() < exp(dG / T)) {
                apply_flip(p);
                G += dG;
                size += ds;
                if (maxpen(s) == 0 && size > bestSize) {
                    bestSize = size;
                    for (int q = 0; q < NP; q++) bestSet[q] = inS[q];
                    stall = 0;
                } else stall++;
            }
            if (stall > 3000000LL) {
                for (int k = 0; k < 3 + rndi(4); k++) {
                    int r = rndi(NP);
                    if (allow[r]) apply_flip(r);
                }
                recompute();
                size = nmemb;
                G = size - PEN * (double)maxpen(s);
                stall = 0;
            }
        }
        for (int p = 0; p < NP; p++) inS[p] = bestSet[p];
        recompute();
        dump(out, s, -1, "max", maxpen(s));
        fprintf(stderr, "mode=max s=%d best_size=%d final_size=%d final_pen=%lld\n",
                s, bestSize, nmemb, maxpen(s));
        return 0;
    }

    fprintf(stderr, "unknown mode %s\n", mode);
    return 2;
}
