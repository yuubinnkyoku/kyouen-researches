---
id: K3423
title: "FAM-IDENTITY（K3422 分類パラメータ化における GAP-FAM 族恒等式: A_q = h²−uv・M = (u²+h²)(v²+h²)・Brahmagupta–Fibonacci・主副両場合で成立）+ FAM-NEC（全称: すべての原始 (−h,h,0) 三点点組は GAP-FAM 族インスタンス・族は (−h,h,0) 形に対してちょうど正しいクラス）+ FAM-K3-TABLE（k3 witness の族パラメータ・公表時 72 は K3424 で 87 に訂正・h∈{4..12} は K3418/K3419 族表と完全一致）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- gaussian-integers
- brahmagupta-fibonacci
aliases:
- FAM-IDENTITY (proved, universal, both cases): in the K3422 classification parametrization of primitive (-h,h,0) triples, with u = y_q - y_1 and v = y_q + y_1: (1) A_q = h^2 - uv identically (main case: from the safety identity uv = tau(2h^2-m), tau = g+1, and A_q = m*tau - 2h^2*g - h^2; sub case: from uv = h*tau*(h*g-delta)/g and A_q = h*delta*tau/g - h^2*g); (2) M = A_q^2 + 4h^2*y_q^2 = (u^2+h^2)(v^2+h^2) by the Brahmagupta-Fibonacci two-squares identity (h^2-uv)^2 + h^2(u+v)^2 = (u^2+h^2)(v^2+h^2); (3) the GAP-FAM decomposition of K3418 is given explicitly by (t,b) = (v,-u) up to order and signs.
- FAM-NEC (corollary, proved, universal): for every h >= 2, every primitive (-h,h,0) triple is a GAP-FAM family instance M = (u^2+h^2)(v^2+h^2) with u = y_q - y_1 >= h, v = y_q + y_1 > u. Combined with K3418's GAP-FAM (sufficiency: family instances carry A-gap 2h^2 pairs), the family is EXACTLY the right class for the (-h,h,0) shape. The K3418/K3419 observation that all sharpness witnesses are family instances is now a theorem. Geometric meaning of the family parameters: |b| = u = y-gap between the q-point and the third point, t = v = y-sum.
- FAM-K3-TABLE (finite data): all k=3 witnesses at h in {4..24} (72 at publication, 87 after the K3424 roster correction; the family fit was machine-verified for ALL 485 candidates, so it covers the corrected roster in full) carry family parameters (h=4: (17,23), 5: (12,44), 6: (13,637), 7: (36,396), 8: (25,247)+(91,1215), 9: (50,70)+(68,15730), 10: (33,91)+(63,817)+(661,98697), 11: (18,94), 12: (49,223), 13: (436,3306)+(2552,3350), ..., 23: (28,486) of 11, 24: (289,1043) of 6); the 9 low-band ones coincide exactly with the K3418/K3419 GAP-FAM tables. NOTE: u^2+h^2 and v^2+h^2 need NOT be prime (h=6: 83190025 = 205*405805 = 5*41*5*81161).
relations:
- type: depends_on
  target: K3422
  note: 分類パラメータ化（主・副場合）とその完全性（帰着は h について一様）が前提。485 候補の機械検証は K3422 kit の class 出力に対して実施
- type: depends_on
  target: K3418
  note: GAP-FAM 補題（十分性）が相手側の半分。FAM-NEC は必要性を確定し、族を (−h,h,0) 形のちょうど正しいクラスにする
- type: related
  target: K3421
  note: h=3 の 5 候補も族インスタンス（例: 4935457 = 73·67609 = (8²+9)(260²+9)・(u,v) = (8,260)）
- type: related
  target: K3419
  note: KERNEL-DMIN-SHARP witness 7 本の族表 (13,637) 等と FAM-K3-TABLE が完全一致
- type: related
  target: K3424
  note: FAM-K3-TABLE の witness 数は K3424 で 72→87 に訂正。族適合の機械検証は全 485 候補に対して実施済みなので本 item の定理（FAM-IDENTITY・FAM-NEC）は影響なし
artifacts:
- path: research/experiments/k8k10-famnec-1130z-20261226/README.md
  role: experiment-report
  note: 定理 2 本の陳述と証明の骨格・72 witness の族表・検証 3 種・エピステミック区分
- path: research/experiments/k8k10-famnec-1130z-20261226/scripts/famident.js
  role: verification
  note: 恒等式検証器（I1: A_q=h²−uv・I2: M=(u²+h²)(v²+h²) BigInt・I3: 独立素因数分解による (t,b) 全列挙照合・Pollard rho + Miller-Rabin）
- path: research/experiments/k8k10-famnec-1130z-20261226/scripts/famcheck.js
  role: verification
  note: 族適合チェック（k3 witness の (t,b) 表を含む）
- path: research/experiments/k8k10-famnec-1130z-20261226/outputs/famident-2-24.json
  role: data
  note: 検証結果 allOK=true（485/485・3 検証すべて PASS）
- path: research/experiments/k8k10-famnec-1130z-20261226/MANIFEST-sha256
  role: manifest
  note: キット全ファイルの sha256
scope: FAM-IDENTITY・FAM-NEC は全称定理（恒等式証明・分類帰着の h 一様性による。485/485 の機械検証は独立確認であり根拠は恒等式）。FAM-K3-TABLE は有限データ（h∈{4..24} の完全列挙による）。(u,v) 座標での k=3 条件の族内特徴付けは OPEN（u²+h²・v²+h² は常に素とは限らない）。決定性: 反復順序固定・乱数不使用。11×11 空盤は UNKNOWN 不変・verdicts 不消費（repo checkout なし・慣例開示）
evidence: 恒等式証明（主副両場合・Brahmagupta–Fibonacci）+ 485/485 機械検証（I1・I2・I3 の独立 3 経路・I3 は M の完全素因数分解による照合・M は最大 ~4.4e23）+ k3 witness の族表（公表時 72 本・K3424 で 87 本に訂正・低帯域 9 本は K3418/K3419 と完全一致）+ 決定性
---

# K3423: (−h,h,0) 分類の GAP-FAM 族恒等式と必要性

## 概要

K3422 が確立した (−h,h,0) 形の帯ごと完全分類のパラメータ化を眺めると、
族構造が**恒等式として埋め込まれている**ことがわかった。
u = y_q − y_1・v = y_q + y_1 とおくと:

1. A_q = h² − uv（主場合は安全恒等式 uv = τ(2h²−m) から、
   副場合は uv = hτ(hg−δ)/g から、それぞれ 2 行の検算）
2. M = A_q² + 4h²y_q² = (u²+h²)(v²+h²)（Brahmagupta–Fibonacci）

つまり K3418 の GAP-FAM 族 M = (t²+h²)(b²+h²) は十分性の補題
だっただけでなく、**(−h,h,0) 形の必要条件**でもある（FAM-NEC）。
分類から出るすべての候補（h に依らず・主副両場合）が族インスタンスで、
(t,b) = (v,−u) が明示的な分解を与える。
K3418/K3419 で witness が全員族インスタンスだった観察は定理に昇格した。

族パラメータの幾何学的意味も直接読める: |b| = u（q 点と第3点の
y 差）・t = v（両点の y 和）。

## 検証

h = 2..24 の全候補 485 個について 3 つの独立検証がすべて PASS
（`outputs/famident-2-24.json`・allOK=true）:

- I1: A_q = h² − uv（485/485）
- I2: M = (u²+h²)(v²+h²)（BigInt・485/485・M は最大 ~4.4e23）
- I3: M を独立に素因数分解（Pollard rho・Miller-Rabin）して
  族適合 (t,b) を全列挙し、(u,v) と一致（485/485・因数分解経由の
  完全に独立した確認）

k3 witness の族表（公表時 72 本・K3424 で 87 本に訂正）では、h ∈ {4..12} の 9 本が K3418/K3419 の
族表と完全一致（(17,23)・(12,44)・(13,637)・(36,396)・(25,247)・
(50,70)・(33,91)・(18,94)・(49,223)）。

## 未解決（次課題）

- (u,v) 座標での k = 3 条件の特徴付け（u²+h²・v²+h² は常に素とは
  限らない: h=6 の 83190025 = 5·41·5·81161）。
- (u,v) 座標で候補条件は (hτ−δ)² − w² = 4τ(2h²−m) の平方差に
  再帰着し、K3422 の K_m 方程式と同値。この形での一般構成
  （KERNEL-DMIN-EQ の h ≥ 25 と全称解決への応用）。
