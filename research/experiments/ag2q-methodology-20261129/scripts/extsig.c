/*
 * extsig.c — K1338 型「極大拡大による層構造分類」の AG(2,8) 版。
 *
 * 各安全集合 S に対して
 *   E(S) = { m : S を含む極大安全集合のサイズが m }
 * （極大拡大のサイズ集合）を計算し、サイズ k × E(S) の分類表を出す。
 * AG(2,7) の K1338 では 6-cap を極大拡大のパリティで分類し Grundy を同定した。
 * AG(2,8) s=2 では極大サイズが 6/8/10 と 3 種あるがすべて偶数なので
 * Grundy は |S| mod 2（K1298）で E(S) によらないはずであり、
 * 本表は「Grundy が E(S) によらずサイズの偶奇で決まる」ことの構造的裏付けと、
 * 層ごとの拡大構造（6 のみに拡大 / 8 のみ / 10 のみ / 混在）の計量を与える。
 *
 * 手法:
 *   Phase 1: DFS で全安全集合を列挙し mask をサイズ別バケットに保存。
 *            終局（free_cnt==0）の mask は極大リストに (mask, size) で保存。
 *   Phase 2: 全 mask のハッシュ表を作る。
 *   Phase 3: 各極大集合 M（サイズ m）の全部分集合 T に sig[T] |= bit(m)。
 *   Phase 4: バケットを走査し (k, sig) ごとの個数を出力。
 *
 * 自己検査: 極大集合の sig は自サイズの bit のみ（それより大きい極大集合を
 *   部分集合として含めば極大でなくなるため）。
 *
 * 使い方: extsig <board.txt> <s>
 * 出力: SIG k sig_hex count （sig_hex は bit m を「極大サイズ m を含む拡大あり」とする）
 *       と SIZE k total、検査結果。
 *
 * ビルド: gcc -O2 -o extsig extsig.c
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

static int v, b, s_cap;
static int *clen;
static int **cpts;
static int *adj_off, *adj;
static int *cnt, *blk;
static char *used;
static long long free_cnt;

/* バケット（サイズ別 mask 配列） */
static uint64_t *bucket[128];
static long long bcount[128], bcap[128];
/* 極大集合リスト */
static uint64_t *maxmask;
static int *maxsize_of;
static long long nmaximal, maxcap;

/* sig（極大拡大サイズの bit集合）: バケット並びに対応 */
static unsigned long long *sigarr;

/* ハッシュ表: mask -> バケット内 index（+1、0 は空） */
typedef struct {
    uint64_t *keys;
    unsigned int *vals;
    size_t cap;
} Map;

static void map_init(Map *m, size_t cap) {
    m->cap = cap;
    m->keys = calloc(cap, sizeof(uint64_t));
    m->vals = calloc(cap, sizeof(unsigned int));
}
static size_t hash64(uint64_t x) {
    x ^= x >> 33; x *= 0xff51afd7ed558ccdULL;
    x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL;
    x ^= x >> 33;
    return (size_t)x;
}
static void map_put(Map *m, uint64_t key, unsigned int val) {
    size_t h = hash64(key) & (m->cap - 1);
    while (m->vals[h] != 0 && m->keys[h] != key) h = (h + 1) & (m->cap - 1);
    if (m->vals[h] == 0) { m->keys[h] = key; m->vals[h] = val; }
}
static unsigned int map_get(Map *m, uint64_t key) {
    size_t h = hash64(key) & (m->cap - 1);
    while (m->vals[h] != 0) {
        if (m->keys[h] == key) return m->vals[h];
        h = (h + 1) & (m->cap - 1);
    }
    return 0;
}

static void push_mask(int size, uint64_t mask) {
    if (bcount[size] == bcap[size]) {
        bcap[size] = bcap[size] ? bcap[size] * 2 : 1024;
        bucket[size] = realloc(bucket[size], (size_t)bcap[size] * sizeof(uint64_t));
    }
    bucket[size][bcount[size]++] = mask;
}

static void add_point(int p) {
    used[p] = 1;
    free_cnt--;
    for (int t = adj_off[p]; t < adj_off[p + 1]; t++) {
        int c = adj[t];
        if (++cnt[c] == s_cap) {
            const int *cp = cpts[c];
            int len = clen[c];
            for (int u = 0; u < len; u++) {
                int q = cp[u];
                if (!used[q] && blk[q]++ == 0) free_cnt--;
            }
        }
    }
}
static void remove_point(int p) {
    for (int t = adj_off[p]; t < adj_off[p + 1]; t++) {
        int c = adj[t];
        if (cnt[c] == s_cap) {
            const int *cp = cpts[c];
            int len = clen[c];
            for (int u = 0; u < len; u++) {
                int q = cp[u];
                if (!used[q] && --blk[q] == 0) free_cnt++;
            }
        }
        cnt[c]--;
    }
    used[p] = 0;
    if (blk[p] == 0) free_cnt++;
}

static void dfs(int size, uint64_t mask, int last) {
    push_mask(size, mask);
    if (free_cnt == 0) {
        if (nmaximal == maxcap) {
            maxcap = maxcap ? maxcap * 2 : 4096;
            maxmask = realloc(maxmask, (size_t)maxcap * sizeof(uint64_t));
            maxsize_of = realloc(maxsize_of, (size_t)maxcap * sizeof(int));
        }
        maxmask[nmaximal] = mask;
        maxsize_of[nmaximal] = size;
        nmaximal++;
    }
    for (int p = last + 1; p < v; p++) {
        if (used[p] || blk[p] > 0) continue;
        add_point(p);
        dfs(size + 1, mask | (1ULL << p), p);
        remove_point(p);
    }
}

/* グローバル index = Σ_{k'<k} bcount[k'] + i */
static long long *prefix;

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s board.txt s\n", argv[0]); return 2; }
    FILE *f = fopen(argv[1], "r");
    if (!f) { perror("open board"); return 1; }
    if (fscanf(f, "%d %d", &v, &b) != 2) { fprintf(stderr, "bad header\n"); return 1; }
    s_cap = atoi(argv[2]);
    if (s_cap < 1) { fprintf(stderr, "bad s\n"); return 2; }
    if (v > 64) { fprintf(stderr, "v=%d exceeds 64-bit mask\n", v); return 1; }

    clen = malloc((size_t)b * sizeof(int));
    cpts = malloc((size_t)b * sizeof(int *));
    int *deg = calloc((size_t)v, sizeof(int));
    for (int c = 0; c < b; c++) {
        int len;
        if (fscanf(f, "%d", &len) != 1) { fprintf(stderr, "truncated\n"); return 1; }
        clen[c] = len;
        cpts[c] = malloc((size_t)len * sizeof(int));
        for (int j = 0; j < len; j++) {
            if (fscanf(f, "%d", &cpts[c][j]) != 1) { fprintf(stderr, "truncated\n"); return 1; }
            deg[cpts[c][j]]++;
        }
    }
    fclose(f);
    adj_off = malloc((size_t)(v + 1) * sizeof(int));
    adj_off[0] = 0;
    for (int p = 0; p < v; p++) adj_off[p + 1] = adj_off[p] + deg[p];
    adj = malloc((size_t)adj_off[v] * sizeof(int));
    int *fill = calloc((size_t)v, sizeof(int));
    for (int c = 0; c < b; c++)
        for (int j = 0; j < clen[c]; j++) {
            int p = cpts[c][j];
            adj[adj_off[p] + fill[p]++] = c;
        }
    free(fill);
    free(deg);
    cnt = calloc((size_t)b, sizeof(int));
    blk = calloc((size_t)v, sizeof(int));
    used = calloc((size_t)v, sizeof(char));
    free_cnt = v;

    clock_t t0 = clock();
    dfs(0, 0ULL, -1);
    double enum_secs = (double)(clock() - t0) / CLOCKS_PER_SEC;

    long long total = 0;
    int maxk = 0;
    for (int k = 0; k < 128; k++) {
        total += bcount[k];
        if (bcount[k]) maxk = k;
    }
    prefix = calloc((size_t)(maxk + 2), sizeof(long long));
    for (int k = 0; k <= maxk + 1; k++) prefix[k + 1] = prefix[k] + bcount[k];
    printf("BOARD %d %d s=%d\nPOINTS_TOTAL %lld\nMAXIMAL %lld\nENUM_SECONDS %.3f\n",
           v, b, s_cap, total, nmaximal, enum_secs);

    /* Phase 2: ハッシュ表 */
    size_t cap = 1;
    while (cap < (size_t)total * 2 + 16) cap <<= 1;
    Map map;
    map_init(&map, cap);
    sigarr = calloc((size_t)total, sizeof(unsigned long long));
    for (int k = 0; k <= maxk; k++)
        for (long long i = 0; i < bcount[k]; i++) {
            unsigned int idx = (unsigned int)(prefix[k] + i + 1);
            map_put(&map, bucket[k][i], idx);
        }
    /* 挿入漏れ検査 */
    if (map_get(&map, 0ULL) == 0) { fprintf(stderr, "empty cap missing\n"); return 1; }

    /* Phase 3: 極大集合の部分集合へ sig を OR */
    for (long long z = 0; z < nmaximal; z++) {
        uint64_t M = maxmask[z];
        int m = maxsize_of[z];
        unsigned long long bit = 1ULL << m;
        for (uint64_t t = M; ; t = (t - 1) & M) {
            unsigned int idx = map_get(&map, t);
            if (idx == 0) { fprintf(stderr, "submask not a cap?!\n"); return 1; }
            sigarr[idx - 1] |= bit;
            if (t == 0) break;
        }
    }

    /* 自己検査: 極大集合の sig は自サイズ bit のみ */
    long long sig_self_bad = 0;
    for (long long z = 0; z < nmaximal; z++) {
        unsigned int idx = map_get(&map, maxmask[z]);
        if (sigarr[idx - 1] != (1ULL << maxsize_of[z])) sig_self_bad++;
    }
    printf("MAXIMAL_SIG_SELF_BAD %lld\n", sig_self_bad);

    /* Phase 4: (k, sig) 集計。sig の動的リスト化 */
    /* sig の種類は少ない（極大サイズの組合せ）ので線形探索で圧縮する */
    unsigned long long *siglist = NULL;
    int nsig = 0, sigcap2 = 0;
    long long **sigcount = NULL; /* sigcount[s][k] */
    for (int k = 0; k <= maxk; k++) {
        for (long long i = 0; i < bcount[k]; i++) {
            unsigned long long sg = sigarr[prefix[k] + i];
            int s = -1;
            for (int t = 0; t < nsig; t++)
                if (siglist[t] == sg) { s = t; break; }
            if (s < 0) {
                if (nsig == sigcap2) {
                    sigcap2 = sigcap2 ? sigcap2 * 2 : 8;
                    siglist = realloc(siglist, (size_t)sigcap2 * sizeof(unsigned long long));
                    sigcount = realloc(sigcount, (size_t)sigcap2 * sizeof(long long *));
                    for (int t = nsig; t < sigcap2; t++) sigcount[t] = NULL;
                }
                s = nsig++;
                siglist[s] = sg;
                sigcount[s] = calloc((size_t)(maxk + 1), sizeof(long long));
            }
            sigcount[s][k]++;
        }
    }
    for (int s = 0; s < nsig; s++) {
        for (int k = 0; k <= maxk; k++)
            if (sigcount[s][k])
                printf("SIG k=%d sig=%llX count=%lld\n", k, siglist[s], sigcount[s][k]);
    }
    printf("DISTINCT_SIGS %d\n", nsig);
    printf("TOTAL_CHECK %lld\n", total);
    printf("SECONDS %.3f\n", (double)(clock() - t0) / CLOCKS_PER_SEC);
    return 0;
}
