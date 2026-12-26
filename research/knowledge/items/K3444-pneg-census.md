---
id: K3444
title: "PNEG-CENSUS（全称: den<0 領域（σ > h・t < σ−h）の root-2 積分 MN-解は C = hσ((σ−h)²+h²) の約数対 (X′,Y′)（X′Y′=C・X′≡Y′≡σh (mod g)・X′≡Y′ (mod 2g)・σh−g(σ−h) < X′ ≤ σh−g・X′>Y′・g=2h−σ）との全単射・K3440 R2-COUNT の X<0 側鏡像）+ COMPLETE-CENSUS（全称: 簡約系の正整数解は X>0 側（R2-COUNT・正準解を含む）と X<0 側（PNEG-CENSUS・σ>h のみ非空）の直和で完全に尽くされる）+ 稀少性の源泉の特定（候補窓は 99.2% 非空だが合同・整除条件の通過率 ~5×10⁻⁷・h≤500 で 312 解・h≤1000 で 1,079 解・独立2実装で集合完全一致）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- divisor-function
- parity
- search-procedure
aliases:
- PNEG-CENSUS (proved, universal): h ≥ 2・偶数 σ（h < σ ≤ 2h−2）に対し、m=hσ・root-2 積分・b > t ≥ 1・t ≡ b (mod 2)・t < σ−h の MN-解（X = gt−σh < 0 領域）は C := hσ((σ−h)²+h²) の約数対 (X′,Y′)（X′Y′ = C・X′ ≡ σh (mod g)・Y′ ≡ σh (mod g)・X′ ≡ Y′ (mod 2g)・σh−g(σ−h) < X′ ≤ σh−g・X′ > Y′・g = 2h−σ）と一対一対応（t = (σh−X′)/g・b = (σh−Y′)/g・b ≥ 1 は自動）。証明: 完成平方 X·Y = C（X = gt−σh = −X′・Y = gb−σh = −Y′）と条件の翻訳。n = 2htb/σ の正整数性は (C) の mod σ 読みで自動・root-2 積分は σ 偶数と t ≡ b (mod 2) で自動・Case A は m = hσ < 2h² で自動。K3443 PNEG-SCAN の有限観測（312 解）の全称定理化。
- COMPLETE-CENSUS (proved, universal): 偶数 σ ∈ [2, 2h−2] に対し簡約系の正整数解（b > t ≥ 1・t ≡ b mod 2・root-2 積分）は (a) X > 0 側 = K3440 R2-COUNT 約数対（正準 t > h を含む・σ < h では t ≤ h の非正準解も含む）と (b) X < 0 側 = PNEG-CENSUS 約数対（σ > h でのみ非空）の直和で完全に尽くされる。σ ≤ h では X < 0 ⟹ b < 0（分子正・分母負）で解なし・σ > h では pole = σh/g > h なので正準解はすべて X > 0 側。
- PNEG-RARITY (computed): 候補窓 max(√C, σh−g(σ−h)) < X′ ≤ σh−g は (h,σ) の 99.2%（62,001/62,475・h ≤ 500）で非空。稀少性の源泉は窓の空きではなく合同・整除条件: h ≤ 500 で 6.67 億候補 → 312 解（通過率 4.7×10⁻⁷）・h ≤ 1000 で 10.7 億候補 → 1,079 解。t ≡ b (mod 2) は全数で成立（両偶 287・両奇 25・h ≤ 500）・170/312 は root-1 も積分（h ≤ 1000 では 570/1,079）・g の観測最小値は 10（h ≤ 500）。個数 N⁻(h,σ) の閉形式は未解決。
relations:
- type: extends
  target: K3443
  note: PNEG-SCAN（有限観測・312 解）を全称定理（約数双射）に昇格。SCAN-GAP の理論化
- type: related
  target: K3440
  note: R2-COUNT（X > 0 側）の X < 0 側鏡像。COMPLETE-CENSUS で両者が簡約系の解集合の完全分割を与える。SIGMA-DOMAIN の混入側（σ < h・X > 0・t ≤ h）と本項目の除外側（σ > h・X < 0）で σ-走査の母集団ギャップが両方向とも閉じた
- type: depends_on
  target: K3434
  note: R2ONLY-STRUCTURE（σ-パラメータ化・完成平方の出発点）と DIV-CENSUS と同一の証明枠組み
artifacts:
- path: research/experiments/r2div-census-1115z-20261226/README.md
  role: experiment-report
  note: PNEG-CENSUS・COMPLETE-CENSUS の証明全文・稀少性統計・機械検証 10 層（K3443 セクションに追記）
- path: research/experiments/r2div-census-1115z-20261226/scripts/pnegcensus.js
  role: verification
  note: 約数窓 census（定理ルート）と独立 t-走査の二実装 + 集合一致検証・全行 BigInt 検証（決定的）
- path: research/experiments/r2div-census-1115z-20261226/outputs/pnegcensus-2-500.json
  role: data
  note: h ≤ 500・312 解全行 + census/scan 集合一致（miss 0・extra 0）+ 窓統計（62,001 非空・6.67 億候補）
- path: research/experiments/r2div-census-1115z-20261226/outputs/pnegcensus-2-1000.json
  role: data
  note: h ≤ 1000 拡張・1,079 解（要約統計・rows なし）・249,001 非空窓・10.7 億候補
- path: research/experiments/r2div-census-1115z-20261226/MANIFEST-sha256
  role: manifest
  note: キット全ファイルの sha256（K3444 追加分 3 ファイルを含む更新版）
scope: PNEG-CENSUS・COMPLETE-CENSUS は手証明（全称・初等・完成平方と合同の翻訳のみ）。PNEG-RARITY の統計（通過率・偶奇・g 分布）は有限計算（h ≤ 500・h ≤ 1000）であって個数の全称分類ではない。Pneg 解は正準母集団（b > t > h）の外（t < σ−h < h）にあり、R2-PRIM 等の既存の全称定理の母集団には影響しない。機械検証は独立確認であり証明の必要条件ではない。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は repo checkout なしのため未実施
evidence: 手証明 2 本（PNEG-CENSUS・COMPLETE-CENSUS・全称・初等）+ 機械検証（約数窓 census と独立 t-走査の二実装が h ≤ 500 で 312 = 312・h ≤ 1000 で 1,079 = 1,079・集合完全一致 miss 0 extra 0・全行 BigInt で MN 系と root-2 積分を再検証・r2div.js censusNeg との 312 行完全一致・決定的）
---

# K3444: den<0 領域の約数双射（PNEG-CENSUS）と簡約系の完全分割

## 概要

K3443 PNEG-SCAN で有限観測した「σ-走査の den>0 フィルタが落とす
本物の MN-解」（t < σ−h < h・σ > h・312 解・h ≤ 500）を全称定理化した:
K3440 R2-COUNT（X = gt−σh > 0 側）と同一の定数 C = hσ((σ−h)²+h²)
の約数対との全単射で、X ↦ −X′ の翻訳（合同条件の符号反転・
順序の反転・窓の (σh−g(σ−h), σh−g] への移動）で得られる。
あわせて簡約系の正整数解の完全分割（COMPLETE-CENSUS）を確定した。

## 意義

- σ-走査の母集団ギャップが両方向（K3440 SIGMA-DOMAIN の混入側・
  本項目の除外側）とも約数双射で閉じ、簡約系の解集合の全景が
  確定した。
- 稀少性の源泉が特定された: 候補窓は 99.2% で非空だが、
  合同・整除条件の通過率は ~5×10⁻⁷。個数理論の標的が
  「窓の空き」でなく「C の約数の合同構造」に絞られた。

## 未解決（次課題）

1. N⁻(h,σ) の閉形式・漸近（C の約数の mod-g / mod-2g 合同構造）。
2. g ≥ 10（h ≤ 500 の観測最小値）の理論的説明。
3. Pneg 解の幾何学的意味（正準配置の外で何を表すか）。
