/*
 * test_common.c — ag2q8_common.h の自己検証（wave 2）
 *
 * 検査項目:
 *  1. GF(8): 位数 7 の原始元 2・乗算の結合性サンプル・φ の位数（φ_1^3 = id）
 *  2. 直線生成: 72 本・各 8 点・全点対 λ=1（全数）・点次数 9・平行類 9
 *  3. 既存 board ファイルとの曲線集合完全一致
 *  4. GL(2,8) の位数 = 3528・AΓL 生成元の閉包 = 677,376
 *  5. 要素の置換性（全要素サンプルで全単射）
 *
 * 使い方: test_common <board.txt>
 */

#include "ag2q8_common.h"

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: %s board.txt\n", argv[0]); return 2; }
    gf8_init();
    gf8_phi_init();

    /* 1. GF(8) */
    int ok = 1;
    for (int i = 0; i < 200; i++) {
        int a = rand() & 7, b = rand() & 7, c = rand() & 7;
        int ab_c = GF8_MUL(GF8_MUL(a, b), c);
        int a_bc = GF8_MUL(a, GF8_MUL(b, c));
        int d_ab_c = GF8_ADD(GF8_MUL(a, b), GF8_MUL(a, c));
        int a_db_c = GF8_MUL(a, GF8_ADD(b, c));
        if (ab_c != a_bc || d_ab_c != a_db_c) ok = 0;
    }
    printf("GF8_RING_CHECK %s\n", ok ? "OK" : "FAIL");
    /* φ_1 の位数 3（3 回作用で元に戻る） */
    int phi3 = 1;
    for (int x = 0; x < 8; x++) {
        int y = gf8_phi[1][x];
        y = GF8_MUL(y, y);
        y = GF8_MUL(y, y);
        if (y != x) phi3 = 0;
    }
    printf("GF8_PHI_ORDER3 %s\n", phi3 ? "OK" : "FAIL");

    /* 2-3. 直線 */
    ag2q8_build_lines();
    ag2q8_build_pt_lines();
    int board_ok = ag2q8_check_board_file(argv[1]);
    printf("BOARD_SET_MATCH %s\n", board_ok ? "OK" : "FAIL");

    /* λ=1 全数検査（全点対 → 恰度 1 直線） */
    long long pair_err = 0;
    for (int p = 0; p < 64; p++)
        for (int q = p + 1; q < 64; q++) {
            int lam = 0;
            for (int c = 0; c < NL8; c++) {
                int has = 0;
                for (int j = 0; j < 8; j++) {
                    if (line_pts[c][j] == p) has++;
                    if (line_pts[c][j] == q) has++;
                }
                if (has == 2) lam++;
            }
            if (lam != 1) pair_err++;
        }
    printf("PAIR_LAMBDA1_BAD %lld\n", pair_err);

    /* 平行類: 直線 c の平行類 = {c} ∪ {c と交わらない直線}（アフィン平面では
     * 「平行 = 交わらない」で同値関係）。9 類・各 8 本になるはず。 */
    int par[NL8];
    for (int c = 0; c < NL8; c++) par[c] = -1;
    int nclass = 0, class_bad = 0;
    for (int c = 0; c < NL8; c++) {
        if (par[c] >= 0) continue;
        par[c] = nclass;
        int n = 1;
        for (int c2 = c + 1; c2 < NL8; c2++) {
            if (par[c2] >= 0) continue;
            int inter = 0;
            for (int j = 0; j < 8; j++)
                for (int i = 0; i < 8; i++)
                    if (line_pts[c][j] == line_pts[c2][i]) inter++;
            if (inter == 0) { par[c2] = nclass; n++; }
        }
        if (n != 8) class_bad++;
        nclass++;
    }
    printf("PARALLEL_CLASSES %d (expect 9, bad %d)\n", nclass, class_bad);

    /* 4. GL 位数と閉包 */
    long long glcnt = 0;
    for (int a = 0; a < 8; a++)
        for (int b = 0; b < 8; b++)
            for (int c = 0; c < 8; c++)
                for (int d = 0; d < 8; d++)
                    if (GF8_ADD(GF8_MUL(a, d), GF8_MUL(b, c)) != 0) glcnt++;
    printf("GL_ORDER %lld\n", glcnt);
    long long cl = aelem_closure_check();
    printf("CLOSURE_SIZE %lld\n", cl);

    /* 5. 置換性のサンプル検査 */
    srand(12345);
    unsigned char perm[64];
    long long perm_bad = 0;
    for (int t = 0; t < 5000; t++) {
        u64 g = aelem_pack(rand() & 7, rand() & 7, rand() & 7, rand() & 7,
                           rand() & 7, rand() & 7, rand() % 3);
        int m11, m12, m21, m22, dum1, dum2, dum3;
        aelem_unpack(g, &m11, &m12, &m21, &m22, &dum1, &dum2, &dum3);
        /* det = 0 の要素は除外（AΓL の要素は det ≠ 0 と t, φ の任意組） */
        if (GF8_ADD(GF8_MUL(m11, m22), GF8_MUL(m12, m21)) == 0) continue;
        aelem_perm(g, perm);
        /* 全単射検査: 各値が恰度 1 回 */
        int seen[64] = {0};
        for (int i = 0; i < 64; i++) seen[perm[i]]++;
        for (int i = 0; i < 64; i++) if (seen[i] != 1) perm_bad++;
    }
    printf("PERM_BIJECTIVE_BAD %lld\n", perm_bad);
    return 0;
}
