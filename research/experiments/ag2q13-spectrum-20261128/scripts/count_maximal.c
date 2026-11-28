// Independent count of maximal caps inside the cone of triangle F in AG(2,q),
// s=2, by size, via canonical increasing-order DFS (no memoization).
// A cap is maximal iff no point is addable to it (full candidate set empty).
// Usage: count_maximal <q> <F0,F1,F2>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64;
#define W 3
#define NMAX 170
static int Q, N;
static int ADD[16][16], MUL[16][16], NEG[16];
static u64 PAIRLINE[NMAX][NMAX][W];
static u64 FULL[W];
static inline int getbit(const u64 *m, int i) { return (int)((m[i / 64] >> (i % 64)) & 1); }
static void build_board(int q) {
  Q = q; N = q * q;
  if (q == 9) {
    for (int e1 = 0; e1 < 9; e1++) for (int e2 = 0; e2 < 9; e2++) {
      int a1 = e1 / 3, b1 = e1 % 3, a2 = e2 / 3, b2 = e2 % 3;
      ADD[e1][e2] = ((a1 + a2) % 3) * 3 + (b1 + b2) % 3;
      MUL[e1][e2] = ((a1 * a2 + 2 * b1 * b2) % 3) * 3 + (a1 * b2 + a2 * b1) % 3;
    }
    for (int e = 0; e < 9; e++) NEG[e] = ((3 - e / 3) % 3) * 3 + (3 - e % 3) % 3;
  } else {
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) { ADD[a][b] = (a + b) % q; MUL[a][b] = (a * b) % q; }
    for (int a = 0; a < q; a++) NEG[a] = (q - a) % q;
  }
  for (int i = 0; i < N; i++) {
    int x1 = i / Q, y1 = i % Q;
    for (int j = i + 1; j < N; j++) {
      int x2 = j / Q, y2 = j % Q;
      int dx = ADD[x2][NEG[x1]], dy = ADD[y2][NEG[y1]];
      u64 m[W] = {0, 0, 0};
      for (int t = 0; t < Q; t++) {
        int X = ADD[MUL[t][dx]][x1], Y = ADD[MUL[t][dy]][y1];
        int idx = X * Q + Y; m[idx / 64] |= 1ULL << (idx % 64);
      }
      m[i / 64] &= ~(1ULL << (i % 64));
      m[j / 64] &= ~(1ULL << (j % 64));
      for (int w = 0; w < W; w++) { PAIRLINE[i][j][w] = m[w]; PAIRLINE[j][i][w] = m[w]; }
    }
  }
  for (int i = 0; i < N; i++) FULL[i / 64] |= 1ULL << (i % 64);
}
static long long MAXCNT[32];
static void dfs(u64 *mask, int minp) {
  int pts[64], np = 0;
  for (int p = 0; p < N; p++) if (getbit(mask, p)) pts[np++] = p;
  u64 cand[W];
  for (int w = 0; w < W; w++) cand[w] = FULL[w] & ~mask[w];
  for (int a = 0; a < np; a++)
    for (int b = a + 1; b < np; b++) {
      const u64 *pl = PAIRLINE[pts[a]][pts[b]];
      for (int w = 0; w < W; w++) cand[w] &= ~pl[w];
    }
  if ((cand[0] | cand[1] | cand[2]) == 0) MAXCNT[np]++;
  for (int p = minp; p < N; p++) {
    if (!(cand[p / 64] & (1ULL << (p % 64)))) continue;
    mask[p / 64] |= 1ULL << (p % 64);
    dfs(mask, p + 1);
    mask[p / 64] &= ~(1ULL << (p % 64));
  }
}
int main(int argc, char **argv) {
  if (argc < 3) { fprintf(stderr, "usage: %s q F0,F1,F2\n", argv[0]); return 1; }
  int q = atoi(argv[1]);
  int F[3];
  if (sscanf(argv[2], "%d,%d,%d", &F[0], &F[1], &F[2]) != 3) { fprintf(stderr, "bad F\n"); return 1; }
  for (int i = 0; i < 3; i++) for (int j = i + 1; j < 3; j++) if (F[i] > F[j]) { int t = F[i]; F[i] = F[j]; F[j] = t; }
  build_board(q);
  u64 mask[W] = {0, 0, 0};
  for (int i = 0; i < 3; i++) mask[F[i] / 64] |= 1ULL << (F[i] % 64);
  dfs(mask, 0);
  printf("q=%d F=%d,%d,%d maximal:", q, F[0], F[1], F[2]);
  for (int k = 0; k < 32; k++) if (MAXCNT[k]) printf(" %d:%lld", k, MAXCNT[k]);
  printf("\n");
  return 0;
}
