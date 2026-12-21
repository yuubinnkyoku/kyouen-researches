/* k54_search.c -- tabu search for blocking sets of W(3,7) in the (transversal, extras)
 * parametrisation.
 *
 *   state  = T  (one point in each of the 50 classes of a fixed spread)  +  `nex` extras E
 *   objective = number of non-spread lines not met by T u E  (weights = breakout method)
 *   moves  = change the point of one class, or move one extra point
 *
 * A blocking k-set with k = 50+nex is found outright when the objective reaches 0.
 * Mode `nex=0` (pure transversal) additionally runs an exact set-cover of the uncovered
 * lines by `cov` points, so a witness of size 50+cov is reported as soon as one exists for
 * the current T.  Necessary condition: uncovered(T) <= 7*cov.
 *
 * Build:  gcc -O2 -o %TEMP%\k54\k54_search.exe k54_search.c
 * Usage:  k54_search.exe BOARD SPREAD nex seed iters tenure stall kick startmode logfile
 *           startmode: 0 = random transversal, 1 = greedy transversal
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <limits.h>
#include <stdarg.h>
#include <time.h>

#define NP 400
#define NL 400
#define NS 350
#define NC 50
#define PPL 8
#define LPP 7

static int ln[NL][PPL];
static int nsl[NS][PPL];
static int clspt[NC][PPL];
static int lop[NP][LPP];
static int cls[NP];
static int alt[NC][PPL];
static short joinl[NP][NP];
static unsigned char onl[NP][NL];
static unsigned char isspread[NL];

static int cur[NC];
static int ex[8];
static int nex;
static int cnt[NS], wt[NS];
static int inC[NP];
static int ow[NP], zw[NP];
static long long phi;
static int u;
static int tabu[NP];
static long long iterc;

static int unclist[NS], uncpos[NS];
static int wmode = 1;


static void check_state(long long it) {
    static int cc[NS];
    memset(cc, 0, sizeof cc);
    for (int i = 0; i < NC; i++) {
        int p = cur[i];
        if (p < 0 || p >= NP || cls[p] != i) {
            fprintf(stderr, "NOT TRANSVERSAL it=%lld cur[%d]=%d cls=%d\n", it, i, p, (p>=0&&p<NP)?cls[p]:-1);
            exit(4);
        }
        for (int t = 0; t < LPP; t++) cc[lop[p][t]]++;
    }
    for (int e = 0; e < nex; e++) {
        if (!inC[ex[e]]) { fprintf(stderr, "EXTRA NOT IN C it=%lld\n", it); exit(4); }
        for (int t = 0; t < LPP; t++) cc[lop[ex[e]][t]]++;
    }
    for (int L = 0; L < NS; L++) if (cc[L] != cnt[L]) {
        fprintf(stderr, "CNT MISMATCH it=%lld L=%d cnt=%d true=%d\n", it, L, cnt[L], cc[L]);
        exit(4);
    }
    int uu = 0;
    for (int L = 0; L < NS; L++) if (cc[L] == 0) uu++;
    if (uu != u) { fprintf(stderr, "U MISMATCH it=%lld u=%d true=%d\n", it, u, uu); exit(4); }
}

static int best_u;
static int best_cur[NC], best_ex[8];

static unsigned long long rs;
static inline unsigned long long rnd64(void) {
    rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs;
}
static inline int rndi(int n) { return (int)(rnd64() % (unsigned long long)n); }

static double now(void) {
    struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t);
    return t.tv_sec + 1e-9 * t.tv_nsec;
}

/* ---------------------------------------------------------------- setup */
static void read_board(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); exit(1); }
    int a, b;
    if (fscanf(f, "%d %d", &a, &b) != 2 || a != NP || b != NL) {
        fprintf(stderr, "bad board header\n"); exit(1);
    }
    for (int i = 0; i < NL; i++)
        for (int j = 0; j < PPL; j++)
            if (fscanf(f, "%d", &ln[i][j]) != 1) { fprintf(stderr, "bad board\n"); exit(1); }
    fclose(f);
}

static void read_spread(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); exit(1); }
    int ids[NC];
    for (int i = 0; i < NC; i++)
        if (fscanf(f, "%d", &ids[i]) != 1) { fprintf(stderr, "bad spread\n"); exit(1); }
    fclose(f);
    memset(isspread, 0, sizeof isspread);
    memset(clspt, 0, sizeof clspt);
    for (int i = 0; i < NC; i++) {
        int L = ids[i];
        if (L < 0 || L >= NL) { fprintf(stderr, "spread id out of range\n"); exit(1); }
        isspread[L] = 1;
        for (int j = 0; j < PPL; j++) { int p = ln[L][j]; clspt[i][j] = p; cls[p] = i; }
    }
    int m = 0;
    for (int L = 0; L < NL; L++) if (!isspread[L]) {
        for (int j = 0; j < PPL; j++) nsl[m][j] = ln[L][j];
        m++;
    }
    if (m != NS) { fprintf(stderr, "nonspread lines = %d\n", m); exit(1); }
    int deg[NP]; memset(deg, 0, sizeof deg);
    for (int L = 0; L < NS; L++) for (int j = 0; j < PPL; j++) {
        int p = nsl[L][j];
        if (deg[p] >= LPP) { fprintf(stderr, "point on too many non-spread lines\n"); exit(1); }
        lop[p][deg[p]++] = L;
    }
    for (int p = 0; p < NP; p++) if (deg[p] != LPP) { fprintf(stderr, "point deg %d\n", deg[p]); exit(1); }
    for (int i = 0; i < NC; i++) {
        int k = 0;
        for (int j = 0; j < PPL; j++) if (clspt[i][j] != -1) alt[i][k++] = clspt[i][j];
        /* alt[i] holds all 8 class members; the current one is skipped in the scan */
        if (k != PPL) { fprintf(stderr, "class size %d\n", k); exit(1); }
    }
    memset(joinl, 0xff, sizeof joinl);
    for (int L = 0; L < NS; L++)
        for (int a = 0; a < PPL; a++)
            for (int b = a + 1; b < PPL; b++) {
                short s = (short)L;
                joinl[nsl[L][a]][nsl[L][b]] = s;
                joinl[nsl[L][b]][nsl[L][a]] = s;
            }
    memset(onl, 0, sizeof onl);
    for (int L = 0; L < NL; L++) for (int j = 0; j < PPL; j++) onl[ln[L][j]][L] = 1;
}

/* ------------------------------------------------------- incremental counts */
static inline void add_line(int L) {
    int c = cnt[L], wl = wt[L];
    if (c == 0) {
        int pos = uncpos[L];
        int last = unclist[u - 1];
        unclist[pos] = last; uncpos[last] = pos;
        u--; phi -= wl;
        for (int t = 0; t < PPL; t++) { int r = nsl[L][t]; zw[r] -= wl; ow[r] += wl; }
    } else if (c == 1) {
        for (int t = 0; t < PPL; t++) ow[nsl[L][t]] -= wl;
    }
    cnt[L] = c + 1;
}
static inline void rem_line(int L) {
    int c = cnt[L], wl = wt[L];
    if (c == 1) {
        u++; phi += wl;
        unclist[u - 1] = L; uncpos[L] = u - 1;
        for (int t = 0; t < PPL; t++) { int r = nsl[L][t]; ow[r] -= wl; zw[r] += wl; }
    } else if (c == 2) {
        for (int t = 0; t < PPL; t++) ow[nsl[L][t]] += wl;
    }
    cnt[L] = c - 1;
}
static void put(int p) { for (int t = 0; t < LPP; t++) add_line(lop[p][t]); inC[p] = 1; }
static void take(int p) { for (int t = 0; t < LPP; t++) rem_line(lop[p][t]); inC[p] = 0; }

static void rebuild_weights(void) {
    memset(ow, 0, sizeof ow); memset(zw, 0, sizeof zw);
    phi = 0; u = 0;
    for (int L = 0; L < NS; L++) uncpos[L] = -1;
    for (int L = 0; L < NS; L++) {
        if (cnt[L] == 0) { unclist[u] = L; uncpos[L] = u; u++; phi += wt[L]; }
        else if (cnt[L] == 1) {
            for (int t = 0; t < PPL; t++) ow[nsl[L][t]] += wt[L];
        }
        if (cnt[L] == 0) for (int t = 0; t < PPL; t++) zw[nsl[L][t]] += wt[L];
    }
}

/* ------------------------------------------------------------- witnesses */
static int uncovered_list(int *out) {
    int n = 0;
    for (int L = 0; L < NS; L++) if (cnt[L] == 0) out[n++] = L;
    return n;
}

/* exact cover of the `nl` lines `list` by at most m points; returns #points used or -1 */
static int cover_rec(int m, const int *list, int nl, int *sol, int depth) {
    if (nl == 0) return depth;
    if (m == 0) return -1;
    /* branch on the line whose points leave the largest residue: cheap heuristic = first */
    int L = list[0];
    int rest[NS];
    for (int t = 0; t < PPL; t++) {
        int p = nsl[L][t];
        sol[depth] = p;
        int nr = 0;
        for (int k = 1; k < nl; k++) if (!onl[p][list[k]]) rest[nr++] = list[k];
        int r = cover_rec(m - 1, rest, nr, sol, depth + 1);
        if (r >= 0) return r;
    }
    return -1;
}

static int greedy_cover(int m, const int *list, int nl, int *sol) {
    int rem[NS], nr = nl, covered = 0;
    memcpy(rem, list, (size_t)nl * sizeof(int));
    for (int s = 0; s < m && nr > 0; s++) {
        int bp = -1, bc = 0;
        for (int p = 0; p < NP; p++) {
            if (inC[p]) continue;
            int c = 0;
            for (int k = 0; k < nr; k++) c += onl[p][rem[k]];
            if (c > bc) { bc = c; bp = p; }
        }
        if (bc <= 0) break;
        sol[s] = bp; covered += bc;
        int nr2 = 0;
        for (int k = 0; k < nr; k++) if (!onl[bp][rem[k]]) rem[nr2++] = rem[k];
        nr = nr2;
    }
    return covered;
}

/* independent verification of a point set against all 400 lines */
static int verify_set(const int *ids, int n) {
    unsigned char hit[NL];
    memset(hit, 0, sizeof hit);
    for (int i = 0; i < n; i++)
        for (int L = 0; L < NL; L++) if (onl[ids[i]][L]) hit[L] = 1;
    int unc = 0;
    for (int L = 0; L < NL; L++) if (!hit[L]) unc++;
    return unc;
}

static FILE *LOGF = NULL;
static void logf_(const char *fmt, ...) {
    va_list ap;
    va_start(ap, fmt);
    vfprintf(LOGF, fmt, ap);
    va_end(ap);
    fflush(LOGF);
    va_start(ap, fmt);
    vprintf(fmt, ap);
    va_end(ap);
    fflush(stdout);
}

int main(int argc, char **argv) {
    if (argc < 12) {
        fprintf(stderr, "usage: %s BOARD SPREAD nex seed iters tenure stall kick start logfile tag\n", argv[0]);
        return 2;
    }
    const char *board = argv[1], *spread = argv[2];
    nex = atoi(argv[3]);
    rs = (unsigned long long)atoll(argv[4]) * 0x9E3779B97F4A7C15ULL + 0x1234567ULL;
    if (!rs) rs = 88172645463325252ULL;
    long long iters = atoll(argv[5]);
    int tenure = atoi(argv[6]);
    long long stall = atoll(argv[7]);
    int kick = atoi(argv[8]);
    int startmode = atoi(argv[9]);
    int tprob = (argc > 12) ? atoi(argv[12]) : 0;
    LOGF = fopen(argv[10], "a");
    if (!LOGF) { perror(argv[10]); return 1; }
    const char *tag = argv[11];
    if (argc > 13) wmode = atoi(argv[13]);
    if (nex < 0 || nex > 6) { fprintf(stderr, "bad nex\n"); return 2; }

    read_board(board);
    read_spread(spread);

    memset(cnt, 0, sizeof cnt);
    memset(inC, 0, sizeof inC);
    for (int L = 0; L < NS; L++) { wt[L] = 1; unclist[L] = L; uncpos[L] = L; }
    u = NS; phi = NS;   /* start with nothing covered, rebuild sets it right */
    memset(ow, 0, sizeof ow); memset(zw, 0, sizeof zw);
    for (int L = 0; L < NS; L++) for (int t = 0; t < PPL; t++) zw[nsl[L][t]] += wt[L];

    double t0 = now();

    /* ---- initial state */
    if (startmode == 0) {
        for (int i = 0; i < NC; i++) { int p = clspt[i][rndi(PPL)]; cur[i] = p; put(p); }
    } else {
        int order[NC];
        for (int i = 0; i < NC; i++) order[i] = i;
        for (int i = NC - 1; i > 0; i--) { int j = rndi(i + 1); int t = order[i]; order[i] = order[j]; order[j] = t; }
        for (int oi = 0; oi < NC; oi++) {
            int i = order[oi], bp = -1, bc = INT_MAX;
            for (int j = 0; j < PPL; j++) {
                int p = clspt[i][j], c = 0;
                for (int t = 0; t < LPP; t++) c += (cnt[lop[p][t]] > 0);
                if (c < bc) { bc = c; bp = p; }
            }
            cur[i] = bp; put(bp);
        }
    }
    for (int e = 0; e < nex; e++) {
        int p;
        do { p = rndi(NP); } while (inC[p]);
        ex[e] = p; put(p);
    }
    memset(tabu, 0, sizeof tabu);
    best_u = u;
    memcpy(best_cur, cur, sizeof cur);
    memcpy(best_ex, ex, sizeof ex);
    logf_("[%s] start nex=%d seed=%s u=%d t=%.1f\n", tag, nex, argv[4], u, now() - t0);

    long long last_improve = 0;
    long long phibest = phi;
    int restart_count = 0;

    for (iterc = 1; iterc <= iters; iterc++) {
        int bi = -1, be = -1, bq = -1;
        long long bd = LLONG_MAX;

        for (int i = 0; i < NC; i++) {
            int a = cur[i], oa = ow[a];
            for (int j = 0; j < PPL; j++) {
                int q = alt[i][j];
                if (q == a) continue;
                if (inC[q]) continue;      /* q is an extra point: not allowed as T_i */
                long long d = (long long)oa - zw[q];
                if (tabu[q] > (int)iterc) continue;
                if (d < bd) { bd = d; bi = i; bq = q; }
            }
        }
        for (int e = 0; e < nex; e++) {
            int a = ex[e], oa = ow[a];
            for (int q = 0; q < NP; q++) {
                if (inC[q]) continue;
                long long d = (long long)oa - zw[q];
                int jl = joinl[a][q];
                if (jl >= 0 && cnt[jl] == 1) d += wt[jl];
                if (tabu[q] > (int)iterc) continue;
                if (d < bd) { bd = d; bi = -1; be = e; bq = q; }
            }
        }
        int did = 0;
        if (tprob > 0 && u > 0 && (int)(rnd64() % 1000) < tprob) {
            int tries = 0;
            while (tries < 8 && !did) {
                int L = unclist[rndi(u)];
                int p = nsl[L][rndi(PPL)];
                int i = cls[p];
                if (cur[i] != p && !inC[p] && tabu[p] <= (int)iterc) {
                    int a = cur[i]; take(a); put(p); cur[i] = p; tabu[a] = (int)iterc + tenure;
                    did = 1;
                }
                tries++;
            }
        }
        if (did) goto applied;
        if (bq < 0) {   /* everything tabu: random kick */
            int i = rndi(NC), a = cur[i], q, guard = 0;
            do { q = alt[i][rndi(PPL)]; } while ((q == a || inC[q]) && ++guard < 200);
            take(a); put(q); cur[i] = q; tabu[a] = (int)iterc + tenure;
        } else if (bi >= 0) {
            int a = cur[bi];
            take(a); put(bq); cur[bi] = bq; tabu[a] = (int)iterc + tenure;
        } else {
            int a = ex[be];
            take(a); put(bq); ex[be] = bq; tabu[a] = (int)iterc + tenure;
        }

applied:
        if (u < best_u) {
            best_u = u;
            check_state(iterc);
            {   /* paranoid self-check of the incremental counters */
                int uu = 0;
                for (int L = 0; L < NS; L++) if (cnt[L] == 0) uu++;
                int nn = 0;
                for (int p = 0; p < NP; p++) nn += inC[p];
                if (uu != u || nn != NC + nex) {
                    fprintf(stderr, "COUNTER MISMATCH u=%d/%d |C|=%d\n", u, uu, nn);
                    exit(3);
                }
            }
            memcpy(best_cur, cur, sizeof cur);
            memcpy(best_ex, ex, sizeof ex);
            last_improve = iterc;
            phibest = phi;
            if (u <= 45) {
                char bf[512];
                snprintf(bf, sizeof bf, "%s.best", argv[10]);
                FILE *bg = fopen(bf, "w");
                if (bg) {
                    fprintf(bg, "# tag=%s nex=%d best_u=%d it=%lld\n", tag, nex, best_u, iterc);
                    for (int i = 0; i < NC; i++) fprintf(bg, "%d ", cur[i]);
                    fprintf(bg, "\n");
                    for (int e = 0; e < nex; e++) fprintf(bg, "%d ", ex[e]);
                    fprintf(bg, "\n");
                    fclose(bg);
                }
            }
            logf_("[%s] it=%lld u=%d t=%.1f\n", tag, iterc, u, now() - t0);
            if (u == 0) {
                int ids[64], n = 0;
                for (int i = 0; i < NC; i++) ids[n++] = cur[i];
                for (int e = 0; e < nex; e++) ids[n++] = ex[e];
                int v = verify_set(ids, n);
                logf_("[%s] *** BLOCKING k=%d (verify uncov=%d) ids:", tag, n, v);
                for (int i = 0; i < n; i++) logf_(" %d", ids[i]);
                logf_("\n");
                fflush(LOGF);
            } else if (nex == 0 && u <= 45) {
                int list[NS], nl = uncovered_list(list), sol[8];
                for (int cov = 3; cov <= 5; cov++) {
                    if (nl > 7 * cov) continue;
                    int r = cover_rec(cov, list, nl, sol, 0);
                    if (r >= 0) {
                        int ids[64], n = 0;
                        for (int i = 0; i < NC; i++) ids[n++] = cur[i];
                        for (int s = 0; s < r; s++) ids[n++] = sol[s];
                        int v = verify_set(ids, n);
                        logf_("[%s] *** BLOCKING k=%d (verify uncov=%d) ids:", tag, n, v);
                        for (int i = 0; i < n; i++) logf_(" %d", ids[i]);
                        logf_("\n");
                        fflush(LOGF);
                    }
                }
                /* greedy 3/4-cover metric: how good is the best 53/54-set from this T */
                for (int cov = 3; cov <= 4; cov++) {
                    int g = greedy_cover(cov, list, nl, sol);
                    logf_("[%s] greedy cov=%d nl=%d covered=%d residual=%d\n",
                          tag, cov, nl, g, nl - g);
                }
            }
        }

        if (iterc % 2000000 == 0)
            logf_("[%s] progress it=%lld u=%d best=%d t=%.1f\n",
                  tag, iterc, u, best_u, now() - t0);

        /* ---- stall handling: perturb the best solution, bump weights (breakout) */        if (iterc - last_improve > stall) {
            restart_count++;
            double el = now() - t0;
            logf_("[%s] restart#%d it=%lld u=%d best=%d t=%.1f\n",
                  tag, restart_count, iterc, u, best_u, el);
            fflush(LOGF);
            if (el > 3600.0 * 4) { logf_("[%s] wallclock stop\n", tag); break; }
            /* restore best */
            memset(cnt, 0, sizeof cnt); memset(inC, 0, sizeof inC);
            for (int L = 0; L < NS; L++) wt[L] = 1;
            for (int i = 0; i < NC; i++) { cur[i] = best_cur[i]; put(best_cur[i]); }
            for (int e = 0; e < nex; e++) { ex[e] = best_ex[e]; put(best_ex[e]); }
            rebuild_weights();
            memset(tabu, 0, sizeof tabu);
            if (restart_count % 3 == 0) {
                /* full random restart */
                memset(cnt, 0, sizeof cnt); memset(inC, 0, sizeof inC);
                for (int L = 0; L < NS; L++) wt[L] = 1;
                for (int i = 0; i < NC; i++) { int p = clspt[i][rndi(PPL)]; cur[i] = p; put(p); }
                for (int e = 0; e < nex; e++) { int p; do { p = rndi(NP); } while (inC[p]); ex[e] = p; put(p); }
                rebuild_weights();
            } else {
                /* breakout: raise weights of the uncovered lines, then kick `kick` classes */
                int list[NS], nl = uncovered_list(list);
                if (wmode) for (int k = 0; k < nl; k++) if (wt[list[k]] < 40) wt[list[k]]++;
                rebuild_weights();
                for (int k = 0; k < kick; k++) {
                    int i = rndi(NC), a = cur[i], q, guard = 0;
                    do { q = alt[i][rndi(PPL)]; } while ((q == a || inC[q]) && ++guard < 200);
                    take(a); put(q); cur[i] = q;
                }
                for (int k = 0; k < nex; k++) {
                    int a = ex[k], q;
                    do { q = rndi(NP); } while (inC[q]);
                    take(a); put(q); ex[k] = q;
                }
            }
            last_improve = iterc;
            phibest = phi;
        }
    }

    logf_("[%s] DONE it=%lld best_u=%d restarts=%d t=%.1f\n",
          tag, iterc - 1, best_u, restart_count, now() - t0);
    /* dump best state */
    char fn[512];
    snprintf(fn, sizeof fn, "%s.best", argv[10]);
    FILE *g = fopen(fn, "w");
    if (g) {
        fprintf(g, "# tag=%s nex=%d best_u=%d\n", tag, nex, best_u);
        for (int i = 0; i < NC; i++) fprintf(g, "%d ", best_cur[i]);
        fprintf(g, "\n");
        for (int e = 0; e < nex; e++) fprintf(g, "%d ", best_ex[e]);
        fprintf(g, "\n");
        fclose(g);
    }
    fclose(LOGF);
    return 0;
}
