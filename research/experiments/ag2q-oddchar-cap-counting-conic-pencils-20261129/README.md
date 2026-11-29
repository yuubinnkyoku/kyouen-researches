# AG(2,q) 奇数q cap 計数の統一定理 (conic pencil 法) — K1428 仮番号

宣言: `563f2df8` (HEAD pin `047c906f`,
log `research/log/2026-11-29-ag2q-oddchar-cap-counting-conic-pencils-declaration.md`)。
K1427 レジューム「サイズq−1 slotの一般計数・非conic族」レーンの直接編成。

## 主結果

1. **補題 L1/L2 [PROVEN・標数自由・q≥3]**: 任意の3-cap・4-cap は非退化円錐に含まれ、
   含む円錐の個数はそれぞれちょうど (q−1)²・q−2 (pencil/net の退化元の完全な分類)。
2. **補題 L3 [PROVEN・標数自由]**: 任意の5-cap はちょうど1つの非退化円錐に含まれる。
3. **定理 T1 [PROVEN・奇数q≥5]**: conic-contained t-cap (5≤t≤q+1) は
   conic(t) = N_0C(q+1,t)+N_1C(q,t)+N_2C(q−1,t) 個。t=q+1/q/q−1 で
   K1423 定理A / K1422 計数 / K1427 定理C を回収。
4. **定理 T2 [PROVEN・奇数q≥5]**: #3-caps = conic(3)/(q−1)²・
   #4-caps = conic(4)/(q−2)・#5-caps = conic(5)。#3-caps は初等直接式
   C(q²,3)−q(q+1)C(q,3) とも一致。
5. **定理 T3**: NC_t(q) (= #t-cap − conic(t)) は t≤5 と t≥q で 0 [PROVEN]。
   NC_6(7) = 263,424 = K1427 NC族。q=9 は #3/#4/#5-caps = 77,760/1,108,080/8,328,096
   を独立DFS census で新確定。[HEURISTIC] q=9 の NC 標本 (20,000/サイズ・seed固定):
   t=8 (=q−1) の NC cap 16,859個すべて完全かつ u=0
   (K1427 定理A の裏付け + 開放問題「非conic完全 (q−1)-cap の u=0」への強い支持)。
   conic側 joint は E/P/S 族の (u,完全) 対応を q=9 でも厳密に再現。

詳細・証明・数値表・開示は PROOF.md。宣言時の事前登録表と実測は全セル一致。

## 再現

```sh
./fresh_run.sh   # ~25s: census -> conic_enum -> mult_check -> nc_probe -> verify -> FRESH-RUN OK
```

依存: node, python3 (標準ライブラリのみ)。決定性: 乱数は seed固定
(mulberry32)・DFS順固定・出力はすべて byte 再現可能。

## ファイル

- `gf.js` GF(5)/GF(7)/GF(9)=GF(3)[t]/(t²+1) の共通体実装 (enc = 3e0+e1)。
- `census.js` t-cap DFS census (q=5,7,9・t≤5)。
- `conic_enum2.js` 正規化2次形式による円錐census (N_0,N_1,N_2)。
- `mult_check2.js` conic 多重数 (m_3,m_4,m_5) の直接線形代数検査。
- `nc_probe_q9.js` [HEURISTIC] q=9 NC 標本・witness。
- `verify_k1428.py` 独立検証 V1..V5 (Python)。`out/verify_k1428_out.json` 参照。
- `out/` 出版出力 (census_caps.json・conic_enum.json・mult_check.json・
  nc_probe_q9.json・verify_k1428_out.json)。
- `MANIFEST.json` sha256 一覧 (MANIFEST 自身を除く)。

## 較正 (他の項目との一致)

- K1423: q=5 全サイズ cap 数・perT。K1427: q=7 全サイズ cap 数・定理C
  (conic(6)=197,568)・NC_6=263,424・4族 (u,完全) 対応の q=9 再現。
- K1422: q=11 #サイズ11 cap 813,120・#サイズ12 cap 66,550・perT。
- 多重数: m_4 = q−2 は q=5 (3)・q=7 (5)・q=9 (7) で全標本一致、
  m_3 = (q−1)² は 16/36/64。

## 備考

- K番号 K1428 は仮番号 (宣言時点で main は K1427 まで)。統合時に再採番判定。
- 開発バグ2件 (q=9 を mod 9 環で実装・GF(9) 単位元リテラル) は公開前修正・開示
  (PROOF.md §8)。
- 11×11 (=AG(2,11)) 接続: #5-caps = 79,540,560 など閉形式の bookkeeping のみで、
  ゲーム上の主張は一切しない。標準11×11空盤・19 roots・二石root・第三手・S2・
  全closure class は全時点 UNKNOWN・verdict 不消費。
