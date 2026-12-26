---
id: K3440
title: "R2-COUNT（全称・K3439 open question 1 を全 σ に一般化: Case-A root-2 積分 MN 解の (h, σ) ごとの約数双射計数公式 N(h,σ) = #{X : X|C, X≡−σh (mod g), C/X≡−σh (mod g), X≡C/X (mod 2g), X>max(0,2h(h−σ)), X²<C}・C=hσ((σ−h)²+h²)・g=2h−σ）+ SIGMA-DOMAIN 訂正（K3434/K3438 の σ-走査の t≤h 混入 389 行・正しい MN 定義域計数 2,877/510/77）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- divisor-function
- parity
- erratum
aliases:
- R2-COUNT (proved, universal): 各 (h, 偶数 σ∈[2,2h−2]) に対し Case-A root-2 積分 MN 解（m=hσ・n=2h·tb/σ・b>t>h・t≡b (mod 2)）は X := g·t−σh の約数対 (X, C/X)（C := hσ((σ−h)²+h²)・g := 2h−σ）と双射で対応し、個数は上の有限和で正確に与えられる。σ=h スライスは M-H2-COUNT (K3439) に正確に一致（厳密な一般化）。各 (h,σ) の解集合の有限性が即座に従い、scan3/r2prim の break ヒューリスティクスが暗黙に仮定していた完全性が閉じる。
- SIGMA-DOMAIN (erratum): scan3.js・r2prim-check.js の σ-走査は t>h を検査しておらず、σ<h で pole=σh/(2h−σ)<h となり t≤h の行（MN 系の定義域外）が混入。h=2..50 で 389 行。正しい MN 定義域計数: root-2 積分解 3,266→2,877・root-2-only 618→510・m≠h² 3,189→2,800・m=h² 77→77（不変）。K3434/K3438/K3439 の全称定理はすべて無影響（証明は t>h 不使用で簡約系の全整数解の上で成立）。kparam-verify・probe（tlo=h+1）の出版値と M-H2-COUNT の 547 は無影響。
relations:
- type: generalizes
  target: K3439
  note: M-H2-COUNT は R2-COUNT の σ=h スライス（g=h・C=h⁴・X=h·d で d|h²・d≡h²/d (mod 2)・0<d<h に正確に帰着）。K3439 open question 1（m≠h² の計数構造）を全 σ の (h,σ) ごとの閉じた約数公式として解決
- type: corrects
  target: K3438
  note: r2prim-check.js の計数（3,266・618・m≠h² 3,189）に t≤h の混入 389 行。正しい MN 定義域では 2,877・510・2,800。定理本体（補題A・R2-PRIM・R2-GCD・M-H2-FAM・ROOT2-EXCLUSION-3RD）は無影響
- type: corrects
  target: K3434
  note: scan3.js の「root-2-only 618」は MN 定義域では 510（108 行が t≤h）。THM-KPARAM-ALG・R2ONLY-STRUCTURE 等の定理と kparam-verify/probe の出版値（257,720・8,799・80,706）は無影響
- type: depends_on
  target: K3432
  note: MN-REDUCE・CASEA-WINDOW が前提
artifacts:
- path: research/experiments/kparam-thm-1050z-20261226/README.md
  role: experiment-report
  note: R2-COUNT の定理・証明全文・SIGMA-DOMAIN 訂正表・機械検証（K3439 セクション後に追記）
- path: research/experiments/kparam-thm-1050z-20261226/scripts/r2count.js
  role: verification
  note: 三方/二方照合器（σ-走査 t>h フィルタ・MN 直接明示 root-2 判定・約数公式・決定的）
- path: research/experiments/kparam-thm-1050z-20261226/outputs/r2count-2-50.json
  role: data
  note: h=2..50 三方一致 2,877・per-key 不一致 0・無フィルタ計数（訂正の根拠）
- path: research/experiments/kparam-thm-1050z-20261226/outputs/r2count-2-200.json
  role: data
  note: h=2..200 二方一致 45,634・root-2-only 8,799（kparam-verify 出版値と一致）・σ=h スライス 547（K3439 と一致）
- path: research/experiments/kparam-thm-1050z-20261226/MANIFEST-sha256
  role: manifest
  note: キット全ファイルの sha256（K3440 追加分 3 ファイルを含む更新版・16 エントリ）
scope: R2-COUNT は手証明（全称・初等・恒等式と合同のみ）。対象は Case-A root-2 積分 MN 解（b>t>h）。機械検証（h=2..50 三方・h=2..200 二方・per-key 不一致 0）は独立確認であって証明の必要条件ではない。SIGMA-DOMAIN は出版済み計数への訂正記録であり、訂正されるのは σ-走査由来の計数のみ。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は repo checkout なしのため未実施
evidence: 手証明（X·Y = C ⟺ 簡約系の恒等式・合同条件の翻訳・t>h ⟺ X>2h(h−σ)）+ 機械検証（h=2..50: σ-走査(t>h)=MN直接=約数公式=2,877・per-key 不一致 0・無フィルタ計数 3,266/618/smallT=389 を同時記録。h=2..200: MN直接=約数公式=45,634・per-key 不一致 0・root-2-only 8,799=kparam-verify 出版値・σ=h スライス 547=M-H2-COUNT）
---

# K3440: 全 σ の約数双射計数公式（R2-COUNT）+ SIGMA-DOMAIN 訂正

## 概要

K3439 M-H2-COUNT（σ=h スライス）を全 σ に一般化した双射定理
R2-COUNT を証明し、あわせて K3434/K3438 の σ-走査の計数にあった
定義域の混入（t ≤ h・389 行・h=2..50）を訂正した。

```
N(h, σ) = #{X : X | C, X ≡ −σh (mod g), C/X ≡ −σh (mod g),
              X ≡ C/X (mod 2g), X > max(0, 2h(h−σ)), X² < C}
  where C = hσ((σ−h)² + h²), g = 2h−σ, σ even in [2, 2h−2]
```

機械検証: h=2..50 三方一致 2,877（per-key 不一致 0）・
h=2..200 二方一致 45,634・σ=h スライス 547 = M-H2-COUNT。

## 未解決（次課題）

1. N(h, σ) の σ 依存性の閉形式（特定 σ 族・例えば σ = 2h−2 や
   σ = h±2 の C = hσ((σ−h)²+h²) の約数構造の解析）。
2. R2-GCD の gcd(tb,h) ≥ 2 と X の合同条件の関係の理論化
   （K3438/K3439 と共有）。
3. k の構造特徴付け（K3433/K3434 と共有・並走リスク注意）。
