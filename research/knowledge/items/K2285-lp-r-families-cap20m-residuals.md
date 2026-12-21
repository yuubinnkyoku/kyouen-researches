---
id: K2285
title: "s0放物線モーメント曲線 第4層族 L′(p)/R(p)（K2283 cap 20m m=58 残余2件の族化: L′(2)=18m+2・R(1)=20m−6。「m=58のみ残余」の正体はG/G2/poolとの値一致の途切れ。K2283 §3 witness 形状 erratum B+3→B+1）"
kind: proposition
status: proved
date: 2026-12-13
topics: [s0-parabola-moment-curve, mu-spectrum, multi-exchange, value-model, exchange-graph]
aliases: [lp-family, r-family, fourth-layer-families, cap-20m-residual-family]
relations:
  - type: extends
    target: K2283
    note: "§3 が観測記録のまま残した cap 20m m=58 残余2件（1046=18m+2・1154=20m−6）を全称族 L′(2)/R(1) に昇格。§6 の「残余2件の族化」課題を完了"
  - type: erratum
    target: K2283
    note: "§3 の 1154 witness 記述「add {−1, H, B+3}」（A-relative）は誤り。この形状の inc は 28m+2 となり 1154=20m−6 と矛盾（m=58 では cap 20m=1160 超で census に出現すらしない）。真の witness は add {−1, H, B+1} = R(1)。census からの直接抽出で確認（V6）。値 1154 自体は正しかった"
  - type: depends_on
    target: K2283
    note: "J/K/L/M/N 族・説明スタック（pool ∪ 模型 ∪ G/G2/H ∪ J/K ∪ L/M/N）と census 手順を土台に使用"
  - type: depends_on
    target: K2282
    note: "チェーン合法性は Lemma C と同一の単位交換規則（ブロック底 x→x−1・頂 y→y+1）で検証"
  - type: related
    target: K2279
    note: "L′(1) = 10m = GA = L(1) = H(1;1)。GA の第4層族への統一を継承"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-lp-r-family-1930z-20261213
    role: experiment-kit
    note: "L′/R 族統合 verifier（V1..V6）・verbatim 依存6本・ログ・MANIFEST-sha256"
  - path: research/experiments/parabola-ddim-moment-curve-s0-lp-r-family-1930z-20261213/scripts/lp_r_family_check.py
    role: verifier
    note: "V1 inc恒等式（A-自由・Fraction・p≤8）/ V2 witness妥当性 / V3 構成チェーン box 1080本（L′ p≤6・R p≤4・m∈[13,120]・全ステップ合法・正増分・終点・総和）/ V4 cap 20m BFS 到達 5標本 / V5 pool吸収 census m≤500 / V6 K2283プロトコル吸収解析+m=58 witness一致。ALL PASS・2回実行 byte-identical"
---

# 第4層族 L′(p) / R(p): K2283 cap 20m 残余の族化

## 1. 対象と主張

d = 2m レジスタ、W = candidate(2m, m) = [A, H−1] ∪ [H+1, B]
（A = min W, H = A+m, B = A+4m, 単一ホール H）。単位交換は
「ブロック底 x → x−1・ブロック頂 y → y+1」（和保存・正増分）。

- **L′(p)（p ≥ 1）**: remove {A+1, H−1, B−p+1}, add {A−p, H, B+1},
  **inc = 8mp + 2m + 2p − 2**（全称・A-自由）。
- **R(p)（p ≥ 1）**: remove {A, H+2, B−2}, add {A−p, H, B+p},
  **inc = 8mp + 2p² + 12m − 8**（全称・A-自由）。

特殊値: L′(1) = 10m = GA = L(1) = H(1;1)（witness 一致）、
L′(2) = 18m+2、R(1) = 20m−6、R(2) = 28m、L′(3) = 26m+4、R(3) = 36m+10。

## 2. 構成チェーン（proved・全称）

- **L′(p)**（長さ p+1）: Ex1 (x=A, y=H−1, inc 2m) →
  Ex_i i=2..p (x=A−i+1, y=B−i+2, inc 8m+4) →
  Ex(p+1) (x=A+1, y=B−p+1, inc 8m−2p+2)。B 側は頂点から
  階段状に剥がす（B→B+1, B−1→B, …, B−p+2→B−p+3）。
- **R(p)**（長さ p+2・対構造）:
  xs = [A, A−1, …, A−p+1] ∪ [H+1, H+2]（p+2 降下）、
  ys = [B, B−1, B−2] ∪ [B+1, B+2, …, B+p−1]（p+2 上昇）、
  j 番目の x と y を交換。B 側は頂点から3回剥がして
  （正味 remove B−2・B−1, B は残存・B+1 を露出）露出 singleton を
  B+p まで歩く。H 側は H+1→H, H+2→H+1（正味 remove H+2, add H）。
  A 側は A→A−p の階段。p=1 では (A,B), (H+1,B−1), (H+2,B−2)
  に帰着。記号総和: Σ_j [2(y_j−x_j)+2] = 8mp+2p²+12m−8。
- V3: 1080チェーン（L′ p≤6・R p≤4 × m ∈ [13,120]）で
  全ステップ合法・正増分・終点が族 witness と一致・総和が族 inc と一致。

## 3. K2283 §3 残余の族化（証明完了）

m=58 cap 20m census で **census[1046] == L′(2) witness・
census[1154] == R(1) witness**（要素まで完全一致・V6）。
K2283 が「観測記録・次回課題」とした2残余は全称族に昇格し、
cap 20m での K2283 説明スタックの被覆が完了した。

**erratum（K2283 §3・1154 witness 形状）**: K2283 は
「remove {0, H+2, B−2} → add {−1, H, B+3}」（A-relative 記法）と
記録したが、この形状の inc は (A−1)² + H² + (B+3)² − A² − (H+2)² −
(B−2)² = 28m+2 であり 1154 = 20m−6 と矛盾する（28·58+2 = 1626 ≠ 1154。
m=58 では cap 20m = 1160 を超え、そもそも census に出現しない）。
census から直接抽出した真の witness は
remove {A, H+2, B−2} → add {A−1, H, B+1}、すなわち R(1) そのもの。
値 1154 と「右ブロック中段抜き」の観察は正しかったが、
加える要素の記録（B+3）が誤り（B+1 が正）。

## 4. 「m=58 のみ残余」の機構（V6・computed・決定）

L′(2)/R(1) の値は m ∈ {33,50,58,64,100} 全点で cap 20m
到達可能（V4・BFS）。K2283 説明スタックでの扱いは:

| m | 18m+2 | 20m−6 |
|---|-------|-------|
| 33 | G(2,6,2) = G2(1,4;1,5) | G(2,7,2) = G(1,3,11) = G2(1,5;2,4) = G2(1,3;3,6) |
| 50 | pool 値 | G2(3,4;1,3) |
| 58 | **どの層とも不一致 → 残余** | **どの層とも不一致 → 残余** |
| 64 | G(1,3,6) | G2(2,3;1,5) |

すなわち「m=58 のみ残余」は protocol cap のアーティファクトではなく、
**族値と G/G2/pool 値の偶然一致が m=58 でのみ途切れる**ことによる
（K2283 §5 の open 課題「深層分類の cap 依存性」への部分的回答:
依存するのは cap ではなく値の一致構造）。L′/R 族は全 m で
一様にこれらの値を説明する。

## 5. pool 吸収 census（V5・computed・m ≤ 500）

- 18m+2 ∈ T(m) ∪ T(3m) ⟺ m ∈ {3, 17, 21, 23, 28, 31, 36, 39, 41,
  50, 51, 61, 71, 81, 91}
- 20m−6 ∈ T(m) ∪ T(3m) ⟺ m ∈ {3, 19, 25, 30, 36, 38, 41, 51, 52,
  63, 74, 85, 96, 107}

それ以外の m（58 を含む）では真の非 pool スペクトル値。
m=58 は両方のリストから除外されており、§4 の残余観測と整合。

## 6. エピステミック状態と限界

- 族代数（inc 恒等式・witness 妥当性・構成チェーン）は**全称**。
  到達可能性は構成チェーンが担い、有限実験のみの主張ではない。
- V4/V5/V6 は computed（有限標本・有限 census）。
- cap 20m での到達可能状態集合の閉形式特徴づけ（Theorem Q の
  cap 20m 版）はまだ無く、L′/R を含む状態集合の確定は次回課題。
- **cap 16m 非干渉（universal・証明）**: すべての整数 m ≥ 2・p ≥ 1 に
  対し、L′(p) = 8mp+2m+2p−2 ≤ 16m ⟺ p(8m+2) ≤ 14m+2 であり、
  p ≥ 2 では 2(8m+2) = 16m+4 > 14m+2（全 m ≥ 1）で不成立。
  よって cap 16m 以下に現れる L′/R 値は L′(1) = 10m = GA
  （既存の模型値）のみ。また R(p) ≥ R(1) = 20m−6 > 16m ⟺ m ≥ 2
  （R は p について単調増加）。したがって **cap 16m census は
  L′/R 族の影響を一切受けない**（K2283 VJ4 の m ∈ {33,…,100} での
  unexplained=[] と整合し、cap 16m 閉形式化に L′/R パターンの
  組込みは不要）。数値確認: m ∈ [2,500) × p ∈ [1,12) で違反 0。
- 11×11 空盤は UNKNOWN のまま。check.py/build.py は実行していない
  （repo checkout なし・fast-lane 慣例。generated 領域には触れていない）。

## 7. 今後の課題

- cap 20m 到達可能状態集合の閉形式（Theorem Q の拡張）。L′/R 族の
  状態は S54 に含まれない新パターン（remove/add が3点ずつ）で、
  臨界値法への組込みは形式数の増加に注意。
- μ₄₉以降の merged μ-index 延伸（K2283 §6 継続）に L′/R の値
  （18m+2, 20m−6, 26m+4, 28m, 36m+10, …）を加えた tag 表。
- ~~cap 16m での L′/R 干渉の有無の確定~~ → **§6 で全称決定済み**
  （非干渉: cap 16m 以下の L′/R 値は GA のみ・R は全 m ≥ 2 で cap 外）。
