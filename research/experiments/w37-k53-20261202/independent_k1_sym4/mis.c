/* mis.c -- exact maximum-clique / max-independent-set solver.
 *
 * Reads an undirected graph ("n m" then m edges, 0-based) and computes a
 * maximum clique with the bit-parallel branch and bound of Tomita/San Segundo
 * (greedy sequential colouring as the bound, reverse colour order branching).
 *
 * The caller feeds the COMPLEMENT of the graph whose independence number is
 * wanted, so max-clique here == max independent set there.
 *
 * Options
 *   -f/--file   path        graph file (required)
 *   -F/--force  "a,b,c"     vertices forced into the clique (must be a clique)
 *   -b/--best   B           initial lower bound on the clique number (for
 *                           decision mode: pass target-1 and the search only
 *                           proves "no clique larger than B")
 *   -k/--target T           stop as soon as a clique of size T is found
 *   -s/--seconds S          wall clock limit
 *   -n/--maxnodes N         node limit
 *   -q/--quiet              no progress lines
 *   --json                  final one-line JSON report
 *
 * Exit code 0 always (status is in the report).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define MAXN 400
#define NW ((MAXN + 63) / 64)

static int n;
static int nw;
static uint64_t adj[MAXN][NW];
static int best;
static long long nodes;
static clock_t t_start;
static double time_limit = 1e18;
static long long node_limit = -1;
static int target;
static int aborted;
static int cur[MAXN], bestwit[MAXN], bestsize;
static int order[MAXN + 2], colr[MAXN + 2];

static double elapsed(void)
{
    return (double)(clock() - t_start) / (double)CLOCKS_PER_SEC;
}

static inline int firstbit(const uint64_t *Q)
{
    for (int w = 0; w < nw; w++)
        if (Q[w]) return w * 64 + __builtin_ctzll(Q[w]);
    return -1;
}

static void expand(uint64_t *P, int size)
{
    nodes++;
    if ((nodes & 0x3FFFF) == 0) {
        if (elapsed() > time_limit) aborted = 1;
        if (node_limit >= 0 && nodes > node_limit) aborted = 1;
    }
    if (aborted) return;

    /* greedy sequential colouring of P (independent sets of P in the graph,
       i.e. colour classes whose members are mutually non-adjacent) */
    uint64_t copy[NW], Q[NW];
    memcpy(copy, P, sizeof(uint64_t) * nw);
    int idx = 0, colour = 0;
    while (firstbit(copy) >= 0) {
        colour++;
        memcpy(Q, copy, sizeof(uint64_t) * nw);
        int v;
        while ((v = firstbit(Q)) >= 0) {
            Q[v >> 6] &= ~(1ULL << (v & 63));
            copy[v >> 6] &= ~(1ULL << (v & 63));
            for (int w = 0; w < nw; w++) Q[w] &= ~adj[v][w];
            order[idx] = v;
            colr[idx] = colour;
            idx++;
        }
    }
    for (int i = idx - 1; i >= 0; i--) {
        if (size + colr[i] <= best) return;
        int v = order[i];
        if (!((P[v >> 6] >> (v & 63)) & 1ULL)) continue;
        cur[size] = v;
        uint64_t newP[NW];
        int cnt = 0;
        for (int w = 0; w < nw; w++) {
            newP[w] = P[w] & adj[v][w];
            cnt += __builtin_popcountll(newP[w]);
        }
        if (size + 1 > best) {
            best = size + 1;
            bestsize = size + 1;
            memcpy(bestwit, cur, sizeof(int) * (size + 1));
            if (target && best >= target) return;
        }
        if (cnt && (size + 1 + cnt > best))
            expand(newP, size + 1);
        if (target && best >= target) return;
        if (aborted) return;
        P[v >> 6] &= ~(1ULL << (v & 63));
    }
}

int main(int argc, char **argv)
{
    const char *path = NULL;
    const char *force = NULL;
    int initbest = 0;
    int quiet = 0, json = 0, use_json = 0;

    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "-f") || !strcmp(argv[i], "--file")) path = argv[++i];
        else if (!strcmp(argv[i], "-F") || !strcmp(argv[i], "--force")) force = argv[++i];
        else if (!strcmp(argv[i], "-b") || !strcmp(argv[i], "--best")) initbest = atoi(argv[++i]);
        else if (!strcmp(argv[i], "-k") || !strcmp(argv[i], "--target")) target = atoi(argv[++i]);
        else if (!strcmp(argv[i], "-s") || !strcmp(argv[i], "--seconds")) time_limit = atof(argv[++i]);
        else if (!strcmp(argv[i], "-n") || !strcmp(argv[i], "--maxnodes")) node_limit = atoll(argv[++i]);
        else if (!strcmp(argv[i], "-q") || !strcmp(argv[i], "--quiet")) quiet = 1;
        else if (!strcmp(argv[i], "--json")) json = use_json = 1;
    }
    if (!path) { fprintf(stderr, "need --file\n"); return 2; }

    FILE *fh = fopen(path, "r");
    if (!fh) { perror(path); return 2; }
    int m;
    if (fscanf(fh, "%d %d", &n, &m) != 2) return 2;
    nw = (n + 63) / 64;
    if (n > MAXN) { fprintf(stderr, "n too large\n"); return 2; }
    memset(adj, 0, sizeof(adj));
    for (int e = 0; e < m; e++) {
        int a, b;
        if (fscanf(fh, "%d %d", &a, &b) != 2) return 2;
        adj[a][b >> 6] |= 1ULL << (b & 63);
        adj[b][a >> 6] |= 1ULL << (a & 63);
    }
    fclose(fh);

    /* forced vertices */
    int forced[MAXN], nf = 0;
    if (force) {
        char *s = strdup(force), *p = s;
        while (*p) {
            forced[nf++] = (int)strtol(p, &p, 10);
            if (*p == ',') p++;
            else break;
        }
        free(s);
    }
    for (int i = 0; i < nf; i++)
        for (int j = i + 1; j < nf; j++)
            if (!((adj[forced[i]][forced[j] >> 6] >> (forced[j] & 63)) & 1ULL)) {
                printf("{\"status\":\"bad-force\",\"n\":%d,\"forced\":%d}\n", n, nf);
                return 1;
            }

    uint64_t P[NW];
    memset(P, 0, sizeof(P));
    if (nf == 0) {
        for (int v = 0; v < n; v++) P[v >> 6] |= 1ULL << (v & 63);
    } else {
        memcpy(P, adj[forced[0]], sizeof(uint64_t) * nw);
        for (int i = 1; i < nf; i++)
            for (int w = 0; w < nw; w++) P[w] &= adj[forced[i]][w];
        for (int i = 0; i < nf; i++)
            for (int j = i + 1; j < nf; j++) {
                P[forced[i] >> 6] &= ~(1ULL << (forced[i] & 63));
                P[forced[j] >> 6] &= ~(1ULL << (forced[j] & 63));
            }
        memcpy(cur, forced, sizeof(int) * nf);
    }
    int cnt = 0;
    for (int w = 0; w < nw; w++) cnt += __builtin_popcountll(P[w]);

    best = initbest > nf ? initbest : nf;
    bestsize = nf;
    memcpy(bestwit, forced, sizeof(int) * nf);
    t_start = clock();

    if (cnt) expand(P, nf);
    else best = best > nf ? best : nf;

    double secs = elapsed();
    if (use_json) {
        printf("{\"file\":\"%s\",\"n\":%d,\"m\":%d,\"forced\":%d,\"target\":%d,"
               "\"best\":%d,\"nodes\":%lld,\"seconds\":%.3f,\"completed\":%d,"
               "\"witness\":[", path, n, m, nf, target, best, nodes, secs,
               !aborted && !(target && best >= target));
        for (int i = 0; i < bestsize; i++) printf("%s%d", i ? "," : "", bestwit[i]);
        printf("]}\n");
    } else {
        printf("best=%d nodes=%lld seconds=%.3f completed=%d witness=", best, nodes,
               secs, !aborted);
        for (int i = 0; i < bestsize; i++) printf("%s%d", i ? "," : "", bestwit[i]);
        printf("\n");
    }
    (void)quiet; (void)json;
    return 0;
}
