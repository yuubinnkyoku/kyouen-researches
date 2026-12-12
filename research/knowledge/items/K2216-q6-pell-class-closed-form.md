---
id: K2216
title: "3×m・q=6 固定Uテンプレート解の Pell 軌道分解と span 位数 hist[U] の完全閉形式: **hist[U] = (C(U) − δ_U)/2**（C(U) = ∏_{p^e ‖ U²+8, p ≡ ±1 (mod 8)}(e+1)・δ_U = [(U²+8)/2 が平方数 = K2043 接線 Pell 族]・不活性素数篩（q ≡ 3 mod 8 偶数回・q ≡ 5 mod 8 不出現・v₂ ∈ {0,3}）・Z[√2] UFD・ε = 3+2√2 軌道・窓構造（各類ヒット ≤ 1・負代表は必ず窓内）まで紙証明可能で、U ≤ 20000 の 3129 篩通過点で全数機械検証・違反ゼロ。帰結: mod 9 定理（U ≡ ±2,±4 mod 9 → hist=0）・U ≡ 2 mod 4 禁止（2進障害）・U ≡ 3 mod 6 優位 65.6% vs 理論 66.7% の定量説明・**K2070 s(k) 値分布表の完全説明（byte 一致）**・**K2213 次課題③ h ≡ 0 mod 6 ギャップ相関の機構特定（c'_h と活動2点関数 A(h) の Spearman 0.997）**・活動密度 (log U)^{−1/2} × 平均類数 (log U)^{+1/2} = c*/2 の供給線形則の構造的理由**"
kind: proposition
date: 2026-12-12
experiment: research/experiments/three-row-q6-pell-classes-1735z-20261212/
topics: [rectangles, number-theory, pell, algebraic-number-theory, asymptotics, verification, q6, q4, integer-theory]
aliases: [hist closed form, Pell class formula, inert sieve, span multiplicity theorem, C(U) divisor formula, delta tangent family, mod 9 theorem, activity two-point, q6 template Pell orbits]
relations:
- type: extends
  target: K2213
  note: "次課題③（h ≡ 0 mod 6 ギャップ相関の閉形式）の機構を特定: 高さの正体は hist の支持集合（アクティブU）の 2 点相関。c'_h と活動 2 点関数 A(h) の Spearman = 0.997（mod 9 のみの予測は 0.476）。次課題①（d 間負相関）は q6_covar.js で分解: E[Σδ_d²] の 83% は凍結 mean² で、真の d 間共分散は −0.059·Var_model（K2213 の −0.6 は過大評価）。次課題④（活性 d 帯）は P_d ≫ W のタイムスケール分離で説明"
- type: extends
  target: K2209
  note: "hist[U]（U-ヒストグラム）の各 U の値に完全閉形式を与える。K2209 の γ = 1/2 則・obs/pred ≈ 0.25 の背景に篩×類数構造"
- type: related
  target: K2070
  note: "K2070 のテンプレート方程式 x²+y²+4 = u² は本対象と同一（span k = U・s(k) = hist[k]）。K2070 が測定のみだった s(k) 値分布 {1:1743, 2:1161, 3:29, 4:183, 5:1, 6:6, 8:3}（k ≤ 20000）を C = ∏(e_p+1) の因子構造で完全説明・機械照合も完全一致（クロスレーン検証）"
- type: related
  target: K2073
  note: "K2073 の密度定数 c = 5·asinh(1)/(4√2π) ≈ 0.2479734 は c*/2 と一致。本項は活動密度 (log)^{−1/2} × 平均類数 (log)^{+1/2} = 一定 という構造的理由を提示（定数の値の証明は含まない）"
- type: depends_on
  target: K2043
  note: "完全パラメータ化 (V−X)(V+X) = Y²+4・X²+Y² = V²−4 を s = Y−X 座標で使い、δ の支持集合が接線型 Pell 族 U²−2V² = −8（U = 8, 48, 280, …）と一致することを確認"
- type: extends
  target: K2051
  note: "窓計数 reformulation（Lemma W）を s²−2V² = −(U²+8) に直列化。等分布予想 S_half/x → c*/2 の内容が「篩×類数の平均」に還元された"
artifacts:
- {path: research/experiments/three-row-q6-pell-classes-1735z-20261212/scripts/q6_pell.js, role: primary-analysis-and-verification}
- {path: research/experiments/three-row-q6-pell-classes-1735z-20261212/output/q6_pell.json, role: primary-output}
- {path: research/experiments/three-row-q6-pell-classes-1735z-20261212/scripts/q6_covar.js, role: roundoff-decomposition-script}
- {path: research/experiments/three-row-q6-pell-classes-1735z-20261212/output/q6_covar.json, role: roundoff-decomposition-output}
- {path: research/experiments/three-row-q6-pell-classes-1735z-20261212/scripts/q6_disc.js, role: point-process-rigidity-script}
- {path: research/experiments/three-row-q6-pell-classes-1735z-20261212/output/q6_disc.json, role: point-process-rigidity-output}
---

## 主定理（紙証明可能・機械検証済み）

3×m・q=6 供給テンプレート（K2208/K2209/K2213 と同一対象・方程式
x²+y²+4 = u²・q4 レーン K2070/K2073 のテンプレート方程式と同一）の
右端 U の span 位数 hist[U]（U ≤ x のテンプレート数・K2070 の s(k)）に対し、
**U ≥ 2 のとき**

  **hist[U] = (C(U) − δ_U) / 2**

が成り立つ。ここで m := U²+8 とおくと:

1. **篩（sieve）**: v₂(m) ∈ {0, 3} かつ q ≡ 3 (mod 8) の素因数はすべて
   偶数回。どれか一つでも崩れれば hist[U] = 0（C(U) := 0）。
   q ≡ 5 (mod 8) は (−8/q) = −1 より m を一切割らない。
   v₂(m) = 2（⟺ U ≡ 2 (mod 4)）は 2 進障害（q6_disc が観測した
   「U ≡ 2 mod 4 禁止」の正体）。
   **（2026-12-12 1735z amend・K2218）**: v₂(m) = 3 のうち U ≡ 4 (mod 8)
   （⟺ o = m/8 ≡ 3 (mod 8)）は p ≡ 3 (8) の奇指数を強制してやはり不通過
   （紙補題・10⁷ 全数検証・適格類は U ≡ 0,1,3,5,7 (mod 8)）。
2. **C(U) = ∏(e_p + 1)**（p^e_p ‖ m・p 奇素数・p ≡ ±1 (mod 8)）:
   ノルム方程式 s² − 2V² = −m の V > 0 枝における ε = 3+2√2 軌道類の
   個数（Z[√2] は UFD・split 素数の π^j π̄^{e−j} 選択・不活性部と 2 部は一意）。
3. **δ_U = [(U²+8)/2 が平方数]**: s = 0 クラス（自己共役軌道）の存在。
   支持集合は U² − 2V² = −8、すなわち **K2043 の接線型 5 点円 Pell 族**
   （U = 8, 48, 280, 1632, 9512, …）と完全一致。

### 証明の構造（キット README に詳細）

- **L1（reformulation）**: hist[U] = #{(s,V): s²−2V² = −m, 2−U ≤ s ≤ −1}
  （s = Y−X = −W・窓条件 W ≥ 1 ⟺ s ≤ −1・Y ≥ 1 ⟺ s ≥ 2−U）。
  (d,Y) ↔ (s,V) の全単射。機械検証: U ≤ 3000 の 736 テンプレートで
  (d,Y) 集合完全一致。
- **L2（類数公式）**: Z[√2] の UFD 性から C(U) = ∏(e_p+1)。
  機械検証: アクティブ U ≤ 3000（517 個）で軌道列挙による類数と全点一致。
- **L3（窓構造）**: 各軌道の非代表点は |s| ≥ √m > U−2（窓外）。
  代表点は |s₀| ≤ √m < U+1 と s ≡ U (mod 2) から |s₀| ≤ U であり、
  |s₀| = U は (V−U)(V+U) = 4 の整数解不在で排除されて **|s₀| ≤ U−2**
  （必ず窓内・窓ミスは存在しない）。点対合 τ: (s,V) → (−s,V) で
  類は共役対をなし、U ≥ 2 では |s| 最小点が一意（タイは m = □ ⟺ U = 1
  のみ）なので τ 不動軌道は s₀ = 0（δ_U）のみ。
  各共役対からちょうど 1 類（負代表）が窓にヒット → hist = (C−δ)/2。

### 機械検証（q6_pell.js・allOk 全項目・実行 2.4 秒）

- **全数定理検証**: 篩通過 U ∈ [2, 20000] の **3129 個すべて**で
  hist[U] = (C(U)−δ_U)/2 が厳密成立（違反 0・(C−δ) の偶数性も全点）。
- mod 9 定理（U ≡ ±2,±4 mod 9 → hist=0）と U ≡ 2 (mod 4) 禁止は
  **U ≤ 10⁶ 全点**で違反ゼロ。
- 篩: U ≤ 20000 の U²+8 完全素因数分解で q ≡ 5 (mod 8) 不出現・
  アクティブ ⟹ q ≡ 3 (mod 8) 偶数回・違反ゼロ。
- 非活動 U の完全分類: 篩不通過 16870 + (U=1 と m = 8·奇平方 型 3 個)。
- **クロスレーン照合**: hist 値分布（U ≤ 20000）が K2070 出版 s(k) 表と
  完全一致（同一方程式・同一窓・独立レーンの出版値）。

## 帰結と有限測定

1. **U ≡ 3 (mod 6) 優位の定量説明**（q6_disc 観測の 53.4% の正体）:
   3 は最小の障害素数。U ≡ 0 (mod 3) は 3-篩自動通過・U ≡ ±1 (mod 9) は
   奇数 v₃ 確率 1/4 で脱落 → 奇数アクティブ U の mod 6 内訳の理論値
   66.7/16.7/16.7% に対し実測 **65.6/17.2/17.2%**（U ∈ [10⁵,10⁶]）。
   mod 27 では U ≡ ±10 (mod 27)（v₃ ≥ 3 層）の活動率 0.070 が分離観測。
2. **K2213 次課題③の解決（機構特定）**: hist[U]hist[U+h] の h ≡ 0 (mod 6)
   高さは U と U+h の活動相関（3-篩・mod 4 ラティスの保存）。
   c'_h と活動 2 点関数 A(h) の Spearman = **0.997**（mod 9 のみの
   予測 0.476）。h=6 < h=12 も h=6 が U ≡ 0 (mod 4) を禁止類
   U ≡ 2 (mod 4) に写すことで説明。
3. **K2070 s(k) 値分布の完全説明**: hist 値は C/2 の因子構造
   （hist=1 ⟺ C=2・hist=2 ⟺ C=4・hist=3 ⟺ C=6・hist=8 ⟺ C=16・…）。
4. **供給線形則の構造的理由**: 活動密度は (log U)^{−1/2} 減衰
   （0.1505 → 0.1267・理論比 0.84 vs 実測比 0.85・篩の Mertens 型
   ∏_{q≡3(8)}(1−2/q) ~ C(log x)^{−1/2}）・平均 hist は (log U)^{+1/2}
   成長（1.641 → 1.957・実測比 1.19 = 理論比 1.19）。**積は一定
   0.247–0.248 ≈ c*/2**。等分布予想の「剰余類一様分布」仮定が
   「篩×類数の平均」に置き換わる（定数の値の証明は残課題）。
5. **Roundoff 分解（K2213 次課題①への回答・q6_covar.js）**:
   E[Σδ_d²] = 17,717.8 の 83% は凍結成分の mean²（P_d ≫ 窓幅）で、
   真の d 間共分散は −1,478.6 = −0.059·Var_model（対角の −49%）。
   K2213 の「≈ −0.6·Var_model」は過大評価。obs/pred = 0.247 は
   0.71 → 0.120（タイムスケール分離 ×5.9）→ 0.061（ペア相殺 ×2.0）。
   (d,3d) 共分散は厳密に 0（3d は常に 3 ≡ 3 mod 4 をもつため ρ(6d) = 0）。
6. **点過程の剛性（q6_disc.js）**: 変分図は w ≈ 2200–3000 で Poisson を
   横切り w ≥ 2×10⁴ で飽和（ratio 0.146 @ 8×10⁴）→ hist 支持集合は
   篩で制限された有界偏差の剛性過程。Roundoff の滑らかなトレンド
   （K2213 次課題④）の深層理由。

## エピステミック状態

- 主定理（閉形式・篩・類数公式・窓構造・mod 9 定理・パリティ定理）は
  **無条件の数学的定理**（紙証明の骨子はキット README・使用する標準事実は
  Z[√2] の UFD 性のみ）。機械検証は有限範囲（U ≤ 20000 全数・U ≤ 10⁶ の
  剰余類定理）で、全称は証明による。
- スケール則 ((log)^{∓1/2})・A(h) 順位相関・剛性の解釈は**有限測定に基づく
  経験的主張**。等分布定数 c*/2 の値は未証明（K2051/K2073 と同様）。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費・WIN/LOSS 裁定は
  chain owner 専限・check.py/build.py 未実行（repo checkout なし・慣例開示）。
- K2216 は仮番号（main 反映時に空きを確認して付番。K2214 は窓制限レーン・
  K2215 は六角形RSA が使用済みのため K2216 を使用）。
