/* w37.c -- blocking-set search for W(3,q) = GQ(q,q), specialised to q=7 (also q=3,5
 * for calibration on cases whose answer is known).
 *
 * Board: points = 1-dim subspaces of F_q^4, ids = lexicographic order of canonical reps
 *        (first nonzero coordinate = 1); lines = totally isotropic 2-spaces
 *        (B(x,y)=x0y1-x1y0+x2y3-x3y2), q+1 points each.
 * Objective: f(S) = #{lines with S cap L = empty}.  Want f = 0 at |S| = k.
 *
 * Search: tabu search with weighted objective (breakout-style weight bumping),
 *         guided move generation (target a random uncovered line), restarts,
 *         OpenMP over independent runs.
 *
 * Modes:
 *   board  q                          -> build, print stats, write lines_q<q>.txt, run self-tests
 *   search q k secs seed threads start chunk cands
 *   check  q k id1 id2 ...            -> verify a set
 *   checkf q k path                   -> verify a set read from a file (whitespace separated ids)
 *   exhaust q a b                     -> from the 55-set: remove a, add b, exhaustive check
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <limits.h>
#ifdef _OPENMP
#include <omp.h>
#endif

#define MAXP 512
#define MAXL 512
#define LZMAX 16

static int Q, NP, NL, LZ;
static int pt[MAXP][4];
static int ln[MAXL][LZMAX];
static int lo[MAXP][LZMAX];
static int Bz[MAXP][MAXP];        /* B(pi,pj) == 0  (collinear / equal) */

/* ---------------------------------------------------------------- RNG */
typedef struct { unsigned long long s; } RNG;
static inline unsigned long long xr(RNG *r) {
    unsigned long long x = r->s;
    x ^= x << 13; x ^= x >> 7; x ^= x << 17;
    r->s = x; return x;
}
static inline int ri(RNG *r, int n) { return (int)(xr(r) % (unsigned)n); }
static inline double rd(RNG *r) { return (double)(xr(r) >> 11) * (1.0 / 9007199254740992.0); }

static int modinv(int a) { for (int i = 1; i < Q; i++) if ((a * i) % Q == 1) return i; return 1; }

/* ---------------------------------------------------------------- geometry */
static void canon(int *v) {
    int i = 0;
    while (i < 4 && v[i] % Q == 0) i++;
    if (i == 4) return;
    int inv = modinv(v[i]);
    for (int j = 0; j < 4; j++) v[j] = ((v[j] % Q) * inv) % Q;
}

static int cmpvec(const void *a, const void *b) {
    const int *x = (const int *)a, *y = (const int *)b;
    for (int i = 0; i < 4; i++) if (x[i] != y[i]) return x[i] - y[i];
    return 0;
}
static int LZg;
static int cmpln(const void *a, const void *b) {
    const int *x = (const int *)a, *y = (const int *)b;
    for (int i = 0; i < LZg; i++) if (x[i] != y[i]) return x[i] - y[i];
    return 0;
}

static void build_board(void) {
    int q = Q;
    int seen[2401];                     /* q^4 <= 2401 for q <= 7 */
    memset(seen, 0, sizeof(int) * (size_t)(q * q * q * q));
    int n = 0;
    int v[4];
    for (v[0] = 0; v[0] < q; v[0]++)
    for (v[1] = 0; v[1] < q; v[1]++)
    for (v[2] = 0; v[2] < q; v[2]++)
    for (v[3] = 0; v[3] < q; v[3]++) {
        if (!v[0] && !v[1] && !v[2] && !v[3]) continue;
        int w[4] = {v[0], v[1], v[2], v[3]};
        canon(w);
        int code = ((w[0] * q + w[1]) * q + w[2]) * q + w[3];
        if (seen[code]) continue;
        seen[code] = 1;
        if (n >= MAXP) { fprintf(stderr, "MAXP too small\n"); exit(1); }
        memcpy(pt[n], w, sizeof(int) * 4);
        n++;
    }
    NP = n;
    qsort(pt, (size_t)NP, sizeof(int) * 4, cmpvec);

    LZ = q + 1;
    LZg = LZ;
    /* all spans of collinear pairs */
    int ntmp = NP * (q + 1) * q / 2 + 8;
    int *tmp = (int *)malloc(sizeof(int) * (size_t)ntmp * LZ);
    int nt = 0;
    int vec[4], cv[4];
    for (int i = 0; i < NP; i++)
        for (int j = i + 1; j < NP; j++) {
            int b = (pt[i][0] * pt[j][1] - pt[i][1] * pt[j][0]
                   + pt[i][2] * pt[j][3] - pt[i][3] * pt[j][2]) % q;
            if (b != 0) continue;
            if (nt >= ntmp) { fprintf(stderr, "tmp too small\n"); exit(1); }
            int *row = tmp + (size_t)nt * LZ;
            row[0] = i; row[1] = j;
            int m = 2;
            for (int a = 1; a < q; a++) {
                int dup = 0;
                for (int t = 0; t < 4; t++) {
                    vec[t] = (a * pt[i][t] + pt[j][t]) % q;
                    cv[t] = vec[t];
                }
                canon(cv);
                int id = -1;
                /* binary search in pt */
                int lo2 = 0, hi2 = NP - 1;
                while (lo2 <= hi2) {
                    int mid = (lo2 + hi2) / 2, c = 0;
                    for (int t = 0; t < 4; t++) { if (cv[t] != pt[mid][t]) { c = cv[t] - pt[mid][t]; break; } }
                    if (c == 0) { id = mid; break; }
                    if (c < 0) hi2 = mid - 1; else lo2 = mid + 1;
                }
                if (id < 0) { fprintf(stderr, "canon lookup failed\n"); exit(1); }
                for (int t = 0; t < m; t++) if (row[t] == id) { dup = 1; break; }
                if (!dup) row[m++] = id;
            }
            if (m != LZ) { fprintf(stderr, "span size %d != %d\n", m, LZ); exit(1); }
            /* sort row */
            for (int a = 0; a < m; a++) for (int bb = a + 1; bb < m; bb++)
                if (row[bb] < row[a]) { int t = row[a]; row[a] = row[bb]; row[bb] = t; }
            nt++;
        }
    qsort(tmp, (size_t)nt, sizeof(int) * LZ, cmpln);
    NL = 0;
    for (int i = 0; i < nt; i++) {
        int *row = tmp + (size_t)i * LZ;
        if (NL > 0 && cmpln(row, ln[NL - 1]) == 0) continue;
        if (NL >= MAXL) { fprintf(stderr, "MAXL too small\n"); exit(1); }
        memcpy(ln[NL], row, sizeof(int) * LZ);
        NL++;
    }
    free(tmp);

    int cntp[MAXP];
    memset(cntp, 0, sizeof(cntp));
    for (int L = 0; L < NL; L++)
        for (int t = 0; t < LZ; t++) {
            int p = ln[L][t];
            if (cntp[p] >= LZ) { fprintf(stderr, "point on too many lines\n"); exit(1); }
            lo[p][cntp[p]++] = L;
        }
    for (int p = 0; p < NP; p++) if (cntp[p] != LZ) { fprintf(stderr, "point %d on %d lines\n", p, cntp[p]); exit(1); }

    for (int i = 0; i < NP; i++)
        for (int j = 0; j < NP; j++)
            Bz[i][j] = ((pt[i][0] * pt[j][1] - pt[i][1] * pt[j][0]
                       + pt[i][2] * pt[j][3] - pt[i][3] * pt[j][2]) % q == 0);
}

static void board_stats(void) {
    printf("q=%d points=%d lines=%d points_per_line=%d lines_per_point=%d\n", Q, NP, NL, LZ, LZ);
    /* per-point line count already asserted.  print the B(.,.)=0 point count sanity */
    int s = 0;
    for (int p = 0; p < NP; p++) { int c = 0; for (int x = 0; x < NP; x++) c += Bz[p][x]; s += c; }
    {   int pl = Q * Q + Q + 1;
        printf("sum_p #{x: B(p,x)=0} = %d (expected %d = points * (q^2+q+1))\n", s, NP * pl);
        if (s != NP * pl) { fprintf(stderr, "PERP SIZE WRONG\n"); exit(1); }
    }
}

/* ---------------------------------------------------------------- set I/O */
static int read_ids(const char *path, int *out, int maxn) {
    FILE *f = fopen(path, "r");
    if (!f) { fprintf(stderr, "cannot open %s\n", path); exit(1); }
    int n = 0, x;
    while (fscanf(f, "%d", &x) == 1) { if (n < maxn) out[n++] = x; }
    fclose(f);
    return n;
}

static int hist_of(const int *sel, int k, int *cnt) {
    memset(cnt, 0, sizeof(int) * NL);
    for (int i = 0; i < k; i++) for (int t = 0; t < LZ; t++) cnt[lo[sel[i]][t]]++;
    int unc = 0;
    for (int L = 0; L < NL; L++) if (cnt[L] == 0) unc++;
    return unc;
}

static int uniq(int *v, int n) {              /* sort + unique in place, returns new n */
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (v[j] < v[i]) { int t = v[i]; v[i] = v[j]; v[j] = t; }
    int m = 0;
    for (int i = 0; i < n; i++) if (m == 0 || v[m - 1] != v[i]) v[m++] = v[i];
    return m;
}

static void report_set(const int *selin, int k, const char *tag) {
    static int hc[MAXL];
    int buf[MAXP];
    int n = uniq((int *)memcpy(buf, selin, sizeof(int) * k), k);
    if (n != k) printf("%s WARNING: input had duplicates, %d distinct\n", tag, n);
    const int *sel = buf;
    k = n;
    int unc = hist_of(sel, k, hc);
    int h[LZ + 8];
    memset(h, 0, sizeof(h));
    for (int L = 0; L < NL; L++) h[hc[L] < LZ + 7 ? hc[L] : LZ + 7]++;
    printf("%s |S|=%d uncovered=%d hist={", tag, k, unc);
    int first = 1;
    for (int i = 0; i <= LZ + 7; i++) if (h[i]) { printf("%s%d:%d", first ? "" : ",", i, h[i]); first = 0; }
    printf("}\n");
    if (unc) {
        printf("%s uncovered_lines:", tag);
        int shown = 0;
        for (int L = 0; L < NL; L++) if (hc[L] == 0) { if (shown++ < 40) printf(" %d", L); }
        if (unc > 40) printf(" ...(+%d)", unc - 40);
        printf("\n");
    }
    printf("%s IDS", tag);
    for (int i = 0; i < k; i++) printf(" %d", sel[i]);
    printf("\n");
}

/* ---------------------------------------------------------------- search state */
/* per-thread (OpenMP) */
static _Thread_local int cnt[MAXL];
static _Thread_local unsigned char inS[MAXP];
static _Thread_local int Slist[MAXP], Spos[MAXP], Ssz;
static _Thread_local int Tlist[MAXP], Tpos[MAXP], Tsz;
static _Thread_local int uncL[MAXL], uncPos[MAXL], nunc;
static _Thread_local int wgt[MAXL];
static _Thread_local long long phi;

static inline void add_unc(int L) { uncPos[L] = nunc; uncL[nunc++] = L; phi += wgt[L]; }
static inline void rem_unc(int L) { int i = uncPos[L], last = uncL[--nunc]; uncL[i] = last; uncPos[last] = i; phi -= wgt[L]; }

static void set_state(const int *sel, int k) {
    memset(inS, 0, sizeof(unsigned char) * NP);
    for (int i = 0; i < k; i++) {           /* a set, not a multiset */
        if (sel[i] < 0 || sel[i] >= NP || inS[sel[i]]) {
            fprintf(stderr, "FATAL: invalid/duplicate start point %d at %d\n", sel[i], i);
            abort();
        }
        inS[sel[i]] = 1;
    }
    memset(cnt, 0, sizeof(int) * NL);
    Ssz = Tsz = nunc = 0; phi = 0;
    for (int i = 0; i < k; i++) {
        int p = sel[i];
        inS[p] = 1; Spos[p] = Ssz; Slist[Ssz++] = p;
        for (int t = 0; t < LZ; t++) cnt[lo[p][t]]++;
    }
    for (int p = 0; p < NP; p++) if (!inS[p]) { Tpos[p] = Tsz; Tlist[Tsz++] = p; }
    for (int L = 0; L < NL; L++) if (cnt[L] == 0) { uncPos[L] = nunc; uncL[nunc++] = L; phi += wgt[L]; }
}

static inline void swap_pts(int p, int r) {          /* p in S, r not in S */
    int i, last;
    inS[p] = 0; inS[r] = 1;
    i = Spos[p]; last = Slist[--Ssz]; Slist[i] = last; Spos[last] = i;
    Spos[r] = Ssz; Slist[Ssz++] = r;
    i = Tpos[r]; last = Tlist[--Tsz]; Tlist[i] = last; Tpos[last] = i;
    Tpos[p] = Tsz; Tlist[Tsz++] = p;
    for (int t = 0; t < LZ; t++) { int L = lo[p][t]; if (--cnt[L] == 0) add_unc(L); }
    for (int t = 0; t < LZ; t++) { int L = lo[r][t]; if (++cnt[L] == 1) rem_unc(L); }
}

/* ---------------------------------------------------------------- double pencil 55-set */
/* x = <e0>, y = <e2>; L = xy ; U_t = { (t,0,c,1) } ; W_t = { (c,1,t,0) } ; T subset of F_q */
static int find_pt(const int *cv) {
    int lo2 = 0, hi2 = NP - 1;
    while (lo2 <= hi2) {
        int mid = (lo2 + hi2) / 2, c = 0;
        for (int t = 0; t < 4; t++) if (cv[t] != pt[mid][t]) { c = cv[t] - pt[mid][t]; break; }
        if (c == 0) return mid;
        if (c < 0) hi2 = mid - 1; else lo2 = mid + 1;
    }
    return -1;
}

static int mk_dp55(int *out, int Tmask) {   /* bit t of Tmask => put U_t (else W_t) */
    int n = 0, v[4], cv[4];
    int x = -1, y = -1;
    v[0] = 0; v[1] = 0; v[2] = 0; v[3] = 1; memcpy(cv, v, sizeof v); canon(cv); x = find_pt(cv);
    v[0] = 1; v[1] = 0; v[2] = 0; v[3] = 0; memcpy(cv, v, sizeof v); canon(cv); y = find_pt(cv);
    /* x = <e3>, y = <e0> -- rename: use L = span(e0,e3)?  keep it simple: use
       x = <e0>, y = <e2> as in the summary, i.e. v=(1,0,0,0) and v=(0,0,1,0). */
    v[0] = 1; v[1] = 0; v[2] = 0; v[3] = 0; memcpy(cv, v, sizeof v); canon(cv); x = find_pt(cv);
    v[0] = 0; v[1] = 0; v[2] = 1; v[3] = 0; memcpy(cv, v, sizeof v); canon(cv); y = find_pt(cv);
    if (x < 0 || y < 0) { fprintf(stderr, "cannot find x,y\n"); exit(1); }
    /* L = xy = span(e0,e2);  L \ {x,y} = points <(a,0,c,0)>, q-1 of them */
    for (int a = 0; a < Q; a++)
        for (int c = 0; c < Q; c++) {
            if (!a && !c) continue;
            v[0] = a; v[1] = 0; v[2] = c; v[3] = 0;
            memcpy(cv, v, sizeof v); canon(cv);
            int id = find_pt(cv);
            if (id < 0) { fprintf(stderr, "L point missing\n"); exit(1); }
            if (id == x || id == y) continue;
            int dup = 0;
            for (int i = 0; i < n; i++) if (out[i] == id) { dup = 1; break; }
            if (!dup) out[n++] = id;
        }
    for (int t = 0; t < Q; t++) {
        int useU = (Tmask >> t) & 1;
        for (int c = 0; c < Q; c++) {
            if (useU) { v[0] = t; v[1] = 0; v[2] = c; v[3] = 1; }
            else      { v[0] = c; v[1] = 1; v[2] = t; v[3] = 0; }
            memcpy(cv, v, sizeof v); canon(cv);
            int id = find_pt(cv);
            if (id < 0) { fprintf(stderr, "upoint missing (t=%d c=%d)\n", t, c); exit(1); }
            int dup = 0;
            for (int i = 0; i < n; i++) if (out[i] == id) { dup = 1; break; }
            if (!dup) out[n++] = id;
        }
    }
    return n;
}

/* ---------------------------------------------------------------- tabu search */
typedef struct {
    int q, k;
    double secs;
    unsigned long long seed;
    int startmode;     /* 0 random, 1 greedy-prune dp55, 2 greedy-prune perp(x)\{x} */
    long long chunk;   /* iterations per restart */
    int cands;         /* 0 = full scan over S */
    int tenure_base, tenure_span;
    long long stall_limit;
    int verbose;
} Cfg;

typedef struct {
    int bestnunc;
    int bestset[MAXP];
    long long iters, evals, restarts;
} Res;

static double now(void) {
#ifdef _OPENMP
    return omp_get_wtime();
#else
    return (double)clock() / CLOCKS_PER_SEC;
#endif
}

static void prune_start(int *sel, int *k, RNG *rng, int mode) {
    /* start from a larger blocking set and greedily delete down to *k */
    int base[MAXP], cnt2[MAXL];   /* NOT static: called from parallel threads */
    int nb = 0;
    if (mode == 1) { nb = mk_dp55(base, 0x5); }   /* T = {0,2} : 2^? -> any nonempty proper T */
    else {
        /* perp(x)\{x} for x = <e0>: 56 points, blocking (KlM) */
        int v[4] = {1, 0, 0, 0}, cv[4];
        memcpy(cv, v, sizeof v); canon(cv);
        int x = find_pt(cv);
        for (int p = 0; p < NP; p++) if (p != x && Bz[x][p]) base[nb++] = p;
    }
    (void)rng;
    while (nb > *k) {
        int bestp = -1, bestv = INT_MAX, tie = 0;
        for (int i = 0; i < nb; i++) {
            int damage = 0;
            memset(cnt2, 0, sizeof(int) * NL);
            for (int j = 0; j < nb; j++) if (j != i)
                for (int t = 0; t < LZ; t++) cnt2[lo[base[j]][t]]++;
            for (int t = 0; t < LZ; t++) if (cnt2[lo[base[i]][t]] == 0) damage++;
            if (damage < bestv) { bestv = damage; bestp = i; tie = 1; }
            else if (damage == bestv && ri(rng, ++tie) == 0) bestp = i;
        }
        base[bestp] = base[--nb];
    }
    memcpy(sel, base, sizeof(int) * nb);
    *k = nb;
}

static void run_one(Cfg *c, int tid, Res *res) {
    RNG rng;
    rng.s = c->seed * 1000003ULL + (unsigned long long)(tid + 1) * 7919ULL + 12345ULL;
    for (int i = 0; i < 20; i++) xr(&rng);

    res->bestnunc = INT_MAX; res->iters = res->evals = res->restarts = 0;
    int sel[MAXP];
    int k = c->k;
    static _Thread_local int tabu_out[MAXP];
    /* diversify regimes across threads */
    int sm = (tid % 4 == 3) ? 0 : c->startmode;
    Cfg cc = *c;
    cc.tenure_base = 5 + 5 * (tid % 3);
    cc.tenure_span = 6 + 5 * ((tid + 1) % 3);
    cc.stall_limit = (tid % 2) ? 1500 : 6000;
    double t0 = now();
    int stop = 0;

    while (!stop) {
        /* --- initial set --- */
        if (sm == 0 || c->k > 55) {
            /* random k-subset */
            for (int p = 0; p < NP; p++) sel[p] = p;
            for (int i = 0; i < k; i++) { int j = i + ri(&rng, NP - i); int t = sel[i]; sel[i] = sel[j]; sel[j] = t; }
        } else {
            int kk = k;
            prune_start(sel, &kk, &rng, sm);
        }
        for (int L = 0; L < NL; L++) wgt[L] = 1;
        set_state(sel, k);
        for (int p = 0; p < NP; p++) tabu_out[p] = -1;
        res->restarts++;

        if (nunc < res->bestnunc) {
            res->bestnunc = nunc;
            for (int i = 0; i < Ssz; i++) res->bestset[i] = Slist[i];
        }
        if (nunc == 0) { res->bestnunc = 0; for (int i = 0; i < Ssz; i++) res->bestset[i] = Slist[i]; return; }

        long long stall = 0;
        for (long long it = 0; it < c->chunk; it++) {
            res->iters++;
            /* --- choose r (a point to insert) --- */
            int r = -1;
            if (nunc > 0 && rd(&rng) < 0.55) {
                for (int tries = 0; tries < 4; tries++) {
                    int L = uncL[ri(&rng, nunc)];
                    int cand = ln[L][ri(&rng, LZ)];
                    if (!inS[cand]) { r = cand; break; }
                }
            }
            if (r < 0) { if (Tsz == 0) break; r = Tlist[ri(&rng, Tsz)]; }

            /* --- choose p (a point to remove) --- */
            int ncand = c->cands > 0 ? c->cands : Ssz;
            if (ncand > Ssz) ncand = Ssz;
            long long bestd = LLONG_MAX;
            int bestp = -1;
            if (ncand == Ssz) {
                for (int i = 0; i < Ssz; i++) {
                    int p = Slist[i];
                    if (tabu_out[p] > it) continue;
                    long long old = phi;
                    swap_pts(p, r); res->evals++;
                    long long d = phi - old;
                    swap_pts(r, p);
                    if (d < bestd) { bestd = d; bestp = p; }
                }
            } else {
                for (int i = 0; i < ncand; i++) {
                    int p = Slist[ri(&rng, Ssz)];
                    if (tabu_out[p] > it) continue;
                    long long old = phi;
                    swap_pts(p, r); res->evals++;
                    long long d = phi - old;
                    swap_pts(r, p);
                    if (d < bestd) { bestd = d; bestp = p; }
                }
            }
            if (bestp < 0) bestp = Slist[ri(&rng, Ssz)];      /* all tabu -> random */
            swap_pts(bestp, r);
            tabu_out[bestp] = (int)(it + cc.tenure_base + ri(&rng, cc.tenure_span + 1));

            if (nunc < res->bestnunc) {
                res->bestnunc = nunc;
                for (int i = 0; i < Ssz; i++) res->bestset[i] = Slist[i];
                stall = 0;
                if (nunc == 0) { stop = 1; break; }
            } else stall++;

            if (stall > cc.stall_limit) {
                for (int i = 0; i < nunc; i++) if (wgt[uncL[i]] < 1000) wgt[uncL[i]]++;
                phi = 0;
                for (int i = 0; i < nunc; i++) phi += wgt[uncL[i]];
                stall = 0;
            }
            if ((it & 1023) == 0 && now() - t0 > c->secs) { stop = 1; break; }
        }
        if (now() - t0 > c->secs) stop = 1;
    }
}

/* ---------------------------------------------------------------- main */
static void usage(void) {
    fprintf(stderr,
        "usage: w37 board q\n"
        "       w37 search q k secs seed threads start chunk cands\n"
        "       w37 check q k id...\n"
        "       w37 checkf q k path\n"
        "       w37 exhaust q a b\n");
    exit(2);
}

int main(int argc, char **argv) {
    if (argc < 3) usage();
    Q = atoi(argv[2]);
    build_board();

    if (!strcmp(argv[1], "board")) {
        board_stats();
        char nm[64];
        snprintf(nm, sizeof nm, "lines_q%d.txt", Q);
        FILE *f = fopen(nm, "w");
        fprintf(f, "%d %d\n", NP, NL);
        for (int L = 0; L < NL; L++) {
            for (int t = 0; t < LZ; t++) fprintf(f, "%d%c", ln[L][t], t + 1 == LZ ? '\n' : ' ');
        }
        fclose(f);
        printf("wrote %s\n", nm);
        /* self-test: double pencil */
        int dps[MAXP];
        for (int mask = 1; mask < (1 << Q) - 1; mask++) {
            int n = mk_dp55(dps, mask);
            static int cc[MAXL];
            int u = hist_of(dps, n, cc);
            printf("dp55 mask=%d size=%d uncovered=%d\n", mask, n, u);
        }
        return 0;
    }

    if (!strcmp(argv[1], "checkf") || !strcmp(argv[1], "check")) {
        int k = atoi(argv[3]);
        int sel[MAXP], n = 0;
        if (!strcmp(argv[1], "checkf")) {
            n = read_ids(argv[4], sel, MAXP);
        } else {
            for (int i = 4; i < argc; i++) sel[n++] = atoi(argv[i]);
        }
        printf("read %d ids (expected k=%d)\n", n, k);
        int tmp[MAXP];
        for (int i = 0; i < n; i++) tmp[i] = sel[i];
        report_set(tmp, n, "CHECK");
        return 0;
    }

    if (!strcmp(argv[1], "exhaust")) {
        int a = atoi(argv[3]), b = atoi(argv[4]);
        int dps[MAXP];
        int n55 = mk_dp55(dps, 0x5);
        static int in55[MAXP];
        memset(in55, 0, sizeof in55);
        for (int i = 0; i < n55; i++) in55[dps[i]] = 1;
        int comp[MAXP], nc = 0;
        for (int p = 0; p < NP; p++) if (!in55[p]) comp[nc++] = p;
        printf("exhaust: from %d-set remove %d add %d  (C(%d,%d)*C(%d,%d) = %lld*%lld)\n",
               n55, a, b, n55, a, nc, b,
               (long long)(a==1?n55:a==2?(long long)n55*(n55-1)/2:a==3?(long long)n55*(n55-1)*(n55-2)/6:
                          a==4?(long long)n55*(n55-1)*(n55-2)*(n55-3)/24:0),
               (long long)(b==1?nc:(long long)nc*(nc-1)/2));
        if (b != 1) { fprintf(stderr, "only b==1 supported\n"); return 2; }
        if (a < 1 || a > 6) { fprintf(stderr, "a out of range\n"); return 2; }
        int idx[8];
        for (int i = 0; i < a; i++) idx[i] = i;
        long long tried = 0, found = 0;
        static int c2[MAXL];
        int rem[8];
        for (;;) {
            int nr = 0;
            for (int i = 0; i < a; i++) rem[nr++] = dps[idx[i]];
            memset(c2, 0, sizeof(int) * NL);
            for (int i = 0; i < n55; i++) {
                int skip = 0;
                for (int j = 0; j < nr; j++) if (dps[i] == rem[j]) { skip = 1; break; }
                if (skip) continue;
                int pp = dps[i];
                for (int t = 0; t < LZ; t++) c2[lo[pp][t]]++;
            }
            int nu = 0;
            for (int L = 0; L < NL; L++) if (c2[L] == 0) nu++;
            for (int ci = 0; ci < nc; ci++) {
                int r2 = comp[ci];
                tried++;
                int hit = 0;
                for (int t = 0; t < LZ; t++) if (c2[lo[r2][t]] == 0) hit++;
                int ok = (hit == nu);
                if (ok) {
                    found++;
                    printf("WITNESS size=%d removed:", n55 - a + 1);
                    for (int j = 0; j < nr; j++) printf(" %d", rem[j]);
                    printf(" added: %d\n", r2);
                    fflush(stdout);
                    int sel2[MAXP], ns = 0;
                    for (int i = 0; i < n55; i++) {
                        int skip = 0;
                        for (int j = 0; j < nr; j++) if (dps[i] == rem[j]) { skip = 1; break; }
                        if (!skip) sel2[ns++] = dps[i];
                    }
                    sel2[ns++] = r2;
                    report_set(sel2, ns, "EXH");
                }
            }
            /* odometer */
            int pos = a - 1;
            while (pos >= 0 && idx[pos] == n55 - a + pos) pos--;
            if (pos < 0) break;
            idx[pos]++;
            for (int j = pos + 1; j < a; j++) idx[j] = idx[j - 1] + 1;
        }
        printf("exhaust done: tried=%lld found=%lld\n", tried, found);
        return 0;
    }

    if (!strcmp(argv[1], "search")) {
        Cfg c;
        memset(&c, 0, sizeof c);
        c.q = Q;
        c.k = atoi(argv[3]);
        c.secs = atof(argv[4]);
        c.seed = strtoull(argv[5], NULL, 10);
        int threads = atoi(argv[6]);
        c.startmode = atoi(argv[7]);
        c.chunk = atoll(argv[8]);
        c.cands = atoi(argv[9]);
        c.tenure_base = 7; c.tenure_span = 9;
        c.stall_limit = 4000;
        c.verbose = 0;
        if (threads < 1) threads = 1;
        printf("search q=%d k=%d secs=%.1f seed=%llu threads=%d start=%d chunk=%lld cands=%d\n",
               Q, c.k, c.secs, c.seed, threads, c.startmode, c.chunk, c.cands);
        fflush(stdout);
        Res *res = (Res *)calloc((size_t)threads, sizeof(Res));
        double t0 = now();
#pragma omp parallel for schedule(dynamic, 1) num_threads(threads)
        for (int t = 0; t < threads; t++) run_one(&c, t, &res[t]);
        int best = INT_MAX, bi = -1;
        long long ti = 0, te = 0, tr = 0;
        for (int t = 0; t < threads; t++) {
            printf("THREAD t=%d best_uncov=%d iters=%lld evals=%lld restarts=%lld\n",
                   t, res[t].bestnunc, res[t].iters, res[t].evals, res[t].restarts);
            ti += res[t].iters; te += res[t].evals; tr += res[t].restarts;
            if (res[t].bestnunc < best) { best = res[t].bestnunc; bi = t; }
        }
        printf("SUMMARY q=%d k=%d best_uncov=%d total_iters=%lld total_evals=%lld restarts=%lld wall=%.1fs\n",
               Q, c.k, best, ti, te, tr, now() - t0);
        if (bi >= 0) {
            char tag[128];
            snprintf(tag, sizeof tag, "BEST q=%d k=%d seed=%llu", Q, c.k, c.seed);
            report_set(res[bi].bestset, c.k, tag);
            char nm[128];
            snprintf(nm, sizeof nm, "best_q%d_k%d_seed%llu.txt", Q, c.k, c.seed);
            FILE *f = fopen(nm, "w");
            for (int i = 0; i < c.k; i++) fprintf(f, "%d\n", res[bi].bestset[i]);
            fclose(f);
            printf("wrote %s\n", nm);
        }
        return 0;
    }
    usage();
    return 2;
}
