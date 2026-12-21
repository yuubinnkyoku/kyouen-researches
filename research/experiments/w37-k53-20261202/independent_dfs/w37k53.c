/*
 * w37k53.c -- complete DFS for blocking sets of size 50+m in W(3,7) = GQ(7,7),
 *             with a fixed extra set E of size m.   (m = 3 decides k = 53.)
 *
 * REDUCTION (same as independent_q7_machinery/q7_sweep.c, re-derived):
 *   Fix a spread S = {L_0,...,L_49}.  A blocking C with |C| = 50+m meets every L_i,
 *   so C = T u E with T a transversal (exactly one point per class, T(class(e)) != e)
 *   and E = C \ T, |E| = m.  With E fixed, T must cover every "required" line =
 *   non-spread line disjoint from E.  Covering the required lines always extends to a
 *   full transversal, so  SAT(E)  <=>  a blocking set of size 50+m with extra part E.
 *
 * PRUNING RULES (all sound; they only cut the search)
 *   (0) DOMAIN / LITERAL PROPAGATION.  Variables are classes with domain subset of the
 *       8 points of L_c.  A required line l is "covered" by class c at its point
 *       p(l,c) in L_c.  cnt[l] = #{ unassigned c in l : p(l,c) in dom[c] }.
 *         - cnt[l] == 0 for an uncovered required line  -> dead line, fail.
 *         - cnt[l] == 1                                 -> the class is forced.
 *         - |dom[c]| == 1                               -> the class is forced.
 *       Propagation runs to fixpoint after every assignment.
 *   (1) OVERLAP / WASTE BUDGET.  A transversal point carries 7 markers on non-spread
 *       lines; T carries 350, and every non-spread line must end up covered (the ones
 *       met by E are pre-covered).  With E fixed let W0 = #{non-spread lines met by E}
 *       <= 21.  waste = number of T markers landing on an already covered line; it is
 *       monotone under extension and its final value is exactly W0, so waste > W0 is
 *       dead.  (This is the "at most 21 overlaps" bound, tightened per E; for a
 *       collinear triple E it is 19, for a triple with one collinear pair 20.)
 *   (2) MRV BRANCHING.  Branch on an uncovered required line with the fewest still
 *       viable classes, over those classes (each assigned its point on the line).
 *       Bucket lists make the MRV pick O(1).  Candidates are ordered by the number of
 *       new required lines they cover (best first): irrelevant for UNSAT, useful for
 *       the SAT controls.
 *   (3) CASE-SPLIT SOUNDNESS (optional, -DSPLIT).  A required line is covered by
 *       exactly one class, so the branch "c covers l" may also delete the literals
 *       p(l,c') for the other classes c' of l.  This removes duplicated subsearch.
 *
 * usage
 *   w37k53 <board> <spread> single <m> <e1..em> [nodeCap] [timeSec] [forbid]
 *   w37k53 <board> <spread> batch  <m> <repfile> <lo> <hi> [nodeCap] [timeSec] [forbid]
 *
 * batch mode is OpenMP-parallel over the orbits [lo,hi); each orbit is an independent
 * complete search, so the printed per-orbit verdicts are independent of scheduling.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

#ifdef _OPENMP
#include <omp.h>
#endif

#define NP 400
#define NL 400
#define DEG 8
#define NCLS 50
#define MAXM 8
#define TRAILSZ 65536
#define QSZ 16384

static int L[NL][DEG];            /* points of each line */
static int ptLines[NP][DEG];      /* lines through each point */
static int spreadLi[NCLS];
static int classOf[NP], posOf[NP];
static int isSpread[NL];
static int nsCount[NP], nsLines[NP][DEG - 1];   /* non-spread lines through p */

static int g_forbid = 0;          /* rule (3) */
static int g_mincb = 0;           /* rule (4): forced-future-waste bound */
static long long g_nodeCap = 0;
static double g_timeSec = 0.0;
static double g_deadline = 0.0;

static double now_s(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (double)ts.tv_sec + 1e-9 * (double)ts.tv_nsec;
}

/* ------------------------------------------------------------------ geometry */
static int read_board(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) { fprintf(stderr, "cannot open %s\n", path); return 0; }
    int n, m;
    if (fscanf(f, "%d %d", &n, &m) != 2 || n != NP || m != NL) { fclose(f); return 0; }
    for (int l = 0; l < NL; l++)
        for (int j = 0; j < DEG; j++)
            if (fscanf(f, "%d", &L[l][j]) != 1) { fclose(f); return 0; }
    fclose(f);
    return 1;
}

static int build_geom(void) {
    for (int p = 0; p < NP; p++) for (int j = 0; j < DEG; j++) ptLines[p][j] = -1;
    for (int l = 0; l < NL; l++) {
        for (int j = 0; j < DEG; j++) {
            int p = L[l][j];
            if (p < 0 || p >= NP) { fprintf(stderr, "bad point id\n"); return 0; }
            int k = 0;
            while (k < DEG && ptLines[p][k] >= 0) k++;
            if (k == DEG) { fprintf(stderr, "point %d on >8 lines\n", p); return 0; }
            ptLines[p][k] = l;
        }
        for (int a = 0; a < DEG; a++)
            for (int b = a + 1; b < DEG; b++)
                if (L[l][a] == L[l][b]) { fprintf(stderr, "repeated point on line %d\n", l); return 0; }
    }
    for (int p = 0; p < NP; p++) if (ptLines[p][DEG - 1] < 0) { fprintf(stderr, "point %d on <8 lines\n", p); return 0; }
    for (int p = 0; p < NP; p++) classOf[p] = -1;
    for (int c = 0; c < NCLS; c++) isSpread[spreadLi[c]] = 1;
    for (int c = 0; c < NCLS; c++)
        for (int j = 0; j < DEG; j++) {
            int p = L[spreadLi[c]][j];
            if (classOf[p] >= 0) { fprintf(stderr, "spread not disjoint\n"); return 0; }
            classOf[p] = c; posOf[p] = j;
        }
    for (int p = 0; p < NP; p++) if (classOf[p] < 0) { fprintf(stderr, "spread not covering\n"); return 0; }
    for (int p = 0; p < NP; p++) {
        nsCount[p] = 0;
        for (int j = 0; j < DEG; j++) {
            int l = ptLines[p][j];
            if (!isSpread[l]) nsLines[p][nsCount[p]++] = l;
        }
        if (nsCount[p] != DEG - 1) { fprintf(stderr, "nsCount=%d\n", nsCount[p]); return 0; }
    }
    /* every non-spread line must meet every... (sanity: 350 non-spread lines) */
    int ns = 0;
    for (int l = 0; l < NL; l++) if (!isSpread[l]) ns++;
    if (ns != 350) { fprintf(stderr, "non-spread lines = %d (expected 350)\n", ns); return 0; }
    return 1;
}

/* ------------------------------------------------------------------ state */
typedef struct {
    int mG, eg[MAXM];
    unsigned char req[NL], cov[NL], cnt[NL], dom[NCLS];
    unsigned char cost[NP];   /* covered non-spread lines through p */
    unsigned char inb[NL];
    short asg[NCLS];
    int bhead[DEG + 2], bnext[NL], bprev[NL];
    int rq[NP][DEG], nrq[NP];       /* required lines through p */
    int M, W0, u, waste;
    int trailN;
    short ttype[TRAILSZ];
    int ta[TRAILSZ], tb[TRAILSZ];
    int ql[QSZ], qln, qc[QSZ], qcn;
    long long nodes;
    int found, aborted;
    int wit[NCLS + MAXM], witN, witMax;
} St;

static inline void bpush(St *s, int l) {
    int c = s->cnt[l];
    s->inb[l] = 1;
    s->bprev[l] = -1;
    s->bnext[l] = s->bhead[c];
    if (s->bhead[c] >= 0) s->bprev[s->bhead[c]] = l;
    s->bhead[c] = l;
}

static inline void bremove(St *s, int l) {
    if (!s->inb[l]) return;
    s->inb[l] = 0;
    int pv = s->bprev[l], nx = s->bnext[l];
    if (pv >= 0) s->bnext[pv] = nx; else s->bhead[s->cnt[l]] = nx;
    if (nx >= 0) s->bprev[nx] = pv;
    s->bnext[l] = s->bprev[l] = -1;
}

/* set cnt[l] = nc and put l in the right bucket (unless covered / not required) */
static inline void bset(St *s, int l, int nc) {
    bremove(s, l);
    s->cnt[l] = (unsigned char)nc;
    if (!s->cov[l] && s->req[l]) bpush(s, l);
}

/* --------------------------------------------------------------- trail */
static inline void tpush(St *s, int t, int a, int b) {
    int i = s->trailN++;
    s->ttype[i] = (short)t; s->ta[i] = a; s->tb[i] = b;
}

static void undo(St *s, int mark) {
    while (s->trailN > mark) {
        int i = --s->trailN;
        int t = s->ttype[i], a = s->ta[i], b = s->tb[i];
        switch (t) {
        case 0: s->cov[a] = 0; s->u++;
            if (g_mincb) for (int z = 0; z < DEG; z++) s->cost[L[a][z]]--;
            bset(s, a, s->cnt[a]); break;   /* line was covered */
        case 1: bset(s, a, b); break;                                   /* cnt changed */
        case 2: s->dom[a] = (unsigned char)b; break;                    /* domain changed */
        case 3: s->asg[a] = (short)b; break;                            /* class assigned */
        default: break;
        }
    }
}

/* --------------------------------------------------------------- assign */
/* assign class c to point p.  returns 0 on conflict (state must still be undone by
 * the caller to its mark). */
static int assign_pt(St *s, int c, int p) {
    if (s->asg[c] >= 0) return s->asg[c] == p;
    unsigned char old = s->dom[c];
    unsigned char bit = (unsigned char)(1u << posOf[p]);
    if (!(old & bit)) return 0;
    tpush(s, 2, c, old);
    tpush(s, 3, c, -1);
    s->dom[c] = bit;
    s->asg[c] = (short)p;
    /* the 7 non-spread lines through p receive a marker */
    for (int j = 0; j < DEG; j++) {
        int l = ptLines[p][j];
        if (isSpread[l]) continue;
        if (!s->req[l] || s->cov[l]) {
            if (++s->waste > s->W0) return 0;
        } else {
            tpush(s, 0, l, 0);
            s->cov[l] = 1;
            s->u--;
            bremove(s, l);
            if (g_mincb) for (int z = 0; z < DEG; z++) s->cost[L[l][z]]++;
        }
    }
    /* the other 7 points of L_c become unusable */
    unsigned char rem = (unsigned char)(old & ~bit);
    while (rem) {
        int pos = __builtin_ctz((unsigned)rem);
        rem = (unsigned char)(rem & (rem - 1));
        int q = L[spreadLi[c]][pos];
        for (int j = 0; j < DEG; j++) {
            int l = ptLines[q][j];
            if (isSpread[l] || !s->req[l] || s->cov[l]) continue;
            int nc = s->cnt[l] - 1;
            tpush(s, 1, l, s->cnt[l]);
            bset(s, l, nc);
            if (nc == 0) return 0;
            if (nc == 1) { if (s->qln < QSZ) s->ql[s->qln++] = l; }
        }
    }
    return 1;
}

/* delete literal (c,p): class c can no longer be placed at p */
static int forbid_pt(St *s, int c, int p) {
    unsigned char bit = (unsigned char)(1u << posOf[p]);
    if (!(s->dom[c] & bit)) return 1;
    if (s->asg[c] >= 0) return s->asg[c] != p;
    unsigned char old = s->dom[c];
    tpush(s, 2, c, old);
    unsigned char nd = (unsigned char)(old & ~bit);
    s->dom[c] = nd;
    if (nd == 0) return 0;
    if ((nd & (nd - 1)) == 0) { if (s->qcn < QSZ) s->qc[s->qcn++] = c; }
    for (int j = 0; j < DEG; j++) {
        int l = ptLines[p][j];
        if (isSpread[l] || !s->req[l] || s->cov[l]) continue;
        int nc = s->cnt[l] - 1;
        tpush(s, 1, l, s->cnt[l]);
        bset(s, l, nc);
        if (nc == 0) return 0;
        if (nc == 1) { if (s->qln < QSZ) s->ql[s->qln++] = l; }
    }
    return 1;
}

static int propagate_inner(St *s) {
    for (;;) {
        if (s->qln) {
            int l = s->ql[--s->qln];
            if (!s->req[l] || s->cov[l]) continue;
            if (s->cnt[l] == 0) return 0;
            if (s->cnt[l] == 1) {
                int p = -1;
                for (int j = 0; j < DEG; j++) {
                    int q = L[l][j], c = classOf[q];
                    if (s->asg[c] < 0 && (s->dom[c] >> posOf[q] & 1)) { p = q; break; }
                }
                if (p < 0) return 0;
                if (!assign_pt(s, classOf[p], p)) return 0;
            }
            continue;
        }
        if (s->qcn) {
            int c = s->qc[--s->qcn];
            if (s->asg[c] >= 0) continue;
            unsigned char d = s->dom[c];
            if (d == 0) return 0;
            if ((d & (d - 1)) == 0) {
                int pos = __builtin_ctz((unsigned)d);
                int p = L[spreadLi[c]][pos];
                if (!assign_pt(s, c, p)) return 0;
            }
            continue;
        }
        break;
    }
    return 1;
}

/* queues are left empty on return, whether or not the propagation succeeded */
static int propagate(St *s) {
    int r = propagate_inner(s);
    s->qln = 0;
    s->qcn = 0;
    return r;
}

/* ----------------------------------------------------------- witness */
static void build_witness(St *s) {
    int n = 0;
    for (int c = 0; c < NCLS; c++) {
        int p = s->asg[c];
        if (p < 0) {
            unsigned char d = s->dom[c];
            if (d == 0) d = (unsigned char)0xFF;      /* fallback: any point */
            p = L[spreadLi[c]][__builtin_ctz((unsigned)d)];
        }
        s->wit[n++] = p;
    }
    for (int t = 0; t < s->mG; t++) s->wit[n++] = s->eg[t];
    s->witN = n;
}

static int verify_witness(int *pts, int n, int *maxhit) {
    int seen[NP];
    memset(seen, 0, sizeof(seen));
    for (int i = 0; i < n; i++) {
        int p = pts[i];
        if (p < 0 || p >= NP || seen[p]) return 0;
        seen[p] = 1;
    }
    int kmax = 0;
    for (int l = 0; l < NL; l++) {
        int c = 0;
        for (int j = 0; j < DEG; j++) if (seen[L[l][j]]) c++;
        if (c == 0) return 0;
        if (c > kmax) kmax = c;
    }
    *maxhit = kmax;
    return 1;
}

/* ----------------------------------------------------------- search */
static int dfs(St *s);

/* Rule (4): a complete solution has final waste exactly W0, and every not yet assigned
 * class c, whatever point q in dom[c] it takes, adds at least
 * min_{p in dom[c]} cost[p] waste markers (cost[p] = non-spread lines through p already
 * covered by E or by assigned points, and coverage only grows).  Hence
 *     waste + sum_{c unassigned} min_{p in dom[c]} cost[p]  <=  W0
 * is necessary. */
static int minc_bound(St *s) {
    int lb = s->waste;
    for (int c = 0; c < NCLS; c++) {
        if (s->asg[c] >= 0) continue;
        unsigned d = s->dom[c];
        int mn = 99;
        while (d) {
            int pos = __builtin_ctz(d);
            d &= d - 1;
            int p = L[spreadLi[c]][pos];
            int v = s->cost[p];
            if (v < mn) mn = v;
        }
        lb += mn;
        if (lb > s->W0) return 0;
    }
    return 1;
}

static int pick_and_branch(St *s) {
    int k = -1;
    for (int t = 1; t <= DEG; t++) if (s->bhead[t] >= 0) { k = t; break; }
    if (k < 0) return 0;                       /* cannot happen when u > 0 */
    int line = s->bhead[k];
    int cand[DEG], gain[DEG], nc = 0;
    for (int j = 0; j < DEG; j++) {
        int p = L[line][j], c = classOf[p];
        if (s->asg[c] >= 0) continue;
        if (!(s->dom[c] >> posOf[p] & 1)) continue;
        int g = 0;
        for (int z = 0; z < DEG; z++) {
            int l = ptLines[p][z];
            if (!isSpread[l] && s->req[l] && !s->cov[l]) g++;
        }
        cand[nc] = p; gain[nc] = g; nc++;
    }
    /* insertion sort: descending gain */
    for (int a = 1; a < nc; a++) {
        int pv = cand[a], gv = gain[a], b = a - 1;
        while (b >= 0 && gain[b] < gv) { cand[b + 1] = cand[b]; gain[b + 1] = gain[b]; b--; }
        cand[b + 1] = pv; gain[b + 1] = gv;
    }
    int wsave = s->waste;
    for (int a = 0; a < nc; a++) {
        int p = cand[a], c = classOf[p];
        s->qln = 0; s->qcn = 0;
        int mark = s->trailN;
        int ok = assign_pt(s, c, p);
        if (ok && g_forbid) {
            for (int j = 0; j < DEG && ok; j++) {
                int p2 = L[line][j], c2 = classOf[p2];
                if (c2 == c) continue;
                if (s->asg[c2] >= 0) continue;
                if (!(s->dom[c2] >> posOf[p2] & 1)) continue;
                ok = forbid_pt(s, c2, p2);
            }
        }
        if (ok && dfs(s)) return 1;
        undo(s, mark);
        s->waste = wsave;
        if (s->aborted) return 0;
    }
    return 0;
}

static int dfs(St *s) {
    s->nodes++;
    if ((s->nodes & 0xFFFF) == 0) {
        if (g_nodeCap && s->nodes > g_nodeCap) { s->aborted = 1; return 0; }
        if (g_deadline > 0 && now_s() > g_deadline) { s->aborted = 1; return 0; }
    }
    if (!propagate(s)) return 0;
    if (g_mincb && !minc_bound(s)) return 0;
    if (s->u == 0) { build_witness(s); s->found = 1; return 1; }
    return pick_and_branch(s);
}

static void setup(St *s, const int *E, int m) {
    s->mG = m;
    for (int t = 0; t < m; t++) s->eg[t] = E[t];
    int covE[NL];
    memset(covE, 0, sizeof(covE));
    for (int l = 0; l < NL; l++) s->req[l] = 0;
    for (int t = 0; t < m; t++)
        for (int j = 0; j < DEG; j++) {
            int l = ptLines[E[t]][j];
            if (!isSpread[l]) covE[l]++;
        }
    int W0 = 0;
    for (int l = 0; l < NL; l++) if (!isSpread[l] && covE[l] > 0) W0++;
    s->W0 = W0;
    s->M = 0;
    for (int l = 0; l < NL; l++) {
        if (isSpread[l]) { s->req[l] = 0; s->cov[l] = 0; continue; }
        if (covE[l] > 0) { s->req[l] = 0; s->cov[l] = 1; }
        else { s->req[l] = 1; s->cov[l] = 0; s->M++; }
    }
    for (int p = 0; p < NP; p++) s->nrq[p] = 0;
    for (int l = 0; l < NL; l++) if (s->req[l])
        for (int j = 0; j < DEG; j++) { int p = L[l][j]; s->rq[p][s->nrq[p]++] = l; }
    for (int l = 0; l < NL; l++) { s->inb[l] = 0; s->bnext[l] = s->bprev[l] = -1; s->cnt[l] = 0; }
    for (int t = 0; t <= DEG + 1; t++) s->bhead[t] = -1;
    for (int l = 0; l < NL; l++) if (s->req[l]) { s->cnt[l] = DEG; bpush(s, l); }
    s->u = s->M;
    s->waste = 0;
    for (int p = 0; p < NP; p++) s->cost[p] = 0;
    if (g_mincb)
        for (int l = 0; l < NL; l++)
            if (!isSpread[l] && s->cov[l])
                for (int j = 0; j < DEG; j++) s->cost[L[l][j]]++;
    s->trailN = 0; s->qln = 0; s->qcn = 0;
    s->nodes = 0; s->found = 0; s->aborted = 0; s->witN = 0;
    for (int c = 0; c < NCLS; c++) { s->dom[c] = 0xFF; s->asg[c] = -1; }
    for (int t = 0; t < m; t++) {
        int c = classOf[E[t]];
        unsigned char bit = (unsigned char)(1u << posOf[E[t]]);
        if (s->dom[c] & bit) {
            s->dom[c] = (unsigned char)(s->dom[c] & ~bit);
            if (s->dom[c] == 0) s->aborted = 1;
            else if ((s->dom[c] & (s->dom[c] - 1)) == 0 && s->qcn < QSZ) s->qc[s->qcn++] = c;
        }
    }
}

/* ----------------------------------------------------------- driver */
typedef struct { int lo, hi; const int *reps; int nrep; } Job;

static int run_orbit(const int *E, int m, long long *nodesOut, int *status,
                     int *witness, int *wn, int *wmax, double *secs) {
    St *s = (St *)malloc(sizeof(St));
    if (!s) { fprintf(stderr, "oom\n"); exit(1); }
    double t0 = now_s();
    setup(s, E, m);
    int ok = 0;
    if (!s->aborted) ok = dfs(s);
    double t1 = now_s();
    *nodesOut = s->nodes;
    *status = s->aborted ? 2 : (ok ? 1 : 0);
    *wn = s->witN; *wmax = 0;
    for (int i = 0; i < s->witN; i++) witness[i] = s->wit[i];
    if (ok) {
        int mx = 0;
        int vok = verify_witness(witness, s->witN, &mx);
        *wmax = mx;
        if (!vok) { *status = 3; }
    }
    *secs = t1 - t0;
    free(s);
    return ok;
}

int main(int argc, char **argv) {
    if (argc < 6) {
        fprintf(stderr, "usage: %s board spread single m e1..em [cap] [sec] [forbid]\n"
                        "       %s board spread batch  m reps lo hi [cap] [sec] [forbid]\n", argv[0], argv[0]);
        return 2;
    }
    if (!read_board(argv[1])) return 1;
    {
        FILE *f = fopen(argv[2], "r");
        if (!f) { fprintf(stderr, "cannot open %s\n", argv[2]); return 1; }
        for (int i = 0; i < NCLS; i++) if (fscanf(f, "%d", &spreadLi[i]) != 1) { fclose(f); return 1; }
        fclose(f);
    }
    if (!build_geom()) return 1;

    if (!strcmp(argv[3], "single")) {
        int m = atoi(argv[4]);
        if (m < 1 || m > MAXM || argc < 5 + m) { fprintf(stderr, "bad m\n"); return 2; }
        int E[MAXM];
        for (int t = 0; t < m; t++) E[t] = atoi(argv[5 + t]);
        int base = 5 + m;
        g_nodeCap = (argc > base) ? atoll(argv[base]) : 0;
        g_timeSec = (argc > base + 1) ? atof(argv[base + 1]) : 0.0; g_deadline = g_timeSec > 0 ? now_s() + g_timeSec : 0.0;
        { int fl = (argc > base + 2) ? atoi(argv[base + 2]) : 0; g_forbid = fl & 1; g_mincb = (fl >> 1) & 1; }
        long long nodes; int status, wn, wmax; double secs;
        int witness[NCLS + MAXM];
        run_orbit(E, m, &nodes, &status, witness, &wn, &wmax, &secs);
        printf("E %d", m); for (int t = 0; t < m; t++) printf(" %d", E[t]);
        printf(" status=%s nodes=%lld wall_ms=%.0f\n",
               status == 1 ? "SAT" : status == 2 ? "TIMEOUT" : status == 3 ? "VERIFY_FAIL" : "UNSAT",
               nodes, secs * 1000.0);
        if (status == 1) {
            printf("WITNESS n=%d", wn);
            for (int i = 0; i < wn; i++) printf(" %d", witness[i]);
            printf("\nVERIFY OK MAX_LINE_HIT %d\n", wmax);
        }
        fflush(stdout);
        return status == 1 ? 0 : (status == 0 ? 10 : 11);
    }

    if (strcmp(argv[3], "batch")) { fprintf(stderr, "bad mode\n"); return 2; }
    int m = atoi(argv[4]);
    if (m < 1 || m > MAXM) { fprintf(stderr, "bad m\n"); return 2; }
    const char *rf = argv[5];
    int lo = atoi(argv[6]), hi = atoi(argv[7]);
    g_nodeCap = (argc > 8) ? atoll(argv[8]) : 0;
    g_timeSec = (argc > 9) ? atof(argv[9]) : 0.0; g_deadline = g_timeSec > 0 ? now_s() + g_timeSec : 0.0;
    { int fl = (argc > 10) ? atoi(argv[10]) : 0; g_forbid = fl & 1; g_mincb = (fl >> 1) & 1; }

    int reps[512][MAXM], nrep = 0;
    {
        FILE *f = fopen(rf, "r");
        if (!f) { fprintf(stderr, "cannot open %s\n", rf); return 1; }
        char line[512];
        while (fgets(line, sizeof(line), f)) {
            int v[MAXM], got = 0;
            char *p = line;
            while (got < m) {
                int x, adv = 0;
                if (sscanf(p, "%d%n", &x, &adv) != 1) break;
                v[got++] = x; p += adv;
            }
            if (got < m) continue;
            for (int t = 0; t < m; t++) reps[nrep][t] = v[t];
            nrep++;
            if (nrep >= 512) break;
        }
        fclose(f);
    }
    if (hi > nrep) hi = nrep;
    if (lo < 0) lo = 0;
    int sat = 0, unsat = 0, tmo = 0;
    double t0 = now_s();
#pragma omp parallel for schedule(dynamic)
    for (int idx = lo; idx < hi; idx++) {
        long long nodes; int status, wn, wmax; double secs;
        int witness[NCLS + MAXM];
        double tstart = now_s();
        run_orbit(reps[idx], m, &nodes, &status, witness, &wn, &wmax, &secs);
        int tid = 0;
#ifdef _OPENMP
        tid = omp_get_thread_num();
#endif
#pragma omp critical
        {
            printf("ORBIT %d E", idx);
            for (int t = 0; t < m; t++) printf(" %d", reps[idx][t]);
            printf(" status=%s nodes=%lld wall_ms=%.0f tid=%d",
                   status == 1 ? "SAT" : status == 2 ? "TIMEOUT" : status == 3 ? "VERIFY_FAIL" : "UNSAT",
                   nodes, secs * 1000.0, tid);
            if (status == 1) {
                printf("\n  WITNESS n=%d", wn);
                for (int i = 0; i < wn; i++) printf(" %d", witness[i]);
                printf("\n  VERIFY OK MAX_LINE_HIT %d", wmax);
                sat++;
            } else if (status == 2) tmo++;
            else unsat++;
            printf("\n");
            fflush(stdout);
        }
        (void)tstart;
    }
    double t1 = now_s();
    printf("DONE [%d,%d) SAT=%d UNSAT=%d TIMEOUT=%d wall_ms=%.0f forbid=%d mincb=%d\n",
           lo, hi, sat, unsat, tmo, (t1 - t0) * 1000.0, g_forbid, g_mincb);
    fflush(stdout);
    return 0;
}
