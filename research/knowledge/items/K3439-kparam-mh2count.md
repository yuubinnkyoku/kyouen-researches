---
id: K3439
title: "M-H2-COUNT（全称・K3438 open question 1 解決: m=h² 型 Case-A root-2 積分解の帯ごとの個数公式 N(h) = 0 (h 奇) / #{(e,f): 1≤e≤2a−1, f|u², 2^e·f < 2^a·u} (h=2^a·u・u 奇)・d=t−h の偶約数条件 v₂(d)∈[1,2a−1] と d<h からの導出）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- divisor-function
- parity
aliases:
- M-H2-COUNT (proved, universal): Case-A root-2 積分解のうち m=h² を満たすものの帯ごとの個数は N(h) = 0 (h 奇)、N(h) = #{(e,f) : 1 ≤ e ≤ 2a−1, f | u², 2^e·f < 2^a·u} (h = 2^a·u・u 奇・a ≥ 1)。導出: m=h² 型は d := t−h・b−h = h²/d でパラメータ表示され（K3438 M-H2-FAM の (t−h)(b−h)=h²）、b > t ⟺ d < h。root-2 積分条件 σ ≡ t+b (mod 2)（σ=h）と t ≡ b (mod 2) は h 偶で同じ条件 d ≡ h²/d (mod 2) に帰着し、両奇は h² 奇 ⟹ h 奇 の矛盾で両偶、v₂(d)+v₂(h²/d) = 2a より 1 ≤ v₂(d) ≤ 2a−1。d = 2^e·f（f | u²・f 奇）。h 奇では σ=h 奇 vs t+b 偶で不成立・解なし。逆方向も成立（tb = h(t+b) の展開確認・システムと root-2 積分の自動成立）。機械検証: h=2,4,...,200 の全偶数帯で σ-走査直接列挙 547 件 = 公式 547 件・不一致 0。h=2..50 の部分計数 77 は K3438 r2prim-2-50.json の mIsH2=77 と一致。
relations:
- type: resolves
  target: K3438
  note: K3438 open question 1（m=h² 型 77 実例の h の特徴付け・(t−h)(b−h)=h² の約数対の数え上げ）を計数公式として解決
- type: extends
  target: K3438
  note: M-H2-FAM（m=h² 型は h 偶のみ・kx=0 ちょうど・(t−h)(b−h)=h²・tb=h(t+b)）の帯ごとの計数。kit は K3434/K3438 の kparam-thm-1050z-20261226 への追加分（scripts/mh2count.js・outputs/mh2count-2-200.json・README セクション・MANIFEST 更新）
- type: depends_on
  target: K3432
  note: MN-REDUCE（(m,n) 系）と CASEA-WINDOW（Case A の定義）が前提
artifacts:
- path: research/experiments/kparam-thm-1050z-20261226/README.md
  role: experiment-report
  note: M-H2-COUNT の証明全文・機械検証（K3438 セクションに追記）
- path: research/experiments/kparam-thm-1050z-20261226/scripts/mh2count.js
  role: verification
  note: σ-走査直接列挙と約数対公式の二重計算照合器（h=2..200・決定的）
- path: research/experiments/kparam-thm-1050z-20261226/outputs/mh2count-2-200.json
  role: data
  note: h=2..200 の照合結果（totScan=547・totFormula=547・mismatches=0）
- path: research/experiments/kparam-thm-1050z-20261226/MANIFEST-sha256
  role: manifest
  note: キット全ファイルの sha256（K3439 追加分を含む更新版）
scope: M-H2-COUNT は手証明（全称・約数と偶奇のみ）。対象は Case-A root-2 積分解のうち m=h² のもの（K3438 M-H2-FAM と同一の族）。機械検証（h=2..200 の 547 件完全一致）は独立確認であって証明の必要条件ではない。m ≠ h² の root-2 積分解の計数は本項目の対象外。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は repo checkout なしのため未実施
evidence: 手証明（d = t−h の偶約数条件 v₂(d) ∈ [1, 2a−1]・d < h からの双方向導出）+ 機械検証（h=2,4,...,200 の全偶数帯で σ-走査直接列挙 547 件と約数対公式 547 件が完全一致・不一致 0・h=2..50 部分計数 77 が K3438 r2prim-2-50.json mIsH2=77 と一致）
---

# K3439: m = h² 型 root-2 積分解の計数公式（M-H2-COUNT）

## 概要

K3438 M-H2-FAM の m = h² 型族（h 偶のみ・(t−h)(b−h) = h²・
tb = h(t+b)・kx = 0・非原始・両 root 積分）の帯ごとの個数を閉じた
式で与えた（K3438 open question 1 の解決）:

```
N(h) = 0                                   (h 奇)
N(h) = #{(e,f) : 1 ≤ e ≤ 2a−1, f | u², 2^e·f < 2^a·u}   (h = 2^a·u・u 奇)
```

証明は d = t−h の偶約数構造（v₂(d) ∈ [1, 2a−1]・d < h）からの
双方向導出。機械検証で h = 2, 4, ..., 200 の全偶数帯で
σ-走査直接列挙 547 件 = 公式 547 件・不一致 0。

## 未解決（次課題）

1. m ≠ h² の Case-A root-2 積分解（3,266 − 77 = 3,189 件・h=2..50）
   の計数構造（σ ≠ h の偶約数条件の一般化）。
2. R2-GCD の gcd(tb,h) ≥ 2 と非原始 witness のスケーリング構造の関係
   （K3434/K3438 と共有）。
3. k の構造特徴付け（K3433/K3434 と共有・並走リスク注意）。
