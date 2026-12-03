/*
 * extsig_orbits_s3.c — s=3 の拡大署名 E(S) の計算（wave 2）。
 *
 * 実験: research/experiments/ag2q-methodology-20261129/
 *
 * 背景: wave 1 の extsig.c は「全局面の mask 保存＋極大集合の全部分集合に sig を OR」
 *   で s=2 の全 9,136,801 局面を分類した。s=3 では極大集合が層 ≥ 10 に初出し、
 *   総局面 ~10^11-10^12・極大数 ~10^9-10^10 見込みでこの算法は不可能
 *   （log §5 の通り）。そこで次の 2 手段に分ける:
 *
 *   (1) orbit 代表の exact E(S): 各軌道の代表 1 つに対して「拡大 DFS」で
 *       E(S) = 極大拡大サイズの集合を全数計算する。拡大 DFS は S の自由点から
 *       追加点を狭義増加順に追加して各極大拡大を恰度 1 回生成し、署名を
 *       ボトムアップ合流する（E(S) = 自身が極大なら {size} ∪ ⋃_子 E(子)）。
 *       同じ軌道の局面は E(S) が一致する（AΓL は安全集合と極大性を保つ）ので、
 *       軌道サイズ × 代表の署名で層別分布の exact が得られる。
 *   (2) sample モード: 一様ランダム k-部分集合（棄却サンプリング）に対する
 *       E(S) のヒストグラム。層 7-9 の構造記述に使う（observed 扱い）。
 *
 * 使い方:
 *   extsig_orbits_s3 <board.txt> <s> probe <k> <mask_hex>
 *   extsig_orbits_s3 <board.txt> <s> exact <k> <mask_hex...>
 *   extsig_orbits_s3 <board.txt> <s> sample <k> <n> <seed>
 *
 * 出力: SIG k sig_hex count と PROBE nodes（probe モード）、MODE 行。
 *
 * ビルド: gcc -O2 -o extsig_orbits_s3 extsig_orbits_s3.c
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
static long long probe_nodes;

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

/* 追加点を狭義増加順に追加する拡大 DFS。極大拡大サイズの bit 集合を返す。
 * （S の自由点のうち index ≥ min_next の点を子にして、子孫はさらに大きい点のみ。
 *  各極大拡大 T の追加点列 T\S は狭義増加順に恰度 1 回生成される。） */
static unsigned long long ext_dfs(int size, int min_next) {
    probe_nodes++;
    unsigned long long sig = 0;
    if (freep_ == 0) return 1ULL << size;   /* 極大 */
    for (int p = min_next; p < NV8; p++) {
        if (used_[p] || blk_[p] > 0) continue;
        add_point(p);
        sig |= ext_dfs(size + 1, p + 1);
        remove_point(p);
    }
    return sig;
}

/* 局面を mask から構築（安全性は呼び出し側が保証） */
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

/* xorshift128+ による一様サンプリング（モジュロ bias なしの整数引き） */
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
    /* 安全性検査（棄却サンプリング） */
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
        fprintf(stderr, "usage: %s board.txt s probe|exact|sample ...\n", argv[0]);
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

    if (!strcmp(mode, "probe") || !strcmp(mode, "exact")) {
        int k = atoi(argv[4]);
        clock_t t0 = clock();
        /* sig ヒストグラム */
        unsigned long long siglist[4096];
        long long sigcount[4096];
        int nsig = 0;
        for (int a = 4; a < argc; a++) {
            uint64_t mask = strtoull(argv[a], NULL, 16);
            build_state(mask);
            probe_nodes = 0;
            unsigned long long sg = ext_dfs(k, 0);
            printf("STATE k=%d mask=%llX sig=%llX nodes=%lld\n",
                   k, (unsigned long long)mask, sg, probe_nodes);
            int f = -1;
            for (int i = 0; i < nsig; i++)
                if (siglist[i] == sg) { f = i; break; }
            if (f < 0) { siglist[nsig] = sg; sigcount[nsig] = 1; nsig++; }
            else sigcount[f]++;
        }
        printf("MODE %s k=%d\n", mode, k);
        for (int i = 0; i < nsig; i++)
            printf("SIG %d %llX %lld\n", k, siglist[i], sigcount[i]);
        printf("SECONDS %.3f\n", (double)(clock() - t0) / CLOCKS_PER_SEC);
    } else if (!strcmp(mode, "sample")) {
        int k = atoi(argv[4]);
        long long n = atoll(argv[5]);
        rs[0] = strtoull(argv[6], NULL, 10) | 1;
        rs[1] = rs[0] * 6364136223846793005ULL + 1442695040888963407ULL;
        rs[2] = rs[1] ^ 0x9E3779B97F4A7C15ULL;
        clock_t t0 = clock();
        unsigned long long siglist[4096];
        long long sigcount[4096];
        int nsig = 0;
        long long tries = 0, accepted = 0;
        while (accepted < n) {
            uint64_t mask;
            tries++;
            if (!sample_subset(k, &mask)) continue;
            accepted++;
            build_state(mask);
            probe_nodes = 0;
            unsigned long long sg = ext_dfs(k, 0);
            int f = -1;
            for (int i = 0; i < nsig; i++)
                if (siglist[i] == sg) { f = i; break; }
            if (f < 0) { siglist[nsig] = sg; sigcount[nsig] = 1; nsig++; }
            else sigcount[f]++;
        }
        printf("MODE sample k=%d n=%lld tries=%lld\n", k, n, tries);
        for (int i = 0; i < nsig; i++)
            printf("SIG %d %llX %lld\n", k, siglist[i], sigcount[i]);
        printf("SECONDS %.3f\n", (double)(clock() - t0) / CLOCKS_PER_SEC);
    } else {
        fprintf(stderr, "bad mode\n");
        return 2;
    }
    return 0;
}
