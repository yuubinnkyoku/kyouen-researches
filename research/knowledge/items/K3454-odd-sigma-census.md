---
id: K3454
title: "R2-ODD-CENSUS（全称・奇数σ の約数双射: 出版済み全 census が偶数 σ のみを走査していた盲点の母集団を定式化・den>0 側は X+Y ≡ g−2σh (mod 2g)・den<0 側は X′+Y′ ≡ 2σh−g (mod 2g) が t+b 奇と対応）+ ODD-H-EXCLUSION（全称・h 奇なら奇数 σ の root-2 積分 MN-解は存在しない・(C) の mod 2 読みの 3 行証明）+ COMPLETE-CENSUS-4WAY（全称・Case-A root-2 積分 MN-解（h | m・b > t ≥ 1）の σ 偶奇 × X 符号による完全 4 分割）+ census（有限・奇数σ den<0 側 214 解・den>0 側 313,092 解・h ≤ 1000・全行 BigInt MN 検証）+ SMALLG-60K（有限・den<0 側小 g 空集合性を 60 倍拡張・偶数 g・奇数 g ≤ 15 とも h ≤ 60,000 で空・最小 g は 17）+ TB-EXACT 新母集団交叉検証（214 + 7 行で違反 0）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- divisor-function
- parity
- census
aliases:
- R2-ODD-CENSUS (proved, universal): 出版済みの全 census（K3440 R2-COUNT・K3444 PNEG-CENSUS・正準 census 類）は偶数 σ のみを走査（sig % 2 !== 0 continue / sig += 2）。これは正準母集団では t+b 偶 ⟹ σ 偶（R2ONLY-STRUCTURE）の帰結で正準 census としては正しいが、MN-解空間の奇数 σ 側（root-2 積分 2h | m−h(t+b) ⟺ t+b 奇）は完全に未走査だった。DIV-CENSUS/PNEG-CENSUS の約数双射は奇数 σ にも拡張され、同奇偶条件だけが置換される: den>0 側 X+Y ≡ g−2σh (mod 2g)・den<0 側 X′+Y′ ≡ 2σh−g (mod 2g)（t+b = (X+Y+2σh)/g・(2σh−X′−Y′)/g の奇奇偶）。手照合: h=2・σ=3・g=1・C=30 の約数対 (1,30),(2,15),(3,10),(5,6) ⟹ (t,b) = (7,36),(8,21),(9,16),(11,12)（4 解・全行 MN 系 BigInt 検証）。
- ODD-H-EXCLUSION (proved, universal): h 奇なら奇数 σ の root-2 積分 MN-解は存在しない（両側）。証明: (C) g·tb = σhS（S = t+b−σ+h）を mod 2 で読む。h 奇・σ 奇 ⟹ g 奇・k = σ−h 偶。root-2 積分より t+b 奇 ⟹ S 奇。tb ≡ σhS ≡ 1 (mod 2) ⟹ t, b とも奇 ⟹ t+b 偶で矛盾。実測: den<0 側 h 奇 499 帯（h ≤ 1000）0 解・den>0 側 313,092 解中 h 奇 0。
- COMPLETE-CENSUS-4WAY (proved, universal): Case-A root-2 積分 MN-解（h | m・b > t ≥ 1）は (1) 偶数 σ・X > 0（K3440）・(2) 偶数 σ・X < 0（K3444）・(3) 奇数 σ・X > 0・(4) 奇数 σ・X < 0 の 4 領域に完全分割（X = 0 は den = 0 で解なし・σ = 2h は Case A で不可）。各領域は C = hσ((σ−h)²+h²) の約数対の有限列挙。領域 (3)(4) の解は t+b 奇なので正準母集団（t ≡ b mod 2）の定義外で、witness の定義・受理条件（K3434 系）への影響なし。
- ODD-CENSUS-NUMBERS (computed, h<=1000): 奇数 σ den<0 側 214 解（83,208,250 候補・最小例 (90,135,20,27)・m=12,150・n=720・g すべて奇数で最小 17）・den>0 側 313,092 解（2,498,517,825 候補・うち t > h は 290,509 = 92.8%・最小例 (2,3,7,36)・m=6・n=336・g=1）。(2,3,7,36) は g=1・root-2 積分の本物の MN-解で、偶数 σ census が原理的に列挙できなかった大母集団の最小例。
- SMALLG-60K (computed, h<=60000): den<0 側の小 g 空集合性を 60 倍拡張。偶数 g ∈ {2,4,6,8,12,16}: 1.08×10^10 候補で空。奇数 g ∈ {1,3,…,15}: 8.10×10^9 候補（h 偶のみ・ODD-H-EXCLUSION により h 奇は不要）で空。最小 g は 17（7 ヒット・すべて 17 | h・有限観測）。g=1 は den>0 側では到達可能（h=2）なので空集合性は den<0 固有。
- TBX-CROSS-ODD (computed): K3453 の母集団非依存定理群（TB-EXACT・EXACT-FAIL・FAIL-LOCUS・AUTO-DIV）を出版時に未知だった奇数 σ 母集団で検証: 新 214 行 + g=17 の 7 行すべてで違反 0・d=h は 125/214・7/7。rad(g) | h は 188/214（有限観測・非全称）。
relations:
- type: extends
  target: K3444
  note: PNEG-CENSUS（偶数 σ・den<0）の奇数 σ 拡張。COMPLETE-CENSUS（偶数 σ の 2 分割）を COMPLETE-CENSUS-4WAY（全 σ の 4 分割）に拡張
- type: extends
  target: K3440
  note: R2-COUNT（偶数 σ・den>0）と合わせて 4 分割の (1)(2) 領域を構成。R2ONLY-STRUCTURE の「正準母集団では σ 偶」の外の母集団を初めて census
- type: validates
  target: K3453
  note: TB-EXACT/EXACT-FAIL/FAIL-LOCUS/AUTO-DIV は母集団非依存の全称定理として出版済み。本項目の新母集団 221 行での交叉検証（違反 0）は定理の適用範囲が出版時の想定を超えることを実証
- type: related
  target: K3434
  note: R2ONLY-STRUCTURE（root-2 積分 ⟺ h|m・σ ≡ t+b mod 2）の奇数 σ 側（t+b 奇）を初めて走査・定式化。正準母集団・witness 定義への影響なし（正準は t ≡ b mod 2 を定義に含む）
artifacts:
- path: research/experiments/r2div-census-1115z-20261226/README.md
  role: experiment-report
  note: R2-ODD-CENSUS・ODD-H-EXCLUSION・COMPLETE-CENSUS-4WAY セクション（証明・census 数値・交叉検証）を追記
- path: research/experiments/r2div-census-1115z-20261226/scripts/pnegodd.js
  role: verification
  note: 奇数σ den<0 census + small モード（TB-EXACT 検査内蔵・全ヒット行 BigInt MN 再検証・決定的）
- path: research/experiments/r2div-census-1115z-20261226/scripts/pnegoddp.js
  role: verification
  note: 奇数σ den>0 scan（count モード・全ヒット行 BigInt MN 再検証・決定的）
- path: research/experiments/r2div-census-1115z-20261226/scripts/pnegsmallg.js
  role: verification
  note: 偶数小 g 空集合 scan（h ≤ 60,000 拡張・決定的）
- path: research/experiments/r2div-census-1115z-20261226/outputs/pnegodd-2-1000.json
  role: data
  note: 奇数σ den<0 census 214 解（h ≤ 1000・gDist・TB-EXACT 交叉検証ブロック込み）
- path: research/experiments/r2div-census-1115z-20261226/outputs/pnegoddp-count-2-1000.json
  role: data
  note: 奇数σ den>0 count 313,092 解（h ≤ 1000・tGtH 290,509・hOdd 0）
- path: research/experiments/r2div-census-1115z-20261226/outputs/pnegodd-small-2-60000.json
  role: data
  note: 奇数小 g scan（g ≤ 17・h ≤ 60,000・g=17 の 7 ヒット・tbx 全 0）
- path: research/experiments/r2div-census-1115z-20261226/outputs/pnsg-2-60000.json
  role: data
  note: 偶数小 g 空集合 scan（g ∈ {2,4,6,8,12,16}・h ≤ 60,000・0 ヒット）
- path: research/experiments/r2div-census-1115z-20261226/MANIFEST-sha256
  role: manifest
  note: K3454 追加分 7 ファイルを含む更新版（25 エントリ）
scope: R2-ODD-CENSUS・ODD-H-EXCLUSION・COMPLETE-CENSUS-4WAY は手証明（全称・完成平方と (C) 恒等式の mod 2 読みのみ・CASEB-EMPTY に依存しない）。census 数値（214・313,092）と SMALLG-60K の空集合性・rad(g) | h（188/214）は有限計算であって漸近論・全称主張ではない。pnegoddp の t 上限は浮動小数点（境界は b=t で除外対象のため偽陰性リスクは理論上ゼロ・全ヒットは BigInt 検証済み）。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は repo checkout なしのため未実施
evidence: 手証明 2 本（R2-ODD-CENSUS・ODD-H-EXCLUSION・ともに全称・DIV-CENSUS/PNEG-CENSUS と同一の完成平方に同奇偶条件の置換のみ・ODD-H-EXCLUSION は (C) の mod 2 読み 3 行）+ 機械検証（den<0 census 214 解・den>0 count 313,092 解・小 g scan 2 本・全ヒット行で MN 系・root-2 積分・Case A を BigInt 再検証・ODD-H-EXCLUSION 実測 h 奇 0・TB-EXACT 交叉検証 221 行違反 0・決定的・全出力 2 回実行で byte-identical）
---

# K3454: 奇数σ 母集団の発見と Case-A root-2 積分 MN-解の完全 4 分割

## 概要

出版済みの全 census（K3440・K3444・正準 census 類）が偶数 σ のみを
走査してきた盲点を発見した。奇数 σ では root-2 積分性は t+b 奇と
同値で、この母集団は簡約系の本物の解を大量に含むことが分かった
（h ≤ 1000 で den<0 側 214 解・den>0 側 313,092 解）。約数双射は
同奇偶条件の置換だけで奇数 σ に拡張され（R2-ODD-CENSUS）・
h 奇では解が存在しない（ODD-H-EXCLUSION・3 行証明）。
これで Case-A root-2 積分 MN-解（h | m・b > t ≥ 1）の完全 4 分割
（COMPLETE-CENSUS-4WAY）が確定した。

## 意義

- K3440/K3444 の 2 分割（偶数 σ の X 符号）が全 σ の 4 分割に
  完了し、約数パラメータ化による MN-解空間の地図が閉じた。
- (2,3,7,36)（m=6・n=336・g=1）は全 census が見落としてきた
  母集団の最小例で、den>0 側の g=1 が到達可能であることを示す。
- K3453 の p 進恒等式群が出版時未知の母集団で違反なく成立し、
  母集団非依存性が実証された。
- SMALLG-60K で den<0 側の最小 g が偶数 σ 側の 10 に対して
  奇数 σ 側は 17 と観測され、rad(g) | h の傾向（188/214）が
  次課題として浮上した。

## 未解決（次課題）

1. den<0 側で g ≥ 17（奇数 σ）・g ≥ 10（偶数 σ）が必要な理由の
   理論化。17 | h の強制（7/7）と rad(g) | h（188/214）が全称か。
2. den>0 側 313,092 解（h ≤ 1000）の密度・漸近と、t > h 92.8% の
   構造。kx primitivity の奇数 σ 母集団への拡張定義。
3. 奇数 σ 解の root-1 積分性（den<0 側 214 解での分布は未集計）。
