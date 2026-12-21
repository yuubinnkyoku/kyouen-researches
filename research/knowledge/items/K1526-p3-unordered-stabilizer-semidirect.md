---
id: K1526
title: "P3無秩序安定化群の半直積構造とswap共役作用の明示: Stab_unord(e2,e2+p0) ≅ (F_q,+)³⋊C₂・φ(c,c0,x3)=(c,c−c0,x3+c−2c0)（全標数）・全swap元が同一φを誘導（S3可換性から）。K1525次候補(a)のP3部分を解決。定理2（addendum）: 標数2のP5/P6nc swap元（κ(1,0,0)・κ(1,0,1)）の共役作用は自明でStab_unord≅F_q^+×C₂（直積）"
kind: theorem
status: proved
topics: [geometry, group-theory, verification]
aliases: [w53, p3-unordered-stabilizer-semidirect, swap-conjugation-action]
relations:
  - {type: extends, target: K1525, note: "K1525が順序対安定化群S3≅(F_q,+)³（可換）と無秩序化の構造系（P2・標数2P6coll）を与えたのに対し、P3の無秩序安定化群を半直積として完全決定し、swap元の共役作用を閉形式で明示。K1525次候補(a)（P3無秩序拡大のswap元の共役作用の明示）を解決。"}
  - {type: extends, target: K1522, note: "K1522のswap族（P3: l_[−1,0,c,−1]κ(c0,−1,x3)・q³個）が全て同一の自己同型φを誘導すること（swap cosetの一意性）を、t0²=idとS3可換性から全称証明。"}
  - {type: extends, target: K1521, note: "無秩序位数2q³（K1521位数表）とStab_unord=S3∪S3·t0の半直積分解が整合。"}
artifacts:
  - {path: research/experiments/w53-p3-unordered-stabilizer-20261202/w53-PROOF.md, role: proof, note: "全称証明: t0=l_{−I}κ(0,−1,0)が位数2のswap元（成分計算）・共役作用の閉形式φ(g(c,c0,x3))=g(c,c−c0,x3+c−2c0)（4基底の成分比較・全標数）・全swap元同一φ（t·t0∈S3可換）・固定部分群と導入群の系（奇標数で固定側(f_q,+)²・標数2で{(0,0,x3)}）"}
  - {path: research/experiments/w53-p3-unordered-stabilizer-20261202/w53.js, role: verifier, note: "独立実装（ガウス消去のt⁻¹・decode照合）でq=2,3,4,5,7,8,9,11,13の9値: A1 conj_t0=φ全要素・A2 全swap q³個が同一φ（swap性全数確認）・B φ(gh)=φ(g)φ(h)全ペア（q⁶・q=13で4,826,809ペア）・C φ²=id・D coset構造。全ALL PASS。"}
  - {path: research/experiments/w53-p3-unordered-stabilizer-20261202/README.md, role: manifest, note: "主張表・再現方法・実行環境開示"}
  - {path: research/experiments/w53-p3-unordered-stabilizer-20261202/outputs/w53_q13.txt, role: output, note: "q=13 ALL PASS・13.7s（B全ペア含む）"}
  - {path: research/experiments/w53-p3-unordered-stabilizer-20261202/w53c-PROOF.md, role: proof, note: "定理2（addendum・全称・標数2）: P5 swap元κ(1,0,0)とP6nc swap元κ(1,0,1)は純粋Heisenberg transvectionで位数2・U⁻を中心化し共役作用は自明。Stab_unord(P5)=U⁻×⟨κ(1,0,0)⟩≅(F_q,+)×C₂・Stab_unord(P6nc)=U⁻×⟨κ(1,0,1)⟩≅(F_q,+)×C₂。P6nc swap族は{l_[1,0,cs,1]κ(1,0,1)}（ちょうどq個）。"}
  - {path: research/experiments/w53-p3-unordered-stabilizer-20261202/w53c.js, role: verifier, note: "標数2のP5: q=2,4,8,16（GF(16)含む）でA1 conj自明・A2 全swap同一作用・C involution。全ALL PASS。"}
  - {path: research/experiments/w53-p3-unordered-stabilizer-20261202/w53d.js, role: verifier, note: "標数2のP6nc: 候補q²個全検査でswap族={g(cs)κ(1,0,1)}（q個）と確定（q≤8はG0全要素列挙で族の完整性も確認）・共役作用自明。q=2,4,8,16全ALL PASS。"}
  - {path: research/log/2026-12-02-w53c-p5-p6nc-swap-addendum.md, role: log, note: "addendum実行ログ"}

---

# K1526: P3 無秩序安定化群の半直積構造と swap 共役作用の明示

## 定理（全称・証明済み・全標数）

設定は K1525 と同一（V = F_q⁴、p0 = e3、G0 = K⋊L）。P3 代表ペア (e2, e2+p0) について:

1. **t0 := l_{−I} κ(0,−1,0) は位数 2 の swap 元**（t0(e2) = −(e2+p0)、t0(e2+p0) = −e2、t0² = id）。
2. **共役作用の閉形式**: S3 = {g(c,c0,x3) = l_[1,0,c,1]κ(c0,0,x3)} ≅ (F_q,+)³（可換・成分加法則）に対し
   **t0 g(c,c0,x3) t0⁻¹ = g(c, c−c0, x3+c−2c0)**。
   行列表現は (c,c0,x3) 基底で φ = [[1,0,0],[1,−1,0],[1,−2,1]]。
3. **全 swap 元が同一の φ を誘導**: 任意の swap 元 t に対し t·t0 ∈ S3（swap∘swap = ordered）で、
   S3 の可換性から conj_t = φ。swap 族（K1522）の q³ 個は全てこの性質を持つ。
4. **主定理**: Stab_unord(e2, e2+p0) = S3 ∪ (S3·t0) ≅ **(F_q,+)³ ⋊ C₂**（位数 2q³・K1521 位数表と整合）。

## 系（全称）

- φ は (F_q,+)³ の位数 2 の自己同型（φ² = id）。
- 固定部分群: 奇標数で {(c, c/2, x3)} ≅ (F_q,+)²、標数 2 で {(0,0,x3)}。
- 導入群 [Stab_unord, Stab_unord] = im(φ−1): 奇標数で S3 全体（冪零でない非可換構造）、
  標数 2 で {(0,c0,c)} ≅ (F_q,+)²。

## 現在の根拠

- 全称証明: w53-PROOF.md（4基底の成分比較、全標数で有効・char 2 を含む）。
- 機械検証（補助・実装独立性）: w53.js が独立実装（ガウス消去による逆元・decode による l·κ 分解照合）で
  q ∈ {2,3,4,5,7,8,9,11,13} で (A1) conj_t0 = φ を全 g、(A2) 全 q³ 個の swap 元（swap 性も全数確認）が
  同一 φ、(B) φ(gh) = φ(g)φ(h) を全 q⁶ ペア（q=13 で 4,826,809 ペア）、(C) φ² = id、
  (D) t² ∈ S3・swap·S3 ⊆ swap coset、を検証し全 ALL PASS。

## 定理2（addendum・全称・標数2）: P5/P6nc の swap 元と Stab_unord ≅ F_q^+ × C₂

- **P5**: t0 = κ(1,0,0) は位数2の swap 元（e1 ↦ e1+e2）で U⁻ を中心化（κ(1,0,0) と l_[1,0,c,1] の
  可換性は4基底の成分比較）。**Stab_unord(P5) = U⁻ × ⟨κ(1,0,0)⟩ ≅ (F_q,+) × C₂**（位数 2q）。
  swap 族 = {g(cs)·κ(1,0,0)}（q 個）は全て同一（自明）作用を誘導。
- **P6nc**: t0' = κ(1,0,1) は位数2の swap 元（e1 ↦ e1+e2+p0・丁度代表ペアの第2点）で
  κ(1,0,1) = κ(1,0,0)·κ(0,0,1)（中心）より U⁻ を中心化。
  **Stab_unord(P6nc) = U⁻ × ⟨κ(1,0,1)⟩ ≅ (F_q,+) × C₂**（位数 2q）。
  swap 族 = {l_[1,0,cs,1]κ(1,0,1)}（ちょうど q 個・候補 q² 個の全数検査で t=1 に限ると確定・
  q≤8 は G0 全要素列挙で族の完整性確認）。
- 観察: P3（奇標数中心）の swap は非自明な L 成分 l_{−I} を持ちねじれ半直積 (F_q,+)³⋊C₂ になるのに対し、
  標数2 の P5/P6nc swap は純粋な Heisenberg transvection で作用自明・直積になる。
  **これで全 swap key（P2・P3・標数2 P5/P6nc/P6coll）の無秩序安定化群の構造が確定。**

## 限界・接続

- P3 のみ。P2・標数2 P6coll の無秩序構造は K1525 の系で処理済み。
  標数2の P5/P6nc swap の共役作用は定理2で解決済み。swap key 全体の無秩序安定化群構造が確定。
- 11×11標準盤・19 roots・二石root {60,27}・第三手 {100,108} の全 closure class は全時点 UNKNOWN・
  verdict 不消費・k-chain 測定なし（新規 WIN/LOSS 行なし）・WIN 行裁定は chain owner 待ち。
- check.py/build.py は sandbox に repo 全体が無く未実行（K1489/K1504/K1505/K1506/K1525 と同じ慣例的開示）。
