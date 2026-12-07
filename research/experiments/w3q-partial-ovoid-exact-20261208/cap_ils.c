/* Iterated local search for a large cap (partial ovoid) of W(3,q).
 *
 * Deterministic: a fixed xorshift seed and a fixed number of restarts, so the
 * output is byte-stable across runs.  Each restart builds a greedy clique in
 * the non-orthogonality graph and then does (1,2)-swaps: drop one vertex of
 * the clique and add two candidates that are adjacent to each other.  Nothing
 * here proves optimality; it only produces lower bounds and witnesses, which
 * the caller re-verifies from coordinates in w3q.py.
 *
 *   cap_ils --q Q [--pin] [--restarts N] [--seed S]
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
static uint64_t ALL[MAXW];
static uint64_t rs;
static inline uint64_t xr(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static inline int rnd(int m) { return (int)(xr() % (uint64_t)m); }

static int bform(int i, int j) {
  long s = (long)P[i][0]*P[j][1] - (long)P[i][1]*P[j][0]
         + (long)P[i][2]*P[j][3] - (long)P[i][3]*P[j][2];
  s %= q; if (s < 0) s += q; return (int)s;
}
static void build(void) {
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
  for (int w = 0; w < W; w++) ALL[w] = 0;
  for (int i = 0; i < n; i++) ALL[i>>6] |= 1ULL << (i & 63);
  for (int i = 0; i < n; i++) for (int w = 0; w < W; w++) adj[i][w] = 0;
  for (int i = 0; i < n; i++) for (int j = 0; j < n; j++)
    if (i != j && bform(i,j) != 0) adj[i][j>>6] |= 1ULL << (j & 63);
}

static int S[MAXP], Ssz;
static uint64_t inS[MAXW];

static int try_add(void) {
  uint64_t c[MAXW];
  for (int w = 0; w < W; w++) c[w] = ALL[w] & ~inS[w];
  for (int t = 0; t < Ssz; t++) { int u = S[t]; for (int w = 0; w < W; w++) c[w] &= adj[u][w]; }
  for (int w = 0; w < W; w++) if (c[w]) {
    int v = w*64 + __builtin_ctzll(c[w]);
    S[Ssz++] = v; inS[v>>6] |= 1ULL << (v & 63); return 1;
  }
  return 0;
}
static int try_swap2(void) {
  int order[MAXP];
  for (int i = 0; i < Ssz; i++) order[i] = i;
  for (int i = Ssz-1; i > 0; i--) { int j = rnd(i+1); int t = order[i]; order[i] = order[j]; order[j] = t; }
  for (int oi = 0; oi < Ssz; oi++) {
    int vi = order[oi], v = S[vi];
    uint64_t c[MAXW];
    for (int w = 0; w < W; w++) c[w] = ALL[w] & ~inS[w];
    for (int t = 0; t < Ssz; t++) {
      if (t == vi) continue;
      int u = S[t];
      for (int w = 0; w < W; w++) c[w] &= adj[u][w];
    }
    for (int w = 0; w < W; w++) {
      uint64_t m = c[w];
      while (m) {
        int b = __builtin_ctzll(m); m &= m-1; int u = w*64 + b;
        for (int w2 = 0; w2 < W; w2++) {
          uint64_t e = adj[u][w2] & c[w2];
          while (e) {
            int b2 = __builtin_ctzll(e); e &= e-1; int u2 = w2*64 + b2;
            if (u2 != u) {
              inS[v>>6] &= ~(1ULL << (v & 63));
              S[vi] = u; inS[u>>6] |= 1ULL << (u & 63);
              S[Ssz++] = u2; inS[u2>>6] |= 1ULL << (u2 & 63);
              return 1;
            }
          }
        }
      }
    }
  }
  return 0;
}
static void greedy(void) {
  Ssz = 0;
  for (int w = 0; w < W; w++) inS[w] = 0;
  uint64_t c[MAXW];
  for (int w = 0; w < W; w++) c[w] = ALL[w];
  int rot = rnd(n);
  for (;;) {
    int bestv = -1, bestc = -1;
    for (int step = 0; step < n; step++) {
      int v = (rot + step) % n;
      if (!((c[v>>6] >> (v & 63)) & 1)) continue;
      int cnt = 0;
      for (int w = 0; w < W; w++) cnt += __builtin_popcountll(adj[v][w] & c[w]);
      if (cnt > bestc) { bestc = cnt; bestv = v; }
    }
    if (bestv < 0) break;
    S[Ssz++] = bestv; inS[bestv>>6] |= 1ULL << (bestv & 63);
    for (int w = 0; w < W; w++) c[w] &= adj[bestv][w];
  }
}

int main(int argc, char **argv) {
  q = 0; int pin = 0; long restarts = 10000; rs = 88172645463325252ULL;
  for (int i = 1; i < argc; i++) {
    if (!strcmp(argv[i], "--q") && i+1 < argc) q = atoi(argv[++i]);
    else if (!strcmp(argv[i], "--pin")) pin = 1;
    else if (!strcmp(argv[i], "--restarts") && i+1 < argc) restarts = atol(argv[++i]);
    else if (!strcmp(argv[i], "--seed") && i+1 < argc) rs = strtoull(argv[++i], 0, 10);
  }
  if (q < 2) { fprintf(stderr, "need --q Q\n"); return 2; }
  build();
  if (pin) {
    for (int v = 0; v < n; v++) if (bform(0, v) == 0) {
      for (int w = 0; w < W; w++) adj[v][w] = 0;
      for (int u = 0; u < n; u++) adj[u][v>>6] &= ~(1ULL << (v & 63));
      ALL[v>>6] &= ~(1ULL << (v & 63));
    }
  }
  int best[MAXP], bestsz = 0;
  for (long r = 0; r < restarts; r++) {
    greedy();
    for (int guard = 0; guard < 5000; guard++) {
      if (try_add()) continue;
      if (Ssz > bestsz) { bestsz = Ssz; memcpy(best, S, sizeof(int)*Ssz); }
      if (!try_swap2()) break;
    }
    if (Ssz > bestsz) { bestsz = Ssz; memcpy(best, S, sizeof(int)*Ssz); }
  }
  printf("{\"q\":%d,\"pin\":%d,\"restarts\":%ld,\"size\":%d,\"points\":[", q, pin, restarts, bestsz);
  for (int i = 0; i < bestsz; i++)
    printf("%s[%d,%d,%d,%d]", i ? "," : "",
           P[best[i]][0], P[best[i]][1], P[best[i]][2], P[best[i]][3]);
  printf("]}\n");
  return 0;
}
