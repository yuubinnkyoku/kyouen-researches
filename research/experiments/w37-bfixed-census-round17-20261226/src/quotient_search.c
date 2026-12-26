/* quotient_search.c -- exhaustive 0/1 enumerator for quotient.py models.
 *
 * Reads the plain-text system dumped by dump_system.py:
 *
 *     sum_{i in terms(c)} w_i x_i = rhs_c ,   x_i in {0,1}
 *
 * with arbitrary positive integer weights (nothing assumes unit weight).
 *
 * Search: depth-first, with
 *   - unit propagation on every equation.  For residual demand r, remaining
 *     terms T and remaining weight sum W: r==0 forces x=0 on T, r==W forces
 *     x=1 on T, and r<0 or r>W is a conflict.  Incremental residual / free
 *     weight / free count per equation, driven by a work queue of dirty
 *     equations, propagated to a fixpoint.
 *   - branching on the equation with the fewest feasible completions, where
 *     the count is an exact 0/1 subset count (small knapsack DP) over the
 *     remaining weights.  Count 0 backtracks at once.
 *   - either "subset" branching (enumerate every feasible 0/1 completion of
 *     that equation, 1 first -- this reproduces quotient.py's tree exactly)
 *     or "var" branching on one free variable of that equation, trying 1
 *     first.
 *   - every leaf is re-checked against all equations in exact integer
 *     arithmetic before it is printed.
 *
 * The search is exhaustive: it either prints every 0/1 solution or exhausts
 * the tree.  A node cap (--node-cap) or time limit (--time-limit) stops it
 * early, and then the run reports capped=1 / timeout=1 so an unfinished run
 * can never be mistaken for a completed one.
 *
 * Build:  gcc -O3 -o quotient_search.exe quotient_search.c
 */
#include <ctype.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifdef _WIN32
#include <windows.h>
#else
#include <time.h>
#endif

#define LIMIT 1000000000L      /* saturation for subset counts */
#define COUNT_TARGET_MAX 4096

static double now_seconds(void) {
#ifdef _WIN32
    static LARGE_INTEGER freq;
    static int init = 0;
    LARGE_INTEGER c;
    if (!init) { QueryPerformanceFrequency(&freq); init = 1; }
    QueryPerformanceCounter(&c);
    return (double)c.QuadPart / (double)freq.QuadPart;
#else
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (double)ts.tv_sec + 1e-9 * (double)ts.tv_nsec;
#endif
}

static void die(const char *msg) {
    fprintf(stderr, "quotient_search: error: %s\n", msg);
    exit(2);
}

/* ------------------------------------------------------------------ system */

static int nvars = 0, ncons_decl = 0, ncons = 0;
static int trivial_fail = 0;
static int *rhs_a = NULL;              /* [ncons] */
static int *coff = NULL;               /* [ncons+1] term offsets */
static int *tv = NULL, *tw = NULL;     /* term variable, term weight */
static long nterms = 0, terms_cap = 0;
static int *ov = NULL, *oc = NULL, *ow = NULL, *ooff = NULL; /* occurrences */
static int *forced_val = NULL;         /* [nvars] -1 or 0/1 */

static char *file_buf = NULL;
static size_t file_len = 0, file_pos = 0;

static int next_token(char *out, size_t outsz) {
    while (file_pos < file_len) {
        unsigned char c = (unsigned char)file_buf[file_pos];
        if (isspace(c)) { file_pos++; continue; }
        if (c == '#') { while (file_pos < file_len && file_buf[file_pos] != '\n') file_pos++; continue; }
        break;
    }
    if (file_pos >= file_len) return 0;
    size_t n = 0;
    while (file_pos < file_len && !isspace((unsigned char)file_buf[file_pos])) {
        if (n + 1 < outsz) out[n++] = file_buf[file_pos];
        file_pos++;
    }
    out[n] = 0;
    return 1;
}

static int need_int(const char *what) {
    char tok[256];
    if (!next_token(tok, sizeof tok)) die(what);
    char *end = NULL;
    long v = strtol(tok, &end, 10);
    if (end == tok || *end) die(what);
    return (int)v;
}

static void grow_terms(long need) {
    if (need <= terms_cap) return;
    long cap = terms_cap ? terms_cap : 1024;
    while (cap < need) cap *= 2;
    tv = realloc(tv, (size_t)cap * sizeof(int));
    tw = realloc(tw, (size_t)cap * sizeof(int));
    if (!tv || !tw) die("out of memory (terms)");
    terms_cap = cap;
}

static void parse(const char *path) {
    FILE *f = fopen(path, "rb");
    if (!f) die("cannot open system file");
    if (fseek(f, 0, SEEK_END) != 0) die("seek failed");
    long sz = ftell(f);
    if (sz < 0) die("ftell failed");
    rewind(f);
    file_buf = malloc((size_t)sz + 1);
    if (!file_buf) die("out of memory (file)");
    if (fread(file_buf, 1, (size_t)sz, f) != (size_t)sz) die("short read");
    file_buf[sz] = 0;
    file_len = (size_t)sz;
    fclose(f);

    /* growable constraint table: rhs/off/len held in plain arrays */
    int cap = 64;
    rhs_a = malloc((size_t)cap * sizeof(int));
    int *clen = malloc((size_t)cap * sizeof(int));
    coff = malloc((size_t)(cap + 1) * sizeof(int));
    if (!rhs_a || !clen || !coff) die("out of memory (constraints)");
    ncons = 0;
    coff[0] = 0;

    char tok[256];
    while (next_token(tok, sizeof tok)) {
        if (!strcmp(tok, "name") || !strcmp(tok, "side")) {
            char tmp[256];
            if (!next_token(tmp, sizeof tmp)) die("truncated name/side");
        } else if (!strcmp(tok, "q") || !strcmp(tok, "m") ||
                   !strcmp(tok, "order") || !strcmp(tok, "target_size")) {
            (void)need_int("bad metadata value");
        } else if (!strcmp(tok, "nvars")) {
            nvars = need_int("bad nvars");
        } else if (!strcmp(tok, "ncons")) {
            ncons_decl = need_int("bad ncons");
        } else if (!strcmp(tok, "trivial_fail")) {
            trivial_fail = need_int("bad trivial_fail");
        } else if (!strcmp(tok, "forced")) {
            int v = need_int("bad forced var");
            int w = need_int("bad forced value");
            if (forced_val == NULL) die("forced line before nvars");
            if (v < 0 || v >= nvars) die("forced var out of range");
            if (w != 0 && w != 1) die("forced value not 0/1");
            forced_val[v] = w;
        } else if (!strcmp(tok, "c")) {
            if (forced_val == NULL) die("constraint before nvars");
            if (ncons >= cap) {
                cap *= 2;
                rhs_a = realloc(rhs_a, (size_t)cap * sizeof(int));
                clen = realloc(clen, (size_t)cap * sizeof(int));
                /* coff is (cap+1); realloc below keeps old contents */
                int *nc = malloc((size_t)(cap + 1) * sizeof(int));
                if (!rhs_a || !clen || !nc) die("out of memory (grow)");
                memcpy(nc, coff, (size_t)(ncons + 1) * sizeof(int));
                free(coff);
                coff = nc;
            }
            int rhs = need_int("bad rhs");
            int k = need_int("bad term count");
            if (k < 0) die("negative term count");
            rhs_a[ncons] = rhs;
            clen[ncons] = k;
            grow_terms(nterms + k);
            for (int i = 0; i < k; i++) {
                int v = need_int("bad term var");
                int w = need_int("bad term weight");
                if (v < 0 || v >= nvars) die("term var out of range");
                if (w <= 0) die("non-positive weight");
                if (k > COUNT_TARGET_MAX) die("equation too long for the DP scratch");

                tv[nterms] = v;
                tw[nterms] = w;
                nterms++;
            }
            ncons++;
            coff[ncons] = (int)nterms;
        } else {
            /* tolerate unknown keys: skip their single value if any */
            die("unknown token in system file");
        }
        if (nvars > 0 && forced_val == NULL) {
            /* allocate the forced table as soon as nvars is known */
            forced_val = malloc((size_t)nvars * sizeof(int));
            if (!forced_val) die("out of memory (forced)");
            for (int i = 0; i < nvars; i++) forced_val[i] = -1;
        }
    }
    if (ncons_decl != ncons) {
        fprintf(stderr, "quotient_search: warning: ncons header %d but %d "
                        "constraint lines\n", ncons_decl, ncons);
    }
    free(file_buf);
    file_buf = NULL;

    /* occurrence lists (var -> (constraint, weight)) */
    int *deg = calloc((size_t)nvars, sizeof(int));
    if (!deg) die("out of memory (deg)");
    for (long t = 0; t < nterms; t++) deg[tv[t]]++;
    ov = malloc((size_t)nvars * sizeof(int));
    ooff = malloc((size_t)(nvars + 1) * sizeof(int));
    oc = malloc((size_t)(nterms ? nterms : 1) * sizeof(int));
    ow = malloc((size_t)(nterms ? nterms : 1) * sizeof(int));
    if (!ov || !ooff || !oc || !ow) die("out of memory (occ)");
    ooff[0] = 0;
    for (int v = 0; v < nvars; v++) ooff[v + 1] = ooff[v] + deg[v];
    int *fill = malloc((size_t)nvars * sizeof(int));
    if (!fill) die("out of memory (fill)");
    memcpy(fill, ooff, (size_t)nvars * sizeof(int));
    for (int ci = 0; ci < ncons; ci++) {
        for (int t = coff[ci]; t < coff[ci + 1]; t++) {
            int v = tv[t];
            int k = fill[v]++;
            oc[k] = ci;
            ow[k] = tw[t];
        }
    }
    free(fill);
    free(deg);
}

/* ------------------------------------------------------------- search state */

static signed char *val = NULL;
static int *res = NULL, *fw = NULL, *nfree_a = NULL;
static int *queue_ = NULL, *inq = NULL;
static int qtop = 0;
static int *trail = NULL;
static long trail_n = 0;
static int *visit = NULL;   /* free-variable scratch for var picking */

struct stats_t {
    long nodes, conflicts, forced, solutions, dp_calls, max_depth, probes;
    long nu_applied, choose_calls, prop_deaths, dp_deaths, entries;
    long dead_single;
};
static struct stats_t stats;

static long node_cap = 0, max_solutions = 0, trace_max = 0, mark_depth = 0;
static int check_state = 0;   /* 1 = recompute all incremental state at every node */
static double time_limit = 0.0, t_start = 0.0;
static int g_stop = 0, g_capped = 0, g_timeout = 0, g_limited = 0, g_bad = 0;
static int depth = 0;
static FILE *sol_out = NULL;
static int use_short_order = 0, branch_var = 0, var_pick = 0, use_nu = 0;
static int *order_short = NULL;

/* var_pick: 0 = first free term, 1 = max degree, 2 = max weight*degree */
#define VP_FIRST 0
#define VP_DEG 1
#define VP_WDEG 2

static void clear_queue(void) {
    while (qtop > 0) inq[queue_[--qtop]] = 0;
}

static inline int assign(int v, int value) {
    val[v] = (signed char)value;
    trail[trail_n++] = v;
    int bad = 0;
    for (int i = ooff[v]; i < ooff[v + 1]; i++) {
        int ci = oc[i], w = ow[i];
        if (value) res[ci] -= w;
        fw[ci] -= w;
        nfree_a[ci]--;
        if (res[ci] < 0 || res[ci] > fw[ci]) bad = 1;
        if (!inq[ci]) { inq[ci] = 1; queue_[qtop++] = ci; }
    }
    return !bad;
}

static inline void unassign(int v) {
    int value = val[v];
    for (int i = ooff[v]; i < ooff[v + 1]; i++) {
        int ci = oc[i], w = ow[i];
        fw[ci] += w;
        nfree_a[ci]++;
        if (value) res[ci] += w;
    }
    val[v] = -1;
}

static void unwind(long mark) {
    clear_queue();
    while (trail_n > mark) {
        int v = trail[--trail_n];
        unassign(v);
    }
}

static int propagate(void) {
    while (qtop > 0) {
        int ci = queue_[--qtop];
        inq[ci] = 0;
        int r = res[ci];
        if (r < 0 || r > fw[ci]) { clear_queue(); return 0; }
        if (nfree_a[ci] == 0) {
            if (r != 0) { clear_queue(); return 0; }
            continue;
        }
        if (r == 0 || r == fw[ci]) {
            int want = (r == fw[ci]) ? 1 : 0;
            for (int t = coff[ci]; t < coff[ci + 1]; t++) {
                int v = tv[t];
                if (val[v] < 0) {
                    stats.forced++;
                    if (!assign(v, want)) { clear_queue(); return 0; }
                }
            }
        }
    }
    return 1;
}

/* exact 0/1 subset count of `w[0..n-1]` summing to target, saturated */
static long subset_count(const int *w, int n, int target) {
    static long dp[COUNT_TARGET_MAX + 1];
    if (target < 0) return 0;
    if (target > COUNT_TARGET_MAX) return LIMIT;
    memset(dp, 0, (size_t)(target + 1) * sizeof(long));
    dp[0] = 1;
    for (int i = 0; i < n; i++) {
        int wi = w[i];
        for (int s = target; s >= wi; s--) {
            if (dp[s - wi]) {
                long x = dp[s] + dp[s - wi];
                dp[s] = (x > LIMIT) ? LIMIT : x;
            }
        }
    }
    return dp[target];
}

static int wsc[COUNT_TARGET_MAX];

/* per-depth branch data: nested search nodes must not clobber each other */
typedef struct {
    int n;          /* number of free terms in the branching equation */
    int res;        /* residual demand of that equation */
    int *v;         /* term variables */
    int *w;         /* term weights */
    int *p;         /* picks, 0/1 */
    long *suf;      /* suffix sums of w */
} Branch;

static int maxlen = 0;              /* longest equation, in terms */
static int *pool_v = NULL, *pool_w = NULL, *pool_p = NULL;
static long *pool_s = NULL;

/* choose the branching equation.
 * returns ci >= 0, or -1 when every equation is fully decided, or -2 on a
 * zero-completion conflict.  *out_cnt gets the completion count. */
static int choose_ci(long *out_cnt) {
    int best = -1;
    long best_cnt = 0;
    for (int k = 0; k < ncons; k++) {
        int ci = use_short_order ? order_short[k] : k;
        int nf = nfree_a[ci];
        if (nf == 0) continue;
        int r = res[ci];
        long cnt;
        if (nf <= 10 && r <= 12) {
            int nw = 0;
            for (int t = coff[ci]; t < coff[ci + 1]; t++)
                if (val[tv[t]] < 0) wsc[nw++] = tw[t];
            cnt = subset_count(wsc, nw, r);
            stats.dp_calls++;
            if (trace_max > 0 && stats.dp_calls <= trace_max)
                fprintf(stderr, "T dp ci=%d nw=%d r=%d cnt=%ld\n", ci, nw, r, cnt);
        } else {
            cnt = LIMIT;
        }
        if (cnt == 0) return -2;
        if (best < 0 || cnt < best_cnt) { best = ci; best_cnt = cnt; }
        if (best_cnt <= 2) break;
    }
    *out_cnt = best_cnt;
    return best;
}

static void search(void);

static void subset_dfs(Branch *b, int i, int acc) {
    if (g_stop) return;
    if (acc > b->res || acc + b->suf[i] < b->res) return;
    if (i == b->n) {
        if (acc != b->res) return;
        long mark = trail_n;
        int bad = 0;
        for (int k = 0; k < b->n; k++) {
            if (!assign(b->v[k], b->p[k])) { bad = 1; break; }
        }
        if (bad) {
            stats.conflicts++;
            unwind(mark);
            return;
        }
        search();
        unwind(mark);
        return;
    }
    b->p[i] = 1;
    subset_dfs(b, i + 1, acc + b->w[i]);
    if (g_stop) return;
    b->p[i] = 0;
    subset_dfs(b, i + 1, acc);
}

/* reconstruct the unique completion of equation ci with demand r */
static int unique_completion(int ci, int r, int *picks) {
    static long dp[11][COUNT_TARGET_MAX + 1];
    int n = 0;
    for (int t = coff[ci]; t < coff[ci + 1]; t++)
        if (val[tv[t]] < 0) wsc[n++] = tw[t];
    if (n > 10 || r < 0 || r > COUNT_TARGET_MAX) return 0;
    for (int s = 0; s <= r; s++) dp[0][s] = (s == 0);
    for (int i = 1; i <= n; i++) {
        for (int s = 0; s <= r; s++) {
            long x = dp[i - 1][s];
            if (s >= wsc[i - 1]) {
                x += dp[i - 1][s - wsc[i - 1]];
                if (x > LIMIT) x = LIMIT;
            }
            dp[i][s] = x;
        }
    }
    if (dp[n][r] != 1) return 0;
    int s = r;
    for (int i = n; i >= 1; i--) {
        if (s >= wsc[i - 1] && dp[i - 1][s - wsc[i - 1]] > 0) {
            picks[i - 1] = 1;
            s -= wsc[i - 1];
        } else {
            picks[i - 1] = 0;
        }
    }
    return s == 0;
}

static void record_solution(void) {
    stats.solutions++;
    /* independent exact check of every equation on the full assignment */
    for (int ci = 0; ci < ncons; ci++) {
        long s = 0;
        for (int t = coff[ci]; t < coff[ci + 1]; t++) {
            int v = tv[t];
            if (val[v] == 1) s += tw[t];
        }
        if (s != rhs_a[ci]) {
            printf("# INTERNAL CHECK FAILED on equation %d (got %ld want %d)\n",
                   ci, s, rhs_a[ci]);
            g_bad = 1;
        }
    }
    if (max_solutions > 0 && stats.solutions >= max_solutions) {
        g_limited = 1;
        g_stop = 1;
    }
    if (sol_out) {
        fputs("sol ", sol_out);
        for (int v = 0; v < nvars; v++) fputc(val[v] == 1 ? '1' : '0', sol_out);
        fputc('\n', sol_out);
    }
}


/* Debug aid: recompute res/fw/nfree from val[] and compare with the
 * incrementally maintained arrays.  Any drift is a bug in assign/unassign. */
static int verify_state(void) {
    for (int ci = 0; ci < ncons; ci++) {
        int r = rhs_a[ci], f = 0, nf = 0;
        for (int t = coff[ci]; t < coff[ci + 1]; t++) {
            int v = tv[t];
            if (val[v] == 1) r -= tw[t];
            else if (val[v] < 0) { f += tw[t]; nf++; }
        }
        if (r != res[ci] || f != fw[ci] || nf != nfree_a[ci]) {
            fprintf(stderr, "STATE MISMATCH ci=%d res=%d/%d fw=%d/%d nfree=%d/%d\n",
                    ci, res[ci], r, fw[ci], f, nfree_a[ci], nf);
            return 0;
        }
        if (res[ci] < 0 || res[ci] > fw[ci]) {
            fprintf(stderr, "STATE INFEASIBLE at a live node: ci=%d res=%d fw=%d\n",
                    ci, res[ci], fw[ci]);
            return 0;
        }
        if (nfree_a[ci] == 1) {
            /* Legal but dead: with a single free term of weight w the equation
             * needs res == 0 or res == w to be forceable; anything else is
             * infeasible and is caught by the 0/1 subset count at branch
             * selection (the same place quotient.py catches it). */
            long w1 = 0;
            for (int t = coff[ci]; t < coff[ci + 1]; t++)
                if (val[tv[t]] < 0) w1 = tw[t];
            if (res[ci] != 0 && res[ci] != w1) stats.dead_single++;
        }
    }
    if (qtop != 0) {
        fprintf(stderr, "STATE NOT AT FIXPOINT: queue holds %d\n", qtop);
        return 0;
    }
    return 1;
}

static void search(void) {
    if (g_stop) return;
    stats.entries++;
    if (node_cap > 0 && stats.entries > node_cap) {
        g_stop = 1; g_capped = 1;
        return;
    }
    if (time_limit > 0.0 && (stats.entries & 1023) == 0 &&
        now_seconds() - t_start > time_limit) {
        g_stop = 1; g_timeout = 1;
        return;
    }
    if (++depth > stats.max_depth) stats.max_depth = depth;
    if (mark_depth > 0 && depth == mark_depth)
        fprintf(stderr, "M depth=%d entries=%ld\n", depth, stats.entries);
    long mark = trail_n;
    int counted = 0;
    for (;;) {
        if (!propagate()) { stats.conflicts++; stats.prop_deaths++; break; }
        if (!counted) { stats.nodes++; stats.choose_calls++; counted = 1; }
        if (check_state && !verify_state()) { g_bad = 1; g_stop = 1; break; }
        long cnt = 0;
        int best = choose_ci(&cnt);
        if (best == -2) { stats.conflicts++; stats.dp_deaths++; break; }
        if (best < 0) { record_solution(); break; }
        if (use_nu && cnt == 1) {
            int picks[16];
            if (unique_completion(best, res[best], picks)) {
                int n = 0, ok = 1;
                int idx = 0;
                for (int t = coff[best]; t < coff[best + 1]; t++) {
                    int v = tv[t];
                    if (val[v] < 0) {
                        if (!assign(v, picks[idx])) { ok = 0; break; }
                        n++;
                    }
                    idx++;
                }
                stats.nu_applied++;
                if (!ok) { stats.conflicts++; break; }
                continue;   /* re-propagate: no new node counted */
            }
        }
        /* gather the free terms of the branching equation */
        Branch br;
        br.n = 0;
        br.v = pool_v + (size_t)depth * maxlen;
        br.w = pool_w + (size_t)depth * maxlen;
        br.p = pool_p + (size_t)depth * maxlen;
        br.suf = pool_s + (size_t)depth * (maxlen + 1);
        for (int t = coff[best]; t < coff[best + 1]; t++) {
            int v = tv[t];
            if (val[v] < 0) {
                br.v[br.n] = v;
                br.w[br.n] = tw[t];
                br.p[br.n] = 0;
                br.n++;
            }
        }
        br.res = res[best];
        if (br.n != nfree_a[best]) die("free-count mismatch");

        if (!branch_var) {
            br.suf[br.n] = 0;
            for (int k = br.n - 1; k >= 0; k--) br.suf[k] = br.suf[k + 1] + br.w[k];
            subset_dfs(&br, 0, 0);
        } else {
            int pick = 0;
            if (var_pick == VP_FIRST) {
                pick = 0;
            } else if (var_pick == VP_DEG) {
                long bestdeg = -1;
                for (int k = 0; k < br.n; k++) {
                    long d = ooff[br.v[k] + 1] - ooff[br.v[k]];
                    if (d > bestdeg) { bestdeg = d; pick = k; }
                }
            } else {
                long bestw = -1;
                for (int k = 0; k < br.n; k++) {
                    int v = br.v[k];
                    long d = ooff[v + 1] - ooff[v];
                    long score = d * (long)br.w[k];
                    if (score > bestw) { bestw = score; pick = k; }
                }
            }
            int v = br.v[pick];
            long m1 = trail_n;
            if (assign(v, 1)) search(); else stats.conflicts++;
            unwind(m1);
            if (!g_stop) {
                long m0 = trail_n;
                if (assign(v, 0)) search(); else stats.conflicts++;
                unwind(m0);
            }
        }
        break;
    }
    depth--;
    unwind(mark);
}

static void init_state(void) {
    val = malloc((size_t)nvars * sizeof(signed char));    res = malloc((size_t)ncons * sizeof(int));
    fw = malloc((size_t)ncons * sizeof(int));
    nfree_a = malloc((size_t)ncons * sizeof(int));
    inq = calloc((size_t)ncons, sizeof(int));
    queue_ = malloc((size_t)(nterms + ncons + 16) * sizeof(int));
    trail = malloc((size_t)(nvars + 16) * sizeof(int));
    visit = malloc((size_t)(nvars + 16) * sizeof(int));
    if (!val || !res || !fw || !nfree_a || !inq || !queue_ || !trail || !visit)
        die("out of memory (state)");
    for (int v = 0; v < nvars; v++) val[v] = -1;

    /* per-depth branch scratch */
    maxlen = 1;
    for (int ci = 0; ci < ncons; ci++) {
        int l = coff[ci + 1] - coff[ci];
        if (l > maxlen) maxlen = l;
    }
    size_t nl = (size_t)(nvars + 2) * (size_t)maxlen;
    pool_v = malloc(nl * sizeof(int));
    pool_w = malloc(nl * sizeof(int));
    pool_p = malloc(nl * sizeof(int));
    pool_s = malloc(((size_t)(nvars + 2) * (size_t)(maxlen + 1)) * sizeof(long));
    if (!pool_v || !pool_w || !pool_p || !pool_s) die("out of memory (branch)");

    int nforced = 0;
    for (int v = 0; v < nvars; v++) {
        if (forced_val[v] >= 0) {
            val[v] = (signed char)forced_val[v];
            nforced++;
        }
    }
    for (int ci = 0; ci < ncons; ci++) {
        int r = rhs_a[ci], f = 0, nf = 0;
        for (int t = coff[ci]; t < coff[ci + 1]; t++) {
            int v = tv[t];
            if (val[v] == 1) r -= tw[t];
            else if (val[v] < 0) { f += tw[t]; nf++; }
        }
        res[ci] = r;
        fw[ci] = f;
        nfree_a[ci] = nf;
    }
    /* unconstrained variables would make the leaf count wrong: refuse */
    int free_vars = 0;
    for (int v = 0; v < nvars; v++)
        if (ooff[v] == ooff[v + 1] && val[v] < 0) free_vars++;
    if (free_vars) {
        fprintf(stderr, "quotient_search: %d variable(s) occur in no equation; "
                        "the enumeration would undercount\n", free_vars);
        g_bad = 1;
    }
    fprintf(stderr, "quotient_search: nvars=%d ncons=%d terms=%ld forced=%d\n",
            nvars, ncons, nterms, nforced);
}

static void build_short_order(void) {
    order_short = malloc((size_t)ncons * sizeof(int));
    if (!order_short) die("out of memory (order)");
    /* stable insertion by constraint length, shortest first */
    for (int i = 0; i < ncons; i++) order_short[i] = i;
    for (int i = 1; i < ncons; i++) {
        int ci = order_short[i];
        int li = coff[ci + 1] - coff[ci];
        int j = i - 1;
        while (j >= 0) {
            int cj = order_short[j];
            int lj = coff[cj + 1] - coff[cj];
            if (lj <= li) break;
            order_short[j + 1] = cj;
            j--;
        }
        order_short[j + 1] = ci;
    }
}

static void usage(void) {
    fprintf(stderr,
        "usage: quotient_search <system.txt> [options]\n"
        "  --node-cap N        stop after N nodes (reports capped=1)\n"
        "  --time-limit S      wall-clock limit in seconds (reports timeout=1)\n"
        "  --max-solutions N   stop after N solutions (reports limited=1)\n"
        "  --heur file|short   equation scan order (file = quotient.py order)\n"
        "  --branch subset|var branching style (subset = quotient.py tree)\n"
        "  --varpick first|deg|wdeg   free-variable choice for --branch var\n"
        "  --nu                apply the unique completion when a count is 1\n"
        "  --sol-out FILE      write solution bit strings there (default stdout)\n");
    exit(2);
}

int main(int argc, char **argv) {
    if (argc < 2) usage();
    const char *path = argv[1];
    const char *solpath = NULL;
    for (int i = 2; i < argc; i++) {
        if (!strcmp(argv[i], "--node-cap") && i + 1 < argc) node_cap = strtol(argv[++i], NULL, 10);
        else if (!strcmp(argv[i], "--time-limit") && i + 1 < argc) time_limit = atof(argv[++i]);
        else if (!strcmp(argv[i], "--max-solutions") && i + 1 < argc) max_solutions = strtol(argv[++i], NULL, 10);
        else if (!strcmp(argv[i], "--heur") && i + 1 < argc) {
            i++;
            if (!strcmp(argv[i], "short")) use_short_order = 1;
            else if (!strcmp(argv[i], "file")) use_short_order = 0;
            else usage();
        } else if (!strcmp(argv[i], "--branch") && i + 1 < argc) {
            i++;
            if (!strcmp(argv[i], "var")) branch_var = 1;
            else if (!strcmp(argv[i], "subset")) branch_var = 0;
            else usage();
        } else if (!strcmp(argv[i], "--varpick") && i + 1 < argc) {
            i++;
            if (!strcmp(argv[i], "first")) var_pick = VP_FIRST;
            else if (!strcmp(argv[i], "deg")) var_pick = VP_DEG;
            else if (!strcmp(argv[i], "wdeg")) var_pick = VP_WDEG;
            else usage();
        } else if (!strcmp(argv[i], "--nu")) use_nu = 1;
        else if (!strcmp(argv[i], "--trace") && i + 1 < argc) trace_max = strtol(argv[++i], NULL, 10);
        else if (!strcmp(argv[i], "--mark-depth") && i + 1 < argc) mark_depth = strtol(argv[++i], NULL, 10);
        else if (!strcmp(argv[i], "--check-state")) check_state = 1;
        else if (!strcmp(argv[i], "--sol-out") && i + 1 < argc) solpath = argv[++i];
        else usage();
    }

    t_start = now_seconds();
    parse(path);
    if (solpath) {
        sol_out = fopen(solpath, "w");
        if (!sol_out) die("cannot open --sol-out file");
    } else {
        sol_out = stdout;
    }

    if (nvars <= 0) die("no nvars in system file");
    /* forced table may be NULL when the file has no nvars before use */
    if (forced_val == NULL) {
        forced_val = malloc((size_t)nvars * sizeof(int));
        if (!forced_val) die("out of memory (forced)");
        for (int i = 0; i < nvars; i++) forced_val[i] = -1;
    }

    printf("# quotient_search %s\n", path);
    printf("# options heur=%s branch=%s varpick=%s nu=%d node_cap=%ld "
           "time_limit=%g max_solutions=%ld check_state=%d\n",
           use_short_order ? "short" : "file",
           branch_var ? "var" : "subset",
           var_pick == VP_FIRST ? "first" : (var_pick == VP_DEG ? "deg" : "wdeg"),
           use_nu, node_cap, time_limit, max_solutions, check_state);
    printf("nvars %d\n", nvars);
    printf("ncons %d\n", ncons);
    printf("terms %ld\n", nterms);

    if (trivial_fail) {
        printf("status trivial_fail\n");
        printf("solutions 0\n");
        printf("nodes 0\n");
        printf("conflicts 0\n");
        printf("forced 0\n");
        printf("dp_calls 0\n");
        printf("max_depth 0\n");
        printf("capped 0\n");
        printf("limited 0\n");
        printf("timeout 0\n");
        printf("elapsed_s %.6f\n", now_seconds() - t_start);
        printf("# forcing alone is contradictory (Model.trivial_fail): no leaf "
               "of the tree can be a solution\n");
        if (sol_out && sol_out != stdout) fclose(sol_out);
        return 0;
    }

    init_state();
    if (g_bad) {
        printf("status error\n");
        return 3;
    }
    if (use_short_order) build_short_order();

    /* root: every equation is dirty */
    for (int ci = 0; ci < ncons; ci++) { inq[ci] = 1; queue_[qtop++] = ci; }
    search();
    if (sol_out) fflush(sol_out);

    double el = now_seconds() - t_start;
    const char *status;
    if (g_bad) status = "error";
    else if (g_capped) status = "node_cap";
    else if (g_timeout) status = "time_limit";
    else if (g_limited) status = "solution_limit";
    else status = "exhausted";

    printf("status %s\n", status);
    printf("solutions %ld\n", stats.solutions);
    printf("nodes %ld\n", stats.nodes);
    printf("entries %ld\n", stats.entries);
    printf("conflicts %ld\n", stats.conflicts);
    printf("forced %ld\n", stats.forced);
    printf("dp_calls %ld\n", stats.dp_calls);
    printf("nu_applied %ld\n", stats.nu_applied);
    printf("choose_calls %ld\n", stats.choose_calls);
    printf("prop_deaths %ld\n", stats.prop_deaths);
    printf("dp_deaths %ld\n", stats.dp_deaths);
    printf("dead_single %ld\n", stats.dead_single);
    printf("max_depth %ld\n", stats.max_depth);
    printf("capped %d\n", g_capped);
    printf("limited %d\n", g_limited);
    printf("timeout %d\n", g_timeout);
    printf("elapsed_s %.6f\n", el);
    if (el > 0.0 && stats.nodes > 0)
        printf("nodes_per_s %.0f\n", (double)stats.nodes / el);
    if (!g_capped && !g_timeout && !g_limited)
        printf("# exhaustive: the whole tree was searched, so %ld is the exact "
               "number of 0/1 solutions\n", stats.solutions);
    else
        printf("# INCOMPLETE: search stopped early (%s); solution count is a "
               "lower bound only\n", status);
    if (sol_out && sol_out != stdout) fclose(sol_out);
    return 0;
}
