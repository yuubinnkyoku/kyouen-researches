/*
 * ag2q8_common.h — AG(2,8) 共通機構（wave 2: 推奨案実行）
 *
 * 実験: research/experiments/ag2q-methodology-20261129/
 *
 * 提供:
 *  - GF(8) = GF(2)[x]/(x^3+x+1) の演算（原始元 2、index = 8x+y。wave 1 の
 *    build_ag2q8_board.py と同一規約）
 *  - アフィン直線 72 本の生成（垂直 8 + 傾き m∈GF(8)*·切片 b 56）と
 *    既存 board ファイル（output/board_ag2q8_independent.txt 系）との集合照合
 *  - 点 → 直線（9 本/点）の接続
 *  - AΓL(2,8) = {x → M·φ(x) + t}（|AΓL| = 3528·64·3 = 677,376）の要素生成・
 *    置換構築・閉包検証用生成元
 *
 * 注意: このヘッダは census_full_par.c / burnside_orbits.c / orbit_decomp.c /
 *       extsig_orbits_s3.c から include される（関数は static inline）。
 */

#ifndef AG2Q8_COMMON_H
#define AG2Q8_COMMON_H

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define Q8 8
#define NV8 64     /* 点数 */
#define NL8 72     /* 直線数 */
#define LINES_PER_PT 9
#define AGL_ORDER 3528        /* |GL(2,8)| */
#define AGAMMA_ORDER 677376   /* |AΓL(2,8)| = 3528 * 64 * 3 */

/* ---- GF(8) 演算（原始元 2、既約多項式 x^3+x+1 = 0b1011） ---- */

static int gf8_log[8];
static int gf8_mul_tab[8][8];

static void gf8_init(void) {
    /* 素朴に構築: exp を 2 の冪として x^3+x+1 (=0b1011) で還元 */
    int exp_[15];
    int e = 1;
    for (int i = 0; i < 14; i++) {
        exp_[i] = e;
        e <<= 1;                 /* x 倍 */
        if (e & 0x8) e ^= 0xB;   /* x^3+x+1 で還元 */
    }
    for (int a = 0; a < 8; a++) gf8_log[a] = -1;
    for (int i = 0; i < 7; i++) {
        gf8_log[exp_[i]] = i;
    }
    for (int a = 0; a < 8; a++)
        for (int b = 0; b < 8; b++) {
            if (a == 0 || b == 0) { gf8_mul_tab[a][b] = 0; continue; }
            gf8_mul_tab[a][b] = exp_[(gf8_log[a] + gf8_log[b]) % 7];
        }
    /* 自己検査: 原始性（exp の 7 個が 1..7 を尽くす）と可換体の性質一部 */
    int seen[8] = {0, 0, 0, 0, 0, 0, 0, 0};
    for (int i = 0; i < 7; i++) seen[exp_[i]]++;
    for (int a = 1; a < 8; a++)
        if (seen[a] != 1) { fprintf(stderr, "GF(8) init broken\n"); exit(1); }
}

#define GF8_MUL(a, b) (gf8_mul_tab[a][b])
#define GF8_ADD(a, b) ((a) ^ (b))

/* Frobenius 自動同型 φ_i(x) = x^(2^i)、i = 0,1,2 */
static int gf8_phi[3][8];

static void gf8_phi_init(void) {
    for (int x = 0; x < 8; x++) gf8_phi[0][x] = x;
    for (int i = 1; i < 3; i++)
        for (int x = 0; x < 8; x++) {
            /* φ_i(x) = (φ_{i-1}(x))^2（φ_1 = 2 乗、φ_2 = 4 乗） */
            gf8_phi[i][x] = GF8_MUL(gf8_phi[i - 1][x], gf8_phi[i - 1][x]);
        }
    /* φ_1(x) = x^2 */
    for (int x = 0; x < 8; x++) {
        if (gf8_phi[1][x] != GF8_MUL(gf8_phi[0][x], gf8_phi[0][x]) ||
            gf8_phi[2][x] != GF8_MUL(gf8_phi[1][x], gf8_phi[1][x])) {
            fprintf(stderr, "GF(8) phi init broken\n"); exit(1);
        }
    }
}

/* ---- board（直線の生成と照合） ---- */

static int line_pts[NL8][8];      /* 各直線の点（index = 8x+y） */

static void ag2q8_build_lines(void) {
    int c = 0;
    for (int a = 0; a < 8; a++) {                 /* 垂直直線 x = a */
        for (int y = 0; y < 8; y++) line_pts[c][y] = 8 * a + y;
        c++;
    }
    for (int m = 0; m < 8; m++)                   /* 傾き m ∈ GF(8)（m=0 は水平） */
        for (int b = 0; b < 8; b++) {
            for (int x = 0; x < 8; x++)
                line_pts[c][x] = 8 * x + (GF8_MUL(m, x) ^ b);
            c++;
        }
}

/* 既存 board ファイル（"v b" + b 行 "len p..."）と曲線集合を照合する。
 * 戻り値: 完全一致 1 / 不一致 0（不一致内容を stderr へ）。 */
static int ag2q8_check_board_file(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); return 0; }
    int v, b;
    if (fscanf(f, "%d %d", &v, &b) != 2 || v != NV8 || b != NL8) {
        fprintf(stderr, "board header mismatch\n"); fclose(f); return 0;
    }
    /* 各直線の点集合を signature（64-bit mask、昇順ソート不要）で比較 */
    unsigned long long mine[NL8];
    for (int c = 0; c < NL8; c++) {
        mine[c] = 0;
        for (int j = 0; j < 8; j++) mine[c] |= 1ULL << line_pts[c][j];
    }
    unsigned char used_mine[NL8];
    memset(used_mine, 0, sizeof(used_mine));
    int bad = 0;
    for (int c = 0; c < NL8; c++) {
        int len;
        if (fscanf(f, "%d", &len) != 1 || len != 8) {
            fprintf(stderr, "board line %d bad len\n", c); fclose(f); return 0;
        }
        unsigned long long m = 0;
        for (int j = 0; j < 8; j++) {
            int p; 
            if (fscanf(f, "%d", &p) != 1 || p < 0 || p >= 64) {
                fprintf(stderr, "board point bad\n"); fclose(f); return 0;
            }
            m |= 1ULL << p;
        }
        int hit = -1;
        for (int c2 = 0; c2 < NL8; c2++)
            if (!used_mine[c2] && mine[c2] == m) { hit = c2; break; }
        if (hit < 0) { bad++; fprintf(stderr, "board line %d has no match\n", c); }
        else used_mine[hit] = 1;
    }
    fclose(f);
    if (bad) return 0;
    return 1;
}

/* 点 → 属する直線（9 本/点）。pt_lines[9*p + i] = 直線 id */
static int pt_lines[NV8 * LINES_PER_PT];

static void ag2q8_build_pt_lines(void) {
    for (int p = 0; p < NV8; p++) {
        int fill = 0;
        for (int c = 0; c < NL8; c++) {
            for (int j = 0; j < 8; j++)
                if (line_pts[c][j] == p) { pt_lines[9 * p + fill++] = c; break; }
        }
        if (fill != LINES_PER_PT) {
            fprintf(stderr, "point %d has %d lines (expect 9)\n", p, fill);
            exit(1);
        }
    }
}

/* ---- AΓL(2,8) 要素 ----
 * 要素 = (m11, m12, m21, m22, tx, ty, phi): x → M·φ(x) + t（成分ごとに φ を作用）
 * 64-bit 整数にパックする。 */

typedef unsigned long long u64;

static u64 aelem_pack(int m11, int m12, int m21, int m22, int tx, int ty, int phi) {
    return (u64)m11 | ((u64)m12 << 3) | ((u64)m21 << 6) | ((u64)m22 << 9)
         | ((u64)tx << 12) | ((u64)ty << 15) | ((u64)phi << 18);
}

static void aelem_unpack(u64 g, int *m11, int *m12, int *m21, int *m22,
                         int *tx, int *ty, int *phi) {
    *m11 = (int)(g & 7); *m12 = (int)((g >> 3) & 7);
    *m21 = (int)((g >> 6) & 7); *m22 = (int)((g >> 9) & 7);
    *tx = (int)((g >> 12) & 7); *ty = (int)((g >> 15) & 7);
    *phi = (int)((g >> 18) & 3);
}

/* 要素 → 64 点の置換 perm[p]（perm_packed の各バイトに点番号を格納） */
static void aelem_perm(u64 g, unsigned char *perm) {
    int m11, m12, m21, m22, tx, ty, phi;
    aelem_unpack(g, &m11, &m12, &m21, &m22, &tx, &ty, &phi);
    const int *pf = gf8_phi[phi];
    for (int x = 0; x < 8; x++)
        for (int y = 0; y < 8; y++) {
            int fx = pf[x], fy = pf[y];
            int X = GF8_ADD(GF8_ADD(GF8_MUL(m11, fx), GF8_MUL(m12, fy)), tx);
            int Y = GF8_ADD(GF8_ADD(GF8_MUL(m21, fx), GF8_MUL(m22, fy)), ty);
            perm[8 * x + y] = (unsigned char)(8 * X + Y);
        }
}

/* g2 ∘ g1（先に g1 を作用） */
static u64 aelem_mul(u64 g1, u64 g2) {
    int a11, a12, a21, a22, ax, ay, ap;
    int b11, b12, b21, b22, bx, by, bp;
    aelem_unpack(g1, &a11, &a12, &a21, &a22, &ax, &ay, &ap);
    aelem_unpack(g2, &b11, &b12, &b21, &b22, &bx, &by, &bp);
    const int *pf = gf8_phi[bp];
    /* 合成: x → B·(φ_b(A·φ_a(x) + a)) + b = (B·φ_b(A))·(φ_bφ_a)(x) + (B·φ_b(a) + b) */
    int c11 = GF8_ADD(GF8_MUL(b11, pf[a11]), GF8_MUL(b12, pf[a21]));
    int c12 = GF8_ADD(GF8_MUL(b11, pf[a12]), GF8_MUL(b12, pf[a22]));
    int c21 = GF8_ADD(GF8_MUL(b21, pf[a11]), GF8_MUL(b22, pf[a21]));
    int c22 = GF8_ADD(GF8_MUL(b21, pf[a12]), GF8_MUL(b22, pf[a22]));
    int cx = GF8_ADD(GF8_ADD(GF8_MUL(b11, pf[ax]), GF8_MUL(b12, pf[ay])), bx);
    int cy = GF8_ADD(GF8_ADD(GF8_MUL(b21, pf[ax]), GF8_MUL(b22, pf[ay])), by);
    int cp = (ap + bp) % 3;   /* φ_b ∘ φ_a = φ_{a+b mod 3}（Frobenius 群 Z3） */
    return aelem_pack(c11, c12, c21, c22, cx, cy, cp);
}

static u64 aelem_identity(void) {
    return aelem_pack(1, 0, 0, 1, 0, 0, 0);
}

/* 生成元（AΓL(2,8) 全体を生成する 7 個。閉包 = 677,376 を aelem_closure_check で検証）:
 *   翻訳 e1 = (1,0), e2 = (0,1)
 *   GL: D = diag(2,1)（原始元スカラー）、U = [[1,1],[0,1]]、V = [[1,0],[1,1]]、
 *       P = [[0,1],[1,0]]（置換行列）
 *   Frobenius F: φ_1 単独（M = I） */
static const int N_GENS = 7;
static u64 aelem_gens[7];

static void aelem_gens_init(void) {
    aelem_gens[0] = aelem_pack(1, 0, 0, 1, 1, 0, 0);  /* 翻訳 (1,0) */
    aelem_gens[1] = aelem_pack(1, 0, 0, 1, 0, 1, 0);  /* 翻訳 (0,1) */
    aelem_gens[2] = aelem_pack(2, 0, 0, 1, 0, 0, 0);  /* D = diag(2,1) */
    aelem_gens[3] = aelem_pack(1, 1, 0, 1, 0, 0, 0);  /* U = [[1,1],[0,1]] */
    aelem_gens[4] = aelem_pack(1, 0, 1, 1, 0, 0, 0);  /* V = [[1,0],[1,1]] */
    aelem_gens[5] = aelem_pack(0, 1, 1, 0, 0, 0, 0);  /* P = [[0,1],[1,0]] */
    aelem_gens[6] = aelem_pack(1, 0, 0, 1, 0, 0, 1);  /* F = φ_1 */
}

/* 閉包検証: 生成元で AΓL 全体（677,376 個）が生成されることを BFS で確認。
 * 戻り値: 閉包サイズ（677,376 なら生成元は十分）。 */
static long long aelem_closure_check(void) {
    aelem_gens_init();
    /* hash set（open addressing） */
    size_t cap = 1;
    while (cap < (size_t)AGAMMA_ORDER * 3) cap <<= 1;
    u64 *keys = calloc(cap, sizeof(u64));
    unsigned char *occ = calloc(cap, 1);
    u64 id = aelem_identity();
    size_t h0 = (size_t)(id * 0x9E3779B97F4A7C15ULL) & (cap - 1);
    keys[h0] = id; occ[h0] = 1;
    long long cnt = 1;
    /* BFS キューはリサイズ配列 */
    size_t qcap = 1 << 20, qh = 0, qt = 0;
    u64 *queue = malloc(qcap * sizeof(u64));
    queue[qt++] = id;
    while (qh < qt) {
        u64 g = queue[qh++];
        for (int i = 0; i < N_GENS; i++) {
            u64 h = aelem_mul(g, aelem_gens[i]);
            size_t hidx = (size_t)(h * 0x9E3779B97F4A7C15ULL) & (cap - 1);
            while (occ[hidx] && keys[hidx] != h) hidx = (hidx + 1) & (cap - 1);
            if (!occ[hidx]) {
                keys[hidx] = h; occ[hidx] = 1; cnt++;
                if (qt == qcap) { qcap <<= 1; queue = realloc(queue, qcap * sizeof(u64)); }
                queue[qt++] = h;
            }
        }
    }
    free(keys); free(occ); free(queue);
    return cnt;
}

/* mask（64 点）に置換 perm を作用（k = popcount） */
static u64 permute_mask(const unsigned char *perm, u64 mask, int k) {
    u64 r = 0;
    u64 m = mask;
    for (int i = 0; i < k; i++) {
        int p = __builtin_ctzll(m);
        m &= m - 1;
        r |= 1ULL << perm[p];
    }
    return r;
}

#endif /* AG2Q8_COMMON_H */
