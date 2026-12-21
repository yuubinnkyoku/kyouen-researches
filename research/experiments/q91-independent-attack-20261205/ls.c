/* ls.c -- independent local search for m-ovoids of W(3,q): min-conflicts with
 * a full best-partner scan, greedy initialisation and noise.
 *
 * State: subset S of the NP points, |S| = M*(NP/LSZ); cnt[l] = |S cap l|;
 * cost = sum_l (cnt[l]-M)^2.  Move: swap p in S with q not in S.
 * Precomputed line_of[p][q] (the unique line through p and q, or -1).
 *
 * Build: gcc -O2 -march=native -o ls ls.c
 * Usage: ./ls <geom.inc> <M> [--seed S] [--moves N] [--time SECS] [--noise P]
 *            [--restarts R] [--out FILE]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>

#define MAXN 512
#define MAXL 512
#define KMAX 16

static int NP, NL, LSZ, M, TARGET;
static int lpts[MAXL][KMAX], plines[MAXN][KMAX], pdeg[MAXN];
static short line_of[MAXN][MAXN];
static int cnt[MAXL];
static unsigned char inS[MAXN];
static int fcost[KMAX + 2];
static unsigned long long rngstate;
static double t0;
static int bad[MAXL], pos[MAXL], nbad = 0;
static int cost;

static double now(void){ return (double)clock() / CLOCKS_PER_SEC; }
static unsigned long long rnd(void){
    rngstate ^= rngstate << 13; rngstate ^= rngstate >> 7; rngstate ^= rngstate << 17;
    return rngstate;
}

static int load(const char *fn){
    FILE *f = fopen(fn, "r");
    if (!f){ perror(fn); return 0; }
    if (fscanf(f, "%d %d %d", &NP, &NL, &LSZ) != 3) return 0;
    for (int l = 0; l < NL; l++) for (int i = 0; i < LSZ; i++)
        if (fscanf(f, "%d", &lpts[l][i]) != 1) return 0;
    fclose(f);
    for (int l = 0; l < NL; l++) for (int i = 0; i < LSZ; i++)
        plines[lpts[l][i]][pdeg[lpts[l][i]]++] = l;
    for (int p = 0; p < NP; p++) for (int q = 0; q < NP; q++) line_of[p][q] = -1;
    for (int l = 0; l < NL; l++) for (int i = 0; i < LSZ; i++) for (int j = 0; j < LSZ; j++)
        line_of[lpts[l][i]][lpts[l][j]] = (short)l;
    return 1;
}

static inline void bump(int l, int d){
    int c = cnt[l];
    cost += fcost[c + d] - fcost[c];
    if (c == M && c + d != M){ pos[l] = nbad; bad[nbad++] = l; }
    else if (c != M && c + d == M){ int i = pos[l]; bad[i] = bad[--nbad]; pos[bad[i]] = i; }
    cnt[l] = c + d;
}

static inline int delta(int p, int q){
    int d = 0, sh = line_of[p][q];
    for (int i = 0; i < pdeg[p]; i++){ int l = plines[p][i]; if (l == sh) continue;
        d += fcost[cnt[l] - 1] - fcost[cnt[l]]; }
    for (int i = 0; i < pdeg[q]; i++){ int l = plines[q][i]; if (l == sh) continue;
        d += fcost[cnt[l] + 1] - fcost[cnt[l]]; }
    return d;
}

static void apply(int p, int q){
    int sh = line_of[p][q];
    for (int i = 0; i < pdeg[p]; i++){ int l = plines[p][i]; if (l != sh) bump(l, -1); }
    for (int i = 0; i < pdeg[q]; i++){ int l = plines[q][i]; if (l != sh) bump(l, +1); }
    inS[p] = 0; inS[q] = 1;
}

static void fresh_start(void){
    /* greedy: random order, insert p only if no line through p is already full */
    for (int i = 0; i < NL; i++) cnt[i] = 0;
    for (int i = 0; i < NP; i++) inS[i] = 0;
    int perm[MAXN];
    for (int i = 0; i < NP; i++) perm[i] = i;
    for (int i = NP - 1; i > 0; i--){ int j = (int)(rnd() % (unsigned)(i + 1)); int t = perm[i]; perm[i] = perm[j]; perm[j] = t; }
    int size = 0;
    for (int i = 0; i < NP; i++){
        int p = perm[i], ok = 1;
        for (int j = 0; j < pdeg[p]; j++) if (cnt[plines[p][j]] >= M){ ok = 0; break; }
        if (ok){ inS[p] = 1; size++; for (int j = 0; j < pdeg[p]; j++) cnt[plines[p][j]]++; }
    }
    /* top up to the required size with random out-points (may overload lines) */
    int i = 0;
    while (size < TARGET && i < NP){
        int p = perm[i++];
        if (!inS[p]){ inS[p] = 1; size++; for (int j = 0; j < pdeg[p]; j++) cnt[plines[p][j]]++; }
    }
    cost = 0; nbad = 0;
    for (int l = 0; l < NL; l++){ pos[l] = -1; cost += fcost[cnt[l]]; }
    for (int l = 0; l < NL; l++) if (cnt[l] != M){ pos[l] = nbad; bad[nbad++] = l; }
}

int main(int argc, char **argv){
    if (argc < 3){ fprintf(stderr, "usage: %s geom M [opts]\n", argv[0]); return 2; }
    if (!load(argv[1])) return 1;
    M = atoi(argv[2]);
    TARGET = M * (NP / LSZ);
    long long maxmoves = 300000, maxrestarts = 1000000;
    double tlimit = 60.0, noise = 0.10;
    rngstate = 0x243F6A8885A308D3ULL;
    char outfile[512] = "";
    for (int i = 3; i < argc; i++){
        if (!strcmp(argv[i], "--seed")) rngstate = 0x9E3779B97F4A7C15ULL ^ (unsigned long long)atoll(argv[++i]);
        else if (!strcmp(argv[i], "--moves")) maxmoves = atoll(argv[++i]);
        else if (!strcmp(argv[i], "--time")) tlimit = atof(argv[++i]);
        else if (!strcmp(argv[i], "--noise")) noise = atof(argv[++i]);
        else if (!strcmp(argv[i], "--restarts")) maxrestarts = atoll(argv[++i]);
        else if (!strcmp(argv[i], "--out")) strncpy(outfile, argv[++i], 500);
        else { fprintf(stderr, "unknown %s\n", argv[i]); return 2; }
    }
    for (int c = 0; c <= KMAX + 1; c++){ int d = c - M; fcost[c] = d * d; }

    int best_cost = 1 << 30, best_hist[KMAX + 2];
    memset(best_hist, 0, sizeof(best_hist));
    long long total_moves = 0, restarts_done = 0;
    t0 = now();
    int found = 0;

    while (restarts_done < maxrestarts && now() - t0 < tlimit && !found){
        restarts_done++;
        fresh_start();
        if (cost < best_cost){
            best_cost = cost; memset(best_hist, 0, sizeof(best_hist));
            for (int l = 0; l < NL; l++) best_hist[cnt[l]]++;
        }
        for (long long step = 0; step < maxmoves; step++){
            total_moves++;
            if (nbad == 0){ found = 1; break; }
            if ((step & 0xFFF) == 0 && now() - t0 > tlimit) break;
            int L = bad[rnd() % (unsigned)nbad];
            int p = -1, q = -1;
            if (cnt[L] > M){
                int cand[KMAX], n = 0;
                for (int j = 0; j < LSZ; j++){ int x = lpts[L][j]; if (inS[x]) cand[n++] = x; }
                p = cand[rnd() % (unsigned)n];
            } else {
                int cand[KMAX], n = 0;
                for (int j = 0; j < LSZ; j++){ int x = lpts[L][j]; if (!inS[x]) cand[n++] = x; }
                q = cand[rnd() % (unsigned)n];
            }
            int found_partner = -1, bd = 1 << 30;
            if ((rnd() % 1000) < (unsigned)(noise * 1000.0)){
                /* noisy: random partner */
                int tries = 0;
                while (tries < 200){
                    int x = (int)(rnd() % (unsigned)NP);
                    tries++;
                    if (q < 0 ? (!inS[x]) : ((int)inS[x])){ found_partner = x; break; }
                }
                if (found_partner < 0) continue;
            } else {
                for (int x = 0; x < NP; x++){
                    if (q < 0 ? ((int)inS[x]) : (!inS[x])) continue;
                    int d = (q < 0) ? delta(x, q) : delta(p, x);
                    if (d < bd){ bd = d; found_partner = x; }
                }
                if (found_partner < 0) continue;
            }
            apply((q < 0) ? p : found_partner, (q < 0) ? found_partner : q);
            if (cost < best_cost){
                best_cost = cost; memset(best_hist, 0, sizeof(best_hist));
                for (int l = 0; l < NL; l++) best_hist[cnt[l]]++;
                if (nbad == 0){ found = 1; break; }
            }
        }
    }
    double el = now() - t0;
    printf("{\"M\":%d,\"seed\":%llu,\"target_size\":%d,\"restarts\":%lld,\"moves\":%lld,\"best_cost\":%d,"
           "\"found\":%s,\"seconds\":%.3f,\"noise\":%.3f,\"best_hist\":[",
           M, (unsigned long long)rngstate, TARGET, restarts_done, total_moves, best_cost,
           found ? "true" : "false", el, noise);
    for (int c = 0; c <= KMAX + 1; c++) printf("%s%d", c ? "," : "", best_hist[c]);
    printf("]}\n");
    if (found && outfile[0]){
        FILE *f = fopen(outfile, "w");
        fprintf(f, "[");
        int first = 1;
        for (int p = 0; p < NP; p++) if (inS[p]){ fprintf(f, "%s%d", first ? "" : ",", p); first = 0; }
        fprintf(f, "]\n"); fclose(f);
        fprintf(stderr, "solution written to %s\n", outfile);
    }
    return 0;
}
