---
id: K3450
title: "GCD-SIGMA（全称・K3443 GCD-REFINE の系: h/gcd(tb,h) | gcd(σ,h)・すなわち gcd(tb,h) ≥ h/gcd(σ,h)・とくに gcd(σ,h)=1 ⟹ gcd(tb,h)=h ちょうど・σ≠h では gcd(σ,h) ≤ h/2 から R2-GCD/K3438 の別証明）+ GCD-DOMINANCE（有限・h=2..200: d=h 支配性 93.6% の説明として e=gcd(σ,h)=1 は不十分（e=1 は 6.6% のみ）・例外 2,903 個はすべて e≥2 で系の予測どおり・h₁|e は 45,634/45,634 で成立・h₁=e 1,285 個 vs h₁<e 1,618 個・e≥2 部分母集団でも h₁=1 が 94.0% は未解決）+ census 総数 45,634 = K3440 r2count-2-200 出版値・σ=h スライス 547 = K3439（第3の独立実装による相互検証）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- gcd
- divisor-function
- parity
aliases:
- GCD-SIGMA (proved, universal; K3443 GCD-REFINE の系): Case-A root-2 積分解（t,b ≥ 1 任意母集団）で h₁ := h/gcd(tb,h) は h₁ | σ（GCD-REFINE）かつ h₁ | h（自明）なので h₁ | gcd(σ,h)。すなわち gcd(tb,h) ≥ h/gcd(σ,h)。系: (a) gcd(σ,h) = 1 ⟹ gcd(tb,h) = h ちょうど。(b) σ ≠ h なら gcd(σ,h) ≤ h/2（gcd(σ,h) = h ⟹ h | σ ⟹ σ = h・σ ∈ [2,2h−2]）なので gcd(tb,h) ≥ 2（K3438 R2-GCD の別証明・σ = h は M-H2-EXACT で gcd(tb,h) = h）。機械検証: h₁ | gcd(σ,h) は h=2..200 の正準解 45,634 個で違反 0（独立した約数 census 実装）。
- GCD-DOMINANCE (computed, h=2..200): 正準 root-2 積分解で gcd(tb,h) = h が 42,731/45,634 = 93.6%（h=2..120 では 16,284/17,201 = 94.7%・K3443 と一致）。この支配性の説明として「gcd(σ,h) = 1 なら d = h」は不十分: e = 1 の解は 3,012 個（6.6%）しかない。d < h の例外 2,903 個はすべて e ≥ 2（系の必要条件の予測どおり・違反 0）。例外の内訳は h₁ = e が 1,285 個・h₁ < e（h₁ ≥ 2）が 1,618 個で多様。e ≥ 2 の部分母集団（42,622 個）でも h₁ = 1 が 94.0% を占め、その強制理由は未解決（h | (2h−σ)tb と簡約系の相互作用の理論化が標的）。
- XCHECK-R2COUNT-200 (verification): 本キットの第 3 の独立実装（約数 census）による h=2..200 の正準 Case-A root-2 積分解の総数 45,634 が K3440 r2count-2-200 の出版値と完全一致。σ = h スライス 547 は K3439 と一致。h=2..120 では 17,201 = K3443 P2 と一致。全行 BigInt で MN 系を再検証。
relations:
- type: extends
  target: K3443
  note: GCD-REFINE の系 GCD-SIGMA を明示化し、K3443 open question 2（gcd(tb,h)=h の支配性 94.7% の理論化）に否定的な中間回答（e=1 では説明できない・例外は e≥2 に限定されることを全称系で精密化）
- type: related
  target: K3438
  note: R2-GCD（gcd(tb,h) ≥ 2）の別証明を GCD-SIGMA から得る（σ ≠ h 側・σ = h は M-H2-EXACT）
- type: related
  target: K3440
  note: r2count-2-200 出版値 45,634 と本キット第 3 実装の census 総数が完全一致（σ=h スライス 547 も K3439 と一致）。open question 2（gcd(tb,h) と X の合同条件の関係）に GCD-SIGMA で寄与
artifacts:
- path: research/experiments/r2div-census-1115z-20261226/README.md
  role: experiment-report
  note: GCD-SIGMA の証明・GCD-DOMINANCE の統計・交叉検証（K3443/K3444 セクションに追記）
- path: research/experiments/r2div-census-1115z-20261226/scripts/gcdexact.js
  role: verification
  note: 約数 census ルートによる GCD-SIGMA 検証器（h₁ | e 違反検査・MN BigInt 再検証・決定的）
- path: research/experiments/r2div-census-1115z-20261226/scripts/gcdxtab.js
  role: verification
  note: h₁ = h/gcd(tb,h) と e = gcd(σ,h) の交叉集計器（決定的）
- path: research/experiments/r2div-census-1115z-20261226/outputs/gcdexact-2-120.json
  role: data
  note: h=2..120（total 17,201 = K3443 P2・dEqH 16,284・例外 917 すべて e≥2・違反 0）
- path: research/experiments/r2div-census-1115z-20261226/outputs/gcdexact-2-200.json
  role: data
  note: h=2..200（total 45,634 = K3440 出版値・dEqH 42,731・例外 2,903 すべて e≥2・違反 0）
- path: research/experiments/r2div-census-1115z-20261226/outputs/gcdxtab-2-200.json
  role: data
  note: h₁ × e 交叉集計（h₁=e 4,297・h₁<e 41,337・σ=h スライス 547 = K3439）
- path: research/experiments/r2div-census-1115z-20261226/MANIFEST-sha256
  role: manifest
  note: キット全ファイルの sha256（K3450 追加分 5 ファイルを含む更新版）
scope: GCD-SIGMA は手証明（全称・GCD-REFINE から 2 行）。GCD-DOMINANCE の統計は有限計算（h=2..200・h=2..120）であって支配性の全称説明ではない（「e=1 では説明が不十分」という否定的所見と「例外は e≥2 に限定」という全称系の有限確認）。census 総数の一致は独立実装による相互検証であり証明の必要条件ではない。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は repo checkout なしのため未実施
evidence: 手証明 1 本（GCD-SIGMA・全称・GCD-REFINE の系）+ 機械検証（独立した約数 census 実装で h=2..120 は 17,201 = K3443 P2・h=2..200 は 45,634 = K3440 r2count-2-200 出版値と完全一致・σ=h スライス 547 = K3439・h₁ | gcd(σ,h) は 45,634/45,634 で違反 0・d < h 例外 2,903 個すべて e ≥ 2・全行 BigInt MN 再検証・決定的）
---

# K3450: GCD-SIGMA（GCD-REFINE の系）と gcd(tb,h)=h 支配性の限界

## 概要

K3443 GCD-REFINE の系として h/gcd(tb,h) | gcd(σ,h)
（等価形: gcd(tb,h) ≥ h/gcd(σ,h)）を明示化した。gcd(σ,h) = 1 なら
gcd(tb,h) = h ちょうど、σ ≠ h なら gcd(tb,h) ≥ 2（R2-GCD の別証明）。
あわせて h=2..200 の交叉集計で、K3443 open question 2 の
「gcd(tb,h) = h 支配性（93.6%）」の説明として e = gcd(σ,h) = 1 仮説が
不十分であることを確定した（e = 1 は 6.6% のみ・例外はすべて e ≥ 2）。

## 意義

- 支配性の説明の探索範囲が「e ≥ 2 の部分母集団で h₁ = 1 が 94.0%」
  に精密化された。h | (2h−σ)tb（簡約系の恒等式）と GCD-SIGMA の
  間の構造が次の標的。
- h=2..200 の census 総数 45,634 が K3440 出版値と第 3 の独立実装で
  一致し、R2-COUNT の確度がさらに上がった。

## 未解決（次課題）

1. e ≥ 2 でも h₁ = 1 が 94.0% を占める理由の理論化。
2. 例外 2,903 個の h₁ = e（1,285）/ h₁ < e（1,618）の分岐の構造。
