// Cone DP over a triangle F in AG(2,q), s=2 cap game. u128 bitmask version.
// Same algorithm/output shape as cone_analysis.py. Compiled with zig cc (or any
// C compiler with unsigned __int128).
// Usage: cone_analysis <q> <F0,F1,F2> <out.json>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef unsigned __int128 u128;
typedef uint64_t u64;
typedef uint32_t u32;
typedef uint8_t u8;

static int Q, N;
static u8 GF_ADD[16][16], GF_MUL[16][16], GF_NEG[16];
static u128 PAIRLINE[128][128];
static u128 FULL;

#define MAXCON 8000000
#define HBITS 21
#define HSIZE (1u << HBITS)
static u128 HKEY[HSIZE];
static u32 HVAL[HSIZE];
static u8 HUSED[HSIZE];
static u128 MASKS[MAXCON];
static int NPOS = 0;
static u8 G[MAXCON];
static u32 MM[MAXCON];
static u8 MAXI[MAXCON];

static inline u64 lo64(u128 x) { return (u64)x; }
static inline u64 hi64(u128 x) { return (u64)(x >> 64); }
static inline u64 mix64(u64 x) {
  x ^= x >> 30; x *= 0xbf58476d1ce4e5b9ULL;
  x ^= x >> 27; x *= 0x94d049bb133111ebULL;
  x ^= x >> 31; return x;
}
static inline u32 hmask(u128 x) {
  return (u32)(mix64(lo64(x)) ^ mix64(hi64(x) + 0x9e3779b9ULL)) & (HSIZE - 1);
}
static int hfind(u128 x) {
  u32 h = hmask(x);
  while (HUSED[h]) {
    if (HKEY[h] == x) return (int)HVAL[h];
    h = (h + 1) & (HSIZE - 1);
  }
  return -1;
}
static int hinsert(u128 x, int v) {
  u32 h = hmask(x);
  while (HUSED[h]) {
    if (HKEY[h] == x) return (int)HVAL[h];
    h = (h + 1) & (HSIZE - 1);
  }
  HUSED[h] = 1; HKEY[h] = x; HVAL[h] = v;
  return v;
}
static inline int pcnt(u128 x) {
  return __builtin_popcountll(lo64(x)) + __builtin_popcountll(hi64(x));
}
static inline int getbit(u128 x, int i) { return (int)((x >> i) & 1); }

static void build_board(int q) {
  Q = q; N = q * q;
  if (q == 5 || q == 7 || q == 11) {
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) {
      GF_ADD[a][b] = (u8)((a + b) % q);
      GF_MUL[a][b] = (u8)((a * b) % q);
    }
    for (int a = 0; a < q; a++) GF_NEG[a] = (u8)((q - a) % q);
  } else if (q == 9) {
    // element e = 3*a + b represents a + b*i, i^2 = 2 (mod 3)
    for (int e1 = 0; e1 < 9; e1++) for (int e2 = 0; e2 < 9; e2++) {
      int a1 = e1 / 3, b1 = e1 % 3, a2 = e2 / 3, b2 = e2 % 3;
      GF_ADD[e1][e2] = (u8)(((a1 + a2) % 3) * 3 + (b1 + b2) % 3);
      GF_MUL[e1][e2] = (u8)(((a1 * a2 + 2 * b1 * b2) % 3) * 3 + (a1 * b2 + a2 * b1) % 3);
    }
    for (int e = 0; e < 9; e++) GF_NEG[e] = (u8)(((3 - e / 3) % 3) * 3 + (3 - e % 3) % 3);
  } else { fprintf(stderr, "bad q\n"); exit(1); }
  // point (X,Y) index X*q+Y; coordinates are GF(q) element indices
  for (int i = 0; i < N; i++) {
    int x1 = i / Q, y1 = i % Q;
    for (int j = i + 1; j < N; j++) {
      int x2 = j / Q, y2 = j % Q;
      int dx = GF_ADD[x2][GF_NEG[x1]], dy = GF_ADD[y2][GF_NEG[y1]];
      u128 m = 0;
      for (int t = 0; t < Q; t++) {
        int X = GF_ADD[GF_MUL[t][dx]][x1], Y = GF_ADD[GF_MUL[t][dy]][y1];
        m |= (u128)1 << (X * Q + Y);
      }
      m &= ~(((u128)1 << i) | ((u128)1 << j));
      PAIRLINE[i][j] = PAIRLINE[j][i] = m;
    }
  }
  FULL = N == 128 ? ~(u128)0 : (((u128)1 << N) - 1);
}

// memo-closure DFS: enumerate exactly the set of caps containing Fmask
// (recursing on ALL addable points, not just p > last, so positions whose
// smallest non-F point lies below max(F) are included too)
static void dfs(u128 mask, int depth) {
  if (NPOS >= MAXCON) { fprintf(stderr, "MAXCON exceeded\n"); exit(1); }
  if (hfind(mask) >= 0) return;
  MASKS[NPOS] = mask;
  hinsert(mask, NPOS);
  NPOS++;
  int pts[16], np = 0;
  for (int p = 0; p < N; p++) if (getbit(mask, p)) pts[np++] = p;
  u128 cand = FULL & ~mask;
  for (int a = 0; a < np; a++)
    for (int b = a + 1; b < np; b++)
      cand &= ~PAIRLINE[pts[a]][pts[b]];
  u128 c = cand;
  while (c) {
    int p = __builtin_ctzll(lo64(c) ? lo64(c) : hi64(c)) + (lo64(c) ? 0 : 64);
    c &= c - 1;
    dfs(mask | ((u128)1 << p), depth + 1);
  }
}

static int cmp_pc_desc(const void *pa, const void *pb) {
  int a = *(const int *)pa, b = *(const int *)pb;
  int d = pcnt(MASKS[b]) - pcnt(MASKS[a]);
  return d ? d : (a < b ? -1 : a > b);
}

static int cmp_u64_generic(const void *pa, const void *pb) {
  u64 a = *(const u64 *)pa, b = *(const u64 *)pb;
  return a < b ? -1 : a > b ? 1 : 0;
}

int main(int argc, char **argv) {
  if (argc < 4) { fprintf(stderr, "usage: %s q F0,F1,F2 out.json\n", argv[0]); return 1; }
  int q = atoi(argv[1]);
  int F[3];
  if (sscanf(argv[2], "%d,%d,%d", &F[0], &F[1], &F[2]) != 3) { fprintf(stderr, "bad F\n"); return 1; }
  // sort F
  for (int i = 0; i < 3; i++) for (int j = i + 1; j < 3; j++) if (F[i] > F[j]) { int t = F[i]; F[i] = F[j]; F[j] = t; }
  build_board(q);
  if (getbit(PAIRLINE[F[0]][F[1]], F[2])) { fprintf(stderr, "F is collinear\n"); return 1; }
  u128 Fmask = ((u128)1 << F[0]) | ((u128)1 << F[1]) | ((u128)1 << F[2]);
  dfs(Fmask, 3);

  int *order = malloc(sizeof(int) * NPOS);
  for (int i = 0; i < NPOS; i++) order[i] = i;
  qsort(order, NPOS, sizeof(int), cmp_pc_desc);

  for (int oi = 0; oi < NPOS; oi++) {
    int i = order[oi];
    u128 mask = MASKS[i];
    int pts[16], np = 0;
    for (int p = 0; p < N; p++) if (getbit(mask, p)) pts[np++] = p;
    u128 cand = FULL & ~mask;
    for (int a = 0; a < np; a++)
      for (int b = a + 1; b < np; b++)
        cand &= ~PAIRLINE[pts[a]][pts[b]];
    if (cand == 0) {
      G[i] = 0; MM[i] = 1u << np; MAXI[i] = 1;
    } else {
      int seen[16]; int ns = 0;
      u32 m = 0;
      u128 c = cand;
      while (c) {
        int p = __builtin_ctzll(lo64(c) ? lo64(c) : hi64(c)) + (lo64(c) ? 0 : 64);
        c &= c - 1;
        u128 chm = mask | ((u128)1 << p);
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

  // aggregates
  long long bykg[16][8]; memset(bykg, 0, sizeof(bykg));
  long long conemax[16]; memset(conemax, 0, sizeof(conemax));
  long long viol = 0; int maxg = 0;
  u64 *pk = malloc(sizeof(u64) * NPOS);
  for (int i = 0; i < NPOS; i++) {
    int k = pcnt(MASKS[i]);
    int g = G[i];
    bykg[k][g]++;
    if (g > maxg) maxg = g;
    u32 mm = MM[i];
    if (MAXI[i]) conemax[k]++;
    if (mm && (mm & (mm - 1)) == 0) {
      int t = __builtin_ctz(mm);
      if (g != ((t - k) % 2 + 2) % 2) viol++;
    }
    if (mm >= (1u << 24)) { fprintf(stderr, "Mmask overflow\n"); return 1; }
    pk[i] = ((u64)k << 27) | (u64)mm;      // signature id
    pk[i] = pk[i] * 8 + (u64)g;             // + G for counting
  }
  qsort(pk, NPOS, sizeof(u64), cmp_u64_generic);
  // write JSON
  FILE *f = fopen(argv[3], "w");
  fprintf(f, "{\"cone_maximal_counts\":{");
  int first = 1;
  for (int k = 0; k < 16; k++) if (conemax[k]) {
    fprintf(f, "%s\"%d\":%lld", first ? "" : ",", k, conemax[k]); first = 0;
  }
  fprintf(f, "},\"cone_size\":%d,\"impl\":\"c\",\"max_g\":%d,\"positions_by_k_g\":{", NPOS, maxg);
  first = 1;
  for (int k = 0; k < 16; k++) {
    int any = 0; for (int g = 0; g < 8; g++) if (bykg[k][g]) any = 1;
    if (!any) continue;
    fprintf(f, "%s\"%d\":{", first ? "" : ",", k); first = 0;
    int f2 = 1;
    for (int g = 0; g < 8; g++) if (bykg[k][g]) {
      fprintf(f, "%s\"%d\":%lld", f2 ? "" : ",", g, bykg[k][g]); f2 = 0;
    }
    fprintf(f, "}");
  }
  fprintf(f, "},\"signature_g\":{");
  first = 1;
  {
    long long i = 0;
    while (i < NPOS) {
      u64 id = pk[i] / 8;
      long long cnt[8]; memset(cnt, 0, sizeof(cnt));
      long long j = i;
      while (j < NPOS && pk[j] / 8 == id) { cnt[pk[j] % 8]++; j++; }
      int k = (int)(id >> 27); u32 mm = (u32)(id & ((1u << 27) - 1));
      fprintf(f, "%s\"%d|", first ? "" : ",", k);
      int b0 = 1;
      for (int t = 1; t < 32; t++) if (mm & (1u << t)) { fprintf(f, "%s%d", b0 ? "" : ".", t); b0 = 0; }
      fprintf(f, "\":{");
      int f2 = 1;
      for (int g = 0; g < 8; g++) if (cnt[g]) {
        fprintf(f, "%s\"%d\":%lld", f2 ? "" : ",", g, cnt[g]); f2 = 0;
      }
      fprintf(f, "}");
      first = 0;
      i = j;
    }
  }
  fprintf(f, "},\"uniform_parity_violations\":%lld", viol);
  // mixed signatures (lexicographic string order, matching py impl)
  fprintf(f, ",\"mixed_signatures\":[");
  {
    char keys[512][32]; int nk = 0;
    long long i = 0;
    while (i < NPOS) {
      u64 id = pk[i] / 8;
      int ngs = 0; long long cnt[8]; memset(cnt, 0, sizeof(cnt));
      long long j = i;
      while (j < NPOS && pk[j] / 8 == id) { if (cnt[pk[j] % 8]++ == 0) ngs++; j++; }
      if (ngs > 1) {
        int k = (int)(id >> 27); u32 mm = (u32)(id & ((1u << 27) - 1));
        char buf[32]; int pos = snprintf(buf, sizeof buf, "%d|", k);
        int b0 = 1;
        for (int t = 1; t < 32; t++) if (mm & (1u << t)) {
          pos += snprintf(buf + pos, sizeof buf - pos, "%s%d", b0 ? "" : ".", t); b0 = 0;
        }
        snprintf(keys[nk], 32, "%s", buf); nk++;
      }
      i = j;
    }
    qsort(keys, nk, 32, (int (*)(const void*, const void*))strcmp);
    first = 1;
    for (int t = 0; t < nk; t++) { fprintf(f, "%s\"%s\"", first ? "" : ",", keys[t]); first = 0; }
  }
  fprintf(f, "],\"F\":[%d,%d,%d],\"q\":%d}\n", F[0], F[1], F[2], q);
  fclose(f);
  printf("q=%d F=%d,%d,%d cone=%d maxg=%d viol=%lld\n", q, F[0], F[1], F[2], NPOS, maxg, viol);
  free(order); free(pk);
  return 0;
}
