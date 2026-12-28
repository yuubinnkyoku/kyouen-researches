---
id: K3684
title: "BMK 全称定理 — (m,1^k) の c=k−1 自己対角線サンドイッチ z*=m−2k の証明 (例外ゼロ) と境界族 (singles c=−1 / all-ones c=n−2) の完全決定"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases: [BMK theorem, c=k-1 self-diagonal, BMK rider universal, singles line c=-1, all-ones line c=n-2]
relations:
- type: extends
  target: K3661
  note: "**BMK rider ((B+1,1^k) on bound−B, z*=B+1−2k) を全称定理化**: m≥2・k≥1・z≥0 全域 (census domain 外の低 z 帯を含む) で例外ゼロ。W(m,k,z):=H(m+2k+z−1,(m,1^k),z) on c=k−1 が sandwich(z; m−2k, (m+k) mod 2)"
- type: extends
  target: K3679
  note: BMK8 ((8,1^k) 自己対角線 62 セルの有限チェック) は m=8 インスタンス。K3679 log の次課題「rider パターンの全称化」の BMK 部分を完了"
- type: related
  target: K3683
  note: "CK3 全称定理と同一の手法 (閉包特定 → 境界族決定 → mex ケース分析 → claim のみの再帰で独立検証)。c=k−1 は c=k−3 と同じ親族・同じ閉包構造だが境界族が綺麗で例外ゼロ (CK3 は k=1, z=0 に3例外)。k=1 行のスパイク z*=m−2 は両ラインで同一。CK3 k≥2 の +2 オフセットの理由は今後の課題"
artifacts:
- path: research/experiments/bmk-theorem-1847z-20261228/NOTES-bmkthm.md
  role: proof
  note: 閉包 (Lemma 0) + E/S1/A2/R2'/K1'/MX' の補題体系和証明、CK3 との比較
- path: research/experiments/bmk-theorem-1847z-20261228/check_bmk_algebra.py
  role: verifier
  note: claim のみから再構成した What が engine と m∈[2,20]×k∈[1,20]×z∈[0,30] の 11,780 セルで完全一致 (BAD=0)。境界補題 S1/A2 (カットオフセル含む) も BAD=0
- path: research/experiments/bmk-theorem-1847z-20261228/probe_bmkclosure.py
  role: code
  note: 閉包の数値確認 (1,920 セル BAD=0) と境界族表の生成。BMK sandwich は m∈[2,12]×k∈[1,12]×z∈[0,15] で例外ゼロ
- path: research/experiments/bmk-theorem-1847z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/bmk-theorem-1847z-20261228/output/probe_bmkclosure.txt
  role: output
  note: 境界族の完全表 (singles c=−1 / all-ones c=n−2 / rows m=2,3,4 / W(m,1,z) 表)
- path: research/experiments/bmk-theorem-1847z-20261228/output/check_bmk_algebra.txt
  role: output
  note: 代数チェックの全結果 (ALL PASS)
date: 2026-12-28
scope: "engine 再帰 H (pin 447f639d) で定義される Grundy 値関数。族 (m,1^k) on c=k−1 の全 m≥2, k≥1, z≥0 (d=k−1+z, R=m+2k+z−1≥2)"
evidence: "閉包: (m,1^k) の着手は A/B/C の3種のみで全て族内に落ちる (定義的)。境界族 (empty / all-ones c=n−2 / singles c=−1) は閉じた再帰で帰納法により完全決定 (singles c=−1 は全 m≥1 で法則成立、all-ones は n mod 2 自明)。row m=2・row k=1 は境界族から帰納、rows k≥2 は子の sandwich 値の有限ケース分析 (K3683 MX と同一のケース表、k=2 特別ケースすら不要) で閉じる。数値検証 11,780 セル"
---

# BMK 全称定理

engine 再帰 H (pin 447f639d) に対し、**W(m,k,z) := H(m+2k+z−1, (m,1^k), z)**
(対角線 c=d−z=k−1、d=k−1+z) とする。
sandwich(z; z*, σ) := 2 (z=z*), 1⊕σ (z<z*), σ (z>z*)。

## 定理

**∀ m≥2, k≥1, z≥0: W(m,k,z) = sandwich(z; m−2k, (m+k) mod 2)。例外ゼロ**
(census domain d≥1 の外の低 z 帯 (d<1) を含む。W 族は R=m+2k+z−1≥2 で
R=0 ショートカット不発)。

rider 記法: bound−B 上の BMK rider (B+1,1^k) の z*=B+1−2k が **全 B≥1** で
成立。K3661/K3679 の BMK 観察の全称化。

## 証明の構成

**Lemma 0 (閉包)**: 着手は A: (m−1,1^k)@(d,z) [c=k−1、同族 m−1 行]、
B: (m,1^{k−1})@(d,z+1) [c=k−2=(k−1)−1、同族 k−1 行;
k=1 では single (m)@(d,z+1), c=−1]、C (z≥1): (m,1^k)@(d−1,z−1) [同行 z−1]
の3種のみで、族 {W} ∪ {singles c=−1} ∪ {all-ones c=n−2} ∪ {empty} が閉じる。

**Lemma E**: H(R,(),z)=0 ∀R,z。

**Lemma S1 (singles (m), c=−1, R=m+z−1)**:
**m≥1: S1(m,z) = 1⊕(m mod 2) (0≤z≤m−1), 2 (z=m), m mod 2 (z≥m+1)**。
再帰 S1(m,z)=mex{S1(m−1,z) [m≥2] or E(z+1) [m=1], [z≥1] 1⊕S1(m,z−1)}
の帰納。R=0 セルは (m,z)=(1,0) のみで値 0 が法則値 1⊕(1 mod 2)=0 に一致
(K3683 の c=−3 singles と違い m=1,2,3 の乱れた行が存在しない)。

**Lemma A2 (all-ones 1^n, c=n−2, R=2n−2+z≥2)**:
**n≥2: A2(n,z) = n mod 2 (∀z)**。スパイクなし。帰納
A2(n,z)=mex{A2(n−1,z+1), [z≥1] 1⊕A2(n,z−1)}、基底 n=2 は S1(1,·)=[0,2,1,1,…]
から全セル 0。

**Lemma R2' (row m=2)**: k=1: [2,1,1,…]; k≥2: (k+2) mod 2 (∀z)。
**両方とも BMK sandwich に一致** (k=1: z*=0; k≥2: z*=2−2k≤−2 純σ)。
k 昇順帰納 (A 子=A2(k+1,·)、B 子=S1(2,·) or 前行、C 子=同行)。

**Lemma K1' (row k=1)**: sandwich z*=m−2、**例外なし**。m 昇順帰納
(A 子=K1'(m−1)、B 子=S1(m,·)、C 子=同行)。m=2 の z=0 (スパイク):
A 子=A2(2,0)=0、B 子=S1(2,1)=1 → mex{0,1}=2 ✓。

**Lemma MX' (k≥2, m≥3)**: σ=(m+k) mod 2、z*=m−2k。子の値:
A=sandwich(z; z*−1, 1⊕σ) [row (m−1,k)、m−1≥2 は sandwich に一致 (R2')]、
B=sandwich(z+1; z*+2, 1⊕σ) [row (m,k−1)、**k=2 も同じ公式**
(B 行 (m,1) の z*_B=m−2=z*+2 ✓、評価点 z+1≥1)]、
C=1⊕sandwich(z−1; z*, σ) (z≥1)。ケース表は K3683 MX と同一:

| z | A | B | C | mex | 主張 |
|---|---|---|---|---|---|
| ≤z*−2 | σ | σ | σ | 1⊕σ | 1⊕σ ✓ |
| z*−1 | 2 | σ | σ | 1⊕σ | 1⊕σ ✓ |
| z* | 1⊕σ | σ | σ | 2 | 2 ✓ |
| z*+1 | 1⊕σ | 2 | 3 | σ | σ ✓ |
| ≥z*+2 | 1⊕σ | 1⊕σ | 1⊕σ | σ | σ ✓ |

エッジ (z=0 で C なし): z*≥2: mex{σ,σ}=1⊕σ ✓; z*=1: mex{2,σ}=1⊕σ ✓;
z*=0: mex{1⊕σ,σ}=2 ✓; z*=−1: mex{1⊕σ,2}=σ ✓; z*≤−2: mex{1⊕σ,1⊕σ}=σ ✓。

**Theorem**: 帰納順序 m(外)→k(内)→z(最内)。行 (m,k−1) を丸ごと確定後、
行 (m,k) を z 昇順に確定。基底 R2'・K1'、ステップ MX'。□

## 独立検証

check_bmk_algebra.py: claim のみから再構成した What が engine と
m∈[2,20]×k∈[1,20]×z∈[0,30] の **11,780 セルで完全一致 (BAD=0)**。
BMK sandwich 直接照合も BAD=0。境界補題 S1/A2 (カットオフセル含む) も
BAD=0。ケース分析は (m,k,z) について一様で、有限検証が全ケースを機械検証。

## エピステミック注記

11×11 は範囲外。verdicts は消費しない、全 row は adoption-pending scratch、
WIN/LOSS 判定は chain-owner 専権、check.py / build.py は未実行
(PC 到達不可、scheduled task)。本項は engine 再帰 H という数学的対象に
ついての全称命題であり、11×11 盤面や特定ゲーム盤の勝敗については
何も主張しない。
