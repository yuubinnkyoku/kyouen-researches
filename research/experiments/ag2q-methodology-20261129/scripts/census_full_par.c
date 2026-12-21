/*
 * census_full_par.c — s=3 安全集合の全深さ（maxsize なし）並列 census（wave 2）。
 *
 * 実験: research/experiments/ag2q-methodology-20261129/
 * 目的: AG(2,8) s=3 の全層 L(k)・EDGES(k)・極大集合のサイズ別本数を exact に確定する。
 *       極大サイズのパリティ一様性が確定すれば K1298 により
 *       G(S) = (p − |S|) mod 2 が全局面で確定（s=3 の完全解判定）。
 *
 * 手法: census_s.c（wave 1, 検証済み）と同じ DFS（増分ブロッキング・canonical 増加順）を、
 *       タスク = 最初の 2 点 (p1 < p2) の 2016 個に分割して pthread 並列化。
 *       各スレッドの作業状態（cnt/blk/used/freep/層別集計）は 1 つの構造体にまとめ、
 *       スレッド間でキャッシュラインを共有しないよう 4096B アラインで独立確保
 *       （false sharing 防止。層 0-1 は main で前処理し、層 ≥ 2 をタスク並列する。
 *       集合は「最小 2 点の接頭辞」で分類されるので全集合が恰度 1 タスクに入る）。
 *
 * 出力: census_s.c と同じ形式（BOARD/SIZE/MAXIMAL/EDGES/TOTAL/TERMINAL/
 *       EDGES_TOTAL/SECONDS）＋ THREADS/NODES 行。進捗（node rate）は stderr。
 *
 * 使い方: census_full_par <board.txt> <s> [maxsize] [threads]
 *   maxsize 指定時は census_s.c と同じ部分列挙（検証モード）。
 *
 * ビルド: gcc -O2 -o census_full_par census_full_par.c
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <pthread.h>
#include <stdatomic.h>
#include <malloc.h>

#include "ag2q8_common.h"

#define MAXK 64
#define NTASK (NV8 * (NV8 - 1) / 2)   /* 2016 */

static int v, b, s_cap, maxsize;

typedef struct {
    long long Lc[MAXK + 1], mc[MAXK + 1], ed[MAXK + 1];
    long long nodes;
    long long freep;
    int cnt[NL8];
    int blk[NV8];
    char used[NV8];
    char pad[64];   /* 構造体全体を 4096B アライン独立確保するので滑ッドは最小限 */
} ThreadState;

/* スレッド状態は 16KB ストライドのアリーナに置く（false sharing 防止） */
#define ST_STRIDE 16384
static char *g_arena;
static ThreadState *st_for(int t) {
    return (ThreadState *)(g_arena + (size_t)t * ST_STRIDE);
}
static int g_nthreads;
static atomic_int g_task_idx;
static atomic_ullong g_nodes_done;
static clock_t g_t0;

static void add_point(ThreadState *st, int p) {
    st->used[p] = 1;
    st->freep--;
    for (int i = 0; i < LINES_PER_PT; i++) {
        int c = pt_lines[9 * p + i];
        if (++st->cnt[c] == s_cap) {
            for (int u = 0; u < 8; u++) {
                int q = line_pts[c][u];
                if (!st->used[q] && st->blk[q]++ == 0) st->freep--;
            }
        }
    }
}

static void remove_point(ThreadState *st, int p) {
    for (int i = 0; i < LINES_PER_PT; i++) {
        int c = pt_lines[9 * p + i];
        if (st->cnt[c] == s_cap) {
            for (int u = 0; u < 8; u++) {
                int q = line_pts[c][u];
                if (!st->used[q] && --st->blk[q] == 0) st->freep++;
            }
        }
        st->cnt[c]--;
    }
    st->used[p] = 0;
    if (st->blk[p] == 0) st->freep++;
}

/* census_s.c の dfs と同一論理（ThreadState 版） */
static void dfs(ThreadState *st, int size, int last) {
    st->Lc[size]++;
    if (st->freep == 0) st->mc[size]++;
    st->ed[size] += st->freep;
    st->nodes++;
    if (size >= maxsize) return;
    for (int p = last + 1; p < v; p++) {
        if (st->used[p] || st->blk[p] > 0) continue;
        add_point(st, p);
        dfs(st, size + 1, p);
        remove_point(st, p);
    }
}

static void *worker(void *arg) {
    ThreadState *st = *(ThreadState **)arg;
    memset(st->Lc, 0, sizeof(st->Lc));
    memset(st->mc, 0, sizeof(st->mc));
    memset(st->ed, 0, sizeof(st->ed));
    st->nodes = 0;
    for (;;) {
        int task = atomic_fetch_add(&g_task_idx, 1);
        if (task >= NTASK) break;
        int p1 = -1, rem = task, p2;
        for (p2 = 1; p2 < v; p2++) {
            if (rem < p2) { p1 = rem; break; }
            rem -= p2;
        }
        if (p1 < 0) break;
        memset(st->cnt, 0, sizeof(st->cnt));
        memset(st->blk, 0, sizeof(st->blk));
        memset(st->used, 0, sizeof(st->used));
        st->freep = v;
        long long n0 = st->nodes;
        add_point(st, p1);
        add_point(st, p2);
        dfs(st, 2, p2);
        atomic_fetch_add(&g_nodes_done, (unsigned long long)(st->nodes - n0));
    }
    return NULL;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "usage: %s board.txt s [maxsize] [threads]\n", argv[0]);
        return 2;
    }
    const char *board_path = argv[1];
    s_cap = atoi(argv[2]);
    maxsize = (argc > 3) ? atoi(argv[3]) : MAXK;
    g_nthreads = (argc > 4) ? atoi(argv[4]) : 4;
    if (g_nthreads < 1 || g_nthreads > 16) { fprintf(stderr, "bad threads\n"); return 2; }
    if (maxsize < 0 || maxsize > MAXK) { fprintf(stderr, "bad maxsize\n"); return 2; }

    gf8_init();
    gf8_phi_init();
    ag2q8_build_lines();
    if (!ag2q8_check_board_file(board_path)) {
        fprintf(stderr, "board mismatch with GF(8) direct construction\n");
        return 1;
    }
    ag2q8_build_pt_lines();
    v = NV8; b = NL8;

    g_arena = calloc((size_t)g_nthreads, ST_STRIDE);
    if (!g_arena) { fprintf(stderr, "alloc failed\n"); return 1; }

    /* 層 0-1（直列・スレッド 0 の状態を使用。値は先にローカルへ退避） */
    ThreadState *base = st_for(0);
    base->freep = v;
    long long b_L0 = 1, b_E0 = base->freep;
    long long b_L1 = 0, b_E1 = 0, b_M1 = 0;
    for (int p = 0; p < v; p++) {
        add_point(base, p);
        b_L1++;
        if (base->freep == 0) b_M1++;
        b_E1 += base->freep;
        remove_point(base, p);
    }
    long long base_nodes = 1 + v;

    atomic_store(&g_task_idx, 0);
    atomic_store(&g_nodes_done, 0);
    g_t0 = clock();

    pthread_t th[16];
    static ThreadState *stargs[16];
    for (int i = 0; i < g_nthreads; i++) {
        stargs[i] = st_for(i);
        if (pthread_create(&th[i], NULL, worker, &stargs[i]) != 0) {
            fprintf(stderr, "pthread_create failed\n"); return 1;
        }
    }

    /* 進捗モニタ（stderr・120 秒ごとに node rate） */
    unsigned long long last_nodes = 0;
    time_t last_rep = time(NULL);
    while (atomic_load(&g_task_idx) < NTASK) {
        if (time(NULL) - last_rep >= 120) {
            unsigned long long now_nodes = atomic_load(&g_nodes_done);
            double secs = (double)(clock() - g_t0) / CLOCKS_PER_SEC;
            fprintf(stderr, "PROGRESS tasks=%d/%d nodes=%llu rate=%.2fM/s secs=%.0f\n",
                    atomic_load(&g_task_idx), NTASK, now_nodes,
                    (double)(now_nodes - last_nodes) / 120.0 / 1e6, secs);
            fflush(stderr);
            last_nodes = now_nodes;
            last_rep = time(NULL);
        }
        struct timespec ts = {0, 200 * 1000 * 1000};
        nanosleep(&ts, NULL);
    }
    for (int i = 0; i < g_nthreads; i++) pthread_join(th[i], NULL);

    double secs = (double)(clock() - g_t0) / CLOCKS_PER_SEC;

    /* 集計（層 0-1 は退避値、層 ≥ 2 は全スレッドの合計） */
    long long Lc[MAXK + 1] = {0}, mc[MAXK + 1] = {0}, ed[MAXK + 1] = {0};
    long long nodes = base_nodes;
    Lc[0] = b_L0; ed[0] = b_E0;
    Lc[1] = b_L1; ed[1] = b_E1; mc[1] = b_M1;
    for (int t = 0; t < g_nthreads; t++) {
        ThreadState *st = st_for(t);
        for (int k = 2; k <= maxsize && k <= MAXK; k++) {
            Lc[k] += st->Lc[k];
            mc[k] += st->mc[k];
            ed[k] += st->ed[k];
        }
        nodes += st->nodes;
    }
    int maxk_layer = 0;
    for (int k = 0; k <= maxsize && k <= MAXK; k++)
        if (Lc[k] || mc[k] || ed[k]) maxk_layer = k;

    long long total = 0, term = 0, totaledge = 0;
    printf("BOARD %d %d s=%d maxsize=%d\n", v, b, s_cap, maxsize);
    for (int k = 0; k <= maxk_layer; k++) {
        printf("SIZE %d %lld\n", k, Lc[k]);
        printf("MAXIMAL %d %lld\n", k, mc[k]);
        printf("EDGES %d %lld\n", k, ed[k]);
        total += Lc[k];
        term += mc[k];
        totaledge += ed[k];
    }
    printf("TOTAL %lld\n", total);
    printf("TERMINAL %lld\n", term);
    printf("EDGES_TOTAL %lld\n", totaledge);
    printf("THREADS %d\n", g_nthreads);
    printf("NODES %lld\n", nodes);
    printf("SECONDS %.3f\n", secs);
    return 0;
}
