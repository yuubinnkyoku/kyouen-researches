/*
 * burnside_orbits.c — Burnside の補題による AΓL(2,8) 軌道数の独立計算（wave 2）。
 *
 * 実験: research/experiments/ag2q-methodology-20261129/
 *
 * 主張: 層 k の s-安全集合の AΓL(2,8) 軌道数 = (Σ_g fix_{s,k}(g)) / |AΓL(2,8)|。
 *   g の不変集合 = g のサイクルの和集合。fix(g) は「サイクルを項とする
 *   census 型 DFS（直線ごとの点数が s を超えたら刈る）」で全数する。
 *   恒等元は除外し、fix(e,k) = L(k) を既知 census 値（argv で注入）で代用する。
 *
 * この値は orbit_decomp.c（生成元画像の union-find による軌道分解）と
 *   完全に独立の算法で、両者の一致が軌道分類の相互検証になる。
 *
 * 使い方: burnside_orbits <board.txt> <s> <kmax> <threads> <L0,L1,...,Lkmax>
 * 出力: ELEMS / GL_ORDER / FIX k / ORBITS k / DIVISIBILITY_BAD
 *
 * ビルド: gcc -O2 -o burnside_orbits burnside_orbits.c
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <pthread.h>
#include <stdatomic.h>

#include "ag2q8_common.h"

static int s_cap, kmax;
static long long g_Llist[64];

typedef struct {
    int ncyc;
    int rep[64];         /* サイクル代表点 */
    int len[64];         /* サイクル長（≤ 63: GL(2,8) の固有値は GF(64)* で位数 ≤ 63） */
    int members[64][64]; /* サイクルの点列 */
} Cyc;

/* サイクルの部分和集合を恰度 1 回ずつ（葉で）数える DFS。
 * cnt は 72 直線の点数（s 超過で刈る）。size + L > kmax の include 枝は
 * それより深い和集合もすべて層超過なので丸ごと刈ってよい。 */
static void cyc_dfs(const Cyc *cy, int idx, int size, int *cnt, long long *fix) {
    if (idx == cy->ncyc) {
        if (size <= kmax) fix[size]++;
        return;
    }
    /* exclude */
    cyc_dfs(cy, idx + 1, size, cnt, fix);
    /* include（刈り込みつつ点を追加） */
    int L = cy->len[idx];
    if (size + L > kmax) return;
    const int *mem = cy->members[idx];
    int added_lines[LINES_PER_PT * 64], nadded = 0;
    int ok = 1;
    for (int i = 0; i < L && ok; i++) {
        int q = mem[i];
        for (int j = 0; j < LINES_PER_PT; j++) {
            int c = pt_lines[9 * q + j];
            added_lines[nadded++] = c;
            if (++cnt[c] > s_cap) { ok = 0; }
        }
    }
    if (ok) cyc_dfs(cy, idx + 1, size + L, cnt, fix);
    for (int i = 0; i < nadded; i++) cnt[added_lines[i]]--;
}

typedef struct {
    long long fix[64];
    long long elems;
} ThOut;

static ThOut g_out[16];
static atomic_int g_lin_idx;
static int g_nthreads;

static void *worker(void *arg) {
    int tid = *(int *)arg;
    ThOut *out = &g_out[tid];
    memset(out, 0, sizeof(ThOut));
    int cnt[NL8];
    unsigned char perm[NV8];
    for (;;) {
        int a = atomic_fetch_add(&g_lin_idx, 1);
        if (a >= 4096) break;   /* 8^4 = 4096 個の 2×2 行列（det ≠ 0 が 3528 個） */
        int m11 = a & 7, m12 = (a >> 3) & 7, m21 = (a >> 6) & 7, m22 = (a >> 9) & 7;
        if (GF8_ADD(GF8_MUL(m11, m22), GF8_MUL(m12, m21)) == 0) continue; /* det = 0 */
        for (int tx = 0; tx < 8; tx++)
            for (int ty = 0; ty < 8; ty++)
                for (int phi = 0; phi < 3; phi++) {
                    u64 g = aelem_pack(m11, m12, m21, m22, tx, ty, phi);
                    if (g == aelem_identity()) continue; /* 恒等は L(k) で注入 */
                    aelem_perm(g, perm);
                    /* サイクル分解 */
                    Cyc cy;
                    memset(&cy, 0, sizeof(Cyc));
                    unsigned char seen[NV8] = {0};
                    for (int p = 0; p < NV8; p++) {
                        if (seen[p]) continue;
                        int L = 0, q = p;
                        do {
                            cy.members[cy.ncyc][L] = q;
                            L++;
                            seen[q] = 1;
                            q = perm[q];
                        } while (q != p);
                        cy.rep[cy.ncyc] = p;
                        cy.len[cy.ncyc] = L;
                        cy.ncyc++;
                    }
                    memset(cnt, 0, sizeof(cnt));
                    cyc_dfs(&cy, 0, 0, cnt, out->fix);
                    out->elems++;
                }
    }
    return NULL;
}

int main(int argc, char **argv) {
    if (argc < 6) {
        fprintf(stderr, "usage: %s board.txt s kmax threads L0,L1,...,Lkmax\n", argv[0]);
        return 2;
    }
    s_cap = atoi(argv[2]);
    kmax = atoi(argv[3]);
    g_nthreads = atoi(argv[4]);
    if (g_nthreads < 1 || g_nthreads > 16) { fprintf(stderr, "bad threads\n"); return 2; }
    if (s_cap < 2 || s_cap > 4 || kmax < 1 || kmax > 40) { fprintf(stderr, "bad s/kmax\n"); return 2; }
    /* L リスト */
    {
        const char *p = argv[5];
        int k = 0;
        char buf[64];
        while (*p && k < kmax + 1) {
            int i = 0;
            while (*p && *p != ',') buf[i++] = *p++;
            if (*p == ',') p++;
            buf[i] = 0;
            g_Llist[k++] = strtoll(buf, NULL, 10);
        }
        if (k != kmax + 1) { fprintf(stderr, "L list must have kmax+1 entries\n"); return 2; }
    }

    gf8_init();
    gf8_phi_init();
    ag2q8_build_lines();
    if (!ag2q8_check_board_file(argv[1])) {
        fprintf(stderr, "board mismatch with GF(8) direct construction\n");
        return 1;
    }
    ag2q8_build_pt_lines();

    atomic_store(&g_lin_idx, 0);
    clock_t t0 = clock();
    pthread_t th[16];
    static int tids[16];
    for (int i = 0; i < g_nthreads; i++) {
        tids[i] = i;
        pthread_create(&th[i], NULL, worker, &tids[i]);
    }
    for (int i = 0; i < g_nthreads; i++) pthread_join(th[i], NULL);
    double secs = (double)(clock() - t0) / CLOCKS_PER_SEC;

    long long fix[64] = {0};
    long long elems = 0;
    for (int i = 0; i < g_nthreads; i++) {
        for (int k = 0; k <= kmax; k++) fix[k] += g_out[i].fix[k];
        elems += g_out[i].elems;
    }

    printf("BOARD %s s=%d kmax=%d\n", argv[1], s_cap, kmax);
    printf("GL_ORDER_CHECK %s\n", elems == AGAMMA_ORDER - 1 ? "OK(677375_nonidentity)" : "FAIL");
    int div_bad = 0;
    for (int k = 0; k <= kmax; k++) {
        long long total = fix[k] + g_Llist[k];
        long long orbits = total / AGAMMA_ORDER;
        long long rem = total % AGAMMA_ORDER;
        if (rem != 0) div_bad++;
        printf("FIX %d %lld\n", k, total);
        printf("ORBITS %d %lld%s\n", k, orbits, rem ? " NOT_INTEGER" : "");
    }
    printf("DIVISIBILITY_BAD %d\n", div_bad);
    printf("SECONDS %.3f\n", secs);
    return 0;
}
