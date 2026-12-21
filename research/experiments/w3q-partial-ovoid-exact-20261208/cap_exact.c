/* Exact maximum cap (partial ovoid) of W(3,q), and exact maximum clique for
 * arbitrary graphs (test mode), by branch and bound with greedy-colouring
 * bounds in the style of Tomita's MCS, using 64-bit bitset intersection.
 *
 * TWO MODES
 *   cap_exact --q Q [--pin] [--nodes N] [--incumbent FILE]
 *       Geometry mode.  Vertices are the points of W(3,q); u~v iff u,v are
 *       NOT collinear, i.e. B(u,v) != 0.  A clique is a cap, so the maximum
 *       clique size is mu(q), the maximum size of a partial ovoid.
 *       --pin         keep only the points x with B(p0,x) != 0 for the fixed
 *                     point p0 = index 0.  Since Sp(4,q) is transitive on
 *                     points, every cap is equivalent to one containing p0,
 *                     so mu(q) = 1 + (max clique on the pinned subgraph).
 *       --nodes N     stop after N branch nodes; output then says
 *                     "complete": false and the value is only a bound.
 *       --incumbent F read points (one "a b c d" per line) as an initial
 *                     lower bound.  Only affects speed, never correctness.
 *   cap_exact --graph FILE
 *       Test mode.  FILE is "n m" then m lines "u v" (0-based); prints the
 *       maximum clique size.  Used to check this program against brute force.
 *
 * The exactness of the output does NOT depend on the incumbent: the incumbent
 * is a genuine clique, so it is a valid lower bound, and the colouring bound
 * is valid for every candidate set.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXP 400
#define MAXW 7

static int q, n, W;
static int P[MAXP][4];
static uint64_t adj[MAXP][MAXW];
static int bestsize, bestsel[MAXP], cur[MAXP], cursz;
static long long nodes, nodemax;
static int halted;

static int bform(int i, int j) {
  long s = (long)P[i][0]*P[j][1] - (long)P[i][1]*P[j][0]
         + (long)P[i][2]*P[j][3] - (long)P[i][3]*P[j][2];
  s %= q; if (s < 0) s += q; return (int)s;
}

static int build_geometry(void) {
  n = 0;
  for (int a = 0; a < q; a++) for (int b = 0; b < q; b++)
  for (int c = 0; c < q; c++) for (int d = 0; d < q; d++) {
    int v[4] = {a,b,c,d};
    if (!(a||b||c||d)) continue;
    int inv = 0, first = 0;
    for (int k = 0; k < 4; k++) if (v[k] % q) {
      int t = v[k] % q; inv = 1;
      for (int e = 0; e < q-2; e++) inv = (inv*t) % q;
      first = 1; break;
    }
    if (!first) continue;
    for (int t = 0; t < 4; t++) { v[t] = (v[t]*inv) % q; if (v[t] < 0) v[t] += q; }
    int dup = 0;
    for (int i = 0; i < n; i++)
      if (P[i][0]==v[0] && P[i][1]==v[1] && P[i][2]==v[2] && P[i][3]==v[3]) { dup = 1; break; }
    if (!dup) { for (int t = 0; t < 4; t++) P[n][t] = v[t]; n++; }
  }
  W = (n + 63) / 64;
  for (int i = 0; i < n; i++) for (int w = 0; w < W; w++) adj[i][w] = 0;
  for (int i = 0; i < n; i++) for (int j = 0; j < n; j++)
    if (i != j && bform(i,j) != 0) adj[i][j>>6] |= 1ULL << (j & 63);
  return n;
}

/* expand with candidate set C (m vertices).  Records every clique it reaches
   at the moment of extension, so a pruned subtree can never hide the best. */
static void expand(uint64_t *C, int m) {
  if (halted) return;
  if (nodemax && nodes > nodemax) { halted = 1; return; }
  if (cursz + m <= bestsize) return;
  int verts[MAXP], colof[MAXP], cnt = 0;
  uint64_t rem[MAXW];
  memcpy(rem, C, sizeof(uint64_t)*W);
  int col = 0;
  for (;;) {
    int any = 0;
    for (int w = 0; w < W; w++) if (rem[w]) any = 1;
    if (!any) break;
    col++;
    uint64_t avail[MAXW];
    memcpy(avail, rem, sizeof(uint64_t)*W);
    for (;;) {
      int found = -1;
      for (int w = 0; w < W; w++) if (avail[w]) { found = w*64 + __builtin_ctzll(avail[w]); break; }
      if (found < 0) break;
      verts[cnt] = found; colof[cnt] = col; cnt++;
      avail[found>>6] &= ~(1ULL << (found & 63));
      for (int w = 0; w < W; w++) avail[w] &= ~adj[found][w];
      rem[found>>6] &= ~(1ULL << (found & 63));
    }
  }
  for (int i = cnt-1; i >= 0; i--) {
    if (cursz + colof[i] <= bestsize) return;
    int v = verts[i];
    cur[cursz++] = v;
    uint64_t nc[MAXW]; int nm = 0;
    for (int w = 0; w < W; w++) nc[w] = 0;
    for (int j = 0; j < i; j++) {
      int u = verts[j];
      if ((adj[v][u>>6] >> (u & 63)) & 1) { nc[u>>6] |= 1ULL << (u & 63); nm++; }
    }
    nodes++;
    if (cursz > bestsize) { bestsize = cursz; memcpy(bestsel, cur, sizeof(int)*cursz); }
    if (nm) expand(nc, nm);
    cursz--;
    if (halted) return;
  }
}

static int parse_point(const char *line, int *out) {
  return sscanf(line, "%d %d %d %d", &out[0], &out[1], &out[2], &out[3]) == 4;
}

int main(int argc, char **argv) {
  const char *graphfile = NULL, *incumbent = NULL;
  int pin = 0;
  q = 0; nodemax = 0;
  for (int i = 1; i < argc; i++) {
    if (!strcmp(argv[i], "--q") && i+1 < argc) q = atoi(argv[++i]);
    else if (!strcmp(argv[i], "--pin")) pin = 1;
    else if (!strcmp(argv[i], "--nodes") && i+1 < argc) nodemax = atoll(argv[++i]);
    else if (!strcmp(argv[i], "--incumbent") && i+1 < argc) incumbent = argv[++i];
    else if (!strcmp(argv[i], "--graph") && i+1 < argc) graphfile = argv[++i];
  }

  if (graphfile) {
    FILE *f = fopen(graphfile, "r");
    if (!f) { fprintf(stderr, "cannot open %s\n", graphfile); return 2; }
    int m, u, v;
    if (fscanf(f, "%d %d", &n, &m) != 2) return 2;
    W = (n + 63) / 64;
    for (int i = 0; i < n; i++) for (int w = 0; w < W; w++) adj[i][w] = 0;
    for (int e = 0; e < m; e++) {
      if (fscanf(f, "%d %d", &u, &v) != 2) { fclose(f); return 2; }
      adj[u][v>>6] |= 1ULL << (v & 63);
      adj[v][u>>6] |= 1ULL << (u & 63);
    }
    fclose(f);
    bestsize = 0; cursz = 0; nodes = 0; halted = 0;
    uint64_t C[MAXW]; int cnt = 0;
    for (int w = 0; w < W; w++) C[w] = 0;
    for (int i = 0; i < n; i++) { C[i>>6] |= 1ULL << (i & 63); cnt++; }
    expand(C, cnt);
    printf("{\"n\":%d,\"omega\":%d,\"complete\":%s,\"nodes\":%lld}\n",
           n, bestsize, halted ? "false" : "true", nodes);
    return 0;
  }

  if (q < 2) { fprintf(stderr, "need --q Q or --graph FILE\n"); return 2; }
  build_geometry();
  if (pin) {
    for (int v = 0; v < n; v++) if (bform(0, v) == 0) {
      for (int w = 0; w < W; w++) adj[v][w] = 0;
      for (int u = 0; u < n; u++) adj[u][v>>6] &= ~(1ULL << (v & 63));
    }
  }
  bestsize = 0; cursz = 0; nodes = 0; halted = 0;
  if (incumbent) {
    FILE *f = fopen(incumbent, "r");
    if (f) {
      char line[128]; int got = 0;
      while (fgets(line, sizeof line, f) && got < MAXP) {
        int t[4];
        if (!parse_point(line, t)) continue;
        for (int i = 0; i < n; i++)
          if (P[i][0]==t[0] && P[i][1]==t[1] && P[i][2]==t[2] && P[i][3]==t[3]) { cur[got++] = i; break; }
      }
      fclose(f);
      bestsize = got;
      memcpy(bestsel, cur, sizeof(int)*got);
    }
  }
  uint64_t C[MAXW]; int cnt = 0;
  for (int w = 0; w < W; w++) C[w] = 0;
  for (int i = 0; i < n; i++) { C[i>>6] |= 1ULL << (i & 63); cnt++; }
  expand(C, cnt);
  printf("{\"q\":%d,\"pin\":%d,\"n\":%d,\"alpha\":%d,\"complete\":%s,\"nodes\":%lld,\"points\":[",
         q, pin, n, bestsize, halted ? "false" : "true", nodes);
  for (int i = 0; i < bestsize; i++)
    printf("%s[%d,%d,%d,%d]", i ? "," : "",
           P[bestsel[i]][0], P[bestsel[i]][1], P[bestsel[i]][2], P[bestsel[i]][3]);
  printf("]}\n");
  return 0;
}
