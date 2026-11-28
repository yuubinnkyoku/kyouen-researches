/*
 * census_s.c — s-パラメータ共演ゲームの安全集合（safe set）の独立 census。
 *
 * 実験: research/experiments/ag2q-methodology-20261129/
 * 役割: pg2q7-cap-game-20261125/scripts/grundy_s.c とは別実装で
 *       (1) AG(2,8) s=2 の全 cap 列挙を再現検証し、
 *       (2) s=3 でサイズ上限付きの部分列挙（層別 exact count と分岐数の計測）により
 *           全局面列挙の実現可能性評価の材料を得る。
 *
 * 盤形式: 1 行目 "v b"、続く b 行 "len p1 ... plen"（design-kyouen-witt 系と同じ）。
 * 局面:   各曲線（ブロック）と高々 s 点で交わる点集合。手 = 1 点追加（安全性を保つ）。
 *
 * 手法: 増分ブロッキング付き DFS。曲線の stone 数が s に達した瞬間、その曲線の
 *       残り点を blk で禁止する。free_cnt = 現在打てる点数（= ゲームグラフでの
 *       合法手数）を O(1) 維持し、各節点で
 *         SIZE k count       層 k の安全集合数（canonical 増加順で各集合 1 回）
 *         MAXIMAL k count    free_cnt == 0 の終局局面数（切断があっても真の終局判定）
 *         EDGES k count      層 k から層 k+1 への（親から見た）合法手の総数
 *       を数える。
 *
 * 使い方: census_s <board.txt> <s> [maxsize]
 *   maxsize を指定すると層 maxsize までだけ列挙する（部分列挙モード）。
 *
 * ビルド: gcc -O2 -o census_s census_s.c
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

static int v, b, s_cap, maxsize;
static int *clen;
static int **cpts;
static int *adj_off, *adj;   /* 点 -> 曲線 の接続リスト */
static int *cnt;             /* 曲線ごとの現在の石数 */
static int *blk;             /* 点ごとの禁止（飽和曲線）数 */
static char *used;           /* 現在の集合に入っているか */
static long long free_cnt;   /* used でなく blk==0 の点数 = 合法手数 */
static long long *Lcnt, *maxcnt, *edges;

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

static void dfs(int size, int last) {
    Lcnt[size]++;
    if (free_cnt == 0) maxcnt[size]++;
    edges[size] += free_cnt;
    if (size >= maxsize) return;
    for (int p = last + 1; p < v; p++) {
        if (used[p] || blk[p] > 0) continue;
        add_point(p);
        dfs(size + 1, p);
        remove_point(p);
    }
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "usage: %s board.txt s [maxsize]\n", argv[0]);
        return 2;
    }
    FILE *f = fopen(argv[1], "r");
    if (!f) { perror("open board"); return 1; }
    if (fscanf(f, "%d %d", &v, &b) != 2) { fprintf(stderr, "bad header\n"); return 1; }
    s_cap = atoi(argv[2]);
    if (s_cap < 1) { fprintf(stderr, "bad s\n"); return 2; }
    maxsize = (argc > 3) ? atoi(argv[3]) : v;
    if (maxsize < 0 || maxsize > v) { fprintf(stderr, "bad maxsize\n"); return 2; }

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

    /* 各曲線の長さは s 以上あること（そうでないと初期化の意味が壊れる） */
    for (int c = 0; c < b; c++)
        if (clen[c] < s_cap) { fprintf(stderr, "curve %d shorter than s\n", c); return 1; }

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
    Lcnt = calloc((size_t)(maxsize + 1), sizeof(long long));
    maxcnt = calloc((size_t)(maxsize + 1), sizeof(long long));
    edges = calloc((size_t)(maxsize + 1), sizeof(long long));
    free_cnt = v;

    clock_t t0 = clock();
    dfs(0, -1);
    double secs = (double)(clock() - t0) / CLOCKS_PER_SEC;

    long long total = 0, term = 0, totaledge = 0;
    printf("BOARD %d %d s=%d maxsize=%d\n", v, b, s_cap, maxsize);
    for (int k = 0; k <= maxsize; k++) {
        printf("SIZE %d %lld\n", k, Lcnt[k]);
        printf("MAXIMAL %d %lld\n", k, maxcnt[k]);
        printf("EDGES %d %lld\n", k, edges[k]);
        total += Lcnt[k];
        term += maxcnt[k];
        totaledge += edges[k];
    }
    printf("TOTAL %lld\n", total);
    printf("TERMINAL %lld\n", term);
    printf("EDGES_TOTAL %lld\n", totaledge);
    printf("SECONDS %.3f\n", secs);
    return 0;
}
