/* Tabu / min-conflicts local search for minimum blocking sets of W(3,q)
 * (q=7: 400 points, 400 lines, 8 points per line).
 *
 * usage: w37ls lines.txt out_prefix seconds budget1 [budget2 ...]
 *   e.g. w37ls w37_lines.txt res 240 52 53 54 55
 *
 * Reads: one line per line: the 8 point ids (0-based).
 * Writes: <out_prefix>_k<K>.txt for every budget K, containing one row per
 *         best-known state: "<uncovered> <iter> <p1 p2 ... pK>", plus a final
 *         summary row on stdout.
 *
 * Symmetry break: point 0 is forced into the set.  PGSp(4,q) is transitive on
 * points, and the property "meets every line" is invariant, so if any blocking
 * set of size K exists then one containing point 0 exists.
 * This is a sound restriction of the search space (it is not used in any
 * claimed lower-bound argument).
 *
 * HEURISTIC ONLY: a run that finds no solution does not prove nonexistence.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <math.h>
#ifdef _OPENMP
#include <omp.h>
#endif

#define MAXP 400
#define MAXL 400
#define MAXLEN 16
static int linelen = 8;
#define MAXBUD 32

static int line[MAXL][MAXLEN];
static int ptl[MAXP][MAXLEN];        /* lines through each point */
static int npt = MAXP, nline = MAXL;

/* ---- shared result slots (one per budget index) ---- */
static int bestUnc[MAXBUD];
static long long bestIter[MAXBUD];
static long long restartsDone[MAXBUD];
static long long itersDone[MAXBUD];
static int witness[MAXBUD][MAXP];
static int hasWitness[MAXBUD];
static int budgets[MAXBUD];
static int nbudget;
static FILE *resfile[MAXBUD];


static double now_sec(void) {
#ifdef _OPENMP
    return omp_get_wtime();
#else
    return (double)clock() / (double)CLOCKS_PER_SEC;
#endif
}

static inline unsigned int rnd(unsigned int *s) {
    unsigned int x = *s;
    x ^= x << 13; x ^= x >> 17; x ^= x << 5;
    *s = x; return x;
}

/* per-thread workspace */
typedef struct {
    char inS[MAXP];
    int cnt[MAXL];
    int gain[MAXP];   /* for p not in S: # uncovered lines through p */
    int loss[MAXP];   /* for p in S    : # lines through p with cnt==1   */
    int tabuAdd[MAXP];
    int tabuRem[MAXP];
    int unc;
} Ws;

static void recompute(Ws *w) {
    int i, j, p;
    for (i = 0; i < nline; i++) w->cnt[i] = 0;
    for (p = 0; p < npt; p++) if (w->inS[p])
        for (j = 0; j < linelen; j++) w->cnt[ptl[p][j]]++;
    w->unc = 0;
    for (i = 0; i < nline; i++) if (w->cnt[i] == 0) w->unc++;
    for (p = 0; p < npt; p++) {
        if (w->inS[p]) {
            int c = 0;
            for (j = 0; j < linelen; j++) if (w->cnt[ptl[p][j]] == 1) c++;
            w->loss[p] = c; w->gain[p] = 0;
        } else {
            int c = 0;
            for (j = 0; j < linelen; j++) if (w->cnt[ptl[p][j]] == 0) c++;
            w->gain[p] = c; w->loss[p] = 0;
        }
    }
}

static void apply_swap(Ws *w, int p, int q) {
    int j;
    w->inS[q] = 0;
    for (j = 0; j < linelen; j++) w->cnt[ptl[q][j]]--;
    w->inS[p] = 1;
    for (j = 0; j < linelen; j++) w->cnt[ptl[p][j]]++;
    recompute(w);
}

/* record a state; returns 1 if it is a strict improvement of the budget best */
static int record(int bi, int k, int unc, long long iter, Ws *w, int is_witness) {
    int improved = 0, p;
#pragma omp critical
    {
        if (unc < bestUnc[bi]) { bestUnc[bi] = unc; bestIter[bi] = iter; improved = 1; }
        if (unc == 0 && !hasWitness[bi]) {
            hasWitness[bi] = 1;
            for (p = 0; p < npt; p++) witness[bi][p] = w->inS[p];
        }
        if (resfile[bi] && (improved || is_witness)) {
            fprintf(resfile[bi], "%d %lld", unc, iter);
            for (p = 0; p < npt; p++) if (w->inS[p]) fprintf(resfile[bi], " %d", p);
            fprintf(resfile[bi], "\n");
            fflush(resfile[bi]);
        }
    }
    return improved;
}

static void run_budget(int bi, int k, double deadline, unsigned int seed) {
    Ws *w = (Ws *)calloc(1, sizeof(Ws));
    int iter = 0, restarts = 0, stall = 0;
    int bestLocal = 1 << 20;
    char bestSeen[MAXP];
    int bestSeenUnc = 1 << 20;
    memset(bestSeen, 0, sizeof(bestSeen));
    int p, q, i, j, t, tenure;
    if (!w) { fprintf(stderr, "oom\n"); exit(1); }
    w->tabuRem[0] = 1 << 28;               /* point 0 is never removed */

    while (1) {
        /* ---------------- initialisation ---------------- */
        memset(w->inS, 0, sizeof(w->inS));
        for (i = 0; i < MAXP; i++) w->tabuAdd[i] = w->tabuRem[i] = 0;
        w->tabuRem[0] = 1 << 28;
        w->inS[0] = 1;
        if (restarts % 2 == 1 && bestSeenUnc < (1 << 19)) {
            /* restart from the incumbent with a random kick */
            memcpy(w->inS, bestSeen, sizeof(w->inS));
            recompute(w);
            int kick = 6 + (int)(rnd(&seed) % 10);
            for (i = 0; i < kick; i++) {
                int ps, qs;
                do { ps = 1 + (int)(rnd(&seed) % (npt - 1)); } while (w->inS[ps]);
                do { qs = 1 + (int)(rnd(&seed) % (npt - 1)); } while (!w->inS[qs]);
                apply_swap(w, ps, qs);
            }
        } else if (restarts % 2 == 0) {
            /* greedy from point 0 */
            recompute(w);
            int have = 1;
            while (have < k) {
                int bg = -1, ties[4], nt = 0;
                for (p = 1; p < npt; p++) {
                    if (w->inS[p]) continue;
                    if (w->gain[p] > bg) { bg = w->gain[p]; nt = 0; ties[nt++] = p; }
                    else if (w->gain[p] == bg && nt < 4) ties[nt++] = p;
                }
                if (nt == 0) break;
                int pick = ties[rnd(&seed) % nt];
                w->inS[pick] = 1;
                for (j = 0; j < linelen; j++) w->cnt[ptl[pick][j]]++;
                recompute(w);
                have++;
            }
        } else {
            /* random set of size k containing point 0 */
            int have = 1;
            while (have < k) {
                p = 1 + (int)(rnd(&seed) % (npt - 1));
                if (w->inS[p]) continue;
                w->inS[p] = 1; have++;
            }
            recompute(w);
        }
        restarts++;
        bestLocal = w->unc;
        record(bi, k, w->unc, iter, w, 0);
        stall = 0;

        /* ---------------- tabu search ---------------- */
        while (1) {
            if (w->unc == 0) { record(bi, k, 0, iter, w, 1); break; }
            iter++; stall++;
            if ((iter & 63) == 0) {
                /* time check every 64 iterations */
                double now = now_sec();
                if (now > deadline) { fprintf(stderr, "[k=%d iters=%d restarts=%d bestlocal=%d]\n", k, iter, restarts, bestLocal); free(w); 
#pragma omp critical
                    { itersDone[bi] += iter; restartsDone[bi] += restarts; }
                    return; }
            }
            if (stall > 25000) break;        /* restart */

            tenure = 10 + (int)(rnd(&seed) % 25);

            /* ---- choose the point to add ---- */
            p = -1;
            if ((rnd(&seed) % 100) < 55) {
                /* greedy: best gain, tabu-aware with aspiration */
                int bg = -1;
                for (t = 1; t < npt; t++) {
                    if (w->inS[t]) continue;
                    if (w->tabuAdd[t] > iter && !(w->unc - w->gain[t] < bestUnc[bi])) continue;
                    if (w->gain[t] > bg) bg = w->gain[t];
                }
                if (bg > 0) {
                    int ties[8], nt = 0;
                    for (t = 1; t < npt; t++) {
                        if (w->inS[t] || w->gain[t] != bg) continue;
                        if (w->tabuAdd[t] > iter && !(w->unc - w->gain[t] < bestUnc[bi])) continue;
                        if (nt < 8) ties[nt++] = t;
                    }
                    if (nt) p = ties[rnd(&seed) % nt];
                }
            } else {
                /* targeted: random uncovered line, random point on it */
                int ucv[MAXL], nu = 0;
                for (i = 0; i < nline; i++) if (w->cnt[i] == 0 && nu < MAXL) ucv[nu++] = i;
                if (nu) {
                    int L = ucv[rnd(&seed) % nu];
                    int cand[linelen], nc = 0;
                    for (j = 0; j < linelen; j++) {
                        t = line[L][j];
                        if (w->inS[t]) continue;
                        if (w->tabuAdd[t] > iter && !(w->unc - w->gain[t] < bestUnc[bi])) continue;
                        if (nc < linelen) cand[nc++] = t;
                    }
                    if (nc) p = cand[rnd(&seed) % nc];
                }
            }
            if (p < 0) {
                /* random walk */
                do { p = 1 + (int)(rnd(&seed) % (npt - 1)); } while (w->inS[p]);
            }

            /* ---- choose the point to remove ---- */
            {
                int bl = 1 << 20;
                for (t = 1; t < npt; t++) {
                    if (!w->inS[t]) continue;
                    if (w->tabuRem[t] > iter && !(w->unc - w->gain[p] + w->loss[t] < bestUnc[bi])) continue;
                    if (w->loss[t] < bl) bl = w->loss[t];
                }
                if (bl >= (1 << 20)) { q = -1; }
                else {
                    int ties[8], nt = 0;
                    for (t = 1; t < npt; t++) {
                        if (!w->inS[t] || w->loss[t] != bl) continue;
                        if (w->tabuRem[t] > iter && !(w->unc - w->gain[p] + w->loss[t] < bestUnc[bi])) continue;
                        if (nt < 8) ties[nt++] = t;
                    }
                    q = nt ? ties[rnd(&seed) % nt] : -1;
                }
                if (q < 0) {   /* all tabu: take any removable point */
                    do { q = 1 + (int)(rnd(&seed) % (npt - 1)); } while (!w->inS[q]);
                }
            }

            apply_swap(w, p, q);
            w->tabuRem[p] = iter + tenure;    /* p may not be removed yet */
            w->tabuAdd[q] = iter + tenure;    /* q may not be re-added yet  */

            if (w->unc < bestLocal) { bestLocal = w->unc; stall = 0; }
            if (w->unc < bestSeenUnc) { bestSeenUnc = w->unc; memcpy(bestSeen, w->inS, sizeof(bestSeen)); }
            record(bi, k, w->unc, iter, w, 0);
        }
    }
    free(w);
}

int main(int argc, char **argv) {
    if (argc < 5) {
        fprintf(stderr, "usage: %s lines.txt out_prefix seconds budget1 [budget2 ...]\n", argv[0]);
        return 2;
    }
    const char *linesfile = argv[1];
    const char *prefix = argv[2];
    double seconds = atof(argv[3]);
    nbudget = 0;
    for (int i = 4; i < argc && nbudget < MAXBUD; i++) budgets[nbudget++] = atoi(argv[i]);

    FILE *f = fopen(linesfile, "r");
    if (!f) { fprintf(stderr, "cannot open %s\n", linesfile); return 1; }
    nline = 0;
    {
        char buf[8192];
        while (nline < MAXL && fgets(buf, sizeof(buf), f)) {
            int j = 0, off = 0, got, v;
            while (j < MAXLEN && sscanf(buf + off, "%d%n", &v, &got) == 1) {
                line[nline][j++] = v; off += got;
            }
            if (j == 0) continue;
            if (nline == 0) linelen = j;
            else if (j != linelen) { fprintf(stderr, "ragged lines file\n"); return 1; }
            nline++;
        }
    }
    fclose(f);
    {   /* number of points = largest point id + 1 */
        int maxid = -1;
        for (int i = 0; i < nline; i++)
            for (int j = 0; j < linelen; j++) if (line[i][j] > maxid) maxid = line[i][j];
        npt = maxid + 1;
        if (npt > MAXP) { fprintf(stderr, "too many points\n"); return 1; }
    }
    {
        int nseen[MAXP];
        for (int p = 0; p < npt; p++) { memset(ptl[p], 0, sizeof(ptl[p])); nseen[p] = 0; }
        for (int i = 0; i < nline; i++)
            for (int j = 0; j < linelen; j++) {
                int pu = line[i][j];
                if (nseen[pu] >= MAXLEN) { fprintf(stderr, "point %d on too many lines\n", pu); return 1; }
                ptl[pu][nseen[pu]++] = i;
            }
        for (int p = 0; p < npt; p++)
            if (nseen[p] != linelen) {
                fprintf(stderr, "point %d on %d lines (expected %d)\n", p, nseen[p], linelen);
                return 1;
            }
    }
    {
        int seen[MAXP]; memset(seen, 0, sizeof(seen));
        for (int i = 0; i < nline; i++) for (int j = 0; j < linelen; j++) seen[line[i][j]]++;
        for (int p = 0; p < npt; p++) if (seen[p] != linelen) {
            fprintf(stderr, "point %d on %d lines (expected %d)\n", p, seen[p], linelen);
            return 1;
        }
    }
    fprintf(stderr, "read %d lines, %d points, each point on %d lines\n", nline, npt, linelen);

    for (int b = 0; b < nbudget; b++) {
        bestUnc[b] = 1 << 20; bestIter[b] = -1; hasWitness[b] = 0;
        itersDone[b] = 0; restartsDone[b] = 0;
        char name[512];
        snprintf(name, sizeof(name), "%s_k%d.txt", prefix, budgets[b]);
        resfile[b] = fopen(name, "w");
    }

    double t0 = now_sec();

#ifdef _OPENMP
    int nth = omp_get_max_threads();
#else
    int nth = 1;
#endif
    fprintf(stderr, "threads=%d budgets=%d time=%.1fs\n", nth, nbudget, seconds);

#pragma omp parallel num_threads(nth)
    {
#ifdef _OPENMP
        int tid = omp_get_thread_num(), nthreads = omp_get_num_threads();
#else
        int tid = 0, nthreads = 1;
#endif
        unsigned int seed = 0x9e3779b9u * (unsigned)(tid + 1) + 12345u;
        /* each thread cycles through the budgets in a rotated order */
        for (int rot = 0; rot < nbudget; rot++) {
            int bi = (tid + rot) % nbudget;
            double now = now_sec();
            double left = seconds - (now - t0);
            int remaining = nbudget - rot;
            if (left <= 0.5) break;
            double slice = left / (remaining > 0 ? remaining : 1);
            /* keep a little time for the final budget of each thread */
            if (remaining == 1) slice = left;
            run_budget(bi, budgets[bi], now + slice, seed);
        }
    }

    for (int b = 0; b < nbudget; b++) {
        if (resfile[b]) fclose(resfile[b]);
        printf("k=%d best_uncovered=%d (iter %lld) witness=%s\n",
               budgets[b], bestUnc[b], bestIter[b], hasWitness[b] ? "YES" : "no");
    }
    return 0;
}
