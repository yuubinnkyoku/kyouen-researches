/* m=2-cover (100-line) scratch adaptation of tracked m4 ir_aut.c (see make_ir_aut_m2.py).
 *
 * C port of the tracked custom exact enumerator common.enumerate_isomorphisms
 * (research/experiments/w37-asymmetric-m4-census-round10-20261226/common.py),
 * used by ir_scan.py.  Same joint colour refinement, same smallest-non-singleton
 * cell branching, same target-cell branching order, same adjacency verification
 * at discrete leaves and same cap semantics (stop as soon as cap automorphisms
 * have been emitted; complete = search tree exhausted).  The port only changes
 * data structures/performance so all 11,524 gen2 masks can be classified.
 *
 * Inputs (prepared by prep_inputs.py from tracked geometry and masks):
 *   geometry.txt : "400 400" then 400 lines x 8 point ids
 *   tasks.bin    : uint32 ntasks, then ntasks x 200 uint16 selected line ids
 * Output JSONL: one record per task with line-graph and coloured-bipartite
 * incidence-graph results {count, complete, nodes, elapsed}.
 *
 * Build: gcc -O3 -march=native -fopenmp -o ir_aut.exe ir_aut.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

#define MAXN 605
#define MAXW 10
#define MAXD 605
#define MAXDEG 32

typedef struct { int oldc; int np; int cols[MAXDEG]; int cnts[MAXDEG]; } Sig;

typedef struct {
    int n;
    int deg[MAXN];
    int nbr[MAXN][MAXDEG];
    uint64_t adj[MAXN][MAXW];
    int csbuf[MAXD][MAXN];
    int ctbuf[MAXD][MAXN];
    Sig sigs[2 * MAXN];
    int order[2 * MAXN];
    int tmp[2 * MAXN];
    int ms[2 * MAXN];
    int mt[2 * MAXN];
    int cnts_s[MAXN];
    int cnts_t[MAXN];
    int first_s[MAXN];
    int first_t[MAXN];
    int k;
    int cap;
    int out_count;
    int nodes;
    int stopped;
} Solver;

static inline int sigcmp(const Sig *a, const Sig *b) {
    if (a->oldc != b->oldc) return a->oldc < b->oldc ? -1 : 1;
    int m = a->np < b->np ? a->np : b->np;
    for (int i = 0; i < m; i++) {
        if (a->cols[i] != b->cols[i]) return a->cols[i] < b->cols[i] ? -1 : 1;
        if (a->cnts[i] != b->cnts[i]) return a->cnts[i] < b->cnts[i] ? -1 : 1;
    }
    if (a->np != b->np) return a->np < b->np ? -1 : 1;
    return 0;
}

static inline int sigeq(const Sig *a, const Sig *b) { return sigcmp(a, b) == 0; }

/* Bottom-up mergesort of indices 0..m-1 by signature order (stable, exact). */
static void sort_order(Solver *s, int m) {
    int *a = s->order, *tmp = s->tmp;
    for (int i = 0; i < m; i++) a[i] = i;
    for (int width = 1; width < m; width *= 2) {
        for (int l = 0; l < m; l += 2 * width) {
            int mid = l + width < m ? l + width : m;
            int r = l + 2 * width < m ? l + 2 * width : m;
            int i = l, j = mid, k = l;
            while (i < mid && j < r) {
                if (sigcmp(&s->sigs[a[i]], &s->sigs[a[j]]) <= 0) tmp[k++] = a[i++];
                else tmp[k++] = a[j++];
            }
            while (i < mid) tmp[k++] = a[i++];
            while (j < r) tmp[k++] = a[j++];
        }
        int *t = a; a = tmp; tmp = t;
    }
    if (a != s->order) memcpy(s->order, a, (size_t)m * sizeof(int));
}

static void build_sig(Solver *s, int *colors, int v, Sig *g) {
    int pc[MAXDEG], pn[MAXDEG], np = 0;
    int d = s->deg[v];
    const int *nb = s->nbr[v];
    for (int j = 0; j < d; j++) {
        int c = colors[nb[j]];
        int found = -1;
        for (int t = 0; t < np; t++) if (pc[t] == c) { found = t; break; }
        if (found < 0) { pc[np] = c; pn[np] = 1; np++; }
        else pn[found]++;
    }
    /* insertion sort pairs by colour id (np <= 24) */
    for (int i = 1; i < np; i++) {
        int c = pc[i], n = pn[i], j = i - 1;
        while (j >= 0 && pc[j] > c) { pc[j + 1] = pc[j]; pn[j + 1] = pn[j]; j--; }
        pc[j + 1] = c; pn[j + 1] = n;
    }
    g->oldc = colors[v];
    g->np = np;
    for (int i = 0; i < np; i++) { g->cols[i] = pc[i]; g->cnts[i] = pn[i]; }
}

/* Returns 1 if colour multiplicities agree in the two copies, else 0.
 * On return with 1, cs/ct hold the stable joint refinement and s->k is the
 * number of colour classes. */
static int joint_refine(Solver *s, int *cs, int *ct) {
    int n = s->n;
    int prev = 0;
    for (int v = 0; v < n; v++) if (cs[v] + 1 > prev) prev = cs[v] + 1;
    for (int iter = 0;; iter++) {
        for (int v = 0; v < n; v++) build_sig(s, cs, v, &s->sigs[v]);
        for (int w = 0; w < n; w++) build_sig(s, ct, w, &s->sigs[n + w]);
        sort_order(s, 2 * n);
        int rank = -1;
        for (int pos = 0; pos < 2 * n; pos++) {
            int id = s->order[pos];
            if (pos == 0 || !sigeq(&s->sigs[id], &s->sigs[s->order[pos - 1]])) rank++;
            if (id < n) cs[id] = rank; else ct[id - n] = rank;
        }
        int nnew = rank + 1;
        for (int i = 0; i < nnew; i++) { s->ms[i] = 0; s->mt[i] = 0; }
        for (int v = 0; v < n; v++) { s->ms[cs[v]]++; s->mt[ct[v]]++; }
        for (int i = 0; i < nnew; i++) if (s->ms[i] != s->mt[i]) return 0;
        if (nnew == prev) { s->k = nnew; return 1; }
        prev = nnew;
    }
}

static void rec(Solver *s, int depth) {
    if (s->stopped) return;
    s->nodes++;
    int n = s->n;
    int *cs = s->csbuf[depth], *ct = s->ctbuf[depth];
    if (!joint_refine(s, cs, ct)) return;
    int k = s->k;
    for (int c = 0; c < k; c++) { s->cnts_s[c] = 0; s->cnts_t[c] = 0; s->first_s[c] = -1; s->first_t[c] = -1; }
    for (int v = 0; v < n; v++) {
        int c = cs[v];
        if (s->cnts_s[c] == 0) s->first_s[c] = v;
        s->cnts_s[c]++;
    }
    for (int w = 0; w < n; w++) {
        int c = ct[w];
        if (s->cnts_t[c] == 0) s->first_t[c] = w;
        s->cnts_t[c]++;
    }
    int best_len = n + 1, best_c = -1;
    for (int c = 0; c < k; c++) {
        if (s->cnts_s[c] > 1 && s->cnts_s[c] < best_len) { best_len = s->cnts_s[c]; best_c = c; }
    }
    if (best_c < 0) {
        /* discrete colouring: unique colour-preserving bijection; verify adjacency exactly */
        int tgt[MAXN];
        for (int w = 0; w < n; w++) tgt[ct[w]] = w;
        for (int v = 0; v < n; v++) {
            int pv = tgt[cs[v]];
            uint64_t img[MAXW];
            memset(img, 0, sizeof(img));
            int d = s->deg[v];
            for (int j = 0; j < d; j++) {
                int u = s->nbr[v][j];
                int pu = tgt[cs[u]];
                img[pu >> 6] |= 1ULL << (pu & 63);
            }
            for (int word = 0; word < MAXW; word++)
                if (img[word] != s->adj[pv][word]) return;
        }
        s->out_count++;
        if (s->cap > 0 && s->out_count >= s->cap) s->stopped = 1;
        return;
    }
    int v = s->first_s[best_c];
    int newc = k;
    if (depth + 1 >= MAXD) { fprintf(stderr, "depth overflow\n"); exit(2); }
    for (int w = 0; w < n; w++) {
        if (ct[w] != best_c) continue;
        int *ncs = s->csbuf[depth + 1], *nct = s->ctbuf[depth + 1];
        memcpy(ncs, cs, (size_t)n * sizeof(int));
        memcpy(nct, ct, (size_t)n * sizeof(int));
        ncs[v] = newc;
        nct[w] = newc;
        rec(s, depth + 1);
        if (s->stopped) return;
    }
}

static inline void adj_add(Solver *s, int a, int b) {
    s->adj[a][b >> 6] |= 1ULL << (b & 63);
    s->adj[b][a >> 6] |= 1ULL << (a & 63);
}

static int build_graph(Solver *s, int kind, const int *ls, const int geom[400][8]) {
    memset(s, 0, sizeof(Solver));
    if (kind == 0) {
        s->n = 100;
        int members[400][8];
        int mc[400];
        for (int p = 0; p < 400; p++) mc[p] = 0;
        for (int i = 0; i < 100; i++) {
            int L = ls[i];
            for (int k = 0; k < 8; k++) {
                int p = geom[L][k];
                if (p < 0 || p >= 400 || mc[p] >= 8) return 0;
                members[p][mc[p]++] = i;
            }
        }
        for (int p = 0; p < 400; p++) {
            if (mc[p] != 2) return 0;
            for (int a = 0; a < 2; a++)
                for (int b = a + 1; b < 2; b++)
                    adj_add(s, members[p][a], members[p][b]);
        }
        int edges = 0;
        for (int v = 0; v < 100; v++) {
            int d = 0;
            for (int word = 0; word < MAXW; word++) {
                uint64_t x = s->adj[v][word];
                while (x) {
                    int b = __builtin_ctzll(x);
                    int u = word * 64 + b;
                    if (d >= MAXDEG) return 0;
                    s->nbr[v][d++] = u;
                    x &= x - 1;
                }
            }
            s->deg[v] = d;
            edges += d;
            if (d != 8) return 0;
        }
        if (edges != 800) return 0;
        return 1;
    } else {
        s->n = 500;
        for (int i = 0; i < 100; i++) {
            int L = ls[i];
            for (int k = 0; k < 8; k++) {
                int p = geom[L][k];
                if (p < 0 || p >= 400) return 0;
                adj_add(s, i, 100 + p);
            }
        }
        int edges = 0;
        for (int v = 0; v < 500; v++) {
            int d = 0;
            for (int word = 0; word < MAXW; word++) {
                uint64_t x = s->adj[v][word];
                while (x) {
                    int b = __builtin_ctzll(x);
                    int u = word * 64 + b;
                    if (d >= MAXDEG) return 0;
                    s->nbr[v][d++] = u;
                    x &= x - 1;
                }
            }
            s->deg[v] = d;
            edges += d;
            if (v < 100) { if (d != 8) return 0; }
            else { if (d != 2) return 0; }
        }
        if (edges != 1600) return 0;
        return 1;
    }
}

static int solve_graph(Solver *s, int cap, int *nodes) {
    s->cap = cap;
    s->out_count = 0;
    s->nodes = 0;
    s->stopped = 0;
    s->k = 1;
    for (int v = 0; v < s->n; v++) { s->csbuf[0][v] = (s->n == 500 && v >= 100) ? 1 : 0; s->ctbuf[0][v] = s->csbuf[0][v]; }
    rec(s, 0);
    *nodes = s->nodes;
    return s->out_count;
}

typedef struct {
    int lc, lcomp, lnodes, bc, bcomp, bnodes;
    double elapsed;
} Result;

int main(int argc, char **argv) {
    if (argc < 6) {
        fprintf(stderr, "usage: %s geometry.txt tasks.bin out.jsonl threads cap\n", argv[0]);
        return 1;
    }
    const char *geompath = argv[1], *taskpath = argv[2], *outpath = argv[3];
    int threads = atoi(argv[4]);
    int cap = atoi(argv[5]);
    static int geom[400][8];
    FILE *fg = fopen(geompath, "r");
    if (!fg) { perror("geometry"); return 1; }
    int nl, np;
    if (fscanf(fg, "%d %d", &nl, &np) != 2 || nl != 400 || np != 400) { fprintf(stderr, "bad geometry header\n"); return 1; }
    for (int L = 0; L < 400; L++)
        for (int k = 0; k < 8; k++) if (fscanf(fg, "%d", &geom[L][k]) != 1) { fprintf(stderr, "bad geometry\n"); return 1; }
    fclose(fg);
    FILE *ft = fopen(taskpath, "rb");
    if (!ft) { perror("tasks"); return 1; }
    uint32_t ntasks = 0;
    if (fread(&ntasks, 4, 1, ft) != 1) { fprintf(stderr, "bad tasks\n"); return 1; }
    uint16_t *tasks = malloc((size_t)ntasks * 100 * sizeof(uint16_t));
    if (!tasks || fread(tasks, sizeof(uint16_t), (size_t)ntasks * 100, ft) != (size_t)ntasks * 100) { fprintf(stderr, "bad tasks body\n"); return 1; }
    fclose(ft);
    Result *res = calloc(ntasks, sizeof(Result));
    int failures = 0;
    double t0 = (double)clock() / CLOCKS_PER_SEC;
    #pragma omp parallel num_threads(threads)
    {
        Solver *sl = malloc(sizeof(Solver));
        Solver *sb = malloc(sizeof(Solver));
        int *ls = malloc(100 * sizeof(int));
        if (!sl || !sb || !ls) { fprintf(stderr, "alloc fail\n"); exit(2); }
        #pragma omp for schedule(dynamic, 1)
        for (uint32_t t = 0; t < ntasks; t++) {
            for (int i = 0; i < 100; i++) ls[i] = tasks[(size_t)t * 100 + i];
            double ts = (double)clock() / CLOCKS_PER_SEC;
            if (!build_graph(sl, 0, ls, geom) || !build_graph(sb, 1, ls, geom)) {
                res[t].lc = -1; failures++;
                #pragma omp atomic
                failures += 0;
                continue;
            }
            res[t].lc = solve_graph(sl, cap, &res[t].lnodes);
            res[t].lcomp = !sl->stopped;
            res[t].bc = solve_graph(sb, cap, &res[t].bnodes);
            res[t].bcomp = !sb->stopped;
            res[t].elapsed = (double)clock() / CLOCKS_PER_SEC - ts;
        }
        free(sl); free(sb); free(ls);
    }
    double wall = (double)clock() / CLOCKS_PER_SEC - t0;
    FILE *fo = fopen(outpath, "w");
    if (!fo) { perror("out"); return 1; }
    for (uint32_t t = 0; t < ntasks; t++) {
        fprintf(fo, "{\"idx\":%u,\"line\":{\"count\":%d,\"complete\":%s,\"nodes\":%d},\"bip\":{\"count\":%d,\"complete\":%s,\"nodes\":%d},\"cpu_elapsed\":%.3f}\n",
                t, res[t].lc, res[t].lcomp ? "true" : "false", res[t].lnodes,
                res[t].bc, res[t].bcomp ? "true" : "false", res[t].bnodes, res[t].elapsed);
    }
    fclose(fo);
    fprintf(stderr, "DONE ntasks=%u threads=%d cap=%d failures=%d wall=%.2fs\n", ntasks, threads, cap, failures, wall);
    return failures ? 3 : 0;
}
