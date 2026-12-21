/* Enumerate every clique of size exactly K in the non-collinearity graph of
 * W(3,q) -- i.e. every partial ovoid of W(3,q) of size exactly K.
 *
 * Complete by construction: a branch is cut only when the greedy colouring
 * bound proves that no clique of size K survives inside the candidate set.
 *
 * Duplicate-free by construction: a clique is generated exactly once, at the
 * step where its smallest vertex is chosen (candidate sets are restricted to
 * larger indices).
 *
 * Calibration anchors (independent of this program):
 *   q=2, K=5  -> 6     (the ovoids of the doily; K1826 test)
 *   q=3, K=7  -> 2880  (K1463's maximal 7-caps)
 *
 * usage: enum_max --q Q --k K [--out FILE] [--nodes N]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXP 400
#define MAXW 7

static int q, n, W, K;
static int P[MAXP][4];
static uint64_t adj[MAXP][MAXW];
static int cur[MAXP], cursz;
static long long found, nodemax, nodes;
static int halted;
static FILE *out;
static uint64_t words[MAXW];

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

static inline int has(const uint64_t *S, int v) { return (S[v>>6] >> (v & 63)) & 1; }

/* remove from C every vertex with index < lo (candidate restriction) */
static int restrict_low(uint64_t *C, int m, int lo, int *outv) {
  int k = 0;
  for (int i = 0; i < m; i++) if (outv[i] >= lo) outv[k++] = outv[i];
  return k;
}

static void emit(void) {
  found++;
  if (!out) return;
  memset(words, 0, sizeof words);
  for (int i = 0; i < cursz; i++) words[cur[i]>>6] |= 1ULL << (cur[i] & 63);
  fwrite(words, sizeof(uint64_t), W, out);
}

/* greedy colouring of the candidate vertex list, Tomita style:
   vertices are reordered so that colour numbers are non-decreasing, and
   colof[i] is an upper bound on the clique size inside verts[0..i]. */
static int colour_sort(const int *cand, int m, int *verts, int *colof, int lo) {
  uint64_t U[MAXW];
  memset(U, 0, sizeof U);
  for (int i = 0; i < m; i++) U[cand[i]>>6] |= 1ULL << (cand[i] & 63);
  int cnt = 0, col = 0;
  while (cnt < m) {
    col++;
    uint64_t Q[MAXW];
    memcpy(Q, U, sizeof U);
    while (1) {
      int v = -1;
      for (int w = 0; w < W && v < 0; w++) {
        uint64_t x = Q[w];
        while (x) { int b = __builtin_ctzll(x); v = w*64 + b; break; }
      }
      if (v < 0 || v >= n) break;
      if (!has(U, v)) {
        /* already assigned in an earlier colour class */
        Q[v>>6] &= ~(1ULL << (v & 63));
        continue;
      }
      U[v>>6] &= ~(1ULL << (v & 63));
      Q[v>>6] &= ~(1ULL << (v & 63));
      verts[cnt] = v; colof[cnt] = col; cnt++;
      for (int w = 0; w < W; w++) Q[w] &= ~adj[v][w];
    }
  }
  (void)lo;
  return cnt;
}

static void expand(int *cand, int m, int lo) {
  if (halted) return;
  if (nodemax && ++nodes > nodemax) { halted = 1; return; }
  int verts[MAXP], colof[MAXP];
  colour_sort(cand, m, verts, colof, lo);
  for (int i = m - 1; i >= 0; i--) {
    if (cursz + colof[i] < K) return;
    int v = verts[i];
    cur[cursz++] = v;
    int nc[MAXP], k = 0;
    int lim = (i < m) ? i : m;
    for (int j = 0; j < lim; j++) {
      int u = verts[j];
      if (has(adj[v], u)) nc[k++] = u;
    }
    if (cursz == K) emit();
    else expand(nc, k, lo);
    cursz--;
  }
}

int main(int argc, char **argv) {
  q = 5; K = 18; out = NULL; nodemax = 0;
  const char *outpath = NULL;
  const char *graphpath = NULL;
  int pin0 = 0;
  for (int i = 1; i < argc; i++) {
    if (!strcmp(argv[i], "--q") && i+1 < argc) q = atoi(argv[++i]);
    else if (!strcmp(argv[i], "--k") && i+1 < argc) K = atoi(argv[++i]);
    else if (!strcmp(argv[i], "--out") && i+1 < argc) outpath = argv[++i];
    else if (!strcmp(argv[i], "--nodes") && i+1 < argc) nodemax = atoll(argv[++i]);
    else if (!strcmp(argv[i], "--pin0")) pin0 = 1;
    else if (!strcmp(argv[i], "--graph") && i+1 < argc) graphpath = argv[++i];
  }
  if (graphpath) {
    FILE *g = fopen(graphpath, "r");
    if (!g) { fprintf(stderr, "cannot open graph\n"); return 2; }
    int m;
    if (fscanf(g, "%d %d", &n, &m) != 2 || n < 1 || n > MAXP) { fprintf(stderr, "bad graph header\n"); return 2; }
    W = (n + 63) / 64;
    for (int i = 0; i < n; i++) for (int w = 0; w < W; w++) adj[i][w] = 0;
    for (int e = 0; e < m; e++) {
      int u, v;
      if (fscanf(g, "%d %d", &u, &v) != 2) { fprintf(stderr, "bad edge\n"); return 2; }
      adj[u][v>>6] |= 1ULL << (v & 63);
      adj[v][u>>6] |= 1ULL << (u & 63);
    }
    fclose(g);
  } else {
    build_geometry();
    if (pin0) {
      /* caps through point 0 <=> (K-1)-cliques on the points non-collinear
         with point 0; Sp(4,q) is transitive on points, so this counts the
         caps through a fixed point. */
      int keep[MAXP], nn = 0;
      for (int v = 1; v < n; v++) if (has(adj[0], v)) keep[nn++] = v;
      int pos[MAXP];
      for (int i = 0; i < nn; i++) pos[keep[i]] = i;
      static uint64_t tmp[MAXP][MAXW];
      memset(tmp, 0, sizeof tmp);
      for (int i = 0; i < nn; i++)
        for (int j = 0; j < nn; j++)
          if (i != j && has(adj[keep[i]], keep[j])) tmp[i][j>>6] |= 1ULL << (j & 63);
      memcpy(adj, tmp, sizeof tmp);
      n = nn;
      W = (n + 63) / 64;
      K -= 1;
    }
  }
  if (K == 0) { printf("{\"q\":%d,\"n\":%d,\"K\":0,\"found\":1,\"complete\":true,\"nodes\":0}\n", q, n); return 0; }
  if (outpath) { out = fopen(outpath, "wb"); if (!out) { fprintf(stderr, "cannot open out\n"); return 2; } }
  /* enumerate by smallest vertex: for v, look for K-1 cliques among N(v) with
     index > v */
  for (int v = 0; v < n && !halted; v++) {
    cur[0] = v; cursz = 1;
    if (K == 1) { emit(); cursz = 0; continue; }
    int cand[MAXP], m = 0;
    for (int u = v + 1; u < n; u++) if (has(adj[v], u)) cand[m++] = u;
    expand(cand, m, v + 1);
    cursz = 0;
  }
  if (out) fclose(out);
  printf("{\"q\":%d,\"n\":%d,\"K\":%d,\"found\":%lld,\"complete\":%s,\"nodes\":%lld}\n",
         q, n, K, found, halted ? "false" : "true", nodes);
  return 0;
}
