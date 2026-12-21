---
id: K2729
title: "θ₀-DEGENERACY 補題と 7 形式窓依存 involution の機構解明 [PROVED + COMPUTED]: 窓領域 (π/(4k−3), π/(4k−5)) の内部で符号付き原子曲線 (f_{2r} = sin(2rθ−π/4)・g_{2r} = sin(2rθ+π/4)・'1' = 1/√2・各 ±) が交差する点はすべて共有窓境界 θ₀ = π/(4k−4) に等しい (三角方程式のケース解析で全称証明・k=8..30 の 23 点で機械検証・交差の θ₀ からの偏差 < 7e−17・交差数公式 4·floor((k−2)/2)+14 (+1・k 奇数) 全点一致)。θ₀ での一致族は 5 族: P (a+b = 2k−2: f_a = −f_b・g_a = g_b)・Q (a+b = 4k−4: f_{X−4} = g_X・g_{X−4} = f_X)・R (f_{X−2} = g_{X−2} = '1')・E (f_X = g_2)・A (f_2 = −g_X)・Z (k 奇数: f_{k−1} = 0)。これにより K2728 の 7 形式窓依存 involution の機構が判明: **θ₀ 置換**。各 ep− のみ形式を達成する 5-部分集合は同一部分集合のまま窓を越えて別形式の値を取り、その対応 (successor map) は rung 記法 X = 2K で k 普遍かつ原子ごとの θ₀ 一致族置換として読める (k=8..15 の 8 点で全列挙機械検証・達成部分集合数 6/2/34/4/4/4/8 は k 非依存の定数): S1 +2g{X−2}↔+2f{X−2} (R 置換)・S2 +g{X−4}+g{X}↔+f{X−4}+f{X} (Q 置換・34 部分集合)・S3 −f{X−10}+g{X}↔−f{X−10}+f{X−4} (Q)・S4 −f{X−6}+g{X−2}↔−f{X−6}+f{X−2} (R)・S5 −f{X−4}+f{X}↔+f{X}−g{X} (Q)・S6 −f{X−4}+g{X−4}↔+g{X−4}−g{X} (Q)・S7 −f{X−4}+g{X−4}↔+f{X}−g{X} (Q・S6 と 8 部分集合を 4+4 に分割)・exit S8 +f{X−4}+g{X−4}→+g2+f{X−4} (P 置換 g{X−4}→g2・両窓達成形式へ脱退)・exit S9 +f{X}+g{X}→+g2+g{X} (E 置換 f{X}→g2・+g2+g{X} は ep− pin)。S1–S9 の 9 リンクは k=8..30 の 23 点すべてで θ₀ で厳密に同値 (|Δ| < 1e−12)。スワップ 14 形式 + exit 2 形式は θ₀ で 5 値クラス A/B/C/D/E に崩壊し successor はクラス保存 (θ₀ 近傍分支は連続性 + 補題から [PROVED]・midSpot 間は k=8..15 実測で [COMPUTED])。**K2728 の提示 7 対ペアの修正**: 提示ペアと機構ペア (successor) が一致するのは #1 のみ。#2/#3 は θ₀ で同値だが successor ではない (#2 LHS の successor は exit S8・#3 LHS の successor は S2)。#4–#7 は θ₀ で不一致 (#4/#6 は窓領域内で交差なし・#5/#7 は k 依存 s* で交差し s→4 へ収束: #5 は 4.5703 (k=8) → 4.1908 (k=30)・#7 は 3.0633 → 3.7782)。49 組合せ交差行列では 15 (k=8)・17 (k=9..15)・18 (k=16..30) 組が窓領域内のどこかで交差し「領域内交差」だけではスワップ対を特徴づけられない。MIN-FAMILY 両窓形式 (ep− = −f{X−4}+f{X} = S5 LHS・ep+ = +g{X−4}−g{X} = S6 RHS) は successor 構造のメンバー。達成集合の窓内 spot 依存性 (U/V spread flip の窓内発生) は未解決・midSpot 実験では不発生"
kind: proof
status: proven
topics:
- window-involution
- theta0-degeneracy
- successor-map
- atom-coincidence
- k-ladder
- conditional-forms
- min-family
- cross-atlas
aliases:
- Theta0-degeneracy lemma (universal, elementary): for k >= 3, every crossing of two signed atom trig curves (sigma*sin(2r*theta -+ pi/4), sigma = +-1, atoms f_2..f_X, g_2..g_X, '1') inside the window region (pi/(4k-3), pi/(4k-5)) lies exactly at the shared window boundary theta0 = pi/(4k-4). Proof: sin(a) = sin(b) iff a = b + 2m*pi or a = pi - b + 2m*pi; sin(a) = -sin(b) iff a = -b + 2m*pi or a = pi + b + 2m*pi; with a = a'*theta -+ pi/4, b = b'*theta -+ pi/4, a', b' even in [2, 2k], every candidate solution has the form theta = c*pi/D with D in {a'+b', a'-b', 2(a'+b'), 2(a'-b')}; theta in the open region iff D/c in (4k-5, 4k-3), which for even a', b' with a', b' <= 2k forces (D, c) to one of: (4k-4, 1) [family Q], (2k-2, 1) [P], (2(2k-2), 1) [P], (2(2k-2), 1) equal-argument [E], (2k-2, 1) anti [A] — each giving theta = pi/(4k-4); the '1' crossings give theta = pi/(2a') with a' = 2k-2 [R]; same-atom +- pairs cross only at atom zeros, in-region only f_{k-1} = 0 for odd k [Z]. Crossing count 4*floor((k-2)/2)+14 (+1 odd k), machine-verified k=8..30
relations:
- type: depends_on
  target: K2685
  note: 窓領域 (ep− = (π/(4k−3), π/(4k−4))・ep+ = (π/(4k−4), π/(4k−5))・共有境界 θ₀) と pin (ep− = +g2+g{X}・ep+ = +f{X}+g{X}) は定理 QG の構成を使用。原子の trig 正規化 (N^k·√2 共通因子) は K2728 と同じ恒等式 (Im∓Re)(z^{2r}) = N^r·√2·sin(2rθ∓π/4) に基づく
- type: depends_on
  target: K2701
  note: GEN-K-ATOMID の有限形式宇宙 (support≤2・係数 {±1,±2}) と box5 値 = 形式値の同一性。successor map の値照合は全列挙で universeMiss 0・ambiguous 0 を再確認
- type: extends
  target: K2728
  note: 次課題 1「7 対の値の間の代数的関係 (同一値か・窓境界での接続か)」に回答: 機構は θ₀ 置換で、successor ペアは θ₀ で同一値。提示 7 対ペアの解釈を修正 (#1 のみ機構と一致・#2/#3 は θ₀ 同値だが非 successor・#4–#7 は θ₀ 不一致)。MIN-FAMILY メンバー属性は S5/S6 として継承
- type: related
  target: K2714
  note: MIN-FAMILY (minCount 4) の両窓形式 −f{X−4}+f{X} / +g{X−4}−g{X} は successor ペア S5 LHS / S6 RHS。S5/S6 の達成部分集合数 4 は minCount 4 と整合
- type: related
  target: K2727
  note: s38 prescan (k=20) の達成構造と本機構は同一データに由来。S1–S9 の k=20 での θ₀ 一致は partB2 で検証済み
---

# θ₀-DEGENERACY 補題と 7 形式窓依存 involution の機構

## 1. θ₀-degeneracy 補題 [PROVED]

**主張** (k ≥ 3): 原子曲線を c_{a,σ}^{f}(θ) = σ·sin(aθ−π/4),
c_{a,σ}^{g}(θ) = σ·sin(aθ+π/4) (a 偶数・2 ≤ a ≤ 2k = X・σ ∈ {±1})、
c^{1}_{σ} = σ/√2 とする。2 つの異なる符号付き原子曲線が窓領域
W_k = (π/(4k−3), π/(4k−5)) の内部で交差する点はすべて
θ₀ = π/(4k−4) に等しい。

**証明**: sin α = sin β ⟺ α = β + 2mπ or α = π − β + 2mπ、
sin α = −sin β ⟺ α = −β + 2mπ or α = π + β + 2mπ。α, β を
±(aθ ∓ π/4) または ±π/4 とすると、各ケースは
(a±b)θ ∈ {π/2, π, 3π/2, 2π} + 2mπ 型の方程式に帰着し、候補解は
θ = cπ/D (D ∈ {a+b, |a−b|, 2(a+b), 2|a−b|}) の形。θ ∈ W_k ⟺
D/c ∈ (4k−5, 4k−3)。偶数制約 (a, b 偶数・2 ≤ a, b ≤ 2k) から
D/c がこの開区間に入る組合せを列挙すると:

- c=1, D = a+b = 4k−4 → θ = π/(4k−4) (族 Q: f_a = g_b 補角)
- c=1, D = a+b = 2k−2 → θ = π/(4k−4) (族 P: f_a = −f_b・g_a = g_b)
- c=1, D = 2|a−b| = 2(2k−2) → θ = π/(4k−4) (族 E: f_X = g_2・
  族 A: g_X = −f_2)
- c=3, D = 2(a+b) = 6k−6 は a+b ≤ 4k ゆえ k ≥ 4 で空
  (f_a = f_b 族は範囲外)
- '1' (±1/√2) との交差: θ = π/(2a) で a = 2k−2 → θ₀ (族 R)。
  θ = π/a・3π/(2a) は範囲外
- 同一原子の ± 対は原子零点でのみ交差: f_a(θ) = 0 の窓内解は
  a = k−1 (k 奇数) の θ₀ のみ (族 Z)。g_a(θ) = 0 の窓内解なし

いずれも θ = π/(4k−4)。∎

**θ₀ 一致族の完全リスト** (k ≥ 4):

| 族 | 条件 | 一致 |
|---|---|---|
| P | a+b = 2k−2 (a<b) | f_a = −f_b・g_a = g_b |
| Q | a+b = 4k−4 | f_{X−4} = g_X・g_{X−4} = f_X |
| R | rung X−2 | f_{X−2} = g_{X−2} = '1' |
| E | a−b = 2k−2 | f_X = g_2 |
| A | a−b = 2k−2 | f_2 = −g_X |
| Z | k 奇数 | f_{k−1} = 0 |

交差数 (符号付き対・同一原子 ± を除く): 4·floor((k−2)/2)+14
(k 奇数は +1)。k=8..30 の 23 点で機械検証: 全交差の θ₀ からの偏差
< 7e−17・個数公式全点一致 (26, 26, 30, 30, …, 70, 70)。

## 2. 帰結: θ₀ クラス保存 [PROVED]

各 5-部分集合 S の正規化 box5 値 Ṽ_S(θ) = box5/(N^k√2) は各軸座標が
±原子 trig 値ゆえ θ の連続関数。max/min 座標選択 (分支形式の決定要因)
は符号付き原子値の順序が変わる点でのみ切り替わる。補題より窓領域内の
順序変化は θ₀ のみ。よって各 S の θ₀⁻ 分支形式 F− と θ₀⁺ 分支形式 F+
は ṽ_{F−}(θ₀) = ṽ_{F+}(θ₀) を満たす (同一 θ₀ 値クラス)。

注意: U/V spread 比較 (max(spread_U, spread_V)) の切り替えは
形式-形式交差でも起こり得るため、midSpot と θ₀ の間の分支変化は
この議論では排除されない。k=8..15 の実測では全 successor リンクが
θ₀ クラス保存 (干渉する U/V flip は不発生)。

## 3. successor map [COMPUTED k=8..15]

各窓 midSpot で C(4k+2,5) 完全列挙を行い、ep− のみ形式を達成する
部分集合を特定、同一部分集合がもう一方の窓の midSpot でどの形式の値を
取るかを追跡 (両方向)。rung 記法 X = 2K:

| id | ep− 側 | ep+ 側 | 部分集合数 | 原子置換 |
|---|---|---|---|---|
| S1 | +2g{X−2} | +2f{X−2} | 6 | R: g{X−2}→f{X−2} |
| S2 | +g{X−4}+g{X} | +f{X−4}+f{X} | 34 | Q: g{X−4}→f{X}・g{X}→f{X−4} |
| S3 | −f{X−10}+g{X} | −f{X−10}+f{X−4} | 4 | Q: g{X}→f{X−4} |
| S4 | −f{X−6}+g{X−2} | −f{X−6}+f{X−2} | 4 | R: g{X−2}→f{X−2} |
| S5 | −f{X−4}+f{X} | +f{X}−g{X} | 4 | Q: f{X−4}→g{X} |
| S6 | −f{X−4}+g{X−4} | +g{X−4}−g{X} | 4 | Q: f{X−4}→g{X} |
| S7 | −f{X−4}+g{X−4} | +f{X}−g{X} | 4 | Q 両原子 |
| exit S8 | +f{X−4}+g{X−4} | +g2+f{X−4} | 2 | P: g{X−4}→g2 |
| exit S9 | +f{X}+g{X} | +g2+g{X} | 2 | E: f{X}→g2 |

- 部分集合数 6/2/34/4/4/4/8 は **k 非依存の定数** (8 点全てで同一)。
- S6/S7 は −f{X−4}+g{X−4} の 8 部分集合が 4+4 に分割されるもの
  (部分集合レベルでは全単射)。
- exit S8/S9 の行き先 (+g2+f{X−4}・+g2+g{X}) は両窓達成形式
  (+g2+g{X} は ep− pin 自身)。スワップ集合からの純粋な脱退。
- ep− のみ 7 形式の部分集合計 62 のうち 60 が ep+ のみ 7 形式へ、
  2 が exit S8 へ流れ、逆向きも同数で対応。

## 4. θ₀ 一致の全 k 検証 [COMPUTED k=8..30]

S1–S9 の 9 リンクは 23/23 点すべてで θ₀ で厳密に同値 (|Δ| < 1e−12)。
族による解析的証明: S1 は R (f{X−2} = g{X−2})、S2/S3/S5/S6/S7 は Q
(f{X−4} = g{X})、S4 は R、S8 は P (g{X−4} = g2・a+b = 2k−2)、
S9 は E (f{X} = g_2)。

**K2728 提示ペアの修正**:

| K2728 ペア | θ₀ 同値 | 機構 |
|---|---|---|
| #1 +2g{X−2}↔+2f{X−2} | ✓ | = S1 |
| #2 +f{X−4}+g{X−4}↔+f{X−4}+f{X} | ✓ | 非 successor (LHS の successor は exit S8) |
| #3 +g{X−4}+g{X}↔+f{X}+g{X} | ✓ | 非 successor (LHS の successor は S2) |
| #4 −f{X−10}+g{X}↔+f{X}−g{X} | ✗ (窓領域内交差なし) | S3 が機構 |
| #5 −f{X−6}+g{X−2}↔+g{X−4}−g{X} | ✗ (s* = 4.5703→4.1908) | S4 が機構 |
| #6 −f{X−4}+f{X}↔−f{X−10}+f{X−4} | ✗ (窓領域内交差なし) | S5 が機構 |
| #7 −f{X−4}+g{X−4}↔−f{X−6}+f{X−2} | ✗ (s* = 3.0633→3.7782) | S6/S7 が機構 |

#5/#7 の交差 s* は k とともに s→4 へ収束するが有限 k では θ₀ と一致
しない。提示ペアはスワップ集合 (7+7) の完全マッチングとしての観察
としては正しいが、対応づけは機構 (successor map) とは別物。

## 5. θ₀ 値クラス

スワップ 14 形式 + exit 2 形式は θ₀ で 5 クラスに崩壊 (等式構造は
k 普遍・値自体は k 依存):

- A: {+2g{X−2}, +2f{X−2}}
- B: {+f{X−4}+g{X−4}, +f{X−4}+f{X}, +g{X−4}+g{X}, +f{X}+g{X},
  +g2+f{X−4}, +g2+g{X}} (6 形式: 2 onlyM・2 onlyP・2 両窓)
- C: {−f{X−10}+g{X}, −f{X−10}+f{X−4}}
- D: {−f{X−6}+g{X−2}, −f{X−6}+f{X−2}}
- E: {−f{X−4}+f{X}, −f{X−4}+g{X−4}, +f{X}−g{X}, +g{X−4}−g{X}}

successor はクラス保存。クラス B 内では S2 が onlyM↔onlyP を結び、
2 形式が両窓形式へ脱退する。

## 6. partB: 49 組合せ交差行列 [COMPUTED・セッション内実行]

ep− のみ × ep+ のみの 49 組合せの trig 交差を窓領域全体で調べると
15 (k=8)・17 (k=9..15)・18 (k=16..30) 組が領域内のどこかで交差。
「領域内交差」だけではスワップ対を特徴づけない
(例: k=10 で +2g18×+f16+f20 が s* = 4.1763 で交差するが
+2g18 の successor は +2f18)。機構の特徴づけは successor map
(部分集合の忠誠切替) + θ₀ 一致による。

## 7. 未解決・次課題

1. **successor map の k≥16 全列挙検証** [CONJECTURED]: S1–S9 の
   k 普遍表は k=8..15 で全列挙検証済み・θ₀ 一致は k=8..30 で検証済み。
   k≥16 での midSpot successor map が同一であることは重い全列挙が必要
   (k=20 で C(82,5) ≈ 3.1e7×2)。
2. **部分集合数の定数性の組合せ論的説明**: 6/2/34/4/4/4/8 が
   k 非依存な理由の box5 分支構造による特徴づけ。
3. **達成集合の窓内 spot 依存性**: U/V spread flip が窓内で起こるか
   (起これば達成集合は窓内で spot 依存)。midSpot 1 点のみの検証では
   検出できていない。窓内 2 spot 以上での達成集合比較が最小実験。
4. **famC/famD 境界挙動との接続** (K2728 次課題 2・継続):
   famD (+f{X−2}+1) の cross が窓 lo-t 端へ収束する挙動は
   R 族 (f{X−2} = g{X−2} = '1') の θ₀ 構造と関連する可能性。
5. **11×11 長期レーンへの接続**: 窓内で符号付き原子順序が一定
   (補題) という事実は、rung 構造に基づく枝刈りに使える可能性。

## 8. 実験キット

`research/experiments/involution-theta0-1320z-20261220/`
(inv1.js: A/B/B2/C/pub モード・outputs/inv1-results.json は
pub モード 2 回実行 byte 一致・sha256 b885fa7a…)。
partB は famdebut-atlas-1210z kit の achieve.json 依存のため
セッション内実行 (2 回 byte 一致) とし数値は本 item に記録した。
