---
id: K3683
title: "CK3 全称定理 — (m,1^k) の c=k−3 対角線サンドイッチの証明と境界族 (singles c=−3 / all-ones c=n−4) の完全決定"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases: [CK3 theorem, c=k-3 diagonal closure, singles line c=-3, all-ones line c=n-4, row m=2 law]
relations:
- type: extends
  target: K3679
  note: "**K3679 の CK3 法則 (m∈[5,9] の有限観察、420 セル) を全称定理化**: m≥2・k≥1・z≥0 全域 (census domain d≥1 の外の低 z 帯を含む) で証明。k≥2 は例外なし、k=1 は z=0 (d=−2、domain 外) に厳密に3例外。K3678 の (5,1^k) 異常は sandwich どおり (domain 内) と確定"
- type: extends
  target: K3678
  note: bound−6 census の (5,1^k) 異常の最終位置づけ: CK3 の m=5 インスタンスであり、例外セルではない"
- type: related
  target: K3661
  note: BMK rider (B+1,1^k) c=k−1 の全称化に本稿の手法 (閉包特定 → 境界族決定 → mex ケース分析) が直接転用可能。TT rider ((B,2,1^j) c=j) は B 子が (m,1^j) に落ちる構造差のみ"
artifacts:
- path: research/experiments/ck3-theorem-1844z-20261228/NOTES-ck3thm.md
  role: proof
  note: 閉包 (Lemma 0) + E/AO/S/R2/K1/MX の補題体系和証明とケース表、残る課題
- path: research/experiments/ck3-theorem-1844z-20261228/check_ck3_algebra.py
  role: verifier
  note: claim のみから再構成した Vhat (境界行=補題公式、他=mex) が engine と m∈[2,20]×k∈[1,20]×z∈[0,30] の 11,780 セルで完全一致 (BAD=0)。境界補題 AO/S (R≤0 カットオフセル含む) も BAD=0
- path: research/experiments/ck3-theorem-1844z-20261228/probe_ck3closure.py
  role: code
  note: 閉包の数値確認 (1,920 セル BAD=0) と境界族表の生成。CK3 sandwich は m∈[2,12]×k∈[1,12]×z∈[0,15] で3例外のみ
- path: research/experiments/ck3-theorem-1844z-20261228/engine.py
  role: code
  note: pin 447f639d (mw5/mw6/mw7 キットと同一 blob)
- path: research/experiments/ck3-theorem-1844z-20261228/output/probe_ck3closure.txt
  role: output
  note: 境界族の完全表 (singles c=−3 / all-ones c=n−4 / rows m=2,3,4 / V(m,1,z) 表)
- path: research/experiments/ck3-theorem-1844z-20261228/output/check_ck3_algebra.txt
  role: output
  note: 代数チェックの全結果 (ALL PASS)
date: 2026-12-28
scope: "engine 再帰 H (pin 447f639d) で定義される Grundy 値関数。族 (m,1^k) on c=k−3 の全 m≥2, k≥1, z≥0 (d=k−3+z, R=m+2k+z−3≥1)。census domain (d≥1) はその部分集合"
evidence: "閉包: (m,1^k) の着手は A/B/C の3種のみで全て族内に落ちる (定義的)。境界族 (empty / all-ones / singles) はそれぞれ閉じた再帰で帰納法により完全決定。row m=2・row k=1 は境界族から帰納、rows k≥2 は子の sandwich 値の有限ケース分析 (mex 表) で閉じる。数値検証 11,780 セルはケース分析の一様性により全ケースを機械検証"
---

# CK3 全称定理

engine 再帰 H (pin 447f639d): H(R,X,z) は R=0 で 0、着手は
{トークン x≥2 を x−1 へ (R−1, 同 z)}、{トークン 1 を除去 (R−1, z+1)}、
{z≥1 のとき flip: 1⊕H(R−1,X,z−1)}、戻り値 = mex。

**V(m,k,z) := H(m+2k+z−3, (m,1^k), z)** (対角線 c=d−z=k−3、d=k−3+z)。
sandwich(z; z*, σ) := 2 (z=z*), 1⊕σ (z<z*), σ (z>z*)。

## 定理

∀ m≥2, k≥1, z≥0 (V 族では R=m+2k+z−3≥1 につき R=0 ショートカット不発):

- **k≥2**: V(m,k,z) = sandwich(z; m+2−2k, (m+k) mod 2)。**例外なし**。
- **k=1**: V(m,1,z) = sandwich(z; m−2, (m+1) mod 2)。ただし厳密に3例外:
  **V(2,1,0)=1, V(3,1,0)=0, V(4,1,0)=2** (いずれも z=0, d=−2 で census
  domain d≥1 の外)。

**系**: census domain (d≥1) では例外ゼロ、全 m≥2・k≥1・z≥0 で成立。
K3679 の CK3 (m∈[5,9], k∈[1,10], z∈[0..8], 420 セルの計算観察) は
m≥2・全 z へ拡張された上で全称定理化された。

## 証明の構成

**Lemma 0 (閉包)**: (m,1^k) の相異なるトークン値は m, 1 のみで、着手は
A: (m−1,1^k)@(d,z) [c=k−3、同族 m−1 行]、B: (m,1^{k−1})@(d,z+1)
[c=k−4=(k−1)−3、同族 k−1 行; k=1 では single (m)@(d,z+1), c=−3]、
C (z≥1): (m,1^k)@(d−1,z−1) [c=k−3、同行 z−1] の3種。族
{V} ∪ {singles c=−3} ∪ {all-ones c=n−4} ∪ {empty} は閉じる。

**Lemma E**: H(R,(),z)=0 ∀R,z (flip 鎖は z=0 で空着手)。

**Lemma AO (all-ones 1^n, c=n−4, R=2n−4+z)**:
A1(1,·)=[1,1,0,2,1,1,…]、A1(2,·)=[0,2,0,0,…]、A1(3,·)=[0,2,1,1,…]、
**n≥4: A1(n,z)=n mod 2 (∀z)**。再帰 A1(n,z)=mex{A1(n−1,z+1), [z≥1]
1⊕A1(n,z−1)} の帰納。カットオフ (R≤0) は (n,z)=(1,0),(1,1),(1,2),(2,0)
のみで明示的に処理。

**Lemma S (singles (m), c=−3, R=m+z−3)**:
S(1,·)=A1(1,·)、S(2,·)=[0,0,2,0,0,…]、S(3,·)=[0,2,0,2,1,1,…]、
**m≥4: S(m,z)=1⊕(m mod 2) (0≤z≤m−1), 2 (z=m), m mod 2 (z≥m+1)**。
再帰 S(m,z)=mex{S(m−1,z), [z≥1] 1⊕S(m,z−1)}。カットオフ (R≤0) は
(m,z)=(1,0),(1,1),(1,2),(2,0),(2,1),(3,0) のみ。

**Lemma R2 (row m=2)**: V(2,1,z)=1 ∀z; V(2,2,z)=[2,0,0,…];
**k≥3: V(2,k,z)=(k+2) mod 2 (∀z)**。k 昇順帰納 (A 子=A1(k+1,·)、
B 子=S(2,·) or 前行、C 子=同行)。row 2 は k≥2 の sandwich 公式と
全セル一致し、MX で m−1=2 を一様に扱える。

**Lemma K1 (row k=1)**: m=2: ≡1、m=3: [0,2,0,0,…]、m=4: [2,0,2,1,1,…]
(sandwich z*=m−2 から z=0 のみ外れる3例外)、**m≥5: sandwich z*=m−2 (全 z)**。
m 昇順帰納 (A 子=K1(m−1)、B 子=S(m,·)、C 子=同行)。m=5 の z=0 は
A 子に例外セル V(4,1,0)=2 を取るが mex{2, S(5,1)=0}=1=1⊕σ で成立。

**Lemma MX (k≥2, m≥3)**: σ=(m+k) mod 2、z*=m+2−2k とおく。子の値は
A=sandwich(z; z*−1, 1⊕σ) [row (m−1,k)、m−1≥2 は sandwich に一致]、
B= k≥3: sandwich(z+1; z*+2, 1⊕σ) [row (m,k−1)] /
k=2: sandwich(z+1; m−2, 1⊕σ) [row (m,1)、評価点 z+1≥1 で K1 例外に不接触]、
C=1⊕sandwich(z−1; z*, σ) (z≥1)。ケース表:

| z | A | B(k≥3) | B(k=2) | C | mex | 主張 |
|---|---|---|---|---|---|---|
| ≤z*−2 | σ | σ | σ | σ | 1⊕σ | 1⊕σ ✓ |
| z*−1 | 2 | σ | 2 | σ | 1⊕σ | 1⊕σ ✓ |
| z* | 1⊕σ | σ | 1⊕σ | σ | 2 | 2 ✓ |
| z*+1 | 1⊕σ | 2 | 1⊕σ | 3 | σ | σ ✓ |
| ≥z*+2 | 1⊕σ | 1⊕σ | 1⊕σ | 1⊕σ | σ | σ ✓ |

エッジ (z=0 で C なし): z*≥2: mex{σ,σ}=1⊕σ ✓; z*=1: mex{2,σ}=1⊕σ ✓
(k=2 は σ=(z*+k) mod 2=1 より mex{2,2}=0=1⊕σ ✓); z*=0 (k≥3):
mex{1⊕σ,σ}=2 ✓ (k=2 の z*=0 は m=2 で不成立ケース); z*=−1:
mex{1⊕σ,2}=σ ✓; z*≤−2: mex{1⊕σ,1⊕σ}=σ ✓。

**Theorem**: 帰納順序 m(外)→k(内)→z(最内)。行 (m,k−1) を丸ごと確定後、
行 (m,k) を z 昇順に確定。基底 R2・K1、ステップ MX。□

## 独立検証

check_ck3_algebra.py: claim のみから再構成した Vhat が engine と
m∈[2,20]×k∈[1,20]×z∈[0,30] の **11,780 セルで完全一致 (BAD=0)**。
CK3 sandwich 直接照合も BAD=0。境界補題 AO/S も R≤0 カットオフセルを
含め BAD=0。ケース分析は (m,k,z) の特定値を参照しない (一様) なので、
この有限検証は証明の全ケースを機械的に検証する。
probe_ck3closure.py: 閉包 1,920 セル BAD=0、境界族の完全表を生成。

## エピステミック注記

11×11 は範囲外。verdicts は消費しない、全 row は adoption-pending scratch、
WIN/LOSS 判定は chain-owner 専権、check.py / build.py は未実行
(PC 到達不可、scheduled task)。本項は engine 再帰 H という数学的対象に
ついての全称命題であり、11×11 盤面や特定ゲーム盤の勝敗については
何も主張しない。
