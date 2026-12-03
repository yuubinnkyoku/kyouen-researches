/*
 * residual_grundy.c — 1 局面の「残余ゲーム」完全 DP による真の Grundy 値（wave 2）。
 *
 * 実験: research/experiments/ag2q-methodology-20261129/
 *
 * 背景: s=3 の全局面 DP はメモリ（層 8 ≈ 78GB）で不可能（wave 1 §5）。
 *   しかし「局面 S の Grundy」は S の上方向（超集合ポセット）だけで決まる
 *   （手は点の追加のみ）。そこで S を含む安全集合全体を拡大 DFS（追加点狭義増加順、
 *   各集合恰度 1 回）で列挙し、grundy_s.c と同じサイズ降順バケット DP で
 *   mex を計算すれば、S の**真の** Grundy がメモリ少量で出る。
 *   層 k の局面の超集合数は k が大きいほど急減する（層 9 ≈ 10^3-10^5、
 *   層 6 ≈ 10^7、層 5 ≈ 10^8）ので、上層ほど安い。
 *
 * 正当性: ゲームグラフは「S から到達可能な局面 = S の安全超集合」のみ。
 *   サイズ降順 mex は grundy_s.c Phase 2 と同一算法（ベンダーエンジン準拠）。
 *
 * 使い方:
 *   residual_grundy <board.txt> <s> one <k> <mask_hex>      （1 局面）
 *   residual_grundy <board.txt> <s> reps <k> <mask_hex...>  （複数局面）
 *   residual_grundy <board.txt> <s> sample <k> <n> <seed>   （一様サンプル n 局面）
 *
 * 出力: GRUNDY k mask_hex g nodes maxg と MODE / SECONDS。
 *
 * ビルド: gcc -O2 -o residual_grundy residual_grundy.c
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#include "ag2q8_common.h"

static int s_cap;
static int *cnt_, *blk_;
static char *used_;
static long long freep_;

static void add_point(int p) {
    used_[p] = 1;
    freep_--;
    for (int i = 0; i < LINES_PER_PT; i++) {
        int c = pt_lines[9 * p + i];
        if (++cnt_[c] == s_cap) {
            for (int u = 0; u < 8; u++) {
                int q = line_pts[c][u];
                if (!used_[q] && blk_[q]++ == 0) freep_--;
            }
        }
    }
}
static void remove_point(int p) {
    for (int i = 0; i < LINES_PER_PT; i++) {
        int c = pt_lines[9 * p + i];
        if (cnt_[c] == s_cap) {
            for (int u = 0; u < 8; u++) {
                int q = line_pts[c][u];
                if (!used_[q] && --blk_[q] == 0) freep_++;
            }
        }
        cnt_[c]--;
    }
    used_[p] = 0;
    if (blk_[p] == 0) freep_++;
}

static void build_state(uint64_t mask) {
    memset(cnt_, 0, NL8 * sizeof(int));
    memset(blk_, 0, NV8 * sizeof(int));
    memset(used_, 0, NV8);
    freep_ = NV8;
    uint64_t m = mask;
    while (m) {
        int p = __builtin_ctzll(m);
        m &= m - 1;
        add_point(p);
    }
}

/* 残余ポセット（S の安全超集合）の格納 */
#define MAXSIZE 40
static uint64_t *bk[MAXSIZE + 1];
static long long bk_n[MAXSIZE + 1], bk_cap[MAXSIZE + 1];

static void push_mask(int k, uint64_t m) {
    if (bk_n[k] == bk_cap[k]) {
        bk_cap[k] = bk_cap[k] ? bk_cap[k] * 2 : 4096;
        bk[k] = realloc(bk[k], (size_t)bk_cap[k] * sizeof(uint64_t));
    }
    bk[k][bk_n[k]++] = m;
}

static long long total_nodes;

static void enum_super(int size, uint64_t mask, int last) {
    push_mask(size, mask);
    total_nodes++;
    for (int p = last + 1; p < NV8; p++) {
        if (used_[p] || blk_[p] > 0) continue;
        add_point(p);
        enum_super(size + 1, mask | (1ULL << p), p);
        remove_point(p);
    }
}

/* hash: mask → index+1 */
static uint64_t *hkey;
static unsigned int *hval;
static size_t hcap;
static size_t hash64(uint64_t x) {
    x ^= x >> 33; x *= 0xff51afd7ed558ccdULL;
    x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL;
    x ^= x >> 33;
    return (size_t)x;
}
static void h_put(uint64_t key, unsigned int val) {
    size_t h = hash64(key) & (hcap - 1);
    while (hval[h] != 0 && hkey[h] != key) h = (h + 1) & (hcap - 1);
    if (hval[h] == 0) { hkey[h] = key; hval[h] = val; }
}
static unsigned int h_get(uint64_t key) {
    size_t h = hash64(key) & (hcap - 1);
    while (hval[h] != 0) {
        if (hkey[h] == key) return hval[h];
        h = (h + 1) & (hcap - 1);
    }
    return 0;
}

/* Grundy 値（mex 用のフラグ配列は呼び出しごとにクリアする小さな配列） */
static unsigned char *grundy;   /* 各局面の Grundy（< 64 を仮定） */
static unsigned char seen[64];

static int solve_root(uint64_t root_mask, int root_k) {
    memset(bk_n, 0, sizeof(bk_n));
    total_nodes = 0;
    build_state(root_mask);
    enum_super(root_k, root_mask, -1);
    /* root 自身も last=-1 から列挙される（追加点 0 個のパス） */
    long long nstates = 0;
    int maxk = 0;
    for (int k = 0; k <= MAXSIZE; k++) { nstates += bk_n[k]; if (bk_n[k]) maxk = k; }

    hcap = 1;
    while (hcap < (size_t)nstates * 2 + 16) hcap <<= 1;
    hkey = calloc(hcap, sizeof(uint64_t));
    hval = calloc(hcap, sizeof(unsigned int));
    grundy = malloc((size_t)nstates + 1);
    unsigned int idx = 1;
    for (int k = 0; k <= maxk; k++)
        for (long long i = 0; i < bk_n[k]; i++)
            h_put(bk[k][i], idx++);

    /* サイズ降順 mex。子 = T ∪ {p}（p は T で合法な任意の点）。
     * 各超集合は列挙済みなので hash で必ず見つかる。 */
    unsigned char mex_ok[64];
    for (int k = maxk; k >= root_k; k--) {
        for (long long i = 0; i < bk_n[k]; i++) {
            uint64_t m = bk[k][i];
            unsigned int gi = h_get(m);
            build_state(m);
            memset(mex_ok, 0, sizeof(mex_ok));
            if (freep_ == 0) {
                grundy[gi] = 0;   /* 終局 */
            } else {
                for (int p = 0; p < NV8; p++) {
                    if (used_[p] || blk_[p] > 0) continue;
                    unsigned int cj = h_get(m | (1ULL << p));
                    if (cj == 0) { fprintf(stderr, "child missing\n"); exit(1); }
                    mex_ok[grundy[cj]] = 1;
                }
                int g = 0;
                while (mex_ok[g]) g++;
                grundy[gi] = (unsigned char)g;
            }
        }
    }
    int root_g = grundy[h_get(root_mask)];
    /* 最大 G（残余ポセット内） */
    int maxg = 0;
    for (long long i = 0; i < nstates; i++)
        if (grundy[i + 1] > maxg) maxg = grundy[i + 1];
    printf("GRUNDY %d %llX %d nodes=%lld maxg=%d states=%lld\n",
           root_k, (unsigned long long)root_mask, root_g, total_nodes, maxg, nstates);
    free(hkey); free(hval); free(grundy);
    for (int k = 0; k <= MAXSIZE; k++) bk_n[k] = 0;   /* bucket は再利用（cap 保持） */
    return root_g;
}

/* xorshift128+（extsig_orbits_s3.c と同じ） */
static unsigned long long rs[4];
static unsigned long long rnd(void) {
    unsigned long long x = rs[0], y = rs[1];
    rs[0] = rs[1]; x ^= x << 23;
    rs[1] = rs[2] ^ (x >> 17) ^ (y >> 26);
    rs[2] = y; rs[1] = x + y;
    return rs[1];
}
static unsigned rnd_upto(unsigned n) {
    unsigned long long lim = (0xFFFFFFFFFFFFFFFFULL / n) * n, x;
    do { x = rnd(); } while (x >= lim);
    return (unsigned)(x % n);
}
static int sample_subset(int k, uint64_t *out) {
    unsigned char deck[NV8];
    for (int i = 0; i < NV8; i++) deck[i] = (unsigned char)i;
    for (int i = 0; i < k; i++) {
        int j = i + (int)rnd_upto((unsigned)(NV8 - i));
        unsigned char t = deck[i]; deck[i] = deck[j]; deck[j] = t;
    }
    uint64_t mask = 0;
    for (int i = 0; i < k; i++) mask |= 1ULL << deck[i];
    *out = mask;
    int cnt[NL8] = {0};
    uint64_t m = mask;
    while (m) {
        int p = __builtin_ctzll(m);
        m &= m - 1;
        for (int j = 0; j < LINES_PER_PT; j++)
            if (++cnt[pt_lines[9 * p + j]] > s_cap) return 0;
    }
    return 1;
}

int main(int argc, char **argv) {
    if (argc < 5) {
        fprintf(stderr, "usage: %s board.txt s one|reps|sample ...\n", argv[0]);
        return 2;
    }
    s_cap = atoi(argv[2]);
    const char *mode = argv[3];
    gf8_init();
    gf8_phi_init();
    ag2q8_build_lines();
    if (!ag2q8_check_board_file(argv[1])) { fprintf(stderr, "board mismatch\n"); return 1; }
    ag2q8_build_pt_lines();
    cnt_ = malloc(NL8 * sizeof(int));
    blk_ = malloc(NV8 * sizeof(int));
    used_ = malloc(NV8);
    clock_t t0 = clock();

    if (!strcmp(mode, "one") || !strcmp(mode, "reps")) {
        int k = atoi(argv[4]);
        printf("MODE %s k=%d\n", mode, k);
        for (int a = 5; a < argc; a++) {
            uint64_t mask = strtoull(argv[a], NULL, 16);
            solve_root(mask, k);
        }
    } else if (!strcmp(mode, "sample")) {
        int k = atoi(argv[4]);
        long long n = atoll(argv[5]);
        rs[0] = strtoull(argv[6], NULL, 10) | 1;
        rs[1] = rs[0] * 6364136223846793005ULL + 1442695040888963407ULL;
        rs[2] = rs[1] ^ 0x9E3779B97F4A7C15ULL;
        printf("MODE sample k=%d n=%lld\n", k, n);
        long long accepted = 0, tries = 0;
        long long gcount[64] = {0};
        int maxg_all = 0;
        while (accepted < n) {
            uint64_t mask;
            tries++;
            if (!sample_subset(k, &mask)) continue;
            accepted++;
            /* solve_root は詳細行を出すので、sample モードでは簡潔にするため
             * 出力を解析せずヒストグラムだけ残す: solve_root の printf はそのまま通す */
            int g = solve_root(mask, k);
            gcount[g]++;
            if (g > maxg_all) maxg_all = g;
        }
        printf("GSUM k=%d tries=%lld\n", k, tries);
        for (int g = 0; g < 64; g++)
            if (gcount[g]) printf("GCOUNT %d %d %lld\n", k, g, gcount[g]);
        printf("GMAX %d %d\n", k, maxg_all);
    } else {
        fprintf(stderr, "bad mode\n");
        return 2;
    }
    printf("SECONDS %.3f\n", (double)(clock() - t0) / CLOCKS_PER_SEC);
    return 0;
}
