# 2026-12-02 w53: P3無秩序安定化群の半直積構造とswap共役作用の明示（K1526）

## 実行内容

K1525 の次候補 (a)（P3無秩序拡大のswap元の共役作用の明示）に着手し、同セッションで全称証明まで完結。

1. **実験**: K1522 の P3 swap 族から代表 t0 = l_[−I}κ(0,−1,0) を取り、独立実装
   （ガウス消去の t⁻¹・decode による l·κ 分解照合）で共役作用 conj_{t0} を (c,c0,x3) 座標で抽出。
   q=3,5,7,9,11,13 の最初の数十点から閉形式候補 φ(c,c0,x3) = (c, c−c0, x3+c−2c0) を発見。
2. **全数検証**（w53.js）: q ∈ {2,3,4,5,7,8,9,11,13} で
   (A1) conj_t0 = φ を全 g（q³）、(A2) 全 swap 元 q³ 個（swap 性も全数確認）が probe g 上で同一 φ、
   (B) φ(gh) = φ(g)φ(h) を**全 q⁶ ペア**（q=13 で 4,826,809 ペア・13.7s）、
   (C) φ² = id、(D) coset 構造（t² ∈ S3・swap·S3 ⊆ swap）。全 ALL PASS。
3. **全称証明**（w53-PROOF.md・全標数を含む）:
   - t0 は位数 2 の swap 元（成分計算: t0(e2) = −(e2+p0)、t0(e2+p0) = −e2、t0² = id）。
   - 共役作用の閉形式 φ(g(c,c0,x3)) = g(c, c−c0, x3+c−2c0)（4基底の成分比較・char 2 も同一式）。
   - 全 swap 元が同一 φ: t·t0 ∈ S3（swap∘swap = ordered）+ S3 可換性（K1525）から conj_{s·t0} = φ。
   - 主定理: **Stab_unord(e2, e2+p0) ≅ (F_q,+)³ ⋊ C₂**（位数 2q³・K1521 位数表と整合）。
   - 系: φ の固定部分群は奇標数で (F_q,+)²（{(c,c/2,x3)}）、標数2で {(0,0,x3)}。導入群は奇標数で S3 全体。
4. **出版**: kit `research/experiments/w53-p3-unordered-stabilizer-20261202/`（w53.js・w53-PROOF.md・README・outputs 9 file）・
   item K1526・本 log。K1525 に extended_by K1526 relation と系の追記。

## 開示

- 11×11標準盤・19 roots・二石root {60,27}・第三手 {100,108} の全 closure class は全時点 UNKNOWN・
  verdict 不消費・k-chain 測定なし（新規 WIN/LOSS 行なし）・WIN 行裁定は chain owner 待ち。
- check.py/build.py は sandbox に repo 全体が無く未実行（K1489/K1504/K1505/K1506/K1525 と同じ慣例的開示）。

## 次候補

(a) 標数2の P5/P6nc swap の共役作用の明示（U⁻ ≅ F_q^+ 上の C₂ 作用・同一手法で走る見込み）
(b) keycensus q=29,31（K1511 の全ペア census 方式・q=27 が20s なので現実的）
(c) P5=P6nc 同一部分群の幾何的理由（K1525 次候補 (b)）
(d) r人・d次元への一般化。
