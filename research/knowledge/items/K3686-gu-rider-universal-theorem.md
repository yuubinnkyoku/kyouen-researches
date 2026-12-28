---
id: K3686
title: "GU rider 全称定理 — (m,1^k) の c=k−2 対角線サンドイッチ z*=3−m=w* の証明 (例外ゼロ、rider パターン全完了)"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases: [GU rider theorem, c=k-2 diagonal, GU rider universal, (m,1^k) GU family]
relations:
- type: extends
  target: K3658
  note: "**GU w* sandwich 定理の (m,1^k) 族インスタンスを全称証明**: G(m,k,z):=H(m+2k+z−2,(m,1^k),z) on c=k−2 が sandwich(z; 3−m, (m+k) mod 2)。z*=3−m は (m,1^k) の w*=(m−1)−2(m−2)=3−m と完全一致、m≥2・k≥1・z≥0 全域で例外ゼロ。GU rider ((B,1^k) on bound−B、B≥4 で純 σ) が全称的に確定"
- type: extends
  target: K3679
  note: "GU7 ((7,1^k) 有限チェック) は m=7 インスタンス。**rider パターン (GU/BMK/TT) の 3 rider がすべて全称定理化完了** (K3684 BMK・K3685 TT に続き最後のピース)"
- type: related
  target: K3684
  note: "手法同一 (自己閉包 + singles/all-ones 境界族 + mex ケース分析)。GU の z*=3−m は k 非依存で 3 rider で唯一 (BMK z*=m−2k、TT z*=m−3−2j は k/j 依存)"
- type: related
  target: K3685
  note: "TT が BMK を子の値として使用するのと対照的に、GU は自分自身 + singles c=−2 + all-ones c=n−3 のみで閉じ、外部定理に依存しない"
- type: related
  target: K3683
  note: "4 定理構造表: CK3 (c=k−3, 3例外) / BMK (c=k−1, 例外ゼロ) / GU (c=k−2, 例外ゼロ) / TT (c=j, 例外ゼロ)。singles・all-ones 境界族は c が下がるほど乱れる (c=−1 全 m 綺麗 → c=−2 m≤2 乱れ → c=−3 m≤3 乱れ)"
artifacts:
- path: research/experiments/gu-theorem-1905z-20261228/NOTES-guthm.md
  role: proof
  note: 閉包 (Lemma 0) + S2/A3/R2''/K1''/MX'' の補題体系和証明とケース表、4 定理の構造まとめ表
- path: research/experiments/gu-theorem-1905z-20261228/check_gu_algebra.py
  role: verifier
  note: claim のみの再帰 Ghat (S2/A3 補題込み) が engine と m∈[2,20]×k∈[1,20]×z∈[0,30] の 11,780 セルで完全一致 (BAD=0)、GU 主張式も BAD=0、境界補題も BAD=0
- path: research/experiments/gu-theorem-1905z-20261228/probe_gurider.py
  role: probe
  note: (1) 純 σ からの逸脱が m=2 (z0,z1) と m=3 (z0) のみ → sandwich z*=3−m。(2) mex 閉包 2,688 セル BAD=0。(3) 境界族表 (S2/A3/row m=2/row k=1)
- path: research/experiments/gu-theorem-1905z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/gu-theorem-1905z-20261228/output/check_gu_algebra.txt
  role: output
  note: 代数チェック全結果 (ALL PASS、境界 ALL PASS)
- path: research/experiments/gu-theorem-1905z-20261228/output/probe_gurider.txt
  role: output
  note: probe 全結果 (sandwich 完全成立・mex 閉包 BAD=0・境界族表)
date: 2026-12-28
scope: "engine 再帰 H (pin 447f639d) で定義される Grundy 値関数。族 (m,1^k) on c=k−2 の全 m≥2, k≥1, z≥0 (d=k−2+z, R=m+2k+z−2)"
evidence: "閉包: (m,1^k) on c=k−2 の着手は A (m−1 行、m=2 は all-ones c=n−3)・B (k−1 行 = 自己閉包、k=1 は singles c=−2)・C (同行) の3種で、外部定理に依存せず自分自身 + 2 境界族のみ。境界補題 S2 (singles c=−2: m≥3 で m mod 2) と A3 (all-ones c=n−3: 全 n≥2 で sandwich z*=2 一様) を帰納法で証明し、row m=2 (z*=1)・row k=1・一般行 (m≥3, k≥2、B は z+1>z* が常に成立し 1⊕σ) の mex ケース分析で全行が閉じる。数値検証 11,780 セル ALL PASS + probe 2,688+ セル"
---

# GU rider 全称定理

## 主定理

∀ m≥2, k≥1, z≥0:

G(m,k,z) := H(m+2k+z−2, (m,1^k), z)  (対角線 c=d−z=k−2)

**G(m,k,z) = sandwich(z; 3−m, (m+k) mod 2)**

- sandwich(z; z*, σ) := 2 (z=z*)、1⊕σ (z<z*)、σ (z>z*)。
- z* = 3−m は **m のみに依存** (3 rider で唯一の k 非依存 z*)。
  m=2: z*=1、m=3: z*=0、m≥4: 純 σ。
- **例外ゼロ** (m=2・m=3 の低 z スパイクも sandwich の一部であり、
  domain 外の例外は K3683 CK3 と違い一切ない)。
- z* = 3−m = (m−1)−2(m−2) は GU (K3658) の w* そのもの →
  **K3658 の rider 部分 ((m,1^k) 族) の全称証明**。

## 証明の骨子

1. **閉包**: B 子 (1 を除去) は (m,1^{k−1})@(d,z+1) on c=k−3=(k−1)−2、
   すなわち **GU 族自身の k−1 行** (自己閉包。CK3 ラインは k−4 なので
   K3683 は不要)。m=2 の A 子は all-ones 1^{k+1} on c=n−3、k=1 の B 子は
   single (m) on c=−2 の 2 境界族。
2. **境界補題**: S2 (singles c=−2: m=1: [1,0,2,1,…]、m=2: [0,2,0,…]、
   m≥3: m mod 2) と A3 (all-ones c=n−3: 全 n≥2 で sandwich(z; 2, n mod 2)、
   スパイク z*=2 が一様) を帰納法で証明。
3. **mex ケース分析**: m≥3 では z*=3−m≤0 より B 子は常に z+1>z* で 1⊕σ。
   A は z*+1 スパイク、C は z* スパイクの 1⊕ 関数で、K3684/K3685 と
   同一のケース表で全行が閉じる。row m=2 は A3 のスパイク (z=2) が
   A 子に入るため個別ケース (z=0,1,2,≥3) で確認。
4. **独立検証**: claim のみの再帰 Ghat が engine と 11,780 セルで完全一致。

## rider パターン全完了

K3679 の 3 rider 観察 (GU/BMK/TT) がすべて全称定理化された:

| rider | 定理 | ライン | z* | 例外 |
|---|---|---|---|---|
| GU | K3686 | c=k−2 | 3−m (=w*, k 非依存) | ゼロ |
| BMK | K3684 | c=k−1 | m−2k | ゼロ |
| TT | K3685 | c=j | m−3−2j | ゼロ |

(CK3 (K3683, c=k−3) は rider ではないが同一手法の第 1 定理。)

## エピステミック定型文

11×11 は範囲外。verdicts は消費しない、全 row は adoption-pending scratch、
WIN/LOSS 判定は chain-owner 専権、check.py / build.py は未実行 (PC 到達不可、
scheduled task)。本定理の検証は engine 再帰 H (pin 447f639d) の数値照合と
補題体系和証明のみ。
