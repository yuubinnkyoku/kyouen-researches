# Claim: 2026-12-24 2200z — q=373 の K_atom = QR_17^⊥ が構成的同型で確定 (17-cycle 自己同型の発見と cyclic 化・QR_17 との集合一致)

## Status: CLOSE (2026-12-24 22:00Z fetch-back 検証済み: 出版 7 ファイルすべて remote main と byte-exact 一致・commit 214b5efe)

## セッション

2100z fastlane の第 3 ハーフ (K3214-K3215 出版完了後・同一実行)。

## 主張

**K3216 (proposition/computed)**: q=373 の関係コード R =
K_atom^⊥ (dim 9・長さ 17) は 2 元 QR 符号 QR_17 と明示的に同型。

1. weight-5 語 34 個・co-degree {2: 68 対, 3: 68 対}・G₃ は 8-正則。
2. Aut(G₃) の 17-cycle を orbit backtracking で探索し **σ (orbit
   [0,1,5,9,13,14,10,6,2,16,3,7,11,15,12,8,4])** を発見。
   σ(R) = R を全 512 語で直接検証 ✓。
3. σ による relabel で R は cyclic ✓。
4. **R_cyclic == QR_17** (剰余集合 {1,2,4,8,9,13,15,16} circulant
   + all-ones から独立構成・512 語すべて一致・乗法子不要)。

よって K_atom(q=373) ≅ QR_17^⊥ が符号同型として確定。K_atom 分類
は 25 例外中 24 が同型レベル・残る重量分布同定は [15,6,6]
(q=89) のみ。

## 検証

- 決定的計算・クリーンアップ後のスクリプトで再実行し同一結果。
- σ(R)=R は全 512 語の直接比較・cyclic 性は全語の shift 不変性
  ・QR_17 との一致は独立構成との集合比較。
- 依存: light_cprime.py・verify_relation_code.py (出版済み
  キットの scripts と byte-exact)。

## エピステミック状態

有限対象の明示的同型 (computed)。全称主張なし。11×11 空盤
UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
(repo checkout なし・慣例開示)。
