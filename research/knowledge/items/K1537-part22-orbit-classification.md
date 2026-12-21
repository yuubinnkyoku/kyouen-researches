---
id: K1537
title: "part22 4点集合（p0 通過2直線×各2点）の G0 軌道の完全分類定理: ι = ΔhA·ΔhB/D(dA,dB) の F_q^×/{±1} 類による全称分類、軌道数 奇 (q−1)/2・偶 q−1、安定化群 奇4元 V₄・偶8元、kernel・diag・swap の明示語、SL(2,q) 全射性の初等証明"
kind: proposition
status: proved
topics: [geometry, group-theory, verification]
aliases: [w65, part22-orbit-classification, part22-iota-theorem]
relations:
  - {type: extends, target: K1536, note: "K1536 の予想セクション（part22 軌道数 奇 (q−1)/2・偶 q−1）を全称証明し、residual split の大域不変量を ι の {±1} 類として確定。K1536 が purity で弾いた素朴不変量群の失敗原因は D(dA,dB) 補正の欠落と特定。"}
  - {type: depends_on, target: K1527, note: "像位数 q³(q²−1) と中心 Z = ⟨τ_{p0}⟩ の H 上自明性（補題Z）を前提として使う。"}
  - {type: depends_on, target: K1531, note: "H 内三点の軌道分類の枠組み（方向×高さの座標、K1530 定理B の高さ不変量）の上に4点版を構成。"}
  - {type: verifies, target: K1536, note: "定理の有限側を独立センサスで検証（q∈{2,3,4,5,7,8,9,11,13,16,25} に拡張、軌道数・stab・purity 全PASS）。"}
artifacts:
  - {path: research/experiments/w65-part22-orbit-classification-20261202/proof.md, role: proof, note: "全称証明: 形状補題（[[A,0],[a,1]]・A∈SL(2,q)）、ラベル付き ι の λ キャンセルによる厳密保存、SL(2,q) 生成の明示恒等式（D(t) = U(1)L(t−1)U(−t⁻¹)L(−t(t−1))・J_x = U(x)L(−x⁻¹)U(x)・LDU 分解）、kernel 明示語 K0/K2、正準形 S_c への帰着、安定化群 4/8 元の完全列挙、軌道数×サイズ=part22 総数の計数恒等式。"}
  - {path: research/experiments/w65-part22-orbit-classification-20261202/README.md, role: manifest, note: "主張と根拠の区別、数値表（q≤25・11体）、再現方法、慣例的開示。"}
  - {path: research/experiments/w65-part22-orbit-classification-20261202/w65.js, role: verifier, note: "part22 全数 BFS センサス: 軌道数・stab 一様性・ι purity/injectivity・f(pair)=canon(D) を q∈{2,3,4,5,7,8,9,11,13,16,25} で全 PASS。q=25 は 29,250,000 集合を 73.3s。"}
  - {path: research/experiments/w65-part22-orbit-classification-20261202/w65b.js, role: verifier, note: "V1: ラベル付き ι の生成元レベル厳密不変性（q≤11 全数・13以上標本10⁵・失敗0）。V3(q≤9): 行列全列挙で |G0|=q⁴(q²−1)・A-block 像=SL(2,q) ちょうど・kernel (a0,a2) 一様重複度 q・diag/swap fiber 各 q³。V4: kernel 語 K0=τ_{e2}^{q−1}τ_{e2+p0}→(1,0)・K2=τ_{e0}^{q−1}τ_{e0+p0}→(0,−1)、diag/swap 族の実語（word≤6）と H 作用形を直接照合。"}
  - {path: research/experiments/w65-part22-orbit-classification-20261202/w65c.js, role: verifier, note: "証明の明示恒等式の独立数値検証（全11体・23,000+ 検査・失敗0）: D(t) 語・J_x 語・SL(2,q) 全要素の LDU/JDU 分解・安定化群積 M1·W1=W2。"}
  - {path: research/experiments/w65-part22-orbit-classification-20261202/outputs/w65_out_q25.txt, role: output, note: "最大ケース: 12 軌道・stab 4・ι 値 1,2,5,6,7,8,9,10,11,12,13,14（GF(25) で平方類と一致しない値を含む完全リスト）"}
  - {path: research/experiments/w65-part22-orbit-classification-20261202/outputs/w65_out_q16.txt, role: output, note: "GF(16): 15 軌道 = q−1・stab 8。偶数体で F_q^×/{±1} = F_q^× が崩れないことを確認"}
  - {path: research/experiments/w65-part22-orbit-classification-20261202/outputs/w65b_out_q9.txt, role: output, note: "V3 全列挙最大: |G0|=524,880・A-blocks=720=|SL2(9)|・kernel 81 組 (a0,a2) 一様重複度 9・diag 7/swap 8 fibers 各 729"}
  - {path: research/experiments/w65-part22-orbit-classification-20261202/outputs/w65c_out.txt, role: output, note: "恒等式検証: 全11体で fails=0"}
---

## 命題・範囲

任意の素数冪 q（GF(4)/GF(8)/GF(9)/GF(16)/GF(25) などの拡大体を含む）に対し、
H = p0^⊥ 内の part22 4点集合（p0 を通る相異なる2直線に属する H の点 4個、
各直線に2個）への G0 = ⟨τ_u : u ∈ H⟩ の誘導像の軌道を完全分類する:

1. **分類子**: 各直線上の2点の（正準方向での）高さ差 ΔhA, ΔhB と方向ベクトルの
   行列式 D(dA,dB) に対し、**ι = ΔhA·ΔhB/D(dA,dB) ∈ F_q^×**。
   ラベル付き配置では ι は全 G0 要素で厳密に保存し、順序なし集合では
   F_q^×/{±1} の類まで保存する。
2. **完全性**: 同じ類を持つ2集合は同じ軌道に属す。よって軌道数は
   q 奇数: (q−1)/2、q 偶数: q−1。
3. **安定化群**: 正準代表 S_c = {線0 の高さ 0,1} ∪ {線∞ の高さ 0,c} の
   安定化群は（有効像 G0|_H で）奇数 q: 4 元 {id, M1, W1, W2} ≅ C₂×C₂
   （M1 = (A=−I, a0=−1, a2=−c) 両線内同時交換、W1/W2 線交換）、
   偶数 q: 8 元（kernel (a0,a2) ∈ {0,1}×{0,c} と swap 4 元）。
   ((q−1)/2 または (q−1)) × q³(q²−1)/4or8 = C(q+1,2)C(q,2)² が
   両パリティで代数的に成立する。
4. **構造補題**: 全 M ∈ G0 は [[A,0],[a,1]]（A ∈ SL(2,q), a ∈ F_q²）の形で、
   A-block 写像 G0 → SL(2,q) は全射（明示語で初等証明）、
   kernel は F_q²（高さ平行移動）× Z = ⟨τ_{p0}⟩（位数 q・H 上自明）。

## 現在の根拠と限界

- 証明は proof.md に全称記述（補題1〜5・定理・安定化群列挙・計数恒等式）。
  用いるのは生成元の形状計算、積閉性、λ キャンセル、SL(2,q) の
  U/L 生成の明示恒等式、Borel の軌道論法のみで、外的な定理参照は
  像位数（K1527 補題Z）に限る。
- 有限側の独立検証は三系統: センサス w65（11体・part22 全数・73.3s@q25）、
  検証器 w65b（V1 不変性・V3 行列全列挙・V4 明示語）、恒等式検証 w65c
  （明示語を含む SL2 分解の全要素照合）。全PASS。
- q=27 以上の有限検証は未実施（実行時間制限）。定理自体は証明済みで
  q に依存しない。
- 偶数 q の安定化群 8 元のうち kernel 4 元は H 上の作用が
  (a0,a2) ∈ {0,1}×{0,c} の平行移動で、鏡像 M1 と偶数体では一致する
  （−1 = 1）。奇数 q の V₄ は w65 センサスの stab=4 と一致。

## 意義

- K1536 の part22 residual split は大域不変量 ι で完全に説明され、
  「4点 sieve の purity は三点クラスと ι で閉じる」ことが確定。
- part4・part211・part1111 の残差分裂（K1536）には本定理の方法は
  直接適用されず、それぞれ別の構造（AGL 部分群・PSL(2,q) 4点作用）
  が必要なことを、ι の取り方の特殊性（2直線×2点でのみ λ キャンセルが
  働く）が示唆する。

## 慣例的開示

- 標準 11×11 空盤・二石 root・全 closure class は全時点 UNKNOWN・
  verdict 不消費・k-chain 測定なし。
- check.py / build.py は sandbox に repo 全体がなく未実行（慣例的開示）。
