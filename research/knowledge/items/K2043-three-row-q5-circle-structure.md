---
id: K2043
title: "3×m 盤の ≥5 点円の完全 Diophantine 構造定理 — 全ての ≥5 点円は 2V² = U² + W² + 8 の非負整数解テンプレート (U,V,W = 行 span の倍整数) + 平行移動で生成され、5 点円は接線型（零座標・Pell x²−2y²=−8）または境界クリップ型、N₆c(m) = Σ (m − max span) 計数公式、テンプレート列挙とカタログが m=4..45 全 42 点で集合完全一致、N₅=Θ(m²) ⟺ 解供給 Θ(m)（実測 0.492·m で m=2000 まで線形安定）に還元"
kind: proposition
date: 2026-12-10
experiment: research/experiments/three-row-q5-deficiency-ie-20261210/
topics: [rectangles, number-theory, geometry, verification]
aliases: [q5 circle Diophantine structure, 3xm circle template theorem, 円テンプレート定理]
relations:
- type: depends_on
  target: K1658
  note: "catalog_exact.py の catalog(3,m,5) で生成した m=4..45 カタログ（円数 m=4..23 は公表値全一致）を正本として、テンプレート列挙との集合一致を機械検証"
- type: related
  target: K2042
  note: "K2042 の N₅ 成長観察（N₅/m² 台地 1.28–1.33）の構造的説明。N₅ = Θ(m²) が「2V²=U²+W²+8 の全座標非零解供給が Θ(m) か」に還元された。IE 分解の背後構造（原子 (2,2,1)・t=3 不可能・t=4 クラスタ）も本定理の直接の帰結"
- type: related
  target: K1671
  note: "δ₁ = Θ(N₅/m⁵) の漸近挙動が、2V²−8 の二平方和分解の個数という整数論問題に接続。q=4 レーンの δ=Θ(1/m) 証明と対照的に、q=5 の Θ(1/m³) は解供給 Θ(m) に条件付き"
artifacts:
- {path: research/experiments/three-row-q5-deficiency-ie-20261210/scripts/verify_circle_structure.py, role: verification-script}
- {path: research/experiments/three-row-q5-deficiency-ie-20261210/output/circle_structure_verification.json, role: primary-output}
- {path: research/experiments/three-row-q5-deficiency-ie-20261210/output/circle_structure_stats.json, role: stats-output}
- {path: research/experiments/three-row-q5-deficiency-ie-20261210/output/constructive_family_verification.json, role: family-verification}
- {path: research/experiments/three-row-q5-deficiency-ie-20261210/scripts/verify_complete_parametrization.py, role: parametrization-script}
- {path: research/experiments/three-row-q5-deficiency-ie-20261210/output/complete_parametrization_verification.json, role: parametrization-verification}
---

## 定理（紙証明つき・機械検証 m=4..45）

**3×m 円構造定理**。3×m 格子盤（行 y=0,1,2）上の格子点を ≥5 点含む円は、
次のテンプレートと平行移動で過不足なく列挙される:

1. 円と水平線は ≤2 点で交わる ⟹ ≥5 点円の行形状は (2,2,1)（5 点円）または
   (2,2,2)（6 点円）。
2. 2 点行のペア (a, a′) の垂直二等分線から中心 x 座標は cx = (a+a′)/2
   （全 2 点行で共通）。行 span を倍整数 U = a−a′, V = c−c′, W = e−e′
   （行 0,1,2）とすると、等距離条件（中心 (cx, h)）から
   **2V² = U² + W² + 8**（行 0,1 から h = (V²−U²)/8 + 1/2・行 1,2 から
   h = (W²−V²)/8 + 3/2・両者の一致が方程式）。
3. 逆に、方程式の各非負整数解 (U, V, W)（零座標 = 接線: その行は中心真下の
   1 点 (cx, r) のみ寄与）はテンプレート点
   (cx±U/2, 0), (cx±V/2, 1), (cx±W/2, 2) を定め、これらは同一円上
   （h は上式で決まる）。方程式から U, W は同値類（混合パリティは
   U²+W²+8 が奇数となり不可能）で V も同パリティ ⟹ テンプレート点は
   cx が整数（全偶）または半整数（全奇）のとき全部整数点。
4. 5 点円は 2 種: **接線型**（座標のひとつが 0・円がその行に接する。
   例 (0,6,8): 点 (cx,0), (cx±3,1), (cx±4,2)）と **境界クリップ型**
   （全座標非零の 6 点テンプレートの 1 点が盤面外にはみ出す。
   クリップされる行の span が最大であることが必要）。
   5 点円の「6 点目」は常に鏡像 2cx−x として平面上に存在し、
   パリティから格子点になる（盤外または接線の重解）。

**計数公式**: N₆c(m) = Σ_{全座標非零解, max(U,V,W) ≤ m−1} (m − max(U,V,W))
（m=4..45 の 42 点全てでカタログと一致）。接線型 5 点円は
Pell 方程式 x² − 2y² = −8 の解 (W,V) = (8,6), (48,34), (280,198), (1632,1154), …
（公比 3+2√2・O(log m) 個）から m − max(V,W) 個ずつ
（m=45 で (8,6) と鏡像のみ盤内 ⟹ 74 = 2·(45−8) 個・カタログと完全一致）。

## 機械検証

- **集合完全一致**: テンプレート列挙（解列挙 + 平行移動スキャン）と
  K1658 系カタログの円集合が m=4..45 全 42 点で set equality
  （5 点円・6 点円の内訳も全点一致）。
- m=45: 418 六点円 = 18 シグネチャ（相異なる解）× 平行移動で完全再生
  （(3,3,1)→42, (9,7,3)→36, (15,11,3)→30, (19,15,9)→26, (21,15,1)→24,
  (24,18,8)→21 個等・U/W 入れ替えの鏡像対は同数）。
- 174 五点円 = 接線型 74 + クリップ型 100（いずれもテンプレートから再生）。
- **完全パラメータ化検証（第2アメンド）**: 因子分解パラメータ化
  （鏡映込み）とカタログの 6 点円シグネチャ集合が m=4..45 全 42 点で
  集合完全一致（missing=0・extra=0）・シグネチャごとの計数公式
  count(sig) = m − max(U,V,W) も全点違反ゼロ
  （complete_parametrization_verification.json）。

## 帰結: N₅ 成長問題の還元

N₅ = N₅c + 6·N₆c（K2042）。接線型は O(m log m) = o(m²)、クリップ型は
六点円と同程度のオーダーなので、**N₅ = Θ(m²) ⟺ 方程式
2V² = U² + W² + 8 の全座標非零解で max span ≤ m の個数が Θ(m)**。
実測（circle_structure_stats.json）: 解数は m=45,100,200,400,800,1500,2000
で 18, 48, 92, 198, 392, 738, 984 と線形成長し、解数/m は m ≥ 800 で
0.490–0.492 に安定。N₅ = Θ(m²) の経験的証拠が独立に強化され、
δ₁ = Θ(1/m³)（K2042 の条件付き予想）は「2V²−8 の二平方和分解の個数」
という具体的な整数論問題に帰着した。厳密な Θ(m) 証明は未解決。

## 構成的下界（紙証明つき・2026-12-10 アメンドメント）

**多項式族**: 各整数 t ≥ 3 に対し **(U, V, W) = (t²+2t, t²+2, t²−2t)** は
恒等式 2(t²+2)² = (t²+2t)² + (t²−2t)² + 8 を満たし方程式の解
（全座標は t と同パリティ）。構造定理により t²+2t ≤ m−1 なら
ちょうど m − (t²+2t) 個の六点円を生成（異なる (sig, cx) は異なる円・
重複計数なし・6 点とも盤内ならちょうど 6 点円）。ゆえに
**N₆c(m) ≥ Σ_{t=3}^{⌊√m⌋−1} (m − t² − 2t) = (2/3)m^{3/2} − O(m)**、
N₅(m) ≥ 4m^{3/2} − O(m)、δ₁ 閉形式（K2042）から
**δ₁(m) = Ω(m^{−7/2})**（厳密な構成的下界。K1671 の δ_q = O(1/m^{q−3})
上界と挟撃の下側として新規。δ 自体の下界は δ₂ の上界がないため未帰結）。
機械検証: m=4..45 全 42 点で族員がカタログ中に期待個数ちょうど存在
（constructive_family_verification.json。例 m=45: t=3→(15,11,3) 30 円・
t=4→(24,18,8) 21 円・t=5→(35,27,15) 10 円）。
完全パラメータ化（機械検証済み・2026-12-10 第2アメンド）:
X=(U+W)/2, Y=(U−W)/2 とすると X²+Y² = V²−4、すなわち
**(V−X)(V+X) = Y²+4** であり、各 Y ≥ 1 と Y²+4 の各同パリティ因子分解
d·e（d ≤ e）ごとに X=(e−d)/2, V=(e+d)/2, U=X+Y, W=X−Y と完全に
パラメータ化される（t-族は d=2, Y=2t の特例）。Y ≥ 1 は U > W 側のみを
生成するため、水平鏡映 (W,V,U)（盤面中央線に関する反射・行0↔行2・
方程式は U,W に対して対称）を合わせて解集合全体になる。
機械検証（complete_parametrization_verification.json）: m=4..45 全 42 点で
カタログの 6 点円シグネチャ集合とパラメータ化集合（鏡映込み）が
**missing=0・extra=0 で集合完全一致**、かつ
**シグネチャごとの計数公式 count(sig) = m − max(U,V,W) も全 42 点で
違反ゼロ**（集計公式 N₆c(m)=Σ(m−max span) の強化版）。

## エピステミック状態

- 構造定理・計数公式（シグネチャごと版を含む）・完全パラメータ化・構成的下界 δ₁=Ω(m^{−7/2}) は紙証明可能（上の証明概略）で、有限検証 m=4..45 が
  機械照合済み（全称は証明本文による・検証は有限）。
- 解供給 Θ(m) は m ≤ 2000 の実測による経験的主張（全称ではない）。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費・check.py/build.py 未実行
  （repo checkout なし・慣例開示）。
- K2043 は仮番号（main 反映時に空きを確認して付番）。
