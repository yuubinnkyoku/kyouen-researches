/* mcq294.c -- maximum-clique branch and bound (written for this experiment).
 *
 * Input: undirected graph in DIMACS-ish form "n m" then m edges (0-based).
 * Run on the COMPLEMENT of H, so a clique of the input graph is an independent
 * set of H:  omega(complement(H)) = alpha(H).
 *
 * Method: Tomita-style MCQ.  Bitset adjacency, greedy sequential colouring of
 * the candidate set as an upper bound (each colour class is independent in the
 * input graph, so the number of colours bounds any clique inside it), branching
 * on vertices in decreasing colour order.
 *
 * Modes
 *   (default)              exact omega (exhaustive unless --time hits)
 *   --k K                  decision: stop as soon as a K-clique is found;
 *                          "completed && !found" certifies omega < K
 *   --fix v                only cliques containing vertex v (valid on a
 *                          vertex-transitive graph; H is vertex-transitive)
 *   --time T               CPU-second limit
 *   --out FILE             write the best clique found (input labels)
 *
 * Output: one JSON line.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define MAXN 400
#define MAXW ((MAXN + 63) / 64)

static int n;
static uint64_t adj[MAXN][MAXW];
static int ktarget = 0;
static int fixv = -1;
static double tlimit = 0.0;
static long long nodes = 0;
static int best = 0;
static int curset[MAXN];
static int bestset[MAXN];
static int found = 0, aborted = 0;
static clock_t t0;

/* per-depth buffers */
static int cbuf[MAXN][MAXN];   /* candidate list           */
static int obuf[MAXN][MAXN];   /* vertices, colour-sorted  */
static int lbuf[MAXN][MAXN];   /* colour of each obuf slot */

static inline int adjtest(int a, int b) { return (int)((adj[a][b >> 6] >> (b & 63)) & 1ULL); }

static void colouring(int depth, int m)
{
    static uint64_t cls[MAXN + 1][MAXW];
    static int ccol[MAXN];
    int ncls = 0, i, c, w;

    for (c = 0; c <= m; c++) for (w = 0; w < MAXW; w++) cls[c][w] = 0ULL;
    for (i = 0; i < m; i++) {
        int v = cbuf[depth][i];
        for (c = 1; c <= ncls; c++) {
            int hit = 0;
            for (w = 0; w < MAXW; w++) if (adj[v][w] & cls[c][w]) { hit = 1; break; }
            if (!hit) break;
        }
        if (c > ncls) ncls = c;
        ccol[i] = c;
        cls[c][v >> 6] |= 1ULL << (v & 63);
    }
    {
        int t = 0;
        for (c = 1; c <= ncls; c++)
            for (i = 0; i < m; i++)
                if (ccol[i] == c) { obuf[depth][t] = cbuf[depth][i]; lbuf[depth][t] = c; t++; }
    }
}

static void expand(int depth, int m)
{
    int i, j;
    nodes++;
    if ((nodes & 2047) == 0 && tlimit > 0.0) {
        if ((double)(clock() - t0) / CLOCKS_PER_SEC > tlimit) { aborted = 1; return; }
    }
    if (m == 0) {
        if (depth > best) {
            best = depth;
            memcpy(bestset, curset, depth * sizeof(int));
            if (ktarget && best >= ktarget) found = 1;
        }
        return;
    }
    colouring(depth, m);
    if (depth + lbuf[depth][m - 1] <= best) return;          /* colouring bound */
    for (i = m - 1; i >= 0; i--) {
        int v, nn = 0;
        int *nc;
        if (depth + lbuf[depth][i] <= best) return;
        v = obuf[depth][i];
        curset[depth] = v;
        nc = cbuf[depth + 1];
        for (j = 0; j < i; j++) if (adjtest(v, obuf[depth][j])) nc[nn++] = obuf[depth][j];
        expand(depth + 1, nn);
        if (found || aborted) return;
    }
}

int main(int argc, char **argv)
{
    const char *path = NULL, *outpath = NULL;
    FILE *f;
    int m, i, a, b;
    for (i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--k")) { ktarget = atoi(argv[++i]); }
        else if (!strcmp(argv[i], "--fix")) { fixv = atoi(argv[++i]); }
        else if (!strcmp(argv[i], "--time")) { tlimit = atof(argv[++i]); }
        else if (!strcmp(argv[i], "--out")) { outpath = argv[++i]; }
        else path = argv[i];
    }
    if (!path) {
        fprintf(stderr, "usage: mcq294 graph [--k K] [--fix v] [--time T] [--out F]\n");
        return 2;
    }
    f = fopen(path, "r");
    if (!f) { perror(path); return 2; }
    if (fscanf(f, "%d %d", &n, &m) != 2 || n > MAXN) { fprintf(stderr, "bad header\n"); return 2; }
    for (i = 0; i < n; i++) for (a = 0; a < MAXW; a++) adj[i][a] = 0ULL;
    for (i = 0; i < m; i++) {
        if (fscanf(f, "%d %d", &a, &b) != 2) { fprintf(stderr, "bad edge %d\n", i); return 2; }
        adj[a][b >> 6] |= 1ULL << (b & 63);
        adj[b][a >> 6] |= 1ULL << (a & 63);
    }
    fclose(f);

    t0 = clock();
    best = ktarget ? ktarget - 1 : 0;
    {
        int nn = 0;
        if (fixv >= 0) {
            curset[0] = fixv;
            for (i = 0; i < n; i++) if (i != fixv && adjtest(fixv, i)) cbuf[1][nn++] = i;
            if (ktarget && ktarget <= 1) found = 1;
            if (!found) expand(1, nn);
        } else {
            for (i = 0; i < n; i++) cbuf[0][nn++] = i;
            expand(0, nn);
        }
    }
    {
        double secs = (double)(clock() - t0) / CLOCKS_PER_SEC;
        if (outpath && !(ktarget && best <= ktarget - 1)) {   /* no real incumbent */
            FILE *g = fopen(outpath, "w");
            if (g) {
                fprintf(g, "%d\n", best > 0 ? best : 0);
                for (i = (best > 0 ? best : 0) - 1; i >= 0; i--) fprintf(g, "%d\n", bestset[i]);
                fclose(g);
            }
        }
        printf("{\"graph\":\"%s\",\"n\":%d,\"k\":%d,\"fix\":%d,"
               "\"best\":%d,\"found\":%s,\"completed\":%s,\"aborted\":%s,"
               "\"nodes\":%lld,\"seconds\":%.2f}\n",
               path, n, ktarget, fixv, best,
               found ? "true" : "false", (!aborted && !found) ? "true" : "false",
               aborted ? "true" : "false", nodes, secs);
    }
    return 0;
}
