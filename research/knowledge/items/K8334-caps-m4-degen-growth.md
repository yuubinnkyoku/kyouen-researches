---
id: K8334
title: "CAPS クロス除数問題 m=4 行: 定理DEGEN-GROWTH — Pascal 形退化域 (D* = 0) の成長の全称法則。D*(t,v) = 0 ⟺ tv ≤ a−2 で、年 a の新点は丁度 N_a = {(t,v) : tv = a−2, t ≥ 4, v ≥ 2}、個数は |N_a| = #{d : d | (a−2), 4 ≤ d ≤ (a−2)/2} — 退化域成長が a−2 の素因数分解から完全予測可能になり、K8329 スコープ外リストの「退化域成長の a−2 素因数分解則」を全称化 (a=28..30 出版観測を完全レトロディクション、a=31..40 を前方予測)。1820z 精緻化: 総数公式 |D_a| = Σ_{t=4}^{a−2}(⌊(a−2)/t⌋−1) と停滞則の完全同値 |N_a| = 0 ⟺ (a−2 素数 or a−2 ∈ {4,6,9}) を追加"
kind: proposition
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, degenerate-region, pascal-form-degeneracy, dstar-vanishing, hyperbola-growth, divisor-count-formula, a-minus-2-factorization, forward-prediction, independent-cross-verification, total-size-formula, stall-law-exact-iff]
relations:
  - extends K8326
  - extends K8327
  - extends K8328
  - extends K8329
artifacts:
  - research/experiments/caps-m4row-degen-growth-20261231/README.md
  - research/experiments/caps-m4row-degen-growth-20261231/scripts/verify_degen_growth.py
  - research/experiments/caps-m4row-degen-growth-20261231/output/degen_growth_verification.json
  - research/experiments/caps-m4row-degen-growth-20261231/MANIFEST.sha256
  - research/experiments/caps-m4row-front-xcheck-degen-20261231/README.md
  - research/experiments/caps-m4row-front-xcheck-degen-20261231/scripts/verify_front_xcheck_degen.py
  - research/experiments/caps-m4row-front-xcheck-degen-20261231/output/front_xcheck_degen_verification.json
  - research/experiments/caps-m4row-front-xcheck-degen-20261231/MANIFEST.sha256
scope: |
  全称 (grade: universal theorem、手証明 + 機械対照 59,819 チェック)。
  **定理DEGEN-GROWTH**: D*(t,v) := t·Π_{i=0}^{a−2}(tv−i) (年 a の Pascal 形分母
  因子)、定義域 t ≥ 4・v ≥ 2 (below-Φ(5) ティア) として:

  (D1) **消滅判定**: D*(t,v) = 0 ⟺ t·v ≤ a−2。積は因子 (tv−i) を i = tv で持つ
  ⟺ 0 ≤ tv ≤ a−2 (i の範囲 [0, a−2])。tv > a−2 では全因子 ≥ 1 かつ t ≥ 4 > 0。
  (D2) **領域成長**: D_a := {(t,v) : t ≥ 4, v ≥ 2, tv ≤ a−2} は
  D_a = D_{a−1} ⊔ N_a、N_a = {(t,v) : tv = a−2, t ≥ 4, v ≥ 2} (双曲線 tv = a−2
  の切片)。定義の差が丁度この双曲線。
  (D3) **個数公式**: |N_a| = #{d : d | (a−2), 4 ≤ d ≤ (a−2)/2} (各新点は
  t = d を a−2 の約数として持ち v = (a−2)/d ≥ 2 ⟺ d ≤ (a−2)/2)。

  **系**: a−2 が素数 (または ≤ 7) の年は新点なし、a−2 = 2p (p ≥ 5 素数) は
  丁度1点 (p, 2)、**全未来年の退化域成長が a−2 の素因数分解から完全予測可能**。

  **レトロディクション**: a=28 新点 {(13,2)} (K8326)・a=29 新点 {(9,3)} (K8327)・
  a=30 新点 {(14,2),(7,4),(4,7)} かつ |D_30| = 25 = 11+6+4+2+1+1 (K8328) —
  すべて公式から導かれ出版値と完全一致。

  **前方予測 (G5 に記録済み)**: a=31: 0点 (29 素数)・a=32: 4点
  {(15,2),(10,3),(6,5),(5,6)}・a=33: 0点 (31 素数)・a=34: 3点
  {(16,2),(8,4),(4,8)} (32 = 2⁵)・a=35: 1点・a=36: 1点・a=37: 2点 (35 = 5·7)・
  a=38: 5点 (36 = 2²·3²)・a=39: 0点 (37 素数)・a=40: 1点 (38 = 2·19)。

  **1820z 精緻化 (独立交叉検証 + 2追加命題)**: (D4) **総数公式**
  |D_a| = Σ_{t=4}^{a−2}(⌊(a−2)/t⌋−1) (t 行は v = 2..⌊(a−2)/t⌋ の
  ⌊(a−2)/t⌋−1 点を寄与、⌊(a−2)/t⌋ = 1 の行は 0)。a=6..300 で列挙と厳密一致。
  (D6) **停滞則の完全同値**: |N_a| = 0 ⟺ (a−2 が素数) or (a−2 ∈ {4, 6, 9})。
  上の系の「素数 (または ≤ 7)」は同値でない — a=11 (a−2 = 9 = 3²) は合成数
  だが新点なし (約数 1, 3, 9 のうち [4, 9/2] に入るものなし)。証明: 合成数
  n ≥ 10 は必ず約数 d ∈ [4, n/2] を持つ (最小素因子 p とすると p ≥ 5 なら
  d = p ≤ √n ≤ n/2、p = 2 なら d = n/2 ≥ 5、p = 3 なら d = n/3 ≥ 5 — n ≥ 15)。
  n = 8 は d = 4。例外は n ∈ {4, 6, 9} のみ。a=6..500 で検証。
  交叉検証: D1/D2/D3/D5(レトロディクション a=28..31)/D7(約数対構造) は
  1820z レーンの独立導出・独立検証器でも完全一致 (個数公式は
  d(a−2) − 2 − [2|(a−2)] − [3|(a−2)] という別表現でも一致)。

  スコープ外: 退化点上での V の実際の値 (auto-below 殻の構造・別問題)、
  t ≤ 3 行、行内位置、11×11 判定、ゲーム勝敗、他次元・多人数一般化。
evidence: |
  検証器 verify_degen_growth.py (標準ライブラリのみ、fail-closed、@gate 構成、
  2.4秒): G1 消滅判定 (積直接評価、a=6..60 × t=4..40 × v=2..30) 59,015 /
  G2 領域成長 (a=6..300、集合として厳密照合・交わり空も確認) 295 /
  G3 個数公式 (a=6..500) 495 / G4 出版観測レトロディクション (a=28,29,30 +
  |D_30| = 25) 4 / G5 前方予測 a=31..40 (記録後に検証で確定) 10。
  **計 59,819 チェック・0 失敗・ALL GATES PASS**。全て厳密整数・浮動小数点なし。
  check.py / build.py は未実行 (PC 到達不可)。
  **1820z 独立交叉検証 + 精緻化 (verify_front_xcheck_degen.py D-gates、
  19,734 チェック・0 失敗・ALL PASS)**: D1 消滅軌跡 (a=6..40 × t=4..30 ×
  v=2..20) 17,955 / D2 成長則 (a=7..200 集合等号) 194 / D3 個数公式の別表現
  d(a−2)−2−[2|]−[3|] (a=6..500) 495 / D4 総数公式 (a=6..300、新) 295 /
  D5 レトロディクション a=28..31 (|D_28|=21, |D_29|=22, |D_30|=25, |D_31|=25
  + 新点集合) + a=32 予測 {(15,2),(10,3),(6,5),(5,6)} 5 / D6 停滞則の完全同値
  (a=6..500、新) 495 / D7 約数対構造 N_a = {(d, n/d) : d | n, 4 ≤ d ≤ n/2}
  (a=6..300) 295。
---

# K8334: CAPS m=4 行 定理DEGEN-GROWTH — 退化域成長の a−2 素因数分解則の全称証明

**定理DEGEN-GROWTH (全称)**: D*(t,v) = 0 ⟺ tv ≤ a−2、年 a の新点は丁度 N_a = {(t,v) : tv = a−2, t ≥ 4, v ≥ 2}、|N_a| = #{d | (a−2) : 4 ≤ d ≤ (a−2)/2}。**退化域成長が a−2 の素因数分解から全未来年にわたって完全予測可能**になった (a−2 素数 → 0点、a−2 = 2p → 1点 (p,2)、a=32 → 4点、a=38 → 5点など)。K8329 スコープ外リストの「退化域成長の a−2 素因数分解則 (29 素数で0点・30 = 2·3·5 で4点予測)」を全称化・確定。

証明は初等的: (D1) 積の消滅因子の範囲判定、(D2) 領域定義の差が双曲線 tv = a−2、(D3) 約数と点の対応。出版観測 (a=28..30・|D_30| = 25) を完全レトロディクション、a=31..40 の前方予測を G5 に記録し検証で確定済み。

検証器 59,819 チェック・ALL GATES PASS (5ゲート・2.4秒)。

**1820z 独立交叉検証 + 2つの精緻化**: 独立導出・独立検証器 (D-gates 19,734 チェック ALL PASS) により本定理を再確認。さらに (1) **総数公式** |D_a| = Σ_{t=4}^{a−2}(⌊(a−2)/t⌋−1) (a=6..300 で列挙と厳密一致)、(2) **停滞則の完全同値** |N_a| = 0 ⟺ (a−2 素数 or a−2 ∈ {4,6,9}) — 系の「素数 (または ≤ 7)」リストは a=11 (n = 9 = 3²、合成数だが約数なし) を見逃す (a=6..500 で検証)。優先権は本項目の出版レーン (1815z)、交叉検証と精緻化は 1820z。

次標的: t+k ≥ M+2 の構造 (FRONT 則の完全化)、L3 停滞則 m(2)(a) = a−5−⌊(a−22)/8⌋ の全称証明 (a=38 が次の停滞判定点・退化域5点成長年でもある)、e(2) グリッチの対 (60,61)、v*(a) = v_A(a) の一般 a 証明。
