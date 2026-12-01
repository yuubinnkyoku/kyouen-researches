/* mfind.c -- WalkSAT / min-conflicts for m-ovoids of W(3,7).
 *
 * Board: "400 400" then 400 lines of 8 point ids.
 * Want 0/1 x with sum_{p in L} x_p = m for all lines (this forces |supp x| = 50m).
 * Cost F = sum_L |lsum[L] - m|;  F = 0  <=>  m-ovoid.
 * Moves: single-point flips (weight floats, F=0 pins it).
 *
 * usage: mfind board m forbidfile seed maxiters_cap seconds_budget [out]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define NP 400
#define NL 400
#define K 8

static int line_pts[NL][K];
static int pt_lines[NP][K];
static int allowed[NP];
static int inS[NP];
static int lsum[NL];
static int m_target;

static unsigned long long rs = 88172645463325252ULL;
static inline unsigned long long xrand(void) {
    rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs;
}
static inline int randint(int n) { return (int)(xrand() % (unsigned long long)n); }

static int load_board(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) { fprintf(stderr, "cannot open %s\n", path); return 0; }
    int a, b;
    if (fscanf(f, "%d %d", &a, &b) != 2) return 0;
    if (a != NP || b != NL) { fprintf(stderr, "bad header\n"); return 0; }
    for (int i = 0; i < NL; i++)
        for (int j = 0; j < K; j++)
            if (fscanf(f, "%d", &line_pts[i][j]) != 1) return 0;
    fclose(f);
    for (int p = 0; p < NP; p++) for (int j = 0; j < K; j++) pt_lines[p][j] = -1;
    for (int i = 0; i < NL; i++)
        for (int j = 0; j < K; j++) {
            int p = line_pts[i][j], s = 0;
            while (s < K && pt_lines[p][s] != -1) s++;
            pt_lines[p][s] = i;
        }
    return 1;
}

static inline int cl(int s) { int d = s - m_target; return d < 0 ? -d : d; }

static inline int add_delta(int q) {
    int d = 0;
    for (int j = 0; j < K; j++) { int L = pt_lines[q][j]; d += cl(lsum[L] + 1) - cl(lsum[L]); }
    return d;
}
static inline int rem_delta(int p) {
    int d = 0;
    for (int j = 0; j < K; j++) { int L = pt_lines[p][j]; d += cl(lsum[L] - 1) - cl(lsum[L]); }
    return d;
}
static inline void do_add(int q) { inS[q] = 1; for (int j = 0; j < K; j++) lsum[pt_lines[q][j]]++; }
static inline void do_rem(int p) { inS[p] = 0; for (int j = 0; j < K; j++) lsum[pt_lines[p][j]]--; }

static int total_cost(void) { int F = 0; for (int i = 0; i < NL; i++) F += cl(lsum[i]); return F; }

int main(int argc, char **argv) {
    if (argc < 7) {
        fprintf(stderr, "usage: %s board m forbidfile seed maxiters seconds [out]\n", argv[0]);
        return 1;
    }
    const char *board = argv[1];
    m_target = atoi(argv[2]);
    const char *ff = argv[3];
    unsigned long long seed = strtoull(argv[4], NULL, 10);
    long maxiters = atol(argv[5]);
    double budget = atof(argv[6]);
    const char *out = (argc > 7) ? argv[7] : NULL;
    rs ^= seed * 0x9E3779B97F4A7C15ULL + 0x51ED270BULL;

    if (!load_board(board)) return 1;
    for (int p = 0; p < NP; p++) allowed[p] = 1;
    if (strcmp(ff, "-") != 0) {
        FILE *f = fopen(ff, "r");
        if (!f) { fprintf(stderr, "cannot open %s\n", ff); return 1; }
        int x;
        while (fscanf(f, "%d", &x) == 1) if (x >= 0 && x < NP) allowed[x] = 0;
        fclose(f);
    }
    int navail = 0; for (int p = 0; p < NP; p++) navail += allowed[p];
    if (navail < m_target * 50) { fprintf(stderr, "too few allowed\n"); return 2; }

    clock_t t0 = clock();
    static long tabu[NP];
    long best_global = 1L << 30;
    long total_iters = 0;

    for (int trial = 0; trial < 100000; trial++) {
        /* random init: each allowed point in with prob ~ m/(q+1) */
        memset(inS, 0, sizeof(inS));
        memset(lsum, 0, sizeof(lsum));
        for (int p = 0; p < NP; p++) tabu[p] = -1;
        for (int p = 0; p < NP; p++) {
            if (!allowed[p]) continue;
            if (randint(8) < m_target) {
                inS[p] = 1;
                for (int j = 0; j < K; j++) lsum[pt_lines[p][j]]++;
            }
        }
        long F = total_cost();
        long bestF = F;
        for (long it = 0; it < maxiters; it++) {
            total_iters++;
            if (F == 0) break;
            if ((it & 0x3FF) == 0 && ((double)(clock() - t0)) / CLOCKS_PER_SEC > budget) {
                if (F == 0) break;
                goto done_time;
            }
            /* pick a violated line (probabilistic: try a few) */
            int L = -1;
            for (int t = 0; t < 30; t++) {
                int c = randint(NL);
                if (lsum[c] != m_target) { L = c; break; }
            }
            if (L < 0) {
                for (int c = 0; c < NL; c++) if (lsum[c] != m_target) { L = c; break; }
            }
            if (L < 0) break;
            int over = (lsum[L] > m_target);
            int best = 1 << 30, bpt = -1, bd = 0;
            int noise = (randint(100) < 8);
            for (int j = 0; j < K; j++) {
                int p = line_pts[L][j];
                if (over) {
                    if (!inS[p]) continue;
                    int d = rem_delta(p);
                    int is_tabu = (tabu[p] > it);
                    if (is_tabu && F + d >= bestF) continue;
                    if (noise) { if (randint(3) == 0) { best = d; bpt = p; bd = -1; } continue; }
                    if (d < best || (d == best && (xrand() & 3) == 0)) { best = d; bpt = p; bd = -1; }
                } else {
                    if (inS[p] || !allowed[p]) continue;
                    int d = add_delta(p);
                    int is_tabu = (tabu[p] > it);
                    if (is_tabu && F + d >= bestF) continue;
                    if (noise) { if (randint(3) == 0) { best = d; bpt = p; bd = +1; } continue; }
                    if (d < best || (d == best && (xrand() & 3) == 0)) { best = d; bpt = p; bd = +1; }
                }
            }
            if (bpt < 0) { it--; continue; }
            if (bd > 0) do_add(bpt); else do_rem(bpt);
            F += best;
            tabu[bpt] = it + 4 + randint(8);
            if (F < bestF) { bestF = F; if (F < 40) fprintf(stderr, "  t%d it%ld F=%ld\n", trial, it, F); }
        }
        if (F < best_global) { best_global = F; fprintf(stderr, "trial %d: F=%ld (iters %ld)\n", trial, F, total_iters); }
        if (F == 0) {
            int w = 0; for (int p = 0; p < NP; p++) w += inS[p];
            fprintf(stderr, "SOLVED trial=%d F=0 weight=%d\n", trial, w);
            if (out) {
                FILE *g = fopen(out, "w");
                for (int p = 0; p < NP; p++) if (inS[p]) fprintf(g, "%d\n", p);
                fclose(g);
            } else {
                for (int p = 0; p < NP; p++) if (inS[p]) printf("%d ", p);
                printf("\n");
            }
            return 0;
        }
    }
done_time:
    /* dump the best-effort configuration seen in the last trial */
    {
        FILE *g = fopen("best_effort.txt", "w");
        for (int p = 0; p < NP; p++) if (inS[p]) fprintf(g, "%d ", p);
        fprintf(g, "\nF %ld\n", bestF);
        fclose(g);
    }
    fprintf(stderr, "FAILED best=%ld iters=%ld bestF_last_trial=%ld\n", best_global, total_iters, bestF);
    return 3;
}


