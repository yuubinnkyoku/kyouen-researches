/* mis.c -- exact maximum independent set by bitset branch and bound.
 *
 * Usage:  mis <graphfile> [timelimit_s]
 *   graphfile: first line "n m", then m lines "u v" (0-based, undirected).
 * Prints: "n=<n> alpha=<alpha> nodes=<nodes> time=<s> witness=<v v ...>"
 * The witness is written to <graphfile>.witness (one line, space separated).
 *
 * This is used only to compute EXACT alpha of small induced subgraphs
 * (<= 294 vertices); the global bound argument lives in levels.py and is not a
 * clique cover: it is a fractional cover of the six value-levels by exact
 * sub-maxima.  The colouring bound inside this program is just a search
 * device.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define MAXN 400
#define W ((MAXN + 63) / 64)

static int n;
static uint64_t adj[MAXN][W];
static uint64_t P0[W];
static char inset[MAXN];
static int best;
static char bestset[MAXN];
static long long nodes;
static double t0;
static double tlimit;

static int isEmpty(const uint64_t *a) { for (int i = 0; i < W; i++) if (a[i]) return 0; return 1; }
static int popcnt(const uint64_t *a) { int s = 0; for (int i = 0; i < W; i++) s += __builtin_popcountll(a[i]); return s; }
static int firstBit(const uint64_t *a) { for (int i = 0; i < W; i++) if (a[i]) return (i << 6) + __builtin_ctzll(a[i]); return -1; }

static time_t t0w;
static int stopflag;
static double wall(void) { return (double)(time(NULL) - t0w); }

/* greedy colouring: order[] in increasing colour, colour[] non-decreasing */
static int colourSort(const uint64_t *P, int *order, int *colour) {
    uint64_t rem[W], cur[W];
    memcpy(rem, P, sizeof(uint64_t) * W);
    int c = 0, cnt = 0;
    while (!isEmpty(rem)) {
        c++;
        memcpy(cur, rem, sizeof(uint64_t) * W);
        while (!isEmpty(cur)) {
            int v = firstBit(cur);
            order[cnt] = v; colour[cnt] = c; cnt++;
            rem[v >> 6] &= ~(1ULL << (v & 63));
            for (int i = 0; i < W; i++) cur[i] &= adj[v][i];
            cur[v >> 6] &= ~(1ULL << (v & 63));
        }
    }
    return c;
}

static void expand(uint64_t *P, int level) {
    nodes++;
    if (stopflag) return;
    if (tlimit > 0 && (nodes & 8191) == 0 && wall() > tlimit) { stopflag = 1; return; }
    int order[MAXN], colour[MAXN];
    int nc = colourSort(P, order, colour);
    if (level + nc <= best) return;
    uint64_t Q[W];
    int nv = popcnt(P);
    for (int i = nv - 1; i >= 0; i--) {
        if (level + colour[i] <= best) return;
        int v = order[i];
        inset[v] = 1;
        for (int j = 0; j < W; j++) Q[j] = P[j] & ~adj[v][j];
        Q[v >> 6] &= ~(1ULL << (v & 63));   /* v itself is already chosen */
        if (isEmpty(Q)) {
            if (level + 1 > best) {
                best = level + 1;
                memcpy(bestset, inset, MAXN);
            }
        } else {
            expand(Q, level + 1);
        }
        inset[v] = 0;
        P[v >> 6] &= ~(1ULL << (v & 63));
    }
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: mis <graphfile> [timelimit]\n"); return 2; }
    t0 = clock(); t0w = time(NULL);
    tlimit = (argc > 2) ? atof(argv[2]) : 0.0;
    FILE *f = fopen(argv[1], "r");
    if (!f) { perror(argv[1]); return 1; }
    int m;
    if (fscanf(f, "%d %d", &n, &m) != 2) return 1;
    if (n > MAXN) { fprintf(stderr, "too big\n"); return 1; }
    memset(adj, 0, sizeof(adj));
    for (int k = 0; k < m; k++) {
        int u, v;
        if (fscanf(f, "%d %d", &u, &v) != 2) return 1;
        adj[u][v >> 6] |= 1ULL << (v & 63);
        adj[v][u >> 6] |= 1ULL << (u & 63);
    }
    fclose(f);
    memset(P0, 0, sizeof(P0));
    for (int v = 0; v < n; v++) P0[v >> 6] |= 1ULL << (v & 63);
    memset(inset, 0, sizeof(inset));
    memset(bestset, 0, sizeof(bestset));
    best = 0;
    /* greedy initial solution: repeatedly take a min-degree vertex */
    {
        int deg[MAXN];
        for (int v = 0; v < n; v++) deg[v] = popcnt(adj[v]);
        char used[MAXN]; memset(used, 0, sizeof(used));
        best = 0;
        for (;;) {
            int b = -1;
            for (int v = 0; v < n; v++) if (!used[v] && (b < 0 || deg[v] < deg[b])) b = v;
            if (b < 0) break;
            bestset[b] = 1; best++;
            used[b] = 1;
            for (int u = 0; u < n; u++) if (!used[u] && ((adj[b][u >> 6] >> (u & 63)) & 1)) used[u] = 1;
        }
    }
    if (!isEmpty(P0)) expand(P0, 0);
    char out[4096];
    snprintf(out, sizeof(out), "%s.witness", argv[1]);
    FILE *g = fopen(out, "w");
    int cnt = 0;
    for (int v = 0; v < n; v++) if (bestset[v]) { fprintf(g, "%d ", v); cnt++; }
    fprintf(g, "\n"); fclose(g);
    printf("n=%d alpha=%d nodes=%lld time=%.2f witness=%d status=%s\n", n, best, nodes, wall(), cnt,
           (tlimit > 0 && wall() > tlimit) ? "INCOMPLETE" : "EXACT");
    return 0;
}
