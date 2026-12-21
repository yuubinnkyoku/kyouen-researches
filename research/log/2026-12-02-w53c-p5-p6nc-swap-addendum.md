# 2026-12-02 w53c/w53d（addendum）: 標数2のP5/P6nc swap元の共役作用は自明 — Stab_unord ≅ F_q^+ × C₂

## 実行内容

K1526 出版（`5bbff3e7`）の直後に次候補 (a)（標数2の P5/P6nc swap の共役作用の明示）へ着手し、
同セッションで全称証明まで完結。K1526 に定理2として統合。

1. **P5（w53c.js）**: swap 族の代表 t0 = l_[1,0,0,1]κ(1,0,0) = **κ(1,0,0)**（標数2で l=I・純粋な
   Heisenberg transvection）。機械抽出で共役作用は**自明**（C(c)=c・全 c）と発見。
   q ∈ {2,4,8,16}（GF(16)=F₂[x]/(x⁴+x+1) を含む）で
   (A1) conj_t0(g(c))=g(c) 全 c、(A2) 全 q 個の swap 元（swap 性全数確認）が全 g 上で同一作用、
   (C) involution 性、全 ALL PASS。
2. **手証明（全称・標数2）**: κ(1,0,0) は e1 ↦ e1+e2 で代表ペア (e1,e1+e2) を交換・κ²=id。
   κ(1,0,0) と l_[1,0,c,1] の可換性は4基底の成分比較（標数非依存の直接計算）。
   **Stab_unord(P5) = U⁻ × ⟨κ(1,0,0)⟩ ≅ (F_q,+) × C₂**（位数 2q・K1521 と整合）。
3. **P6nc（w53d.js）**: swap 族は候補 {l_[1,0,cs,1]κ(1,0,t)} のうち**ちょうど t=1 の q 個**
   {g(cs)·κ(1,0,1)} と確定（q=2,4,8,16 全数検査・q≤8 は G0 全要素列挙で族の完整性も確認）。
   共役作用は自明。手証明: κ(1,0,1)·e1 = e1+e2+p0（丁度第2点）・κ(1,0,1)²=id・
   κ(1,0,1)=κ(1,0,0)κ(0,0,1)（後者は Z(G0)）で U⁻ を中心化。
   **Stab_unord(P6nc) = U⁻ × ⟨κ(1,0,1)⟩ ≅ (F_q,+) × C₂**。
4. **観察**: P3（奇標数中心）の swap は非自明 L 成分 l_{−I} を持ちねじれた半直積 (F_q,+)³⋊C₂ になるのに対し、
   標数2 の P5/P6nc swap は純粋な Heisenberg transvection で作用自明・**直積**になる。
   これで全 swap key（P2・P3・標数2 P5/P6nc/P6coll）の無秩序安定化群の構造が確定。

## 出版物

- `research/experiments/w53-p3-unordered-stabilizer-20261202/w53c.js`・`w53d.js`（検証器）
- `w53c-PROOF.md`（定理1・定理2の全称証明）
- `outputs/w53c_q{2,4,8,16}.txt`・`outputs/w53d_q{2,4,8,16}.txt`
- K1526 item に定理2と artifacts 追記（extended_by 系の更新）。

## 開示

- 標準11×11空盤・19 roots・二石root {60,27}・第三手 {100,108} の全 closure class は全時点 UNKNOWN・
  verdict 不消費・k-chain 測定なし（新規 WIN/LOSS 行なし）・WIN 行裁定は chain owner 待ち。
- check.py/build.py は sandbox に repo 全体が無く未実行（K1489/K1504/K1505/K1506/K1525/K1526 と同じ慣例的開示）。

## 次候補

(a) keycensus q=29,31（K1511 全ペア census 方式・q=27 が20s なので現実的）
(b) P5=P6nc 同一部分群の幾何的理由（K1525 次候補 (b)）
(c) r人・d次元への一般化。
