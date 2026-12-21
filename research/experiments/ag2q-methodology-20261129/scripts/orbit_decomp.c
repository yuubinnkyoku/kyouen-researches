/*
 * orbit_decomp.c — s-安全集合の AΓL(2,8) 全軌道分解（生成元画像 + union-find）。
 *
 * 実験: research/experiments/ag2q-methodology-20261129/
 *
 * 手法:
 *   Phase 1: 層 ≤ kmax の s-安全集合を全数 DFS 列挙し mask をサイズ別バケットへ。
 *            s=2 で kmax=10（= 極大深さ）のとき極大集合 (mask, size) も記録する。
 *   Phase 2: mask → index の open-addressing hash。
 *   Phase 2b (--sig, s=2 用): 各極大集合の全部分集合に sig bit を OR
 *            （wave 1 extsig.c と同一算法。軌道不変性の検証に使う）。
 *   Phase 3: AΓL(2,8) の 7 生成元（ag2q8_common.h。閉包 = 677,376 を test_common で検証済み）
 *            の画像を全状態に適用し union-find（連結成分 = 軌道）。
 *   Phase 4: 成分ごとに（代表 mask、サイズ、sig 一致検査）を出力。
 *
 * 出力: NORBITS k n と ORBIT k idx size rep_mask sig の行、検査行
 *       SUM_BAD / DIV_BAD / SIG_INV_BAD / NSTATES。
 * 軌道サイズは 677,376 の約数、層ごとの和は L(k) に一致しなければならない。
 *
 * 使い方: orbit_decomp <board.txt> <s> <kmax> [--sig]
 * ビルド: gcc -O2 -o orbit_decomp orbit_decomp.c
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#include "ag2q8_common.h"

#define MAXK 40

static int v, b, s_cap, kmax, want_sig;
static int *cnt_, *blk_;
static char *used_;
static long long freep_;

/* バケット */
static uint64_t *bk[40];
static long long bk_n[40], bk_cap[40];

/* 極大集合（--sig のとき） */
static uint64_t *mmask;
static int *msize;
static long long nmax, mcap;

/* hash */
static uint64_t *hkey;
static unsigned int *hval;
static size_t hcap;

/* sig */
static unsigned long long *sig;

/* union-find */
static unsigned int *uf;   /* 親（自分が根なら自分自身） */

static long long Lknown[40];

static void push_mask(int k, uint64_t m) {
    if (bk_n[k] == bk_cap[k]) {
        bk_cap[k] = bk_cap[k] ? bk_cap[k] * 2 : 1024;
        bk[k] = realloc(bk[k], (size_t)bk_cap[k] * sizeof(uint64_t));
    }
    bk[k][bk_n[k]++] = m;
}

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

static void dfs(int size, uint64_t mask, int last) {
    push_mask(size, mask);
    if (freep_ == 0) {
        if (nmax == mcap) {
            mcap = mcap ? mcap * 2 : 4096;
            mmask = realloc(mmask, (size_t)mcap * sizeof(uint64_t));
            msize = realloc(msize, (size_t)mcap * sizeof(int));
        }
        mmask[nmax] = mask;
        msize[nmax] = size;
        nmax++;
    }
    if (size >= kmax) return;
    for (int p = last + 1; p < v; p++) {
        if (used_[p] || blk_[p] > 0) continue;
        add_point(p);
        dfs(size + 1, mask | (1ULL << p), p);
        remove_point(p);
    }
}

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

static unsigned int uf_find(unsigned int x) {
    while (uf[x] != x) { uf[x] = uf[uf[x]]; x = uf[x]; }
    return x;
}
static void uf_union(unsigned int a, unsigned int b) {
    a = uf_find(a); b = uf_find(b);
    if (a == b) return;
    uf[a] = b;   /* サイズヒューリスティックなし（成分計算は最後に一遍） */
}

int main(int argc, char **argv) {
    if (argc < 4) {
        fprintf(stderr, "usage: %s board.txt s kmax [--sig]\n", argv[0]);
        return 2;
    }
    s_cap = atoi(argv[2]);
    kmax = atoi(argv[3]);
    want_sig = (argc > 4 && strcmp(argv[4], "--sig") == 0);
    if (s_cap < 2 || kmax < 1 || kmax > 31) { fprintf(stderr, "bad args\n"); return 2; }

    gf8_init();
    gf8_phi_init();
    ag2q8_build_lines();
    if (!ag2q8_check_board_file(argv[1])) {
        fprintf(stderr, "board mismatch\n");
        return 1;
    }
    ag2q8_build_pt_lines();
    v = NV8; b = NL8;

    cnt_ = calloc(NL8, sizeof(int));
    blk_ = calloc(NV8, sizeof(int));
    used_ = calloc(NV8, 1);
    freep_ = v;

    clock_t t0 = clock();
    dfs(0, 0ULL, -1);
    long long nstates = 0;
    int maxk = 0;
    for (int k = 0; k <= kmax; k++) { nstates += bk_n[k]; if (bk_n[k]) maxk = k; }
    printf("PHASE1 seconds=%.1f states=%lld maximal=%lld\n",
           (double)(clock() - t0) / CLOCKS_PER_SEC, nstates, nmax);

    /* hash */
    hcap = 1;
    while (hcap < (size_t)nstates * 2 + 16) hcap <<= 1;
    hkey = calloc(hcap, sizeof(uint64_t));
    hval = calloc(hcap, sizeof(unsigned int));
    unsigned int idx = 1;
    for (int k = 0; k <= kmax; k++)
        for (long long i = 0; i < bk_n[k]; i++)
            h_put(bk[k][i], idx++);
    if (h_get(0ULL) == 0) { fprintf(stderr, "empty set missing\n"); return 1; }

    /* sig（--sig）: 極大集合の部分集合へ OR */
    sig = calloc((size_t)nstates, sizeof(unsigned long long));
    if (want_sig) {
        long long lookups = 0;
        for (long long z = 0; z < nmax; z++) {
            uint64_t M = mmask[z];
            unsigned long long bit = 1ULL << msize[z];
            for (uint64_t t = M; ; t = (t - 1) & M) {
                unsigned int j = h_get(t);
                if (j == 0) { fprintf(stderr, "submask not found\n"); return 1; }
                sig[j - 1] |= bit;
                lookups++;
                if (t == 0) break;
            }
        }
        printf("SIG_PHASE lookups=%lld\n", lookups);
        /* 自己検査: 極大集合の sig は自サイズ bit のみ */
        long long self_bad = 0;
        for (long long z = 0; z < nmax; z++) {
            unsigned int j = h_get(mmask[z]);
            if (sig[j - 1] != (1ULL << msize[z])) self_bad++;
        }
        printf("MAXIMAL_SIG_SELF_BAD %lld\n", self_bad);
    }

    /* 生成元の perm を準備 */
    unsigned char gperm[7][NV8];
    aelem_gens_init();
    for (int i = 0; i < N_GENS; i++) aelem_perm(aelem_gens[i], gperm[i]);

    /* union-find */
    uf = malloc((size_t)nstates * sizeof(unsigned int));
    for (unsigned int i = 0; i < (unsigned int)nstates; i++) uf[i] = i;
    for (int k = 0; k <= kmax; k++)
        for (long long i = 0; i < bk_n[k]; i++) {
            uint64_t m = bk[k][i];
            unsigned int gi = (unsigned int)(h_get(m) - 1);
            for (int g = 0; g < N_GENS; g++) {
                uint64_t im = permute_mask(gperm[g], m, k);
                unsigned int j = h_get(im);
                if (j == 0) { fprintf(stderr, "image not found (k=%d)\n", k); return 1; }
                uf_union(gi, j - 1);
            }
        }

    /* 成分ごとの集計: 代表 = 最小 mask、サイズ、sig 一致 */
    long long orb_size[MAXK + 1] = {0};
    int div_bad = 0;
    long long sig_bad = 0;
    /* 一時: 根 → (orbit index per layer) は 2 パスで */
    unsigned int *rep = malloc((size_t)nstates * sizeof(unsigned int));  /* 根→orbit番号+1 */
    for (size_t i = 0; i < (size_t)nstates; i++) rep[i] = 0;
    long long norb = 0;
    for (long long i = 0; i < nstates; i++) {
        unsigned int r = uf_find((unsigned int)i);
        if (rep[r] == 0) rep[r] = (unsigned int)(++norb);
    }
    /* orbit ごとの集計領域 */
    long long *osize = calloc((size_t)norb, sizeof(long long));
    unsigned long long *osig = calloc((size_t)norb, sizeof(unsigned long long));
    int *ok_layer = calloc((size_t)norb, sizeof(int));
    uint64_t *orep_mask = calloc((size_t)norb, sizeof(uint64_t));
    int *osig_bad = calloc((size_t)norb, sizeof(int));
    for (int k = 0; k <= kmax; k++)
        for (long long i = 0; i < bk_n[k]; i++) {
            unsigned int gi = (unsigned int)(h_get(bk[k][i]) - 1);
            unsigned int r = uf_find(gi);
            unsigned int o = rep[r] - 1;
            osize[o]++;
            ok_layer[o] = k;
            if (orep_mask[o] == 0 || bk[k][i] < orep_mask[o]) orep_mask[o] = bk[k][i];
            if (osig[o] == 0) osig[o] = sig[gi];
            else if (osig[o] != sig[gi]) { osig_bad[o] = 1; sig_bad++; }
        }
    for (long long o = 0; o < norb; o++) {
        if (AGAMMA_ORDER % osize[o] != 0) div_bad++;
        orb_size[ok_layer[o]]++;
    }

    printf("NSTATES %lld\n", nstates);
    printf("NORBITS_TOTAL %lld\n", norb);
    for (int k = 0; k <= kmax; k++)
        if (orb_size[k] || bk_n[k])
            printf("NORBITS %d %lld\n", k, orb_size[k]);
    printf("DIV_BAD %d\n", div_bad);
    printf("SIG_INV_BAD %lld\n", sig_bad);
    /* 軌道一覧 */
    for (long long o = 0; o < norb; o++)
        printf("ORBIT %d %lld %lld %llX %llX\n",
               ok_layer[o], o, osize[o], orep_mask[o], osig[o]);
    printf("SECONDS %.3f\n", (double)(clock() - t0) / CLOCKS_PER_SEC);
    return 0;
}
