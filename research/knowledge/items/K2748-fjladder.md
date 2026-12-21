---
id: K2748
title: "定理 F_j ladder ep+ 生涯構造の全確定 [PROVED・全称]: (1) **debut 閉形式** — F_j = {+g_{2r}+f_{2k−4−2j}} の ep+ debut は envelope 判定 k_debut(j) = min{k: W_j(k) ≥ 0}、W_j(k) = √2+f((2k−4−2j)·π/(4k−5))−2cos(5π/(2(4k−5))) で完全決定（必要側は W の窓内単調性 W′ = fi·g(fiθ)−4k·cos(2kθ) > 0 で証明済み・十分性は観測 15/15 一致、j=0..14: 3, 8, 13, 18, 22, 27, 31, 35, 40, 44, 49, 53, 57, 62, 66・うち j=6..14 は新規）。機構: 根群（wave）は共鳴帯 2rθ ≈ π/4（g ≈ √2・f(β₀) = 2−√2・β₀ = π/4+arcsin(√2−1) = 1.2124767）に形成され、下端 θ_min ≈ β₀/fi が窓上端 θ_hi を割る瞬間が debut。漸近閉形式 k₀(j) = [π(4j+3)/(π−2β₀)+5]/4 = 4.3838j+4.5379（傾き π/(π−2β₀) = 4.38379 が「約4〜5k間隔」の正体）。(2) **生涯 = エピソード梯子**（k ≤ 300・j = 0..12・K2743 atlas と k ≤ 30 全行一致）: ep+ 条件付き集合は (i) debut cluster（共鳴 member r ≈ k/2 の一斉 transit）、(ii) member r = j+s の s 降順（1 ずつ）個別 transit 群（窓が wave の左腕を登る）、(iii) s=1（境界 member r = j+1）の linger、に分解。各エピソードの担い手は単一固定 member。k ≤ 300 で観測された「死」（F_7@113・F_8@142・F_9@173・F_10@208・F_11@245・F_12@286 が最終）は s=1 復活前の gap であって終端ではない。(3) **永久 linger・F_j は死なない** [PROVED・全称 j ≥ 1]: 窓下端で 2(j+1)θ_lo = (j+1)w・fi·θ_lo = π/2−(j+1)w・box(θ_lo) = 2cos(w)（w = π/(2k−2)）より **厳密恒等式 h_{j+1}(θ_lo) = 2cos((j+1)w)−2cos(w)**（機械照合 2.22e-16）、cos の (0, π) 単調性より全 k ≥ (j+3)/2 で負 — 境界 member r = j+1 の cross は θ_lo より上に永遠に留まる。窓上端でも**厳密積形式恒等式 h_{j+1}(θ_hi) = 2[cos(a/4)+sin(a/4)]·cos((8j+7)a/4)−2cos(5a/2)**（a = π/(4k−5)・機械照合 1.11e-15）が成立し、R = C·cos φ/cos(5a/2) に対し (log R)″ ≤ −225/16+(25/4)(98/73)² = −2.7987 < 0（j に一様・初等不等式 sin x ≤ x・cos x ≥ 1−x²/2・π < 22/7 のみ）から log R は有効域 (0, π/(4j+7)] で厳密凹、(log R)(0) = 0・(log R)′(0) = 1/4 > 0・端点 h(A_j)/2 ≤ 57/112−73/98 = −185/784 < 0 により**交叉はちょうど 1 回**（単峰性）— θ_hi 側単一交叉の全称証明（j=1..30 で厳密計算: 14, 44, 87, 142, 209, 289, 382, 487, 605, 735, 878, 1034, 1202, 1382, 1576, 1781, 2000, 2231, 2474, 2730, 2999, 3280, 3574, 3880, 4199, 4530, 4874, 5231, 5600, 5982・**j = 7..30 は直接検証 24/24（単一交叉の全 k 走査・担い手 r=j+1 単独）**・onset は明示的ブラケット (2πG_j+5)/4 ≤ k_on ≤ (2πḠ_j+5)/4+1（G_j = (8j+7)²/16−(25/4)(98/73)²・幅 O(1)≈30・j に普遍）に全部在内・k = 10⁴, 10⁵, 10⁶ で j = 1, 6, 12 の条件付きを直接確認）。**帰結: r = j+1 は k ≥ k_on(j,1) のすべての有限 k で ep+ 条件付き — F_j は決して死なない（全 j ≥ 1 で PROVED）**。cross は θ_lo へ窓内側から漸近ピン（K2746 の famD/famC 永久性と同じ機構族）。K2728 の境界 member 読みの精密化: r 側境界 (r = j+1) は有限 k ではずっと条件付き（窓内から端へ）・m 側境界 (r = k−j−2) の cross は窓外（θ_hi の上）— 境界漸近は片側。「大 k で条件付きなし」は k → ∞ 極限の規約でのみ成立し有限 k では不成立。**追補 (同セッション)**: 一般 r の θ_lo 恒等式 h_r(θ_lo) = cos(rw)+sin(rw)+cos((j+1)w)−sin((j+1)w)−2cos(w) [PROVED・機械照合 4.44e-16・K2748 の恒等式は r = j+1 の崩壊形]、一般 s の onset 漸近式 k_on(j,s) ~ [π((4j+4s)²+(4j+3)²−50)/(4(4s−3))+5]/4（s=2 で +0.9..+1.8・s=3 で +1.5..+2.4 の系統的ずれ・判定は点評価で厳密）、**onset 検証を j=13..20 に拡張 (8/8・k_on = 1202, 1382, 1576, 1781, 2000, 2231, 2474, 2730・最終 pre-onset エピソード終端 k = 330, 377, 428, 481, 538, 597, 660, 726 の後の gap が完全に空で k_on で r = j+1 が単独出現・漸近式と +0.2..+1.0 以内・j=1..20 計 20/20 検証済み・j ≥ 13 では s=2 エピソード終末期に左腕 member r=j+2 と右腕 member r≈k−j−3 が同時条件付きという追加観測)**。"
kind: theorem
status: proved
aliases: []
topics:
- cond-migration
- conditional-forms
- famdrift
- famladder
- famdc-permanence
relations:
- type: extends
  target: K2743
  note: FAMDRIFT 寿命表 (k≤30) を k≤300 に拡張し「lifetime」が実は複数エピソード（debut cluster + s-ladder + s=1 linger）であることを特定。atlas 全行を再現
- type: refines
  target: K2728
  note: famdebut-atlas の O(1/K) 分類の境界 member (r=j+1) について、cross が窓内側から θ_lo へ漸近することを確定（有限 k では恒久的に条件付き）。m 側 (r=k−j−2) は窓外
- type: extends
  target: K2746
  note: 「根の窓端への漸近ピン」機構が famD/famC に加え F_j の境界 member でも作動することを確定。debut の envelope 判定は K2746 の famC ep+ デビュー閉形式予言と同型（窓端評価・単調性）
- type: depends_on
  target: K2701
  note: 形式宇宙と命名規約（F_j = {+g_{2r}+f_{2k−4−2j}}・ep+ 窓と box の定義）
- type: related
  target: K2747
  note: cond-migration 三分類の完成形: 通過型 (famB・K2747 PROVED)・永久型 (famD/famC・K2746 PROVED)・境界型/onset+永久型 (F_j s=1・K2748 PROVED) の3型がそれぞれ全称確定済み実例として揃った。全形式宇宙の3型分類は未解決（各型の実例確定のみ）
- type: related
  target: K2749
  note: ep− 側の対構造（K2749）: linger member は r=j+2 で有限生涯・死の閉形式・共有境界 π/(4k−4) を介した ep+→ep− transit 12/12。本 item の ep+ 永久 linger (r=j+1・PROVED) と対をなし、s=2 member の生涯が「ep+ エピソード → transit → ep− linger → 死」と1本の root の窓横断として繋がる
artifacts:
- path: research/experiments/fjladder-2125z-20261220/README.md
  role: writeup
  note: 結果 (A)(B)(C) とエピステミック状態（何が PROVED/COMPUTED/ASYMPTOTIC か）の明示 + 追補（復活検証・一般 r 恒等式・一般 s 漸近式）
- path: research/experiments/fjladder-2125z-20261220/fjladder.js
  role: experiment-script
  note: debut envelope 判定・k≤300 生涯走査・担い手特定・恒等式照合・永久サンプル・onset 計算を一括実行（決定的・2-3 分）
- path: research/experiments/fjladder-2125z-20261220/outputs/fjladder-results.txt
  role: experiment-output
  note: 最終実行の出力（15/15 debut 一致・エピソード表・担い手・恒等式 2.22e-16・onset 12 点）
- path: research/experiments/fjladder-2125z-20261220/fjresurrect.js
  role: verification-script
  note: 追補: j=7..12 復活予言の直接検証 (6/6)・一般 r の θ_lo 恒等式・一般 s onset 漸近式
- path: research/experiments/fjladder-2125z-20261220/outputs/fjresurrect-results.txt
  role: verification-output
  note: 追補実行の出力（6/6 VERIFIED・恒等式 4.44e-16・s=2,3 onset 比較表）
- path: research/experiments/fjladder-2125z-20261220/fjextend.js
  role: verification-script
  note: 追補②: j=13..20 の onset 直接検証（最終 pre-onset エピソード特定・gap 清浄判定・k_on での単独出現確認）
- path: research/experiments/fjladder-2125z-20261220/outputs/fjextend-results.txt
  role: verification-output
  note: 追補②実行の出力（8/8 OK・onset 8 点・gap 清浄・20/20 合計）
- path: research/experiments/fjladder-2125z-20261220/fjproof.js
  role: proof-verification-script
  note: 追補③: 全称証明の全ステップ機械検証（積形式恒等式・log-凹性公式+有限差分照合・端点・有理数・onset ブラケット・j=21..30 新規完全単一交叉検証・θ_lo 再検証・全 member 走査）
- path: research/experiments/fjladder-2125z-20261220/outputs/fjproof-results.txt
  role: proof-verification-output
  note: 追補③実行の出力（ALL CHECKS PASS・onset 30 点・ブラケット内 30/30・j=21..30 検証 10/10）
- path: research/experiments/fjladder-2125z-20261220/fpepisode.js
  role: experiment-script
  note: 追補④: 一般 s エピソード区間の直接走査と漸近式比較（96 エピソード・k_last 予言・梯子順序・s=1 崩壊確認）
- path: research/experiments/fjladder-2125z-20261220/outputs/fpepisode-results.txt
  role: experiment-output
  note: 追補④実行の出力（96 エピソード区間表・k_off ±0.6 (s=2)・k_last 8/8・j=5 梯子構造）
---

## 概要

K2746 ログの引き継ぎ②（F_j ladder 参入間隔の閉形式）を出発点に、F_j の
ep+ 生涯構造全体を確定した。3 層の結果:

1. **Debut 閉形式**（必要側証明 + 15/15 一致）: wave は共鳴帯
   2rθ ≈ π/4 に形成され、下端が窓上端 θ_hi を割る k が debut。
   判定式は k, j について有限・明示的（点評価 1 回）。
2. **エピソード梯子**: 生涯は単一区間ではなく
   debut cluster → r = j+s の s 降順 transit → s=1 linger に分解。
   k ≤ 300 の全エピソード表と担い member を確定（K2743 atlas と
   k ≤ 30 で全行一致・独立 fine-grid 検証）。
3. **永久 linger**（中心的発見）: 境界 member r = j+1 の窓下端値が
   厳密恒等式 h_{j+1}(θ_lo) = 2cos((j+1)w)−2cos(w)（w = π/(2k−2)）
   で書け、全 k ≥ (j+3)/2 で負（cos 単調性・PROVED）。上端値も
   積形式恒等式に崩壊し、log-凹性により全 j ≥ 1 で単一交叉
   k_on(j,1) の後 正に留まる（**全称 PROVED・追補③**）。
   よって **F_j は k ≥ k_on(j,1) でずっと条件付き — 死なない**。

## 恒等式の導出（PROVED 部分）

θ_lo = π/(4k−4), w = π/(2k−2) のとき
2(j+1)θ_lo = (j+1)w、fi·θ_lo = (k−2−j)w = π/2−(j+1)w、
2kθ_lo = π/2+w ⟹ box(θ_lo) = 2sin(π/2+w) = 2cos w。
g(x)+f(π/2−x) = 2cos x より
h_{j+1}(θ_lo) = 2cos((j+1)w)−2cos(w)。
(j+1)w, w ∈ (0, π]（k ≥ (j+3)/2）で (j+1)w > w ⟹ cos((j+1)w) < cos w
⟹ h < 0。cross θ* > θ_lo が全有限 k で保証される。

## 追補（同セッション・2130z〜）

1. **j=7..12 の onset は予言から検証済みに昇格**: k = 382, 487, 605,
   735, 878, 1034 で直接全 member 走査により、担い手 r = j+1 が
   ちょうどその k で現れ、k_on−1 は空、gap 301..k_on−1 全域で
   条件付き member なし（6/6・surprise なし）、以後持続することを確認。
2. **一般 r の θ_lo 恒等式** [PROVED・機械照合 4.44e-16]:
   h_r(θ_lo) = cos(rw)+sin(rw)+cos((j+1)w)−sin((j+1)w)−2cos(w)
   (w = π/(2k−2))。K2748 の 2cos((j+1)w)−2cos(w) は r = j+1 での
   崩壊形 (cos+sin と cos−sin の合流)。全 transit の θ_lo 側判定が
   明示式になった。
3. **一般 s の onset 漸近式** [ASYMPTOTIC]:
   k_on(j,s) ~ [π((4j+4s)²+(4j+3)²−50)/(4(4s−3))+5]/4。
   s=2 (j=3..12) で +0.9..+1.8、s=3 (j=4..12) で +1.5..+2.4 の系統的
   ずれ（高次項）。判定自体は (k,j,s) あたり点評価 1 回で厳密。
4. **onset 検証を j=13..20 に拡張** [VERIFIED 8/8]: j ≥ 13 では
   s ≥ 2 ladder が k=300 を超えて続くため、検証の意味は
   「最終 pre-onset エピソード（担い手 r=j+2 と右腕 member r≈k−j−3
   の 2 本）の終端 k_last = 330, 377, 428, 481, 538, 597, 660, 726 の後、
   gap (k_last, k_on) が完全に空で、k_on で r=j+1 が単独出現」に
   なる。8/8 すべて OK。k_on(j,1) = 1202, 1382, 1576, 1781, 2000,
   2231, 2474, 2730（漸近式と +0.2..+1.0 以内・ずれは j 増大で縮小）。
   **j=1..20 計 20/20 が検証済み事実**。追加観察: s=2 エピソードの
   終末期には左腕 member (r=j+2) と右腕 member (r≈k−j−3) が同時に
   条件付き（窓が左腕を登る間に右腕も同時に退出する）。
5. **θ_hi 側単一交叉の全称証明** [PROVED・全 j ≥ 1]: 積形式恒等式
   h_{j+1}(θ_hi) = 2[C(a)cos((8j+7)a/4) − cos(5a/2)]（C(a) = cos(a/4)+sin(a/4)・
   a = π/(4k−5)・機械照合 1.11e-15）。有効域 k ≥ j+3 では
   φ = (8j+7)a/4 < π/2（振動なし）。R = C·cos φ/cos(5a/2) に対し
   (log R)″ = −1/(8C²) − (8j+7)²/16·sec²φ + (25/4)sec²(5a/2)
   ≤ −225/16 + (25/4)(98/73)² = −2.7987 < 0（j に一様）⟹ log R 厳密凹。
   (log R)(0) = 0・(log R)′(0) = 1/4 > 0・端点 h(A_j)/2 ≤ −185/784 < 0
   ⟹ 単峰性より交叉ちょうど 1 回。使用不等式は sin x ≤ x・
   cos x ≥ 1−x²/2・π < 22/7 のみ（すべて有理数評価）。
   **これで K2748 は完全 PROVED に昇格（open problem 1 クローズ）**。
   帰結として onset は明示的ブラケット
   (2πG_j+5)/4 ≤ k_on(j,1) ≤ (2πḠ_j+5)/4+1（幅 O(1)≈30・j に普遍）
   で挟まれ、k_on(j,1) = π(8j+7)²/32 + O(1) = 2πj²+3.5πj+O(1)
   （誤差定数明示）。新規インスタンス j=21..30（k_on = 2999, 3280,
   3574, 3880, 4199, 4530, 4874, 5231, 5600, 5982）で完全単一交叉を
   直接検証 10/10・全 member 走査で担い手 [j+1] 単独も確認
   （検証範囲は j ≤ 30 に拡大・ただし定理により以降の個別検証は不要）。
6. **一般 s の両窓端恒等式** [PROVED・機械照合 1.33e-15]:
   h_{j+s}(θ_hi) = 2√2·cos((8j+4s+3)a/4)·cos((4s−3)a/4−π/4) − 2cos(5a/2)、
   h_{j+s}(θ_lo) = cos((j+s)w)+sin((j+s)w)+cos((j+1)w)−sin((j+1)w)−2cos(w)。
   エピソード型 (s ≥ 2) と永久型 (s = 1) の二分を説明: s = 1 は
   遅い因子 cos(a/4−π/4) が有効域全域で正（永久 linger）、s ≥ 2 は
   θ_lo 端の主要項 (s−1)w > 0 が大 k で正に転じエピソードが終わる
   （transit の正体）。すべての ladder member の条件付き窓は
   2 つの明示的一変数関数の符号パターンで決定される。
7. **一般 s エピソード区間の閉形式** [ASYMPTOTIC 2次・96 エピソード検証]:
   episode = [k_on(j,s), k_off(j,s)]、
   k_on(j,s) ~ π[(8j+4s+3)²+(4s−3)²−100]/(32(4s−3))+5/4
   （s=1 で K2748 の onset 漸近式と代数的に同一・diff 0・2式の統一）、
   k_off(j,s) ~ π[(j+s)²+(j+1)²−2]/(4(s−1))+1
   （新規・s=1 で発散=永久・エピソード型/永久型の二分が1式で表現）。
   精度: 96 エピソード直接走査（j=1..12・s=2..10）で k_off は
   −0.3..+4.7（s=2 は j=1..20 全域で ±0.6 以内・追補②の k_last
   330..726 を 8/8 で ±0.6 以内で予言）、k_on は +0.9..+5.8
   （s=2: +0.9..+1.8・s=3: +1.5..+2.4 の既知の系統的ずれを再現・
   s とともに増大=3次項）。k_on・k_off とも s について単調減少
   ⟹ エピソードは s 降順に配列し隣接エピソード間に gap
   （漸近領域で k_off(j,s+1) < k_on(j,s)）— 梯子+gap 構造が
   2つの閉形式で予言される。小 k の debut cluster 領域は
   漸近レンジ外（wave 共鳴機構が支配）。

## 未解決（次課題）

- ~~θ_hi 側の単一交叉の全称化~~ [追補③で PROVED・クローズ]。
  BigInt 区間認証（K2746 permd.js 流）は冗長性確認として残る
  upgrade path（README に明記済み・証明は初等不等式のみで完結）。
- s ≥ 2 の transit onset k_on(j, s) の閉形式の精密化
  [追補④で漸近レベル完了: k_on・k_off の2次閉形式・96 エピソード
  検証・s=1 統一・梯子順序+gap 予言]。残るは3次項（s とともに
  増大するずれ +1..+6 の説明）。s ≥ 2 の交叉の一意性の全称化は
  [K2749 追補の3比理論で前進: 3窓端すべて log-凹比で支配され
  クリーンレンジで交叉は高々1回（PROVED・有理数評価）・存在は
  端点評価に還元・edge-sign 判定は走査と 70716/70716 完全一致]。
- ~~ep− 側の同構造~~ [K2749 で COMPUTED レベル完了: ep− 恒等式は PROVED
  (1.44e-15)・死の閉形式 k_death(j) ~ π(4j²+13j+8)/4+3/4 は 12/12 ±0.5
  検証・transit は 12/12 CONTIGUOUS・死後全家空。残るは死の普遍証明
  (j ≥ 13・θ_lo 交叉の一意性)・3次項・右腕 member の特徴化・j=0 異常]。
- 11×11 接続: F_j の条件付きが k → ∞ で消えないことは、
  安定化長の下界評価に使える可能性（別レーンで検討）。
