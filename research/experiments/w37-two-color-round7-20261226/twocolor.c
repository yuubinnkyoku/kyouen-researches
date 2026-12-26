/* Coupled two-colour local search for disjoint W(3,7) 2-cover pairs.
 *
 * State: each of the 400 isotropic lines is unselected (0), in X (1), or in Y (2).
 * Disjointness X cap Y = empty is enforced by construction.
 * Energy: E = sum_p [ (L_X(p)-2)^2 + (L_Y(p)-2)^2 ], where L_C(p) is the number
 * of C-lines through point p.  E >= 0, and E = 0 iff X and Y are both 2-covers
 * (then automatically |X| = |Y| = 100 since every line has 8 points).
 *
 * Moves (all incremental, O(1) delta after O(400*8) delta-table rebuild):
 *   same-colour swap: a in C, b unselected : a -> 0, b -> C   (cardinality preserved)
 *   cross-colour swap: a in X, b in Y      : a -> Y, b -> X   (sizes preserved)
 *   add/remove/recolour single line (optional general mode; changes sizes)
 * Tabu keys are (line,colour)-membership toggles.  Aspiration: allow a tabu move
 * whose resulting E is below the global best E.
 *
 * Written from scratch for scratch/two-color-round7 (task-24); no tracked edits.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>

#define N 400
#define NL 8
#define INF 1000000000

static int lp[N][NL];
static int meet[N][N];          /* shared point index, or -1 (skew) */
static unsigned char color[N];
static int members[3][N], cnt[3], pos[N];
static int lx[N], ly[N];
static int rm[3][N], ad[3][N];  /* delta removing / adding line for colour c */
static int curE, bestE;
static unsigned char bestColor[N];
static int tabu[N][3];

static uint64_t rngstate;
static inline uint64_t rnd64(void) {
    uint64_t z = (rngstate += 0x9e3779b97f4a7c15ULL);
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31);
}
static inline int irand(int n) { return (int)(rnd64() % (uint64_t)n); }
static double now(void) { struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts); return ts.tv_sec + ts.tv_nsec*1e-9; }

static inline void move_member(int a, int newc) {
    int old = color[a];
    if (old == newc) return;
    int idx = pos[a];
    int last = members[old][--cnt[old]];
    members[old][idx] = last; pos[last] = idx;
    members[newc][cnt[newc]] = a; pos[a] = cnt[newc]; cnt[newc]++;
    color[a] = (unsigned char)newc;
}

/* Recompute loads, member lists, E, colour-membership tabu table from color[]. */
static int rebuild_from_color(int reset_tabu) {
    cnt[0] = cnt[1] = cnt[2] = 0;
    memset(lx, 0, sizeof(lx)); memset(ly, 0, sizeof(ly));
    for (int a = 0; a < N; a++) {
        int c = color[a];
        members[c][cnt[c]] = a; pos[a] = cnt[c]; cnt[c]++;
        if (c == 1) { for (int j = 0; j < NL; j++) lx[lp[a][j]]++; }
        else if (c == 2) { for (int j = 0; j < NL; j++) ly[lp[a][j]]++; }
    }
    int E = 0;
    for (int p = 0; p < N; p++) { int dx = lx[p]-2, dy = ly[p]-2; E += dx*dx + dy*dy; }
    if (reset_tabu) memset(tabu, 0, sizeof(tabu));
    curE = E;
    return E;
}

static void compute_delta_tables(void) {
    for (int c = 1; c <= 2; c++) {
        int *L = (c == 1) ? lx : ly;
        for (int a = 0; a < N; a++) {
            int sr = 0, sa = 0;
            for (int j = 0; j < NL; j++) {
                int l = L[lp[a][j]];
                sr += 5 - 2*l;
                sa += 2*l - 3;
            }
            rm[c][a] = sr; ad[c][a] = sa;
        }
    }
}

static void save_best(const char *outprefix) {
    char path[1024];
    snprintf(path, sizeof(path), "%s_best.txt", outprefix);
    FILE *f = fopen(path, "w");
    if (!f) return;
    fprintf(f, "# bestE=%d\n", bestE);
    for (int a = 0; a < N; a++) fprintf(f, "%d\n", (int)bestColor[a]);
    fclose(f);
}
static void save_solution(const char *solpath, const char *label, unsigned long long iters, double elapsed) {
    FILE *f = fopen(solpath, "w");
    if (!f) { perror("solution"); return; }
    fprintf(f, "# E=0 label=%s iters=%llu elapsed=%.6f\n", label, iters, elapsed);
    fprintf(f, "X");
    for (int k = 0; k < cnt[1]; k++) fprintf(f, " %d", members[1][k]);
    fprintf(f, "\nY");
    for (int k = 0; k < cnt[2]; k++) fprintf(f, " %d", members[2][k]);
    fprintf(f, "\n");
    fclose(f);
    /* also save full colour state as best if E=0 */
    memcpy(bestColor, color, sizeof(color)); bestE = 0;
}

/* move encoding:
 * T_SWAP1: same-colour swap (a out of colour c, b into c)
 * T_CROSS: a(X)<->b(Y)
 * T_ADD: a(0)->colour c
 * T_REMOVE: a(colour c)->0
 * T_RECOL: a from colour c to colour 3-c
 */
enum { T_SWAP1 = 1, T_CROSS = 2, T_ADD = 3, T_REMOVE = 4, T_RECOL = 5 };

static long long iter_count = 0;
static long long last_improve = 0;

/* Apply a move ignoring tabu; updates loads/E/members. Returns actual delta. */
static int apply_move(int type, int a, int b, int c, int d) {
    int delta = 0;
    if (type == T_SWAP1) {
        /* a in colour c -> 0, b in 0 -> c */
        int *L = (c == 1) ? lx : ly;
        int shared = (meet[a][b] >= 0);
        delta = d - (shared ? 2 : 0);  /* caller passes rm+ad in d */
        for (int j = 0; j < NL; j++) L[lp[a][j]]--;
        for (int j = 0; j < NL; j++) L[lp[b][j]]++;
        move_member(a, 0); move_member(b, c);
    } else if (type == T_CROSS) {
        int shared = (meet[a][b] >= 0);
        delta = d - (shared ? 4 : 0);
        /* a: X->Y, b: Y->X */
        for (int j = 0; j < NL; j++) { lx[lp[a][j]]--; ly[lp[a][j]]++; }
        for (int j = 0; j < NL; j++) { ly[lp[b][j]]--; lx[lp[b][j]]++; }
        move_member(a, 2); move_member(b, 1);
    } else if (type == T_ADD) {
        int *L = (c == 1) ? lx : ly;
        delta = d;
        for (int j = 0; j < NL; j++) L[lp[a][j]]++;
        move_member(a, c);
    } else if (type == T_REMOVE) {
        int *L = (c == 1) ? lx : ly;
        delta = d;
        for (int j = 0; j < NL; j++) L[lp[a][j]]--;
        move_member(a, 0);
    } else if (type == T_RECOL) {
        int *L1 = (c == 1) ? lx : ly;       /* losing colour */
        int *L2 = (c == 1) ? ly : lx;       /* gaining colour 3-c */
        delta = d;
        for (int j = 0; j < NL; j++) { L1[lp[a][j]]--; L2[lp[a][j]]++; }
        move_member(a, 3-c);
    }
    curE += delta;
    return delta;
}

/* Tabu admissibility of a candidate move at current iteration. */
static inline int admissible_swap1(int a, int b, int c, int d) {
    if (curE + d < bestE) return 1; /* aspiration (newE ignores -2 correction: conservative: if even upper bound d already better) */
    return tabu[a][c] <= iter_count && tabu[b][c] <= iter_count;
}
static inline int admissible_cross(int a, int b, int d) {
    if (curE + d < bestE) return 1;
    return tabu[a][1] <= iter_count && tabu[a][2] <= iter_count && tabu[b][1] <= iter_count && tabu[b][2] <= iter_count;
}

static unsigned int tie_pick(unsigned int k, uint64_t *rng) {
    (void)rng; return k;
}

int main(int argc, char **argv) {
    const char *linesPath = NULL, *initPath = NULL, *outPrefix = "run", *label = "run", *solPath = "solution.txt";
    double seconds = 10.0;
    unsigned long long seed = 1;
    int tenure = 20, tenure_var = 8, mode_gen = 0, stagnation = 0, kick = 0, kick_type = 0;
    long long maxiters = 0, progress = 50000;
    int targetE = 0;
    int verify_every = 0;
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--lines") && i+1 < argc) linesPath = argv[++i];
        else if (!strcmp(argv[i], "--init") && i+1 < argc) initPath = argv[++i];
        else if (!strcmp(argv[i], "--out") && i+1 < argc) outPrefix = argv[++i];
        else if (!strcmp(argv[i], "--label") && i+1 < argc) label = argv[++i];
        else if (!strcmp(argv[i], "--solution") && i+1 < argc) solPath = argv[++i];
        else if (!strcmp(argv[i], "--seconds") && i+1 < argc) seconds = atof(argv[++i]);
        else if (!strcmp(argv[i], "--seed") && i+1 < argc) seed = strtoull(argv[++i], NULL, 10);
        else if (!strcmp(argv[i], "--tenure") && i+1 < argc) tenure = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--tenurevar") && i+1 < argc) tenure_var = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--mode") && i+1 < argc) { const char *m = argv[++i]; mode_gen = (!strcmp(m, "gen")); }
        else if (!strcmp(argv[i], "--stagnation") && i+1 < argc) stagnation = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--kick") && i+1 < argc) kick = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--kicktype") && i+1 < argc) kick_type = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--maxiters") && i+1 < argc) maxiters = atoll(argv[++i]);
        else if (!strcmp(argv[i], "--progress") && i+1 < argc) progress = atoll(argv[++i]);
        else if (!strcmp(argv[i], "--target") && i+1 < argc) targetE = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--verify-every") && i+1 < argc) verify_every = atoi(argv[++i]);
        else { fprintf(stderr, "unknown arg %s\n", argv[i]); return 2; }
    }
    if (!linesPath || !initPath) { fprintf(stderr, "need --lines and --init\n"); return 2; }
    FILE *f = fopen(linesPath, "r");
    if (!f) { perror("lines"); return 2; }
    for (int a = 0; a < N; a++) for (int j = 0; j < NL; j++) if (fscanf(f, "%d", &lp[a][j]) != 1) { fprintf(stderr, "bad lines\n"); return 2; }
    fclose(f);
    memset(meet, -1, sizeof(meet));
    for (int a = 0; a < N; a++) {
        for (int b = a+1; b < N; b++) {
            int m = -1;
            for (int j = 0; j < NL && m < 0; j++) for (int k = 0; k < NL; k++) if (lp[a][j] == lp[b][k]) { m = lp[a][j]; break; }
            meet[a][b] = meet[b][a] = (short)m;
        }
    }
    f = fopen(initPath, "r");
    if (!f) { perror("init"); return 2; }
    {
        int a = 0, v;
        while (a < N && fscanf(f, "%d", &v) == 1) { if (v < 0 || v > 2) { fprintf(stderr, "bad init value\n"); return 2; } color[a++] = (unsigned char)v; }
        if (a != N) { fprintf(stderr, "bad init count %d\n", a); return 2; }
        /* optional second integer is ignored */
    }
    fclose(f);
    rngstate = seed * 0x9e3779b97f4a7c15ULL + 0x123456789abcdefULL;
    for (int i = 0; i < 8; i++) rnd64();
    int initE = rebuild_from_color(1);
    bestE = initE; memcpy(bestColor, color, sizeof(color));
    double t0 = now(), tlast = t0;
    printf("START label=%s seed=%llu initE=%d counts=%d/%d/%d mode=%s tenure=%d stagnation=%d kick=%d seconds=%.2f\n",
           label, seed, initE, cnt[0], cnt[1], cnt[2], mode_gen ? "gen" : "bal", tenure, stagnation, kick, seconds);
    fflush(stdout);
    if (initE < bestE) bestE = initE;
    if (initE <= targetE) {
        save_solution(solPath, label, 0, 0.0);
        printf("SOLUTION label=%s bestE=%d iters=0 elapsed=0 E_init=%d\n", label, bestE, initE);
        fflush(stdout);
        return 0;
    }
    long long it = 0;
    int found = 0;
    int best_at_print = bestE;
    for (;;) {
        if (it >= maxiters && maxiters > 0) break;
        if ((it & 127) == 0) {
            double t = now();
            if (t - t0 >= seconds) break;
        }
        if (verify_every > 0 && (it % verify_every) == 0 && it > 0) {
            int savedE = curE;
            int *sx = malloc(sizeof(int)*N), *sy = malloc(sizeof(int)*N);
            memcpy(sx, lx, sizeof(int)*N); memcpy(sy, ly, sizeof(int)*N);
            int re = rebuild_from_color(0);
            if (re != savedE) {
                fprintf(stderr, "ENERGY MISMATCH at it=%lld tracked=%d recomputed=%d counts=%d/%d/%d\n", it, savedE, re, cnt[0], cnt[1], cnt[2]);
                fflush(stderr);
            }
            /* restore tracked loads exactly (rebuild also reconstructed them; fine) */
            (void)sx; (void)sy; free(sx); free(sy);
            curE = savedE; /* do not silently hide a bug in E bookkeeping */
        }
        iter_count = it;
        compute_delta_tables();
        int bestD = INF, bestType = -1, bestA = -1, bestB = -1, bestC = 0;
        unsigned int ties = 0;
        /* ---- same-colour swaps X and Y (balanced moves) ---- */
        for (int c = 1; c <= 2; c++) {
            int nc = cnt[c], nu = cnt[0];
            for (int ia = 0; ia < nc; ia++) {
                int a = members[c][ia];
                int base = rm[c][a];
                const int *me = meet[a];
                for (int ib = 0; ib < nu; ib++) {
                    int b = members[0][ib];
                    int d = base + ad[c][b] - ((me[b] >= 0) ? 2 : 0);
                    if (curE + d >= bestE) {
                        if (tabu[a][c] > iter_count || tabu[b][c] > iter_count) continue;
                    }
                    if (d < bestD) { bestD = d; bestType = T_SWAP1; bestA = a; bestB = b; bestC = c; ties = 1; }
                    else if (d == bestD) { ties++; if (irand((int)ties) == 0) { bestType = T_SWAP1; bestA = a; bestB = b; bestC = c; } }
                }
            }
        }
        /* ---- cross-colour swaps a in X, b in Y ---- */
        {
            int nx = cnt[1], ny = cnt[2];
            for (int ia = 0; ia < nx; ia++) {
                int a = members[1][ia];
                int base = rm[1][a] + ad[2][a];
                const int *me = meet[a];
                for (int ib = 0; ib < ny; ib++) {
                    int b = members[2][ib];
                    int d = base + rm[2][b] + ad[1][b] - ((me[b] >= 0) ? 4 : 0);
                    if (curE + d >= bestE) {
                        if (tabu[a][1] > iter_count || tabu[a][2] > iter_count || tabu[b][1] > iter_count || tabu[b][2] > iter_count) continue;
                    }
                    if (d < bestD) { bestD = d; bestType = T_CROSS; bestA = a; bestB = b; bestC = 0; ties = 1; }
                    else if (d == bestD) { ties++; if (irand((int)ties) == 0) { bestType = T_CROSS; bestA = a; bestB = b; bestC = 0; } }
                }
            }
        }
        /* ---- single-line moves (only general mode) ---- */
        if (mode_gen) {
            for (int a = 0; a < N; a++) {
                int ca = color[a];
                int type = 0, c = 0, b = -1, d = 0;
                int admiss = 0;
                if (ca == 0) {
                    for (int c2 = 1; c2 <= 2; c2++) {
                        int dd = ad[c2][a];
                        if (curE + dd >= bestE && tabu[a][c2] > iter_count) continue;
                        if (dd < bestD) { bestD = dd; bestType = T_ADD; bestA = a; bestC = c2; ties = 1; }
                        else if (dd == bestD) { ties++; if (irand((int)ties) == 0) { bestType = T_ADD; bestA = a; bestC = c2; } }
                    }
                } else if (ca == 1) {
                    int dd = rm[1][a];
                    if (curE + dd < bestE || tabu[a][1] <= iter_count) {
                        if (dd < bestD) { bestD = dd; bestType = T_REMOVE; bestA = a; bestC = 1; ties = 1; }
                        else if (dd == bestD) { ties++; if (irand((int)ties) == 0) { bestType = T_REMOVE; bestA = a; bestC = 1; } }
                    }
                    dd = rm[1][a] + ad[2][a];
                    if (curE + dd < bestE || (tabu[a][1] <= iter_count && tabu[a][2] <= iter_count)) {
                        if (dd < bestD) { bestD = dd; bestType = T_RECOL; bestA = a; bestC = 1; ties = 1; }
                        else if (dd == bestD) { ties++; if (irand((int)ties) == 0) { bestType = T_RECOL; bestA = a; bestC = 1; } }
                    }
                } else {
                    int dd = rm[2][a];
                    if (curE + dd < bestE || tabu[a][2] <= iter_count) {
                        if (dd < bestD) { bestD = dd; bestType = T_REMOVE; bestA = a; bestC = 2; ties = 1; }
                        else if (dd == bestD) { ties++; if (irand((int)ties) == 0) { bestType = T_REMOVE; bestA = a; bestC = 2; } }
                    }
                    dd = rm[2][a] + ad[1][a];
                    if (curE + dd < bestE || (tabu[a][2] <= iter_count && tabu[a][1] <= iter_count)) {
                        if (dd < bestD) { bestD = dd; bestType = T_RECOL; bestA = a; bestC = 2; ties = 1; }
                        else if (dd == bestD) { ties++; if (irand((int)ties) == 0) { bestType = T_RECOL; bestA = a; bestC = 2; } }
                    }
                }
                (void)type; (void)c; (void)b; (void)admiss;
            }
        }
        if (bestType < 0) {
            /* no admissible move: clear tabu, continue (should be rare) */
            memset(tabu, 0, sizeof(tabu));
            it++;
            continue;
        }
        /* apply best move with appropriate tabu setting */
        int tnew = tenure + (tenure_var > 0 ? irand(tenure_var + 1) : 0);
        unsigned long long until = (unsigned long long)iter_count + (unsigned long long)tnew;
        if (bestType == T_SWAP1) {
            int a = bestA, b = bestB, c = bestC;
            apply_move(T_SWAP1, a, b, c, rm[c][a] + ad[c][b]);
            tabu[a][c] = (int)until; tabu[b][c] = (int)until;
        } else if (bestType == T_CROSS) {
            int a = bestA, b = bestB;
            apply_move(T_CROSS, a, b, 0, rm[1][a] + ad[2][a] + rm[2][b] + ad[1][b]);
            tabu[a][1] = (int)until; tabu[a][2] = (int)until; tabu[b][1] = (int)until; tabu[b][2] = (int)until;
        } else if (bestType == T_ADD) {
            int a = bestA, c = bestC;
            apply_move(T_ADD, a, -1, c, ad[c][a]);
            tabu[a][c] = (int)until;
        } else if (bestType == T_REMOVE) {
            int a = bestA, c = bestC;
            apply_move(T_REMOVE, a, -1, c, rm[c][a]);
            tabu[a][c] = (int)until;
        } else if (bestType == T_RECOL) {
            int a = bestA, c = bestC;
            apply_move(T_RECOL, a, -1, c, rm[c][a] + ad[3-c][a]);
            tabu[a][c] = (int)until; tabu[a][3-c] = (int)until;
        }
        it++;
        if (curE < bestE) {
            /* best move may have been chosen on aspiration vs old best; update */
            bestE = curE; memcpy(bestColor, color, sizeof(color)); last_improve = it;
            if (curE <= targetE) {
                double el = now() - t0;
                save_best(outPrefix);
                save_solution(solPath, label, (unsigned long long)it, el);
                printf("SOLUTION label=%s bestE=%d iters=%lld elapsed=%.6f counts=%d/%d/%d\n", label, bestE, it, el, cnt[0], cnt[1], cnt[2]);
                fflush(stdout);
                found = 1; break;
            }
        }
        if (progress > 0 && (it % progress) == 0) {
            double t = now();
            printf("PROG label=%s it=%lld t=%.3f E=%d bestE=%d counts=%d/%d/%d last_improve=%lld\n", label, it, t-t0, curE, bestE, cnt[0], cnt[1], cnt[2], last_improve);
            fflush(stdout);
        }
        if (stagnation > 0 && (it - last_improve) >= stagnation) {
            /* iterated local search: return to best, random kick, clear tabu */
            memcpy(color, bestColor, sizeof(color));
            rebuild_from_color(1);
            int nk = kick;
            for (int k = 0; k < nk; k++) {
                /* random balanced move: 0=same-colour X, 1=same-colour Y, 2=cross */
                int typ = irand(3);
                int a = -1, b = -1, c = 0, d = 0;
                if (typ == 0 || typ == 1) {
                    c = typ + 1;
                    if (cnt[c] == 0 || cnt[0] == 0) continue;
                    a = members[c][irand(cnt[c])]; b = members[0][irand(cnt[0])]; d = 0;
                    apply_move(T_SWAP1, a, b, c, 0);
                } else {
                    if (cnt[1] == 0 || cnt[2] == 0) continue;
                    a = members[1][irand(cnt[1])]; b = members[2][irand(cnt[2])]; d = 0;
                    apply_move(T_CROSS, a, b, 0, 0);
                }
            }
            /* rebuild exact loads/E after the random kick (apply_move's E bookkeeping
             * is only valid when given the precomputed delta; kick passes d=0) */
            rebuild_from_color(1);
            if (curE < bestE) { bestE = curE; memcpy(bestColor, color, sizeof(color)); }
            last_improve = it;
            /* if kick happened to hit target */
            if (curE <= targetE) {
                double el = now() - t0;
                save_best(outPrefix); save_solution(solPath, label, (unsigned long long)it, el);
                printf("SOLUTION label=%s bestE=%d iters=%lld elapsed=%.6f counts=%d/%d/%d (kick)\n", label, bestE, it, el, cnt[0], cnt[1], cnt[2]);
                fflush(stdout); found = 1; break;
            }
        }
    }
    double elapsed = now() - t0;
    if (!found) {
        save_best(outPrefix);
        printf("DONE label=%s bestE=%d finalE=%d iters=%lld elapsed=%.6f counts=%d/%d/%d\n", label, bestE, curE, it, elapsed, cnt[0], cnt[1], cnt[2]);
        fflush(stdout);
    }
    return found ? 0 : 1;
}
