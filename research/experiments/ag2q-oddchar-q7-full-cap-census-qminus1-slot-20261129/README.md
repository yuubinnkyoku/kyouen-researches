# AG(2,7) 全サイズ cap census とサイズ6 (=q−1) slot の構造 (K1427 仮番号)

宣言: `946fd131` (HEAD pin `d1b8d49a`, log `research/log/2026-11-29-ag2q-oddchar-q7-census-qminus1-slot-declaration.md`)。
K1423 備考の残課題「サイズq−1 slot の構造と計数、AG(2,7) の全サイズ census による
スペクトラム拡張」への直接着手。

## 主結果

1. **[EXHAUSTIVE] AG(2,7) 全 cap census** (サイズ0..8・総数 1,102,224・各 cap の
   (u,完全) を記録)。完全 cap スペクトラム {6: 271,656, 7: 2,352, 8: 6,174}、
   **m(7)=6 を全数確認**。
2. **定理A [PROVEN・奇数q全称]**: 非conicサイズq−1 cap は完全 (Segre q-arc⊂conic による
   初等証明・PROOF.md §2)。
3. **定理B [PROVEN・奇数q≥7全称]**: サイズq−1 slot の二分法 — 不完全 ⟺ 円錐曲線
   切断の真部分集合 (放物線−1点 / external−2点)、完全 = secant切断 (u=2) ∪ 非conic (定理A)。
4. **[EXHAUSTIVE] q=7 サイズ6 slot 4族分割**: E6 172,872 (u=0・不完全) /
   P6 16,464 (u=1・不完全) / S6 8,232 (u=2・完全) / NC 263,424 (u=0・完全)。
   族⟺(u,完全) の対応が全数で厳密。宣言時の主判定「完全=secant切断のみか」は
   **否**: 非conic 完全6-cap 263,424 個が主体。
5. **[EXHAUSTIVE] q=5 境界補強**: 全 6,500 個のサイズ4 cap が円錐曲線に含まれる
   (非conic 4-cap は存在しない) → q=5 と q≥7 の差の完全な説明。

詳細・証明・検証は PROOF.md。

## 再現

```sh
./fresh_run.sh   # ~8s: census -> classify -> verify -> sha256 byte 検証 -> FRESH-RUN OK
```

依存: node, python3 (標準ライブラリのみ)。決定性: 乱数なし・DFS順固定・出力は
全て byte 再現可能 (expected_sha256.txt で検証。`out/complete_caps_size6.txt`
(271,656行・4.5MB) はサイズ方針により非出版だが fresh_run で再生成・検証される)。

## ファイル

- `census_q7.js` 全cap DFS census (BigInt mask)。
- `classify6_q7.js` 円錐曲線census (2次形式走査)・4族分割・サイズ7/8較正・q=5補強。
- `verify_q7.py` 独立検証 (V1..V5・ALL_OK)。`out/verify_q7_out.json` 参照。
- `input/dfs7_caps_published.txt` K1422 出版 dfs7_caps.txt のコピー
  (sha256 `05f014ed...`、出典 `research/experiments/ag2q-oddchar-conic-section-dichotomy-20261129/out/dfs7_caps.txt`)。
- `out/` 出版出力 (census_q7.json・classify_q7.json・verify_q7_out.json・
  complete_caps_size7.txt・complete_caps_size8.txt・secant_cuts_size6.txt・
  nonconic_complete6_sample.txt)。
- `MANIFEST.json` sha256 一覧 (MANIFEST 自身を除く)。

## 較正 (他の項目との一致)

- K1422: サイズ7 cap 集合 = dfs7_caps.txt と集合一致・joint 一致。
- K1423: サイズ8 = perT[0] 6,174・すべて完全external切断・q=5 の u-hist {0:2000,1:3000,2:1500}。
- K1422 定理4/5・K1423 定理A の再確認 (完全7=放物線切断・完全8=external切断・secant u=2)。
- 円錐曲線計数: q=7 16,758 (perT [6,174, 2,352, 8,232])・q=5 3,100 (perT [1,000, 600, 1,500])。

## 備考

- K番号 K1427 は仮番号 (宣言時点で main は K1426 まで)。統合時に再採番判定。
- 11×11 (=AG(2,11), q=11 奇数) 接続: 定理A/B は盤面幾何に直接適用可能
  (サイズ10 cap で非conic なら完全)。ゲーム上の主張は一切しない。
  標準11×11空盤・19 roots・二石root・第三手・S2・全closure class は全時点
  UNKNOWN・verdict 不消費。
