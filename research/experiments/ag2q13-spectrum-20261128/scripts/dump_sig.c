// Cone DP over a triangle F in AG(2,q), s=2 cap game. 192-bit (3x u64) mask
// version for q=13 (169 points). Same algorithm/output shape as the published
// cone_analysis.c (K1388 kit, u128) extended to 3 mask words.
// Usage: cone192 <q> <F0,F1,F2> <out.json>   (q in {5,7,9,11,13})
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef uint64_t u64;
typedef uint32_t u32;
typedef uint8_t u8;

#define W 3
#define NMAX 170
#define MAXCON 16000000
#define HBITS 24
#define HSIZE (1u << HBITS)

static int Q, N;
static int ADD[16][16], MUL[16][16], NEG[16];
static u64 PAIRLINE[NMAX][NMAX][W];
static u64 FULL[W];
static u64 (*MASKS)[W];
static u32 *HVAL; // 0xFFFFFFFF = empty
static u8 *G;
static u32 *MM;
static u8 *MAXI;
static int NPOS = 0;

static inline u64 mix64(u64 x) {
  x ^= x >> 30; x *= 0xbf58476d1ce4e5b9ULL;
  x ^= x >> 27; x *= 0x94d049bb133111ebULL;
  x ^= x >> 31; return x;
}
static inline u32 hmask(const u64 *m) {
  return (u32)(mix64(m[0] + 0x9e3779b9ULL) ^ mix64(m[1] + 0x85ebca6bULL) ^
               mix64(m[2] + 0xc2b2ae35ULL)) & (HSIZE - 1);
}
static int hfind(const u64 *m) {
  u32 h = hmask(m);
  while (HVAL[h] != 0xFFFFFFFFu) {
    u32 v = HVAL[h];
    if (MASKS[v][0] == m[0] && MASKS[v][1] == m[1] && MASKS[v][2] == m[2])
      return (int)v;
    h = (h + 1) & (HSIZE - 1);
  }
  return -1;
}
static int hinsert(const u64 *m, int v) {
  u32 h = hmask(m);
  while (HVAL[h] != 0xFFFFFFFFu) {
    u32 e = HVAL[h];
    if (MASKS[e][0] == m[0] && MASKS[e][1] == m[1] && MASKS[e][2] == m[2])
      return (int)e;
    h = (h + 1) & (HSIZE - 1);
  }
  HVAL[h] = (u32)v;
  return v;
}
static inline int pcnt(const u64 *m) {
  return __builtin_popcountll(m[0]) + __builtin_popcountll(m[1]) +
         __builtin_popcountll(m[2]);
}
static inline int getbit(const u64 *m, int i) { return (int)((m[i / 64] >> (i % 64)) & 1); }

static void build_board(int q) {
  Q = q; N = q * q;
  if (q == 9) {
    for (int e1 = 0; e1 < 9; e1++) for (int e2 = 0; e2 < 9; e2++) {
      int a1 = e1 / 3, b1 = e1 % 3, a2 = e2 / 3, b2 = e2 % 3;
      ADD[e1][e2] = ((a1 + a2) % 3) * 3 + (b1 + b2) % 3;
      MUL[e1][e2] = ((a1 * a2 + 2 * b1 * b2) % 3) * 3 + (a1 * b2 + a2 * b1) % 3;
    }
    for (int e = 0; e < 9; e++)
      NEG[e] = ((3 - e / 3) % 3) * 3 + (3 - e % 3) % 3;
  } else {
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) {
      ADD[a][b] = (a + b) % q;
      MUL[a][b] = (a * b) % q;
    }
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
        int idx = X * Q + Y;
        m[idx / 64] |= 1ULL << (idx % 64);
      }
      m[i / 64] &= ~(1ULL << (i % 64));
      m[j / 64] &= ~(1ULL << (j % 64));
      for (int w = 0; w < W; w++) { PAIRLINE[i][j][w] = m[w]; PAIRLINE[j][i][w] = m[w]; }
    }
  }
  for (int i = 0; i < N; i++) FULL[i / 64] |= 1ULL << (i % 64);
}

// memo-closure DFS over ALL addable points (matches published enumeration)
static void dfs(u64 *mask) {
  if (NPOS >= MAXCON) { fprintf(stderr, "MAXCON exceeded\n"); exit(1); }
  if (hfind(mask) >= 0) return;
  u64 *mp = MASKS[NPOS];
  for (int w = 0; w < W; w++) mp[w] = mask[w];
  hinsert(mp, NPOS);
  NPOS++;
  int pts[64], np = 0;
  for (int p = 0; p < N; p++) if (getbit(mp, p)) pts[np++] = p;
  u64 cand[W];
  for (int w = 0; w < W; w++) cand[w] = FULL[w] & ~mp[w];
  for (int a = 0; a < np; a++)
    for (int b = a + 1; b < np; b++) {
      const u64 *pl = PAIRLINE[pts[a]][pts[b]];
      for (int w = 0; w < W; w++) cand[w] &= ~pl[w];
    }
  for (int p = 0; p < N; p++) {
    if (!(cand[p / 64] & (1ULL << (p % 64)))) continue;
    mask[p / 64] |= 1ULL << (p % 64);
    dfs(mask);
    mask[p / 64] &= ~(1ULL << (p % 64));
  }
}

static int cmp_pc_desc(const void *pa, const void *pb) {
  int a = *(const int *)pa, b = *(const int *)pb;
  int d = pcnt(MASKS[b]) - pcnt(MASKS[a]);
  return d ? d : (a < b ? -1 : a > b);
}
static int cmp_u64(const void *pa, const void *pb) {
  u64 a = *(const u64 *)pa, b = *(const u64 *)pb;
  return a < b ? -1 : a > b ? 1 : 0;
}

int main(int argc, char **argv) {
  if (argc < 4) { fprintf(stderr, "usage: %s q F0,F1,F2 out.json\n", argv[0]); return 1; }
  int q = atoi(argv[1]);
  int F[3];
  if (sscanf(argv[2], "%d,%d,%d", &F[0], &F[1], &F[2]) != 3) { fprintf(stderr, "bad F\n"); return 1; }
  for (int i = 0; i < 3; i++) for (int j = i + 1; j < 3; j++) if (F[i] > F[j]) { int t = F[i]; F[i] = F[j]; F[j] = t; }
  if (q != 5 && q != 7 && q != 9 && q != 11 && q != 13) { fprintf(stderr, "bad q\n"); return 1; }
  build_board(q);
  if (getbit(PAIRLINE[F[0]][F[1]], F[2])) { fprintf(stderr, "F is collinear\n"); return 1; }

  MASKS = malloc(sizeof(u64) * W * MAXCON);
  HVAL = malloc(sizeof(u32) * HSIZE);
  memset(HVAL, 0xFF, sizeof(u32) * HSIZE);
  G = malloc(MAXCON); MM = malloc(sizeof(u32) * MAXCON); MAXI = malloc(MAXCON);
  if (!MASKS || !HVAL || !G || !MM || !MAXI) { fprintf(stderr, "OOM\n"); return 1; }

  u64 mask[W] = {0, 0, 0};
  for (int i = 0; i < 3; i++) mask[F[i] / 64] |= 1ULL << (F[i] % 64);
  dfs(mask);

  int *order = malloc(sizeof(int) * NPOS);
  for (int i = 0; i < NPOS; i++) order[i] = i;
  qsort(order, NPOS, sizeof(int), cmp_pc_desc);

  for (int oi = 0; oi < NPOS; oi++) {
    int i = order[oi];
    u64 *mp = MASKS[i];
    int pts[64], np = 0;
    for (int p = 0; p < N; p++) if (getbit(mp, p)) pts[np++] = p;
    u64 cand[W];
    for (int w = 0; w < W; w++) cand[w] = FULL[w] & ~mp[w];
    for (int a = 0; a < np; a++)
      for (int b = a + 1; b < np; b++) {
        const u64 *pl = PAIRLINE[pts[a]][pts[b]];
        for (int w = 0; w < W; w++) cand[w] &= ~pl[w];
      }
    if ((cand[0] | cand[1] | cand[2]) == 0) {
      G[i] = 0; MM[i] = 1u << np; MAXI[i] = 1;
    } else {
      int seen[16], ns = 0;
      u32 m = 0;
      for (int p = 0; p < N; p++) {
        if (!(cand[p / 64] & (1ULL << (p % 64)))) continue;
        u64 chm[W];
        for (int w = 0; w < W; w++) chm[w] = mp[w];
        chm[p / 64] |= 1ULL << (p % 64);
        int ch = hfind(chm);
        if (ch < 0) { fprintf(stderr, "child not found!\n"); return 1; }
        int g = G[ch];
        int found = 0;
        for (int s = 0; s < ns; s++) if (seen[s] == g) found = 1;
        if (!found) seen[ns++] = g;
        m |= MM[ch];
      }
      int g = 0;
      for (;;) {
        int found = 0;
        for (int s = 0; s < ns; s++) if (seen[s] == g) found = 1;
        if (!found) break;
        g++;
      }
      G[i] = (u8)g; MM[i] = m; MAXI[i] = 0;
  }
}

  // dump mode: positions in signature class k=7, M={9,10,11} exactly.
  FILE *f = fopen(argv[3], "w");
  for (int i = 0; i < NPOS; i++) {
    if (MAXI[i]) continue;
    u64 *mp = MASKS[i];
    int np = 0, pts[64];
    for (int p = 0; p < N; p++) if (getbit(mp, p)) pts[np++] = p;
    if (np != 7) continue;
    u32 mm = MM[i];
    u32 want = (1u << 9) | (1u << 10) | (1u << 11);
    if (mm != want) continue;
    u64 cand[W];
    for (int w = 0; w < W; w++) cand[w] = FULL[w] & ~mp[w];
    for (int a = 0; a < np; a++)
      for (int b = a + 1; b < np; b++) {
        const u64 *pl = PAIRLINE[pts[a]][pts[b]];
        for (int w = 0; w < W; w++) cand[w] &= ~pl[w];
      }
    fprintf(f, "P %llx %llx %llx %d\n", (unsigned long long)mp[0],
            (unsigned long long)mp[1], (unsigned long long)mp[2], (int)G[i]);
    for (int p = 0; p < N; p++) {
      if (!(cand[p / 64] & (1ULL << (p % 64)))) continue;
      u64 chm[W];
      for (int w = 0; w < W; w++) chm[w] = mp[w];
      chm[p / 64] |= 1ULL << (p % 64);
      int ch = hfind(chm);
      if (ch < 0) { fprintf(stderr, "child not found!\n"); return 1; }
      fprintf(f, "C %d %d %x %d\n", p, (int)G[ch], MM[ch], pcnt(MASKS[ch]));
    }
  }
  fclose(f);
  printf("dump done\n");
  return 0;
}
