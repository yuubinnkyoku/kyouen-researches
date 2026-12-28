---
id: K3685
title: "TT 全称定理 — (m,2,1^j) の c=j 自己対角線サンドイッチ z*=m−3−2j の証明 (例外ゼロ、BMK 定理を子として使用)"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases: [TT theorem, c=j self-diagonal, TT rider universal, (m,2,1^j) family]
relations:
- type: extends
  target: K3677
  note: "**TT 観察 §7 ((B,2,1^j) の自己対角線 c=j) を全称定理化**: T(m,j,z):=H(m+2j+z+2,(m,2,1^j),z) on c=j が sandwich(z; m−3−2j, (m+j+2) mod 2)、m≥2・j≥0・z≥0 全域で例外ゼロ"
- type: extends
  target: K3679
  note: TT7 ((7,2,1^j) 41 セルの有限チェック) は m=7 インスタンス。rider パターン (GU/BMK/TT) の TT 部分を全称化完了"
- type: depends
  target: K3684
  note: "**2→1 子が BMK ライン c=k−1 に落ちる**: (m,2,1^j) の 2 を 1 に縮小すると (m,1^{j+1}) on c=j=(j+1)−1 = W(m,j+1,z)。m=2 の A 子も (2,1^{j+1}) on c=j = W(2,j+1,z)。TT 族は自分自身 + BMK 族 (定理) のみで閉じ、新しい境界族が一切出ない"
- type: related
  target: K3683
  note: "3 定理構造: CK3 (c=k−3, 3例外) / BMK (c=k−1, 例外ゼロ) / TT (c=j, 例外ゼロ・BMK を子に持つ)。rider パターンの BMK・TT が全称定理化完了、GU は残課題"
artifacts:
- path: research/experiments/tt-theorem-1850z-20261228/NOTES-ttthm.md
  role: proof
  note: 閉包 (Lemma 0) + R2''/J0/MX'' の補題体系和証明とケース表、3 定理の構造まとめ表
- path: research/experiments/tt-theorem-1850z-20261228/check_tt_algebra.py
  role: verifier
  note: (1) probe: TT sandwich が m∈[2,12]×j∈[0,12]×z∈[0,15] の 2,288 セルで例外ゼロ。(2) claim のみの再帰 TtHat (BMK 子は K3684 主張式) が engine と m∈[2,20]×j∈[0,20]×z∈[0,30] の 12,369 セルで完全一致 (BAD=0)
- path: research/experiments/tt-theorem-1850z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/tt-theorem-1850z-20261228/output/check_tt_algebra.txt
  role: output
  note: probe + 代数チェックの全結果 (ALL PASS) と row m=2 / row j=0 の表
date: 2026-12-28
scope: "engine 再帰 H (pin 447f639d) で定義される Grundy 値関数。族 (m,2,1^j) on c=j の全 m≥2, j≥0, z≥0 (d=j+z, R=m+2j+z+2≥4)"
evidence: "閉包: (m,2,1^j) の着手は A/D/B/C の4種で、D (2→1) と m=2 の A は BMK 族 (K3684 定理) に落ち、残りは族内。row m=2 (純 j mod 2) と row j=0 (sandwich z*=m−3) を BMK の値から帰納、一般行 (m≥3, j≥1) は子の sandwich 値の有限ケース分析で閉じる。数値検証 12,369 セル"
---

# TT 全称定理

engine 再帰 H (pin 447f639d) に対し、**T(m,j,z) := H(m+2j+z+2, (m,2,1^j), z)**
(対角線 c=d−z=j、d=j+z) とする。
sandwich(z; z*, σ) := 2 (z=z*), 1⊕σ (z<z*), σ (z>z*)。

## 定理

**∀ m≥2, j≥0, z≥0: T(m,j,z) = sandwich(z; m−3−2j, (m+j+2) mod 2)。例外ゼロ**
(TT 族は R=m+2j+z+2≥4 で R=0 ショートカット不発)。

rider 記法: bound−B 上の TT rider (B,2,1^j) の z*=B−3−2j が **全 B≥2** で
成立。K3677 §7・K3679 TT7 の TT 観察の全称化。

## 証明の構成

**Lemma 0 (閉包)**: (m,2,1^j) の着手は4種:
A (m→m−1, m≥3): 同族 m−1 行 [m=2 では 2→1 は sort されて (2,1^{j+1}) on
c=j = BMK ライン → W(2,j+1,z)、K3684 定理]、
D (2→1, m≥3): (m,1^{j+1}) on c=j=(j+1)−1 = BMK ライン → W(m,j+1,z)
[K3684 定理]、B (1 を除去, j≥1): 同族 j−1 行 (c=j−1)、C (flip): 同行 z−1。
**TT 族は自分自身 + BMK 族 (定理) のみで閉じる** (新しい境界族なし)。

**Lemma R2'' (row m=2)**: T(2,j,z) = j mod 2 (∀z) (主張は z*=−1−2j<0 の
純 σ)。j 昇順帰納: A 子 = W(2,j+1,z) = 1⊕σ (j≥1) / [2,1,1,…] (j=0)、
B 子 = T(2,j−1,z+1) = 1⊕σ、C 子 = 1⊕σ から mex = σ。

**Lemma J0 (row j=0)**: sandwich z*=m−3。m=3 は直接
(T(3,0,z) = mex{T(2,0,z)=0, W(3,1,z)=[1,2,0,…], C} = [2,1,1,…] ✓)。
m≥4 は m 昇順帰納 (A=T(m−1,0,z)、D=W(m,1,z)、C)。

**Lemma MX'' (m≥3, j≥1)**: σ=(m+j+2) mod 2、z*=m−3−2j。子の値:
A=sandwich(z; z*−1, 1⊕σ)、D=sandwich(z; z*+1, 1⊕σ) [BMK: z*_W=m−2(j+1)=z*+1]、
B=sandwich(z+1; z*+2, 1⊕σ)、C=1⊕sandwich(z−1; z*, σ)。ケース表:

| z | A | D | B | C | mex | 主張 |
|---|---|---|---|---|---|---|
| ≤z*−2 | σ | σ | σ | σ | 1⊕σ | 1⊕σ ✓ |
| z*−1 | 2 | σ | σ | σ | 1⊕σ | 1⊕σ ✓ |
| z* | 1⊕σ | σ | σ | σ | 2 | 2 ✓ |
| z*+1 | 1⊕σ | 2 | 2 | 3 | σ | σ ✓ |
| ≥z*+2 | 1⊕σ | 1⊕σ | 1⊕σ | 1⊕σ | σ | σ ✓ |

エッジ (z=0 で C なし): z*≥2: mex{σ,σ,σ}=1⊕σ ✓; z*=1: mex{2,σ,σ}=1⊕σ ✓;
z*=0: mex{1⊕σ,σ,σ}=2 ✓; z*=−1: mex{1⊕σ,2,2}=σ ✓; z*≤−2:
mex{1⊕σ,1⊕σ,1⊕σ}=σ ✓。row j=0 (B なし) も同じ mex 値。

**Theorem**: 帰納順序 m(外)→j(内)→z(最内)。基底 R2''・J0、ステップ MX''。
A 子の行 m−1=2 も一般公式と一致 (sandwich(z; −2−2j, 1⊕σ) = j mod 2 ✓)。□

## 独立検証

check_tt_algebra.py: (1) TT sandwich が m∈[2,12]×j∈[0,12]×z∈[0,15] の
**2,288 セルで例外ゼロ** (domain 外低 z 帯含む)。(2) claim のみから
再構成した TtHat (BMK 子は K3684 の主張式、TT 子は mex) が engine と
m∈[2,20]×j∈[0,20]×z∈[0,30] の **12,369 セルで完全一致 (BAD=0)**。
ケース分析は (m,j,z) について一様で、有限検証が全ケースを機械検証。

## エピステミック注記

11×11 は範囲外。verdicts は消費しない、全 row は adoption-pending scratch、
WIN/LOSS 判定は chain-owner 専権、check.py / build.py は未実行
(PC 到達不可、scheduled task)。本項は engine 再帰 H という数学的対象に
ついての全称命題であり、11×11 盤面や特定ゲーム盤の勝敗については
何も主張しない。
