---
id: K2749
title: "定理 F_j ep− 生涯構造と死 [COMPUTED・恒等式は PROVED]: (1) **ep− θ_lo 恒等式** [PROVED・機械照合 1.44e-15] — u = π/(4k−3) として h_r(θ_lo) = cos(2ru)+sin(2ru)+cos((4j+5)u/2)−sin((4j+5)u/2)−cos(2u)−sin(2u)+sin(3u/2)−cos(3u/2)。**共有境界恒等式** [PROVED・4.44e-16]: ep− θ_hi 値 = ep+ θ_lo 値（同一評価点 π/(4k−4)・2窓は1点の両側）。(2) **ep− は ep+ と同じエピソード梯子を持つが linger member は r = j+2**（ep+ の r=j+1 の1つ上・走査 j=0..20・k≤300）で、**linger は有限=死ぬ**: h_{j+2}(θ_lo) ≈ u−(4j²+13j+8)u² より死の閉形式 **k_death(j) ~ π(4j²+13j+8)/4+3/4** [ASYMPTOTIC]・実測死 12/12 ±0.5（j=1..12: 20, 40, 66, 98, 137, 181, 232, 290, 353, 423, 500, 582・j=9..12 は予言→走査で的中）。死後は全家走査で条件付き member ゼロ（j=3: k=67..300・j=5: k=138..300・0 hits）— ep+ r=j+1 の永久性 (K2748 PROVED) と対照。(3) **transit の正体** [12/12 CONTIGUOUS]: ep+ s=2 エピソード終端+1 = ep− linger 開始（j=1..12: 10→11, 19→20, 32→33, 47→48, 66→67, 88→89, 113→114, 142→143, 173→174, 208→209, 245→246, 286→287）。root が共有境界 π/(4k−4) を ep+ 窓から ep− 窓へ横切る。K2748 追補④の k_off(j,2) と本 item の k_death は同一 member (r=j+2) の root の両窓端交叉 — s=2 member の生涯が「ep+ エピソード → transit → ep− linger → 死」と1本の root の窓横断として繋がる。(4) 未特徴化の観察: ep− エピソードには右腕 member（r ≈ k−c・c はゆっくり増大）が同時条件付きになることが多い。j=0 は異常（散発的 r=1 ヒット・別構造・open → 追補⑩・K2752 で完全クローズ）。エピステミック状態: 恒等式は PROVED・死/transit/死後空は有限走査検証（12/12・全家スポットチェック）で普遍証明ではない・k_death は2次漸近。**追補 (2145z・同セッション)**: (5) **一般 r 積形式** [PROVED・機械照合 1.58e-15/1.55e-15/8.88e-16] — h_r(θ_lo)/√2 = cos((4r+4j+5)u/4)cos((4r−4j−5)u/4−π/4)−cos(7u/4)cos(u/4−π/4)・h_r(θ_hi) = 2√2cos((r+j+1)w/2)cos((r−j−1)w/2−π/4)−2cos(w)（r=j+s では 2√2cos((2j+s+1)w/2)cos((s−1)w/2−π/4)−2cos(w) で s=1 は K2748 永久恒等式 2cos((j+1)w)−2cos(w) に崩壊）。(6) **両窓端単一交叉補題** [PROVED・全 j ≥ 1・s=2 member] — θ_lo 側 R1 = cos(Au)cos(Cu−π/4)/[cos(Bu)cos(Du−π/4)]（A=(8j+13)/4・B=7/4・C=3/4・D=1/4）は (log R1)″ ≤ [−(8j+13)²+49(1352/1231)²]/16−7/16 < 0・R1(0)=1・R1′(0)=1/2>0・端点 P ≤ sin(5π/52)=0.2975 < 0.6438 ≤ Q より交叉はちょうど1回（h_lo < 0 ⟺ k < k_death）。θ_hi 側 R2 = √2cos((2j+3)w/2)cos(w/2−π/4)/cos(w) は (log R2)″ ≤ −(2j+3)²/4−1/4+sec²(π/6) ≤ −8/3 < 0・R2(0)=1・R2′(0)=1/2>0・端点 1+sin w−3cos w ≤ −1.065 < 0 より交叉はちょうど1回（h_hi > 0 ⟺ k > k_off(j,2)）。**帰結: ep− linger r=j+2 の区間は {k: k_off(j,2) < k ≤ k_death(j)} と2つの明示的一変数関数の単一交叉で完全決定（edge-sign レベル・全称）**。s=1 は (log R2)′(0) = (s−1)/2 = 0 + 凹性 ⟹ R2 < 1 常時 — K2748 永久性が同じ補題の傾きゼロ場合として再導出され、**永久/エピソードの二分は原点での傾きの符号になった**（s ≥ 2 は傾き > 0・クリーンレンジ k > j+s/2+3/2 で凹性は同じ有理数評価で成立）。(7) **一般 s の ep− エピソード区間** [ASYMPTOTIC・58/60] — [k_off(j,s)+1, k_death(j,s)]・k_death(j,s) ~ π[16(j+s)²+(4j+5)²−25]/(32(2s−3))+3/4（s=2 で既式と代数的同一・transit contiguity は全 s で確認）。死の検証は j=1..20 に拡大（j=13..20 は予言→走査で 8/8 的中・±0.5・linger 完全連続・開始 = 追補② k_last+1）。(8) **j=0 の異常は解明** — 散発 r=1 ヒットの正体は s=1 member の共有境界値 2cos w−2cos w ≡ 0（機械 8.88e-16・k=4..2000）で、窓端が厳密に 0 に固定された退化境界ケース。(9) **3比理論** [PROVED・機械照合 1.33e-15/1.33e-15/1.67e-15] — 3窓端（ep+ θ_hi・共有境界・ep− θ_lo）はすべて log-凹比 R3/R2/R1 で支配され、原点での傾きは (4s−3)/4・(s−1)/2・(2s−3)/2。**s=1 の三分岐が傾き列で表現される**: 1/4 = K2748 onset・0 = 永久（K2748 恒等式の再導出）・−1/2 = ep− 非条件（j ≥ 1 で PROVED・j=0 は退化境界ケース）。s ≥ 2 は全端で高々1回交叉（3つの凹性評価は有理数のみ: −(8j+4s+3)²/16−(4s−3)²/16+(25/4)(98/73)² < 0 等・クリーンレンジ k > j+s/2+O(1)）。**edge-sign 判定（h_lo < 0 < h_hi）は走査と 70716/70716 = 100.00% 完全一致**（j=1..12・s=2..6・k≤600・両窓）— 内部のみの根は存在せず、梯子全体が3つの明示的一変数関数の符号パターンで完全決定される。K2748 の未解決「s ≥ 2 交叉の一意性」は「各窓端で高々1回（PROVED）+ 存在は端点評価（有限検証）」まで前進。"
kind: theorem
status: computed
aliases: []
topics:
- cond-migration
- conditional-forms
- famdrift
- famladder
relations:
- type: extends
  target: K2748
  note: ep+ 生涯構造 (PROVED) の ep− 側対構造。共有境界 π/(4k−4) を介して s=2 member の生涯が1本に繋がる（ep+ エピソード → transit → ep− linger → 死）。ep+ の永久 linger (r=j+1) と ep− の有限 linger (r=j+2) の対照が ep+/ep− 非対称性の実例
- type: related
  target: K2743
  note: famdrift atlas の ep− 行の閉形式化。atlas の「lifetime」観測のうち ep− 側の生涯が k_death の閉形式で予言される
- type: related
  target: K2747
  note: cond-migration 三分類との接続: F_j ep− linger (r=j+2) は有限区間ののち全家消滅する「通過→死」型で、通過型 (famB)・永久型 (famD/famC)・境界型 (F_j ep+ s=1) に続く第4の挙動の実例（分類語彙は未整備・過大主張しない）
- type: depends_on
  target: K2701
  note: 形式宇宙と命名規約（F_j = {+g_{2r}+f_{2k−4−2j}}・ep− 窓 (π/(4k−3), π/(4k−4)) と box = g(2θ)+g(2kθ) の定義・famdrift.js 規約）
- type: related
  target: K2755
  note: 未解決 (b) を全称クローズ（ARM-DOMINANCE + LIFE-REDUCTION・0130z）。「家族の最後は常に linger」が census 観察から全称定理へ昇格
artifacts:
- path: research/experiments/fjladder-2125z-20261220/README.md
  role: writeup
  note: addendum 5: ep− 生涯構造・死の閉形式・transit 機構・エピステミック状態の明示
- path: research/experiments/fjladder-2125z-20261220/fjepminus.js
  role: experiment-script
  note: ep− 条件付き member 全走査 (j=0..20・k≤300)・窓端値の構造確認
- path: research/experiments/fjladder-2125z-20261220/outputs/fjepminus-results.txt
  role: experiment-output
  note: 全走査の出力（1483 (j,k) hits・j=1..12 の生涯表・右腕 member の同時出現）
- path: research/experiments/fjladder-2125z-20261220/fjepminus2.js
  role: verification-script
  note: ep− θ_lo 恒等式・共有境界恒等式の機械照合・死の閉形式検証 12/12・transit contiguity 12/12・死後全家空
- path: research/experiments/fjladder-2125z-20261220/outputs/fjepminus2-results.txt
  role: verification-output
  note: 検証実行の出力（恒等式 1.44e-15/4.44e-16・死 12/12 ±0.5・transit 12/12 CONTIGUOUS・全家空 0 hits）
- path: research/experiments/fjladder-2125z-20261220/fjepminus3.js
  role: proof-verification-script
  note: 追補: 一般 r 積形式の機械照合・死の検証 j=13..20（予言→8/8 的中）・一般 s ep− エピソード 58/60・j=0 恒等式 0・h_lo 単一交叉 20/20・log R1/R2 凹性の有限差分照合と有理数評価の定数確認
- path: research/experiments/fjladder-2125z-20261220/outputs/fjepminus3-results.txt
  role: proof-verification-output
  note: 追補実行の出力（積形式 1.58e-15・死 8/8・58/60・8.88e-16・単一交叉 20/20・端点 j=1..200・凹性 bound）
- path: research/experiments/fjladder-2125z-20261220/fjepminus4.js
  role: proof-verification-script
  note: 追補②: 3比理論の機械検証（3窓端積形式・R3 凹性有限差分・傾き表・edge-sign 判定 vs 走査 70716/70716）
- path: research/experiments/fjladder-2125z-20261220/outputs/fjepminus4-results.txt
  role: proof-verification-output
  note: 追補②実行の出力（積形式 1.33e-15×2/1.67e-15・凹性 −1.6e7・傾き表一致・100.00%）
- path: research/experiments/fjladder-2125z-20261220/fjepminus5.js
  role: verification-script
  note: 追補③: 右腕 member の特徴化（r = k−(j+3)・ep+/ep− 区間構造・O(1/k) 収束・共有境界値恒等式）
- path: research/experiments/fjladder-2125z-20261220/outputs/fjepminus5-results.txt
  role: verification-output
  note: 追補③実行の出力（右腕区間 12/12・ep+ 末尾 12/12・恒等式 8.88e-16・k_ra_end/k_death → 0.68）
- path: research/experiments/mono-edgesign-2245z-20261220/README.md
  role: writeup
  note: 追補⑨: MONO 補題・edge-sign 全称化・順序・MIRROR（証明は同 kit PROOF.md・詳細は K2750/K2751）
- path: research/experiments/epplus-band-2350z-20261220/README.md
  role: writeup
  note: 追補⑩: j=0 flicker の完全特徴化・edge-sign の両窓全称化（証明は同 kit PROOF.md・詳細は K2752）
- path: research/experiments/epminus-confine-0100z-20261221/README.md
  role: writeup
  note: 追補⑪: PHASE-EXACT 再定式化・LEFT-GATE・死後符号構造法則・閉じ込め census（証明は同 kit PROOF.md・詳細は K2753）
---

## 概要

K2748 の未解決③「ep− 側の同構造」に答えた。F_j の ep− 生涯は
ep+ と同じエピソード梯子（debut cluster → s-ladder → linger）を
持つが、2つの決定的な違いがある:

1. **linger member が r = j+2**（ep+ は r = j+1）。
2. **linger が有限=死ぬ**（ep+ の r=j+1 は全称 PROVED で永久）。

死の位置は閉形式 k_death(j) ~ π(4j²+13j+8)/4+3/4 で予言され、
実測 12/12 が ±0.5 以内（j=9..12 は予言→走査で的中）。

## 恒等式（PROVED 部分）

ep− 窓 (famdrift 規約): θ ∈ (π/(4k−3), π/(4k−4))、
box = g(2θ)+g(2kθ)。θ_lo = π/(4k−3) = u では
2kθ_lo = π/2+3u/2（2k = (4k−3)/2+3/2）なので
g(2kθ_lo) = cos(3u/2)−sin(3u/2)、よって
box(θ_lo) = cos(2u)+sin(2u)+cos(3u/2)−sin(3u/2)。
また fi·θ_lo = π/2−(4j+5)u/2（fi = 2k−4−2j = (4k−3)/2−(4j+5)/2）なので
f(fi·θ_lo) = cos((4j+5)u/2)−sin((4j+5)u/2)。合わせて:

    h_r(θ_lo) = cos(2ru)+sin(2ru)+cos((4j+5)u/2)−sin((4j+5)u/2)
                −cos(2u)−sin(2u)+sin(3u/2)−cos(3u/2)

機械照合 1.44e-15（j=0..15・k≤400・r ∈ {j+1, j+2, k/2, k−3}）。
r = j+2 の小 u 展開の主要項は h ≈ u − (4j²+13j+8)u² で、
θ_lo 交叉は u* ≈ 1/(4j²+13j+8)。u = π/(4k−3) より
k_death ≈ (π/u*+3)/4 = π(4j²+13j+8)/4+3/4。

共有境界 θ = π/(4k−4) では 2kθ = π/2+w（w = π/(2k−2)）・2θ = w
なので、ep+ 側 box = f(2kθ)+g(2kθ) = [cos w+sin w]+[cos w−sin w] = 2cos w、
ep− 側 box = g(2θ)+g(2kθ) = [cos w+sin w]+[cos w−sin w] = 2cos w と
両 box が同一点で同じ値を取る。よって ep− の θ_hi 評価と ep+ の
θ_lo 評価は同一の h 値（機械照合 4.44e-16）— 2つの窓は1つの
評価点の両側であり、root の窓横断は h の符号の連続的変化として
意味を持つ。

## 死と transit（有限検証）

- 死: r=j+2 の ep− 条件付きの最終 k が k_death 漸近式と 12/12 で
  ±0.5 以内。死後全家走査（j=3: k=67..300・j=5: k=138..300）で
  条件付き member は 0 件 — F_j ep− の生涯は有限。
- transit: ep+ s=2 エピソードの終端+1 が ep− linger の開始と
  12/12 で一致。root は共有境界を連続的に横切る。
  K2748 追補④の k_off(j,2)（ep+ 側終端）と本 item の k_death
  （ep− 側終端）が同一 root の両端交叉。

## ep+/ep− 非対称性

| | ep+ | ep− |
|---|---|---|
| linger member | r = j+1 | r = j+2 |
| linger の運命 | 永久 [PROVED・全称] | 死 [検証 12/12・漸近] |
| 窓端の主要項 | (log R) 凹性で単一交叉後正 | u − (4j²+13j+8)u² で大 k で正に転じ死 |

s=2 member の生涯は「ep+ エピソード [k_on, k_off] → transit →
ep− linger [k_off+1, k_death] → 死」と1本の root の窓横断として
完全に記述される（k_on/k_off は K2748 追補④・k_death は本 item）。

## 追補（同セッション・2145z・fjepminus3.js）

1. **一般 r 積形式** [PROVED・機械照合 1.58e-15/1.55e-15/8.88e-16]:
   ep− の両窓端と共有境界（= ep+ θ_lo）がすべて積形式に崩壊。
   共有境界の r=j+s 形は s=1 で K2748 永久恒等式に崩壊 — 3つの
   恒等式（ep− θ_lo・ep− θ_hi・ep+ θ_lo）が1つの積形式族に統一。
2. **両窓端単一交叉補題** [PROVED・全 j ≥ 1・s=2]: θ_lo 側は
   R1 の log-凹性（(log R1)″ ≤ −7/16−23.87 < 0・有理数評価のみ）+
   R1(0)=1・R1′(0)=1/2>0 + 端点 P ≤ sin(5π/52) < (1231/1352)(√2/2) ≤ Q
   （k=j+3 で高速因子が cos(π/2−5π/(16j+36)) = sin になることが鍵）。
   θ_hi 側は (log R2)″ ≤ −8/3 < 0 + 端点 1+sin w−3cos w ≤ −1.065 < 0。
   **ep− linger の区間 {k: k_off(j,2) < k ≤ k_death(j)} が2つの
   単一交叉で完全決定（edge-sign レベル・全称）**。
3. **二分の統一**: (log R2_s)′(0) = (s−1)/2。s=1: 傾き 0 + 凹性 ⟹
   R2 < 1 常時 = K2748 永久性の再導出。s ≥ 2: 傾き > 0 ⟹ 高々1回の
   交叉。永久/エピソードの別は原点での傾きの符号になった
   （s ≥ 2 の凹性はクリーンレンジ k > j+s/2+3/2 で成立）。
4. **一般 s の ep− エピソード区間** [ASYMPTOTIC・58/60]:
   [k_off(j,s)+1, k_death(j,s)]、k_death(j,s) ~ π[16(j+s)²+(4j+5)²−25]/
   (32(2s−3))+3/4（s=2 で既式と代数的同一）。2つの失敗は j≤2・s≥5 の
   微小エピソード（漸近レンジ外）。
5. **死の検証を j=1..20 に拡大**: j=13..20 は予言（670.7, 765.7, 867.0,
   974.6, 1088.5, 1208.7, 1335.1, 1467.9）→ 走査で 8/8 的中（671, 766,
   867, 975, 1089, 1209, 1335, 1468・±0.5・linger 完全連続・開始は
   K2748 追補②の k_last+1 = 331, 378, 429, 482, 539, 598, 661, 727）。
   transit contiguity は s=2 で j=1..20 の 20/20。
6. **j=0 の異常は解明**: 散発 r=1 ヒットの正体は s=1 member の共有
   境界値 2cos w−2cos w ≡ 0（機械 8.88e-16・k=4..2000）。窓端が厳密に
   0 に固定された退化境界ケースで、新構造ではない。
7. **3比理論** [PROVED・fjepminus4.js]: 3窓端の積形式（機械 1.33e-15/
   1.33e-15/1.67e-15）と3つの log-凹比。原点傾き (4s−3)/4・(s−1)/2・
   (2s−3)/2（実測と理論値が4桁一致）。s=1 三分岐: onset（K2748 の
   (log R)′(0)=1/4 と同一）・永久（傾き 0 + 凹性）・ep− 非条件
   （傾き −1/2 + 凹性 ⟹ R1 < 1 常時・j ≥ 1 で PROVED）。s ≥ 2:
   3端とも高々1回交叉（凹性評価は有理数のみ・クリーンレンジ）。
   **edge-sign 判定が走査と 70716/70716 = 100.00% 一致**
   （j=1..12・s=2..6・k≤600・両窓）— 条件付きは窓端符号で完全決定
   され、内部のみの根はこの宇宙に存在しない。K2748 未解決
   「s ≥ 2 交叉の一意性」を「高々1回（PROVED）+ 存在は端点評価」へ前進。
8. **右腕 member の特徴化** [PROVED 恒等式 + 検証 j=1..12・fjepminus5.js]:
   右腕は **r = k−(j+3) が厳密**（c = j+3・定数。「ゆっくり増大」は
   family 混在のアーティファクト）。**共有境界値恒等式**
   h_shared(k−j−3) = h_shared(j+2) [PROVED・8.88e-16・rw = π/2−(j+2)w
   の cos/sin 交換] — 両 member が共有境界を同時横切る理由。
   ep+ では右腕は s=2 エピソードの末尾区間（k_off でちょうど終了・
   12/12）、ep− では linger の前置区間 [k_off+1, k_ra_end]
   （連続・区内の条件付きは {j+2, k−j−3} のみ・j ≥ 2 で追加 0）。
   右腕の ep− θ_lo 端値は O(1/k) で 0+ に収束（k=10⁶ で 1.18e-6）し
   k_ra_end で負から正へ交叉 = 右腕の死。k_ra_end/k_death → 0.68
   （j=1..12・閉形式は未解決）。

9. **MONO・edge-sign 全称化・順序・MIRROR** [PROVED・2245z セッション・
   mono-edgesign kit・K2750]: ep− 窓で h′ ≥ 2k−2j−4 ≥ 2（全 j・k・r・
   初等不等式のみ）で h は窓内厳密単調増加、ep+ 窓は caseA
   （r ≤ k−j−3・右腕を含む）と caseB（2rθ_hi ≤ π/4）で単調増加
   （残る band r = k−c, c ≤ j+2 は単調でない・条件付き实例は拡張
   センサス j=0..8, k ≤ 600 で退化1件のみ [→ 追補⑩・K2752 でクローズ: band は例外 (j,k,c)=(0,3,1) のみ条件付き・他は開窓内終始負]）。よって
   **edge-sign 判定（内部根 ⟺ h_lo < 0 < h_hi）は ep− 側全称・
   ep+ 側 covered class で PROVED**（root-scan との不一致 82 件は
   すべて j=0, r=1 の退化境界接触・追補⑦の 70716/70716 観測を昇格）。
   **(a) k_off < k_death の順序は全称 PROVED**: M− の点別
   h_lo(k) < h_hi(k) + 追補⑥の両端単一交叉 + 連続性（bisection 30/30）。
   **実測整数寿命 = floor(実数交叉 k*)** が k_off/k_death 両側 12/12。
   **MIRROR 恒等式** h_shared(k−c) = h_shared(c−1)（追補⑧ c=j+3 の
   一般化・機械 8.88e-16）。k_ra_end 閉形式・3次項の正体は K2751。
10. **j=0 flicker の完全特徴化と edge-sign の両窓全称化** [PROVED・2350z・
   epplus-band kit・K2752]: (j,r) = (0,1)（s=1 member・共有境界値
   2cos((j+r)w)−2cos w = 0 ⟺ j+r = 1 の唯一の退化メンバー）は
   **どの k でも条件付きにならない**（k=3 は 2r = fi で除外。k ≥ 4 で
   ep− 側は h_lo = f(3u/2)−f(5u/2) < 0 かつ h_hi ≡ 0 + M− 単調 ⟹
   開窓内 h < 0・ep+ 側は h_lo ≡ 0（θ_lo = w/2 で member = box =
   2cos w の閉形式照合）+ caseA M+ 単調 ⟹ 開窓内 h > 0）。散発
   ヒットは境界接触アーティファクト確定。さらに ep+ band（r = k−c・
   1 ≤ c ≤ j+1・c = j+2 は 2r = fi で常に除外）は BAND-NEG で開窓内
   終始負（例外 (j,k,c) = (0,3,1) のみ条件付き・h_lo = 1−√2 < 0 <
   h_hi ∈ (0.0429, 0.0431)・BigInt 認証）で、有効メンバーは caseA ∪
   band で被覆（caseB は不要）⟹ **追補⑦の edge-sign 判定（内部根 ⟺
   h_lo < 0 < h_hi）は両窓とも全メンバー全称定理に昇格**（census
   48974+48974 member・不一致 0・端点符号変化込み root-scan・端点
   マージン ≥ 5.46e-6）。K2750 の band/flicker [OPEN] はクローズ。
   残る未解決: (b) 死後の内部根不在の全称化・(c) 一般 s ≥ 3 の端点評価。
11. **PHASE-EXACT 再定式化・LEFT-GATE・死後符号構造** [PROVED+COMPUTED・0100z・
   epminus-confine kit・K2753]: 両窓端が単一余弦形 (A)/(B) に落ち
   （h_lo/√2 = cos(2ru−π/4)−cos(2u−π/4)−2sin((j+2)u+π/4)sin((2j+1)u/2)・
   h_hi/√2 = cos(rw−π/4)−cos(w−π/4)−2sin((j+2)w/2+π/4)sin(jw/2)・機械 1.11e-15）、
   条件付き ⟺ cos(2ru−π/4) < T_lo ∧ cos(rw−π/4) > T_hi（T_lo, T_hi は r 非依存・
   census 489544 eval 不一致 0・T_lo > T_hi ~ √2π/(8k)・sliver 幅 → 1/2 メンバー
   = 右腕 c=j+3 ちょうどの機構）。**LEFT-GATE** [PROVED・全称・1行]:
   T_hi−cos((j+1)w−π/4) = 2√2sin(jw/2)sin((j+2)w/2) > 0 (j ≥ 1) ⟹ r ≤ j+1
   全メンバーで h_hi < 0（s ≤ 1 の ep− 非条件のクリーンレンジなし一行再導出・
   j=0 は右辺 ≡ 0 で退化 flicker h_hi(1) ≡ 0 がちょうど再現）。
   **大 k 符号構造法則** [COMPUTED]: h_lo<0 ⟺ r ≤ j+1 ∨ c ≤ j+1・h_hi>0 ⟺
   r ≥ j+2 ∧ c ≥ j+3 が k ∈ (k_death(j), 1000]・j=0..12 の全 k（と k ∈ {10⁴..10⁶}・
   j=0..6）で完全成立 ⟹ **(b) の有限検証を j=0..12・k ≤ 1000 に拡張**。
   閉じ込め census [COMPUTED・j=0..30・k≤600]: 左 s ≤ 2j+5（s_max = j+3+round(j/5)）・
   右 c ≤ 3j+5（c_max = 2j+3+⌊(j−1)/5⌋ が j=1..30 で正確一致）・非コア最後は
   s=3 の死（k_death(j,3) ±1.5・j=2..21）・j=26..28 は s=3 の ep− interval 開始が
   > 600（k_off(j,3) 増大の初観測）で範囲内最後は s=4。

12. **(b) 全称クローズ — ARM-DOMINANCE + LIFE-REDUCTION** [PROVED・0130z・
   epminus-bclose kit・K2755]: 新恒等式 h_lo(k−j−3)−h_lo(j+2) =
   2sin(u/4)sin(π/4−(2j+17/4)u) > 0（k ≥ 2j+6・MIRROR の θ_lo 側対応物・
   右腕は linger より長生きできない）+ LIFE-REDUCTION（k > k_off(j,2) で
   F_j の生存 ⟺ linger の h_lo < 0・GATE/FULL-INTERVAL/H-LO-STRUCTURE の
   組立）+ 追補⑥ linger h_lo 単一交叉 + K2750 (a) 順序より、**全 j ≥ 0・
   全 k > k_death(j) で ep− 条件付きメンバー不存在**。F_j の ep− 生涯は
   有限区間 [2j+5, k_death(j)] に含まれ死は永久。「家族の最後は常に linger」
   （K2753 census・COMPUTED）が全称定理に昇格。j = 0 の linger 交叉のみ
   機械検証（k ≤ 10⁵・符号変化 1 回・h_lo(2) < 0 ⟺ k ≤ 7）+ R1 凹性評価の
   j=0 適用。機械: bclose.js 全 20 チェック OK・LIFE-REDUCTION 違反 0
   （j=0..20・k ≤ 1500）・(b) 直接 22,291 ペア 0 件・2 回 byte 一致。
   補足: G_j 因数分解（T_hi−cos((j+2)w−π/4) = √2(cos(w/2)+sin(w/2))G_j・
   G_j″ ≥ 27/20・凸性）で追補⑥ R2 の h_hi 単一交叉を独立再導出・
   k_off(j,2) ≈ π(2j+3)²/8+1 [ASYMPTOTIC・表一致 20/20]。

## 未解決（次課題）

- ~~k_death の普遍証明~~ [追補で h_lo 側は PROVED（単一交叉補題）。
  h_hi 側も PROVED（k_off(j,2) 単一交叉）。(a) k_off < k_death の順序は追補⑨・K2750 で全称 PROVED
  （M− の点別 h_lo < h_hi + 追補⑥単一交叉 + 連続性・bisection 30/30・
  実測整数 = floor(実数交叉 k*) 12/12）。残る:
  (b) ~~死後の内部根の不在の全称化~~ [K2755 でクローズ（0130z・ARM-DOMINANCE
  新恒等式 + LIFE-REDUCTION: k > k_off(j,2) で生存 ⟺ linger h_lo < 0・既 PROVED
  部品のみで全称導出・j=0 の linger 交叉は機械検証 k ≤ 10⁵）]、
  (c) 一般 s ≥ 3 の端点評価の全称化（現状は有限チェック）]。
- ~~3次項（k_death ずれ ±0.5・k_on ずれ +1..+6 と同種の系統的成分）~~
  [追補⑨・K2751: u³ 係数 −(3j²+39j/4+175/24) は k* を +πD/(4A²) ≤ 0.026
  しか動かさず、±0.5 ずれの主因は u⁴ 以上の項 + floor 効果（実測整数 =
  floor(k*) 12/12）。「3次項がずれの主因」仮説は訂正。k_on ずれは未着手]。
- ~~右腕 member の特徴化~~ [追補⑧でほぼ完了: r = k−(j+3) が厳密・
  共有境界値恒等式 PROVED・ep+ 末尾区間/ep− 前置区間構造・O(1/k)
  収束。k_ra_end の閉形式は追補⑨・K2751 で導出（k_ra_end ~
  π(4j²+14j+81/8)/6+3/4 [ASYMPTOTIC]・ratio → 2/3・0.68 は j≈12 の
  pre-asymptotic 値 0.6798・j=13..20 を新規決定 455, 519, 587, 660,
  736, 817, 902, 991）。残る: j=1 の debut cluster 重なり]。
- ~~j=0 の異常構造~~ [追補⑥で解明: 退化境界ケース。flicker の完全な
  パターンは追補⑩・K2752 でクローズ: (j,r) = (0,1) はどの k でも
  条件付きにならない（両窓・FLICKER-CLOSE 全称証明）・散発ヒットは
  境界接触アーティファクト確定]。
- s ≥ 3 member の ep− エピソードの区間閉形式
  [追補で k_death(j,s) 一般式を導出・58/60 検証済み。残るは
  クリーンレンジ外の微小エピソードの説明]。
