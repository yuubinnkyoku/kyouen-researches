/* Constrained tabu / simulated-annealing swap local search for m4 covers
 * containing forced target side T (24 lines) and avoiding forbidden side F (24 lines).
 * State: C = T union S, |S|=176, S subset of 352 lines outside T union F.
 * Move: swap out L in S, swap in M in (allowed \ S).
 * Energy E = sum_p (load_p - 4)^2 = 2*I - 4800, exact m4 iff E=0.
 * Delta for swapping out L and in M:
 *   Rrank[L] = sum_{p in L} (1 - 2 dev_p)
 *   Arank[M] = sum_{p in M} (1 + 2 dev_p)
 *   delta = Rrank[L] + Arank[M] - 2*|L cap M|
 * where dev_p = load_p - 4 before move.
 *
 * usage: ls_repair geom.txt target.txt forbid.txt C0.txt out.txt seed iters mode T0 T1
 * mode 0 = tabu, mode 1 = SA.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>

#define N 400
#define NL 400
#define LPT 8
static int lpts[NL][LPT];
static unsigned char inter[NL][NL];
static int is_target[NL], is_forbid[NL];

static inline uint64_t rng64(uint64_t *s) {
    uint64_t x = *s;
    x ^= x << 13; x ^= x >> 7; x ^= x << 17;
    *s = x;
    return x;
}
static inline double rngd(uint64_t *s) { return (rng64(s) >> 11) * (1.0 / 9007199254740992.0); }

static int load[N], inS[NL], sel[NL], nsel;
static int Rrank[NL], Arank[NL];
static int E;

static void recompute_ranks(void) {
    for (int li = 0; li < NL; li++) {
        int r = 0, a = 0;
        for (int k = 0; k < LPT; k++) { int d = load[lpts[li][k]] - 4; r += 1 - 2 * d; a += 1 + 2 * d; }
        Rrank[li] = r; Arank[li] = a;
    }
}
static inline int delta_only(int l, int m) {
    return Rrank[l] + Arank[m] - 2 * inter[l][m];
}
static void do_swap(int l, int m) {
    inS[l] = 0; inS[m] = 1;
    for (int i = 0; i < nsel; i++) if (sel[i] == l) { sel[i] = m; break; }
    for (int k = 0; k < LPT; k++) load[lpts[l][k]]--;
    for (int k = 0; k < LPT; k++) load[lpts[m][k]]++;
    E = 0; for (int p = 0; p < N; p++) { int d = load[p] - 4; E += d * d; }
    recompute_ranks();
}
static void recompute_all(const int *bestsel_or_sel, int n) {
    memset(load, 0, sizeof(load));
    memset(inS, 0, sizeof(inS));
    for (int li = 0; li < NL; li++) if (is_target[li]) for (int k = 0; k < LPT; k++) load[lpts[li][k]]++;
    for (int i = 0; i < n; i++) {
        int li = bestsel_or_sel[i];
        /* inS tracks only movable S membership; targets are kept separately via is_target */
        inS[li] = 1;
        for (int k = 0; k < LPT; k++) load[lpts[li][k]]++;
    }
    E = 0; for (int p = 0; p < N; p++) { int d = load[p] - 4; E += d * d; }
    recompute_ranks();
}

int main(int argc, char **argv) {
    if (argc < 7) { fprintf(stderr, "usage: %s geom.txt target.txt forbid.txt C0.txt out.txt seed [iters] [mode] [T0] [T1]\n", argv[0]); return 1; }
    FILE *f = fopen(argv[1], "r");
    if (!f) { fprintf(stderr, "cannot open geom\n"); return 2; }
    for (int li = 0; li < NL; li++) for (int k = 0; k < LPT; k++) { if (fscanf(f, "%d", &lpts[li][k]) != 1) { fprintf(stderr, "geom read fail\n"); return 2; } }
    fclose(f);
    for (int li = 0; li < NL; li++) for (int lj = 0; lj < NL; lj++) {
        int c = 0;
        for (int a = 0; a < LPT; a++) for (int b = 0; b < LPT; b++) if (lpts[li][a] == lpts[lj][b]) c++;
        inter[li][lj] = (unsigned char)c;
    }
    memset(is_target, 0, sizeof(is_target)); memset(is_forbid, 0, sizeof(is_forbid));
    int x;
    f = fopen(argv[2], "r"); if (!f) return 2; while (fscanf(f, "%d", &x) == 1) is_target[x] = 1; fclose(f);
    f = fopen(argv[3], "r"); if (!f) return 2; while (fscanf(f, "%d", &x) == 1) is_forbid[x] = 1; fclose(f);
    int C0[NL], nC0 = 0;
    f = fopen(argv[4], "r"); if (!f) return 2; while (fscanf(f, "%d", &x) == 1) C0[nC0++] = x; fclose(f);
    const char *outpath = argv[5];
    uint64_t rs = (uint64_t)strtoull(argv[6], NULL, 10) * 0x9e3779b97f4a7c15ULL + 0x1234567ULL;
    if (!rs) rs = 88172645463325252ULL;
    long iters = argc > 7 ? atol(argv[7]) : 200000L;
    int mode = argc > 8 ? atoi(argv[8]) : 0;
    double T0 = argc > 9 ? atof(argv[9]) : 3.0;
    double T1 = argc > 10 ? atof(argv[10]) : 0.05;

    /* Build initial S from C0: drop target lines into separate forced set, require forbid absent */
    int *initS = malloc(sizeof(int) * NL); int ni = 0;
    for (int i = 0; i < nC0; i++) { int li = C0[i]; if (is_forbid[li]) { fprintf(stderr, "C0 contains forbid %d\n", li); return 3; } if (!is_target[li]) initS[ni++] = li; }
    for (int li = 0; li < NL; li++) if (is_target[li]) { int found = 0; for (int i = 0; i < nC0; i++) if (C0[i] == li) found = 1; if (!found) { fprintf(stderr, "C0 missing target %d\n", li); return 3; } }
    nsel = ni;
    sel[0] = 0; /* silence maybe-uninitialized */
    memcpy(sel, initS, sizeof(int) * ni);
    recompute_all(initS, ni);
    free(initS);

    int allowed[NL], nallow = 0;
    for (int li = 0; li < NL; li++) if (!inS[li] && !is_target[li] && !is_forbid[li]) allowed[nallow++] = li;
    if (nsel != 176) { fprintf(stderr, "expected nsel=176 got %d\n", nsel); return 3; }
    long *tabu = calloc(NL, sizeof(long));
    int bestE = E; int *bestsel = malloc(sizeof(int) * nsel); memcpy(bestsel, sel, sizeof(int) * nsel);
    long last_improve = 0;
    fprintf(stderr, "init nsel=%d nallow=%d E=%d\n", nsel, nallow, E);

    for (long it = 1; it <= iters; it++) {
        if (E == 0) break;
        if (mode == 1) {
            int si = (int)(rng64(&rs) % (uint64_t)nsel);
            int ai = (int)(rng64(&rs) % (uint64_t)nallow);
            int l = sel[si], m = allowed[ai];
            int d = delta_only(l, m);
            double T = T0 * pow(T1 / T0, (double)it / (double)iters);
            if (d <= 0 || rngd(&rs) < exp(-(double)d / T)) {
                do_swap(l, m);
                allowed[ai] = l;
                if (E < bestE) { bestE = E; memcpy(bestsel, sel, sizeof(int) * nsel); last_improve = it; if (bestE <= 24 || bestE % 2 == 0) fprintf(stderr, "it=%ld E=%d bestE=%d\n", it, E, bestE); }
            }
            if (E == 0) { memcpy(bestsel, sel, sizeof(int) * nsel); bestE = 0; break; }
        } else {
            int bestd = 1 << 30, bl = -1, bm = -1, bai = -1;
            int ties = 0;
            int bestEcur = E;
            for (int si = 0; si < nsel; si++) {
                int l = sel[si];
                int tabu_l = (tabu[l] > it);
                int rr = Rrank[l];
                for (int ai = 0; ai < nallow; ai++) {
                    int m = allowed[ai];
                    int d = rr + Arank[m] - 2 * inter[l][m];
                    if (d > bestd) continue;
                    if ((tabu_l || tabu[m] > it) && !(bestEcur + d < bestE)) continue;
                    if (d < bestd) { bestd = d; bl = l; bm = m; bai = ai; ties = 1; }
                    else if ((rng64(&rs) & 0xffffffffULL) % (uint64_t)(++ties) == 0) { bl = l; bm = m; bai = ai; }
                }
            }
            if (bl < 0) { fprintf(stderr, "no admissible move at it=%ld E=%d\n", it, E); break; }
            int l = bl, m = bm;
            int tenure = 7 + (int)(rng64(&rs) % 11);
            do_swap(l, m);
            allowed[bai] = l;
            tabu[l] = it + tenure + (int)(rng64(&rs) % 8);
            tabu[m] = it + tenure + (int)(rng64(&rs) % 8);
            if (E < bestE) { bestE = E; memcpy(bestsel, sel, sizeof(int) * nsel); last_improve = it; fprintf(stderr, "it=%ld E=%d bestE=%d d=%d\n", it, E, bestE, bestd); }
            if (it - last_improve > 30000) {
                /* restore best and perturb with a few random swaps */
                memcpy(sel, bestsel, sizeof(int) * nsel);
                recompute_all(bestsel, nsel);
                nallow = 0; for (int li = 0; li < NL; li++) if (!inS[li] && !is_target[li] && !is_forbid[li]) allowed[nallow++] = li;
                for (int t = 0; t < 2; t++) {
                    int si = (int)(rng64(&rs) % (uint64_t)nsel);
                    int ai = (int)(rng64(&rs) % (uint64_t)nallow);
                    int ll = sel[si], mm = allowed[ai];
                    do_swap(ll, mm);
                    /* update allowed after swap: mm removed, ll inserted at its position */
                    allowed[ai] = ll;
                }
                if (E < bestE) { bestE = E; memcpy(bestsel, sel, sizeof(int) * nsel); }
                last_improve = it;
                memset(tabu, 0, sizeof(long) * NL);
            }
        }
    }
    fprintf(stderr, "final E=%d bestE=%d it_done=%ld\n", E, bestE, iters);
    FILE *fo = fopen(outpath, "w");
    if (!fo) return 2;
    int exact = 0;
    if (E == 0) {
        /* reconstruct final C: target + current S (inS) */
        int ok = 1;
        for (int li = 0; li < NL; li++) if (is_target[li] || inS[li]) fprintf(fo, "%d\n", li);
        for (int i = 0; i < nsel; i++) if (!inS[sel[i]]) ok = 0;
        exact = ok;
        fprintf(stderr, "EXACT FOUND E=0 ok=%d\n", ok);
    } else {
        fprintf(fo, "# bestE=%d\n", bestE);
        for (int li = 0; li < NL; li++) if (is_target[li]) fprintf(fo, "%d\n", li);
        for (int i = 0; i < nsel; i++) fprintf(fo, "%d\n", bestsel[i]);
        memcpy(bestsel, sel, sizeof(int) * nsel); (void)bestE;
    }
    fclose(fo);
    return exact ? 0 : 4;
}
