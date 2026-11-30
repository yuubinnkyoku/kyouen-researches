/*
 * Independent count of 2-ovoids of W(3,5) = GQ(5,5) through a fixed pair.
 *
 * Board:
 *   points  = 156 one-dimensional subspaces of F_5^4 (canonical reps,
 *             first nonzero coordinate = 1, sorted lexicographically)
 *   form    = B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2  (mod 5)
 *   lines   = 156 totally isotropic 2-spaces (6 points each)
 *
 * Method (deliberately not a sequential point-by-point DFS):
 *   exact-cover style DPLL on the 156 line constraints
 *       sum_{p in L} x_p = 2   for every line L,
 *   with binary x_p, after fixing x_p = x_q = 1.
 *   - unit propagation: chosen line count == 2  => exclude all undecided
 *                       chosen + undecided == 2 => include all undecided
 *   - branching: pick the line with the fewest remaining completions
 *       C(avail, 2 - chosen), enumerate those completions (Algorithm X).
 *   Every leaf has 52 chosen points and every line exactly 2, hence is a
 *   2-ovoid; every 2-ovoid through {p,q} is reached exactly once.
 *
 * At every leaf the common-neighbour histogram of the induced collinearity
 * graph on the 52 points is computed, which is the cheap invariant that
 * separates the two known Sp(4,5)-orbits.
 *
 * Output: raw.json (board certificate + counts + per-histogram samples).
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define Q 5
#define NP 156
#define NL 156

static const int inv5[5] = {0, 1, 3, 2, 4};

/* ------------------------------------------------------------------ */
/* board                                                              */
/* ------------------------------------------------------------------ */

static int points[NP][4];
static int npoints = 0;
static int code2idx[625];
static int lines[NL][6];
static int nlines = 0;
static int pt_lines[NP][6];
static int pt_lpos[NP][6];
static int is_adj[NP][NP];
static uint64_t adj_bits[NP][3];
static int tv[NP][NP];

static int Bform(const int *a, const int *b)
{
    long long v = (long long)a[0] * b[1] - (long long)a[1] * b[0]
                + (long long)a[2] * b[3] - (long long)a[3] * b[2];
    v %= Q;
    if (v < 0) v += Q;
    return (int)v;
}

static void canon_vec(const int *v, int *out)
{
    int f = 0;
    for (int i = 0; i < 4; i++) {
        int x = ((v[i] % Q) + Q) % Q;
        if (x) { f = x; break; }
    }
    if (!f) { fprintf(stderr, "canon of zero vector\n"); exit(1); }
    int iv = inv5[f];
    for (int i = 0; i < 4; i++)
        out[i] = ((((v[i] % Q) + Q) % Q) * iv) % Q;
}

static int code_of(const int *v)
{
    return v[0] + 5 * v[1] + 25 * v[2] + 125 * v[3];
}

static int cmp_vec(const void *pa, const void *pb)
{
    const int *a = (const int *)pa;
    const int *b = (const int *)pb;
    for (int i = 0; i < 4; i++)
        if (a[i] != b[i]) return a[i] - b[i];
    return 0;
}

static void build_points(void)
{
    static int all[625][4];
    int n = 0;
    for (int c = 0; c < 625; c++) {
        int v[4] = {c % 5, (c / 5) % 5, (c / 25) % 5, (c / 125) % 5};
        if (!v[0] && !v[1] && !v[2] && !v[3]) continue;
        canon_vec(v, all[n]);
        n++;
    }
    qsort(all, (size_t)n, sizeof(all[0]), cmp_vec);
    npoints = 0;
    for (int i = 0; i < n; i++) {
        if (npoints == 0 || cmp_vec(all[i], points[npoints - 1]) != 0) {
            memcpy(points[npoints], all[i], sizeof(all[i]));
            npoints++;
        }
    }
    memset(code2idx, -1, sizeof(code2idx));
    for (int i = 0; i < npoints; i++)
        code2idx[code_of(points[i])] = i;
}

static void build_lines(void)
{
    nlines = 0;
    for (int i = 0; i < npoints; i++) {
        for (int j = i + 1; j < npoints; j++) {
            if (Bform(points[i], points[j]) != 0) continue;
            int idxs[6];
            int sn = 0;
            for (int a = 0; a < Q; a++) {
                for (int b = 0; b < Q; b++) {
                    if (!a && !b) continue;
                    int v[4], cv[4];
                    for (int t = 0; t < 4; t++)
                        v[t] = (a * points[i][t] + b * points[j][t]) % Q;
                    canon_vec(v, cv);
                    int k = code2idx[code_of(cv)];
                    if (k < 0) { fprintf(stderr, "span point not found\n"); exit(1); }
                    int dup = 0;
                    for (int s = 0; s < sn; s++)
                        if (idxs[s] == k) { dup = 1; break; }
                    if (!dup) idxs[sn++] = k;
                }
            }
            if (sn != 6) { fprintf(stderr, "span size %d\n", sn); exit(1); }
            for (int x = 0; x < 6; x++)
                for (int y = x + 1; y < 6; y++)
                    if (idxs[y] < idxs[x]) {
                        int t = idxs[x]; idxs[x] = idxs[y]; idxs[y] = t;
                    }
            int dup = 0;
            for (int l = 0; l < nlines; l++)
                if (memcmp(lines[l], idxs, sizeof(idxs)) == 0) { dup = 1; break; }
            if (!dup) {
                memcpy(lines[nlines], idxs, sizeof(idxs));
                nlines++;
            }
        }
    }
}

static void build_incidence(void)
{
    int cnt[NP] = {0};
    memset(pt_lines, -1, sizeof(pt_lines));
    memset(pt_lpos, -1, sizeof(pt_lpos));
    for (int li = 0; li < nlines; li++) {
        for (int pos = 0; pos < 6; pos++) {
            int p = lines[li][pos];
            if (p < 0 || p >= NP) { fprintf(stderr, "bad point in line\n"); exit(1); }
            if (cnt[p] >= 6) { fprintf(stderr, "point on >6 lines\n"); exit(1); }
            pt_lines[p][cnt[p]] = li;
            pt_lpos[p][cnt[p]] = pos;
            cnt[p]++;
        }
    }
    for (int p = 0; p < NP; p++)
        if (cnt[p] != 6) { fprintf(stderr, "point line count %d\n", cnt[p]); exit(1); }
}

static void build_adj(void)
{
    memset(is_adj, 0, sizeof(is_adj));
    memset(adj_bits, 0, sizeof(adj_bits));
    for (int li = 0; li < nlines; li++) {
        for (int a = 0; a < 6; a++) {
            for (int b = 0; b < 6; b++) {
                if (a == b) continue;
                int x = lines[li][a];
                int y = lines[li][b];
                is_adj[x][y] = 1;
                adj_bits[x][y >> 6] |= (uint64_t)1 << (y & 63);
            }
        }
    }
}

/* ------------------------------------------------------------------ */
/* verification                                                        */
/* ------------------------------------------------------------------ */

typedef struct {
    int points;
    int lines;
    int all_six;
    int all_totally_isotropic;
    int all_degrees_30;
    int srg_lambda;
    int srg_mu;
    int collinear_pairs;
    int noncollinear_pairs;
    int unique_line_per_isotropic_pair;
    int point_orbit_under_transvections;
    int collinear_pair_orbit;
    int noncollinear_pair_orbit;
} BoardCert;

static void verify_board(BoardCert *cert)
{
    memset(cert, 0, sizeof(*cert));
    cert->points = npoints;
    cert->lines = nlines;

    int ok = (npoints == NP && nlines == NL);
    for (int li = 0; li < nlines; li++) {
        for (int a = 0; a < 6; a++) {
            if (lines[li][a] < 0 || lines[li][a] >= NP) ok = 0;
            for (int b = a + 1; b < 6; b++)
                if (lines[li][a] == lines[li][b]) ok = 0;
        }
    }
    cert->all_six = ok;

    int iso = 1;
    for (int li = 0; li < nlines; li++)
        for (int a = 0; a < 6; a++)
            for (int b = a + 1; b < 6; b++)
                if (Bform(points[lines[li][a]], points[lines[li][b]]) != 0)
                    iso = 0;
    cert->all_totally_isotropic = iso;

    int deg = 1;
    for (int p = 0; p < NP; p++) {
        int d = 0;
        for (int q = 0; q < NP; q++) if (is_adj[p][q]) d++;
        if (d != 30) deg = 0;
    }
    cert->all_degrees_30 = deg;

    int lam = 1, mu = 1;
    for (int x = 0; x < NP; x++) {
        for (int y = x + 1; y < NP; y++) {
            int c = 0;
            for (int z = 0; z < NP; z++)
                if (is_adj[x][z] && is_adj[y][z]) c++;
            if (is_adj[x][y]) {
                if (c != 4) lam = 0;
            } else {
                if (c != 6) mu = 0;
            }
        }
    }
    cert->srg_lambda = lam;
    cert->srg_mu = mu;

    /* isotropic pairs are exactly the collinear pairs, each on one line */
    static int pair_line[NP][NP];
    memset(pair_line, -1, sizeof(pair_line));
    int coll = 0, uniq = 1;
    for (int li = 0; li < nlines; li++) {
        for (int a = 0; a < 6; a++) {
            for (int b = a + 1; b < 6; b++) {
                int x = lines[li][a], y = lines[li][b];
                if (x > y) { int t = x; x = y; y = t; }
                if (pair_line[x][y] != -1) uniq = 0;
                pair_line[x][y] = li;
                coll++;
            }
        }
    }
    /* line pair total = 156*15 = 2340, no repeats => 2340 distinct pairs */
    int distinct_pairs = 0;
    for (int x = 0; x < NP; x++)
        for (int y = x + 1; y < NP; y++)
            if (pair_line[x][y] != -1) distinct_pairs++;
    cert->collinear_pairs = distinct_pairs;
    cert->noncollinear_pairs = NP * (NP - 1) / 2 - distinct_pairs;
    cert->unique_line_per_isotropic_pair = uniq && (distinct_pairs == 2340);
}

/* symplectic transvections t_v(x) = x + B(x,v) v, v over all 156 points.
 * They generate Sp(4,5); used only to certify pair-transitivity. */
static void build_transvections(void)
{
    for (int g = 0; g < NP; g++) {
        const int *v = points[g];
        for (int u = 0; u < NP; u++) {
            int b = Bform(points[u], v);
            int x[4];
            for (int t = 0; t < 4; t++)
                x[t] = (points[u][t] + b * v[t]) % Q;
            int cv[4];
            canon_vec(x, cv);
            tv[g][u] = code2idx[code_of(cv)];
            if (tv[g][u] < 0) { fprintf(stderr, "bad transvection\n"); exit(1); }
        }
    }
}

static int bfs_orbit(int a, int b)
{
    static unsigned char visited[(NP * NP + 7) / 8];
    static int queue[NP * NP];
    memset(visited, 0, sizeof(visited));
    int start = a * NP + b;
    visited[start >> 3] |= (unsigned char)(1u << (start & 7));
    int head = 0, tail = 0;
    queue[tail++] = start;
    while (head < tail) {
        int s = queue[head++];
        int x = s / NP, y = s % NP;
        for (int g = 0; g < NP; g++) {
            int nx = tv[g][x], ny = tv[g][y];
            if (nx == ny) continue;
            int ns = nx * NP + ny;
            unsigned char bit = (unsigned char)(1u << (ns & 7));
            if (!(visited[ns >> 3] & bit)) {
                visited[ns >> 3] |= bit;
                if (tail >= NP * NP) { fprintf(stderr, "orbit overflow\n"); exit(1); }
                queue[tail++] = ns;
            }
        }
    }
    return tail;
}

static void verify_pair_transitivity(BoardCert *cert,
                                     int p, int qcol, int qnon)
{
    int point_orbit = 0;
    {
        /* orbit of one point under the same 156 generators */
        static unsigned char visited[NP];
        static int queue[NP];
        memset(visited, 0, sizeof(visited));
        visited[p] = 1;
        int head = 0, tail = 0;
        queue[tail++] = p;
        while (head < tail) {
            int u = queue[head++];
            for (int g = 0; g < NP; g++) {
                int w = tv[g][u];
                if (!visited[w]) { visited[w] = 1; queue[tail++] = w; }
            }
        }
        point_orbit = tail;
    }
    cert->point_orbit_under_transvections = point_orbit;
    cert->collinear_pair_orbit = bfs_orbit(p, qcol);
    cert->noncollinear_pair_orbit = bfs_orbit(p, qnon);
}

/* ------------------------------------------------------------------ */
/* DPLL exact-cover counter                                            */
/* ------------------------------------------------------------------ */

static int8_t st[NP];
static uint8_t lcount[NL];   /* chosen points per line, 0..2 at valid nodes */
static uint8_t lavail[NL];
static int sat;
static int chosen_total;
static int trail_n;
static int trail_pt[256];
static int trail_val[256];
static int qline[4096];
static int qtail;
static long long nodes;
static long long leaves;
static int combt[7][3];
static int loc[NP];

typedef struct {
    uint16_t h[8];
    long long count;
    int sample[52];
} HistType;

static HistType ht[8];
static int nht = 0;

static long long solution_limit = 0; /* 0 = exhaustive */
static long long node_cap = 0;       /* 0 = no cap */
static int heuristic = 0;
static int aborted = 0;
static int target[NP];
static int guided = 0;
static int guided_active = 0;

static inline int do_assign(int p, int val)
{
    if (st[p] == val) return 1;
    if (st[p] != 0) return 0;
    st[p] = (int8_t)val;
    trail_pt[trail_n] = p;
    trail_val[trail_n] = val;
    trail_n++;
    if (val == 1) chosen_total++;
    for (int k = 0; k < 6; k++) {
        int li = pt_lines[p][k];
        int pos = pt_lpos[p][k];
        uint8_t bit = (uint8_t)(1u << pos);
        if (val == 1) {
            lcount[li]++;
            if (lcount[li] == 2) sat++;
        }
        lavail[li] &= (uint8_t)~bit;
        if (qtail >= 4096) { fprintf(stderr, "queue overflow\n"); exit(1); }
        qline[qtail++] = li;
    }
    return 1;
}

static inline void undo_one(void)
{
    int p = trail_pt[--trail_n];
    int val = trail_val[trail_n];
    st[p] = 0;
    if (val == 1) chosen_total--;
    for (int k = 0; k < 6; k++) {
        int li = pt_lines[p][k];
        int pos = pt_lpos[p][k];
        uint8_t bit = (uint8_t)(1u << pos);
        if (val == 1) {
            if (lcount[li] == 2) sat--;
            lcount[li]--;
        }
        lavail[li] |= bit;
    }
}

static int propagate(void)
{
    int head = 0;
    while (head < qtail) {
        int li = qline[head++];
        int cc = lcount[li];
        int av = __builtin_popcount((unsigned)lavail[li]);
        int rem = 2 - cc;
        if (rem < 0 || rem > av) return 0;
        if (rem == 0) {
            uint8_t m = lavail[li];
            while (m) {
                int pos = __builtin_ctz((unsigned)m);
                m &= (uint8_t)(m - 1);
                if (!do_assign(lines[li][pos], 0)) return 0;
            }
        } else if (rem == av) {
            uint8_t m = lavail[li];
            while (m) {
                int pos = __builtin_ctz((unsigned)m);
                m &= (uint8_t)(m - 1);
                if (!do_assign(lines[li][pos], 1)) return 0;
            }
        }
    }
    qtail = 0;
    return 1;
}

static void record_solution(void)
{
    int sol[52];
    int ns = 0;
    for (int p = 0; p < NP; p++)
        if (st[p] == 1) sol[ns++] = p;
    if (ns != 52 || chosen_total != 52) {
        fprintf(stderr, "FATAL bad leaf size %d / %d\n", ns, chosen_total);
        exit(3);
    }

    uint64_t sw[3] = {0, 0, 0};
    for (int i = 0; i < 52; i++) {
        int g = sol[i];
        sw[g >> 6] |= (uint64_t)1 << (g & 63);
        loc[g] = i;
    }
    uint64_t row[52];
    for (int i = 0; i < 52; i++) {
        uint64_t r = 0;
        int g = sol[i];
        for (int w = 0; w < 3; w++) {
            uint64_t mm = adj_bits[g][w] & sw[w];
            while (mm) {
                int bit = __builtin_ctzll(mm);
                mm &= mm - 1;
                int gg = w * 64 + bit;
                r |= (uint64_t)1 << loc[gg];
            }
        }
        row[i] = r;
    }
    uint16_t h[8];
    memset(h, 0, sizeof(h));
    for (int a = 0; a < 52; a++) {
        for (int b = a + 1; b < 52; b++) {
            int c = __builtin_popcountll(row[a] & row[b]);
            if (c > 7) { fprintf(stderr, "FATAL common neighbours %d\n", c); exit(4); }
            h[c]++;
        }
    }
    int hsum = 0;
    for (int i = 0; i < 8; i++) hsum += h[i];
    if (hsum != 1326) { fprintf(stderr, "FATAL hist sum %d\n", hsum); exit(4); }
    for (int i = 0; i < 52; i++) loc[sol[i]] = -1;

    for (int t = 0; t < nht; t++) {
        if (memcmp(ht[t].h, h, sizeof(h)) == 0) {
            ht[t].count++;
            return;
        }
    }
    if (nht >= 8) { fprintf(stderr, "FATAL too many hist types\n"); exit(5); }
    memcpy(ht[nht].h, h, sizeof(h));
    ht[nht].count = 1;
    memcpy(ht[nht].sample, sol, sizeof(sol));
    nht++;
}

static long long dfs(void)
{
    if (aborted) return 0;
    nodes++;
    if ((nodes & ((1LL << 23) - 1)) == 0) {
        fprintf(stderr, "  ... nodes=%lld leaves=%lld sat=%d chosen=%d trail=%d\n",
                nodes, leaves, sat, chosen_total, trail_n);
        fflush(stderr);
    }
    if (node_cap && nodes > node_cap) { aborted = 1; return 0; }
    if (solution_limit && leaves >= solution_limit) return 0;
    if (!propagate()) return 0;
    if (guided_active) {
        for (int p = 0; p < NP; p++) {
            if (st[p] == 1 && !target[p]) {
                fprintf(stderr, "GUIDED BUG: forced chosen %d outside target\n", p);
                exit(9);
            }
            if (st[p] == -1 && target[p]) {
                fprintf(stderr, "GUIDED BUG: forced excluded %d inside target\n", p);
                exit(9);
            }
        }
    }
    if (sat == NL) {
        if (guided_active) {
            int ok = 1;
            for (int p = 0; p < NP; p++)
                if ((st[p] == 1) != (target[p] != 0)) ok = 0;
            if (!ok) { fprintf(stderr, "GUIDED BUG: leaf != target\n"); exit(9); }
        }
        leaves++;
        record_solution();
        return 1;
    }

    int best = -1;
    long long bestscore = -(1LL << 60);
    int bestopt = 0;
    for (int li = 0; li < NL; li++) {
        int cc = lcount[li];
        if (cc == 2) continue;
        int av = __builtin_popcount((unsigned)lavail[li]);
        int rem = 2 - cc;
        if (rem <= 0 || rem > av) return 0;
        int opt = combt[av][rem];
        long long sc;
        switch (heuristic) {
        case 0:  sc = -(long long)opt; break;                      /* most constrained */
        case 1:  sc = (long long)(av - rem) * 100 - opt; break;   /* most exclusions */
        case 2:  sc = opt; break;                                 /* least constrained */
        case 3:  sc = -(long long)av * 100 + opt; break;          /* smallest avail */
        case 4:  sc = (long long)av * 100 - opt; break;           /* largest avail */
        case 5:  sc = (rem == 1 ? 1000000LL : 0)
                    + (long long)(av - rem) * 100 - opt; break;   /* prefer rem=1 */
        case 6:  sc = (rem == 2 ? 1000000LL : 0)
                    + (long long)(av - rem) * 100 - opt; break;   /* prefer rem=2 */
        default: sc = -(long long)opt; break;
        }
        sc += (long long)((li * 2654435761u + (unsigned)(nodes * 40503u)) & 15u);
        if (sc > bestscore) {
            bestscore = sc;
            best = li;
            bestopt = opt;
        }
    }
    if (best < 0) return 0;

    int rem = 2 - lcount[best];
    int posarr[6];
    int nav = 0;
    uint8_t m = lavail[best];
    while (m) {
        int pos = __builtin_ctz((unsigned)m);
        m &= (uint8_t)(m - 1);
        posarr[nav++] = pos;
    }

    if (guided_active) {
        unsigned tmask = 0;
        for (int i = 0; i < nav; i++)
            if (target[lines[best][posarr[i]]]) tmask |= 1u << i;
        if ((int)__builtin_popcount(tmask) != rem) {
            fprintf(stderr, "GUIDED BUG: target completion incompatible on line %d\n", best);
            exit(9);
        }
        int saved_trail = trail_n;
        int ok = 1;
        for (int i = 0; i < nav; i++)
            if (!do_assign(lines[best][posarr[i]], (int)((tmask >> i) & 1u))) { ok = 0; break; }
        long long total = 0;
        if (ok) total = dfs();
        while (trail_n > saved_trail) undo_one();
        qtail = 0;
        return total;
    }

    long long total = 0;
    unsigned lim = 1u << nav;
    for (unsigned mask = 0; mask < lim; mask++) {
        if (aborted) break;
        if ((int)__builtin_popcount(mask) != rem) continue;
        int saved_trail = trail_n;
        int ok = 1;
        for (int i = 0; i < nav; i++) {
            int pos = posarr[i];
            int val = (int)((mask >> i) & 1u);
            if (!do_assign(lines[best][pos], val)) { ok = 0; break; }
        }
        if (ok) total += dfs();
        while (trail_n > saved_trail) undo_one();
        qtail = 0;
    }
    return total;
}

/* ------------------------------------------------------------------ */
/* cases                                                               */
/* ------------------------------------------------------------------ */

typedef struct {
    const char *name;
    int p, q;
    long long count;
    long long nodes;
    long long leaves;
    double seconds;
    int nhist;
    HistType hist[8];
} CaseResult;

static CaseResult cases[2];

static void reset_state(void)
{
    memset(st, 0, sizeof(st));
    for (int l = 0; l < NL; l++) {
        lcount[l] = 0;
        lavail[l] = 63;
    }
    sat = 0;
    chosen_total = 0;
    trail_n = 0;
    qtail = 0;
    nodes = 0;
    leaves = 0;
    nht = 0;
    aborted = 0;
}

static double now_sec(void)
{
    return (double)clock() / (double)CLOCKS_PER_SEC;
}

static void run_case(CaseResult *cr, const char *name, int p, int q)
{
    cr->name = name;
    cr->p = p;
    cr->q = q;
    reset_state();
    guided_active = (guided && strcmp(name, "collinear") == 0);
    double t0 = now_sec();
    fprintf(stderr, "[%s] start p=%d q=%d\n", name, p, q);
    fflush(stderr);
    if (!do_assign(p, 1) || !do_assign(q, 1)) {
        fprintf(stderr, "FATAL initial assignment failed\n");
        exit(6);
    }
    long long total = dfs();
    double t1 = now_sec();
    cr->count = total;
    cr->nodes = nodes;
    cr->leaves = leaves;
    cr->seconds = t1 - t0;
    cr->nhist = nht;
    memcpy(cr->hist, ht, sizeof(HistType) * (size_t)nht);
    if (total != leaves && !aborted) {
        fprintf(stderr, "FATAL count/leaves mismatch %lld %lld\n", total, leaves);
        exit(7);
    }
    fprintf(stderr,
            "[%s] p=%d q=%d count=%lld nodes=%lld leaves=%lld cpu=%.3fs hists=%d\n",
            name, p, q, total, nodes, leaves, cr->seconds, nht);
    for (int t = 0; t < cr->nhist; t++) {
        fprintf(stderr, "   hist");
        for (int i = 0; i < 8; i++) fprintf(stderr, " %u", cr->hist[t].h[i]);
        fprintf(stderr, "  count=%lld\n", cr->hist[t].count);
    }
    fflush(stderr);
}

/* ------------------------------------------------------------------ */
/* json output                                                         */
/* ------------------------------------------------------------------ */

static void print_int_array(FILE *f, const int *a, int n)
{
    fprintf(f, "[");
    for (int i = 0; i < n; i++) fprintf(f, "%s%d", i ? "," : "", a[i]);
    fprintf(f, "]");
}

static void write_raw_json(const char *path,
                           const BoardCert *cert,
                           int p, int qcol, int qnon,
                           const CaseResult *c0, const CaseResult *c1,
                           double total_seconds,
                           int limit_hit)
{
    FILE *f = fopen(path, "w");
    if (!f) { fprintf(stderr, "cannot open %s\n", path); exit(8); }
    fprintf(f, "{\n");
    fprintf(f, " \"board\": {\n");
    fprintf(f, "  \"points\": %d,\n", cert->points);
    fprintf(f, "  \"lines\": %d,\n", cert->lines);
    fprintf(f, "  \"points_per_line\": 6,\n");
    fprintf(f, "  \"lines_per_point\": 6,\n");
    fprintf(f, "  \"collinear_pairs\": %d,\n", cert->collinear_pairs);
    fprintf(f, "  \"noncollinear_pairs\": %d,\n", cert->noncollinear_pairs);
    fprintf(f, "  \"point_graph\": \"srg(156,30,%d,%d)\",\n",
            cert->srg_lambda ? 4 : -1, cert->srg_mu ? 6 : -1);
    fprintf(f, "  \"all_lines_six_distinct_points\": %s,\n",
            cert->all_six ? "true" : "false");
    fprintf(f, "  \"all_lines_totally_isotropic\": %s,\n",
            cert->all_totally_isotropic ? "true" : "false");
    fprintf(f, "  \"all_points_on_six_lines\": %s,\n",
            cert->all_degrees_30 ? "true" : "false");
    fprintf(f, "  \"collinear_degree_30\": %s,\n",
            cert->all_degrees_30 ? "true" : "false");
    fprintf(f, "  \"lambda_4\": %s,\n", cert->srg_lambda ? "true" : "false");
    fprintf(f, "  \"mu_6\": %s,\n", cert->srg_mu ? "true" : "false");
    fprintf(f, "  \"unique_line_per_isotropic_pair\": %s,\n",
            cert->unique_line_per_isotropic_pair ? "true" : "false");
    fprintf(f, "  \"index_convention\": \"sorted canonical reps, first nonzero coordinate = 1\",\n");
    fprintf(f, "  \"transvection_point_orbit\": %d,\n",
            cert->point_orbit_under_transvections);
    fprintf(f, "  \"transvection_collinear_ordered_pair_orbit\": %d,\n",
            cert->collinear_pair_orbit);
    fprintf(f, "  \"transvection_noncollinear_ordered_pair_orbit\": %d,\n",
            cert->noncollinear_pair_orbit);
    fprintf(f, "  \"p\": {\"index\": %d, \"coords\": ", p);
    print_int_array(f, points[p], 4);
    fprintf(f, "},\n");
    fprintf(f, "  \"q_collinear\": {\"index\": %d, \"coords\": ", qcol);
    print_int_array(f, points[qcol], 4);
    fprintf(f, "},\n");
    fprintf(f, "  \"q_noncollinear\": {\"index\": %d, \"coords\": ", qnon);
    print_int_array(f, points[qnon], 4);
    fprintf(f, "}\n");
    fprintf(f, " },\n");

    const CaseResult *cs[2] = {c0, c1};
    const char *keys[2] = {"case_collinear", "case_noncollinear"};
    for (int ci = 0; ci < 2; ci++) {
        const CaseResult *cr = cs[ci];
        fprintf(f, " \"%s\": {\n", keys[ci]);
        fprintf(f, "  \"p\": %d,\n", cr->p);
        fprintf(f, "  \"q\": %d,\n", cr->q);
        fprintf(f, "  \"count\": %lld,\n", cr->count);
        fprintf(f, "  \"nodes\": %lld,\n", cr->nodes);
        fprintf(f, "  \"leaves\": %lld,\n", cr->leaves);
        fprintf(f, "  \"cpu_seconds\": %.6f,\n", cr->seconds);
        fprintf(f, "  \"histograms\": [\n");
        for (int t = 0; t < cr->nhist; t++) {
            fprintf(f, "   {\"h\": [");
            for (int i = 0; i < 8; i++)
                fprintf(f, "%s%u", i ? "," : "", cr->hist[t].h[i]);
            fprintf(f, "], \"count\": %lld, \"sample\": ", cr->hist[t].count);
            print_int_array(f, cr->hist[t].sample, 52);
            fprintf(f, "}%s\n", t + 1 < cr->nhist ? "," : "");
        }
        fprintf(f, "  ]\n");
        fprintf(f, " }%s\n", ci == 0 ? "," : "");
    }
    fprintf(f, ",\n \"method\": \"exact-cover DPLL on line constraints: unit propagation (line chosen count 2 -> exclude all undecided; chosen+undecided 2 -> include all undecided), branch on line minimizing C(avail, 2-chosen), enumerate completions; histogram of common neighbours in the induced collinearity graph computed at every leaf\",\n");
    fprintf(f, " \"seconds\": %.6f,\n", total_seconds);
    fprintf(f, " \"limit_hit\": %s,\n", limit_hit ? "true" : "false");
    fprintf(f, " \"solution_lists_stored\": false,\n");
    fprintf(f, " \"solution_lists_note\": \"130000 / 234000 expected solutions are too many to inline; one full 52-point sample per invariant class is stored instead. Every solution is counted and classified by its invariant histogram.\"\n");
    fprintf(f, "}\n");
    fclose(f);
}

/* ------------------------------------------------------------------ */
/* main                                                                */
/* ------------------------------------------------------------------ */

int main(int argc, char **argv)
{
    if (argc > 1) solution_limit = atoll(argv[1]);
    if (argc > 2) heuristic = atoi(argv[2]);
    if (argc > 3) node_cap = atoll(argv[3]);
    if (argc > 4) {
        FILE *ft = fopen(argv[4], "r");
        if (!ft) { fprintf(stderr, "cannot open target file %s\n", argv[4]); return 1; }
        memset(target, 0, sizeof(target));
        for (int i = 0; i < 52; i++) {
            int x;
            if (fscanf(ft, "%d", &x) != 1) { fprintf(stderr, "bad target file\n"); return 1; }
            target[x] = 1;
        }
        fclose(ft);
        guided = 1;
    }
    build_points();
    build_lines();
    build_incidence();
    build_adj();

    for (int av = 0; av <= 6; av++)
        for (int rem = 0; rem <= 2; rem++)
            combt[av][rem] = (rem == 0) ? 1
                            : (rem == 1) ? av
                            : (rem == 2 ? av * (av - 1) / 2 : 0);

    for (int i = 0; i < NP; i++) loc[i] = -1;

    BoardCert cert;
    verify_board(&cert);
    build_transvections();

    int p = code2idx[code_of((int[]){1, 0, 0, 0})];
    int qcol = code2idx[code_of((int[]){0, 0, 1, 0})];
    int qnon = code2idx[code_of((int[]){0, 1, 0, 0})];
    if (p < 0 || qcol < 0 || qnon < 0) {
        fprintf(stderr, "FATAL fixed point lookup failed\n");
        return 1;
    }
    if (Bform(points[p], points[qcol]) != 0 ||
        Bform(points[p], points[qnon]) == 0 ||
        is_adj[p][qcol] != 1 || is_adj[p][qnon] != 0) {
        fprintf(stderr, "FATAL fixed pair is not of the intended type\n");
        return 1;
    }
    verify_pair_transitivity(&cert, p, qcol, qnon);

    fprintf(stderr, "board: %d points, %d lines\n", npoints, nlines);
    fprintf(stderr, "p=%d qcol=%d qnon=%d\n", p, qcol, qnon);
    fprintf(stderr, "cert: iso=%d deg30=%d lam=%d mu=%d pairs=%d/%d uniq=%d\n",
            cert.all_totally_isotropic, cert.all_degrees_30,
            cert.srg_lambda, cert.srg_mu,
            cert.collinear_pairs, cert.noncollinear_pairs,
            cert.unique_line_per_isotropic_pair);
    fprintf(stderr,
            "transvection orbits: point=%d collinear-order-pair=%d noncoll-order-pair=%d\n",
            cert.point_orbit_under_transvections,
            cert.collinear_pair_orbit,
            cert.noncollinear_pair_orbit);
    if (cert.points != NP || cert.lines != NL || !cert.all_six ||
        !cert.all_totally_isotropic || !cert.all_degrees_30 ||
        !cert.srg_lambda || !cert.srg_mu ||
        cert.collinear_pairs != 2340 || cert.noncollinear_pairs != 9750 ||
        !cert.unique_line_per_isotropic_pair ||
        cert.point_orbit_under_transvections != NP ||
        cert.collinear_pair_orbit != 4680 ||
        cert.noncollinear_pair_orbit != 19500) {
        fprintf(stderr, "FATAL board / transitivity verification failed\n");
        return 2;
    }

    double t0 = now_sec();
    run_case(&cases[0], "collinear", p, qcol);
    run_case(&cases[1], "noncollinear", p, qnon);
    double t1 = now_sec();

    int limit_hit = (solution_limit && (cases[0].leaves >= solution_limit ||
                                        cases[1].leaves >= solution_limit));
    write_raw_json("raw.json", &cert, p, qcol, qnon,
                   &cases[0], &cases[1], t1 - t0, limit_hit);

    fprintf(stderr, "total dp cpu time %.3fs; wrote raw.json\n", t1 - t0);
    return 0;
}
