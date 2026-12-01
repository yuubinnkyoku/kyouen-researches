/* Maximum-clique branch and bound (Tomita-style MCQ) with bit-parallel
 * greedy colouring, for the K(1)(W(3,q)) computation.
 *
 * Input: text file "n m" then m edges of H (0-based).  We search a maximum
 * clique of G = complement(H), i.e. a maximum independent set of H.
 *
 * Mode --k K: decision mode.  best is seeded with K-1 (so the run is a proof
 * that omega(G) <= K-1) and the search stops early if a K-clique is found.
 * Mode --maxclique: exact maximum clique (best seeded by greedy).
 *
 * --fix v: force vertex v into the clique (transitivity reduction:
 * alpha(H) = 1 + omega(G[N_G(v)]) for any v, because H is vertex-transitive).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

#define MAXN 512
#define WMAX ((MAXN + 63) / 64)

static int n, wc;
static uint64_t adj[MAXN][WMAX];      /* G adjacency, current labelling */
static int best;                      /* incumbent clique size / decision UB+1 */
static int target;                    /* stop as soon as best >= target */
static int stop;
static long long nodes;
static double tlimit;
static double tstart;
static int cur[MAXN], bestset[MAXN];
static int *ordbuf, *bndbuf;          /* MAXN * MAXN */
static int rootbound;

static double now(void) {
    return (double)clock() / (double)CLOCKS_PER_SEC;
}

static inline int first_bit(const uint64_t *s) {
    for (int w = 0; w < wc; w++)
        if (s[w]) return w * 64 + __builtin_ctzll(s[w]);
    return -1;
}
static inline int is_empty(const uint64_t *s) {
    for (int w = 0; w < wc; w++)
        if (s[w]) return 0;
    return 1;
}
static inline int popcount(const uint64_t *s) {
    int c = 0;
    for (int w = 0; w < wc; w++) c += __builtin_popcountll(s[w]);
    return c;
}

/* greedy sequential colouring of G[P]: order[] is nondecreasing in bound[] */
static int colour_sort(const uint64_t *P, int *order, int *bound, int *out_col) {
    uint64_t Q[WMAX], R[WMAX];
    memcpy(Q, P, (size_t)wc * 8);
    int cnt = 0, col = 0;
    while (!is_empty(Q)) {
        col++;
        memcpy(R, Q, (size_t)wc * 8);
        while (!is_empty(R)) {
            int v = first_bit(R);
            order[cnt] = v;
            bound[cnt] = col;
            cnt++;
            Q[v >> 6] &= ~(1ULL << (v & 63));
            R[v >> 6] &= ~(1ULL << (v & 63));
            const uint64_t *a = adj[v];
            for (int w = 0; w < wc; w++) R[w] &= ~a[w];
        }
    }
    *out_col = col;
    return cnt;
}

static void expand(uint64_t *P, int size) {
    nodes++;
    if ((nodes & 1023) == 0 && tlimit > 0 && now() - tstart > tlimit) {
        stop = 1;
        return;
    }
    int *order = ordbuf + (size_t)size * MAXN;
    int *bound = bndbuf + (size_t)size * MAXN;
    int col = 0;
    int cnt = colour_sort(P, order, bound, &col);
    if (size == 0) rootbound = col;
    for (int i = cnt - 1; i >= 0; i--) {
        if (size + bound[i] <= best) return;
        int v = order[i];
        cur[size] = v;
        uint64_t NP[WMAX];
        const uint64_t *a = adj[v];
        for (int w = 0; w < wc; w++) NP[w] = P[w] & a[w];
        if (is_empty(NP)) {
            if (size + 1 > best) {
                best = size + 1;
                memcpy(bestset, cur, (size_t)(size + 1) * sizeof(int));
                if (best >= target) { stop = 1; return; }
            }
        } else {
            expand(NP, size + 1);
        }
        P[v >> 6] &= ~(1ULL << (v & 63));
        if (stop) return;
    }
}

/* greedy clique: pick the vertex with the most neighbours inside P */
static int greedy(uint64_t *P, int *out) {
    uint64_t Q[WMAX];
    memcpy(Q, P, (size_t)wc * 8);
    int k = 0;
    while (!is_empty(Q)) {
        int bv = -1, bd = -1;
        for (int w = 0; w < wc; w++) {
            uint64_t x = Q[w];
            while (x) {
                int b = __builtin_ctzll(x);
                x &= x - 1;
                int v = w * 64 + b;
                uint64_t T[WMAX];
                int d = 0;
                for (int u = 0; u < wc; u++) { T[u] = Q[u] & adj[v][u]; d += __builtin_popcountll(T[u]); }
                if (d > bd) { bd = d; bv = v; }
            }
        }
        out[k++] = bv;
        for (int w = 0; w < wc; w++) Q[w] &= adj[bv][w];
    }
    return k;
}

static unsigned long long rng_state = 88172645463325252ULL;
static unsigned long long xrand(void) {
    rng_state ^= rng_state << 13;
    rng_state ^= rng_state >> 7;
    rng_state ^= rng_state << 17;
    return rng_state;
}

int main(int argc, char **argv) {
    const char *file = NULL, *outfile = NULL;
    int mode_max = 0, fixv = -1, perm_mode = 0, verbose = 0;
    target = MAXN;
    tlimit = 0;
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--k") && i + 1 < argc) target = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--maxclique")) mode_max = 1;
        else if (!strcmp(argv[i], "--time") && i + 1 < argc) tlimit = atof(argv[++i]);
        else if (!strcmp(argv[i], "--fix") && i + 1 < argc) fixv = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--perm") && i + 1 < argc) perm_mode = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--seed") && i + 1 < argc) rng_state = strtoull(argv[++i], NULL, 10) * 2654435761ULL + 1;
        else if (!strcmp(argv[i], "--out") && i + 1 < argc) outfile = argv[++i];
        else if (!strcmp(argv[i], "--verbose")) verbose = 1;
        else file = argv[i];
    }
    if (!file) { fprintf(stderr, "usage: %s graph.txt [--k K|--maxclique] [--time s] [--fix v] [--perm p] [--out f]\n", argv[0]); return 2; }

    FILE *f = fopen(file, "r");
    if (!f) { perror(file); return 2; }
    int m;
    if (fscanf(f, "%d %d", &n, &m) != 2) return 2;
    if (n > MAXN) { fprintf(stderr, "n too big\n"); return 2; }
    wc = (n + 63) / 64;
    uint64_t H[MAXN][WMAX];
    memset(H, 0, sizeof(H));
    for (int i = 0; i < m; i++) {
        int a, b;
        if (fscanf(f, "%d %d", &a, &b) != 2) return 2;
        H[a][b >> 6] |= 1ULL << (b & 63);
        H[b][a >> 6] |= 1ULL << (a & 63);
    }
    fclose(f);

    /* permutation of labels */
    int perm[MAXN], inv[MAXN];
    for (int i = 0; i < n; i++) perm[i] = i;
    if (perm_mode) {
        for (int i = n - 1; i > 0; i--) {
            int j = (int)(xrand() % (unsigned)(i + 1));
            int t = perm[i]; perm[i] = perm[j]; perm[j] = t;
        }
    }
    for (int i = 0; i < n; i++) inv[perm[i]] = i;

    /* build G in the new labelling */
    uint64_t full[WMAX];
    for (int w = 0; w < wc; w++) full[w] = ~0ULL;
    if (n % 64) full[wc - 1] = (1ULL << (n % 64)) - 1;
    for (int i = 0; i < n; i++) {
        int oi = perm[i];
        for (int w = 0; w < wc; w++) adj[i][w] = ~H[oi][w];
        for (int w = 0; w < wc; w++) adj[i][w] &= full[w];
        adj[i][i >> 6] &= ~(1ULL << (i & 63));
        /* relabel columns: adj currently in old labels; fix below */
    }
    /* column relabel: need adj[i][j] = G_old[perm[i]][perm[j]] */
    {
        static uint64_t tmp[MAXN][WMAX];
        for (int i = 0; i < n; i++) {
            int oi = perm[i];
            for (int j = 0; j < n; j++) {
                int oj = perm[j];
                int bit = (int)((H[oi][oj >> 6] >> (oj & 63)) & 1ULL);
                if (!bit && oj != oi) tmp[i][j >> 6] |= 1ULL << (j & 63);
            }
        }
        memcpy(adj, tmp, sizeof(adj));
    }

    uint64_t P0[WMAX];
    for (int w = 0; w < wc; w++) P0[w] = full[w];
    int seedclique[MAXN];
    int gsize = greedy(P0, seedclique);

    if (mode_max) {
        best = gsize;
        memcpy(bestset, seedclique, (size_t)gsize * sizeof(int));
        target = n;
    } else {
        best = target - 1;
        if (verbose) fprintf(stderr, "[greedy] %d, decision k=%d\n", gsize, target);
        if (gsize >= target) {
            printf("{\"n\": %d, \"m\": %d, \"target\": %d, \"found\": true, \"greedy\": %d, \"nodes\": 0, \"time\": 0.0}\n", n, m, target, gsize);
            return 0;
        }
    }

    ordbuf = malloc((size_t)MAXN * MAXN * sizeof(int));
    bndbuf = malloc((size_t)MAXN * MAXN * sizeof(int));
    if (!ordbuf || !bndbuf) { fprintf(stderr, "oom\n"); return 2; }

    uint64_t P[WMAX];
    memcpy(P, full, sizeof(P));
    if (fixv >= 0) {
        /* keep only neighbours of fixv in G and force fixv in the clique */
        int v = inv[fixv];
        cur[0] = v;
        for (int w = 0; w < wc; w++) P[w] = adj[v][w];
        if (mode_max) { best = 1; bestset[0] = v; target = n; }
        else best = target - 1;
        tstart = now();
        nodes = 0;
        stop = 0;
        expand(P, 1);
    } else {
        tstart = now();
        nodes = 0;
        stop = 0;
        expand(P, 0);
    }
    double el = now() - tstart;

    /* best is the certified bound: in decision mode it is target-1 unless a
       target-sized clique was found; in fixed-vertex mode add the fixed vertex */
    int ub = best;   /* in --fix mode best already counts the fixed vertex */
    int outn = 0;
    static int outbuf[MAXN];
    if (mode_max || (stop && best >= target)) {
        outn = best;
        for (int i = 0; i < best; i++) outbuf[i] = perm[bestset[i]];
    }
    printf("{\"n\": %d, \"m\": %d, \"mode\": \"%s\", \"target\": %d, \"certified_bound\": %d, "
           "\"root_colours\": %d, \"nodes\": %lld, \"time\": %.2f, \"completed\": %s, \"witness_size\": %d}\n",
           n, m, mode_max ? "maxclique" : "decision", target, ub,
           rootbound, nodes, el, stop ? "false" : "true", outn);
    if (outfile) {
        FILE *fo = fopen(outfile, "w");
        fprintf(fo, "%d\n", outn);
        for (int i = 0; i < outn; i++) fprintf(fo, "%d%c", outbuf[i], i + 1 == outn ? '\n' : ' ');
        fclose(fo);
    }
    if (verbose) {
        fprintf(stderr, "[clique] size %d:", outn);
        for (int i = 0; i < outn; i++) fprintf(stderr, " %d", outbuf[i]);
        fprintf(stderr, "\n");
    }
    return 0;
}

