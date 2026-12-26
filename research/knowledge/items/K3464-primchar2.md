---
id: K3464
title: "PRIM-CHAR-2: primitivity の完全な特徴付け（A1 奇 ∧ gcd(tb, odd(h)) = 1・全 j）と TB-SUM 恒等式（t + b ≡ h (mod j)）"
kind: theorem
status: proved
topics:
  - primitivity
  - family-equation
  - divisor-theory
  - exact-identity
aliases:
  - PRIM-CHAR-2
  - A1-TB
  - TB-SUM
relations:
  - depends_on K3463
  - depends_on K3461
  - depends_on K3462
artifacts:
  - research/experiments/phase2adic-1310z-20261226/
scope:
  jMax: 16
  hMax: 320
evidence:
  - type: hand-proof
    claims: [PRIM-CHAR-2, A1-TB, TB-SUM, COR-TB-SUM]
  - type: full-enumeration
    tool: prim-char2-check.js (j1..8 h4..240: 1749/1749; j9..16 h4..160: 391/391; j1..8 h241..320: 823/823; TB-SUM/系D 違反 0)
---

# PRIM-CHAR-2: primitivity の完全な特徴付け

## 記号（K3461/K3463 と共通）

k = jh+1, R = k² + (k−1)², N = kR。族 j の候補は除数分割 F < G
（F ≡ G ≡ k mod j）・t = (F−k)/j, b = (G−k)/j。A1 = tb + h²、
primitivity フィルタは gcd(A1 mod 2h, 2h) = 1。

## 定理 A（A1-TB・全称・1 行証明）

**奇素数 p | h に対し p | A1 ⟺ p | t·b**（j に無条件）。

証明: A1 = tb + h²（定義式）と p | h より A1 ≡ tb (mod p)。∎

K3463 の二重根の議論（A ≡ Q ≡ 1・(F−1)² ≡ 0）はこの観察で不要に
なる: mod p の情報はすべて t·b に集中している。

## 定理 B（PRIM-CHAR-2・全称・全 j）

**primitivity ⟺ A1 奇 ∧ gcd(t·b, odd(h)) = 1**（odd(h) = h の
奇部分・h = 2^v₂(h)·odd(h)）。

証明: gcd(A1, 2h) = 1 ⟺「2 ∤ A1」かつ「2h の各奇素因子 p が
A1 を割らない」。2h の奇素因子は h の奇素因子と一致する。
p = 2 は A1 奇。奇素数 p | h に対しては定理 A より p ∤ A1 ⟺
p ∤ t·b。よって primitivity ⟺ A1 奇 ∧ 奇素数 p | h がどれも
t·b を割らない ⟺ A1 奇 ∧ gcd(tb, odd(h)) = 1。∎

これは primitivity フィルタの閉形式であり、K3463 PRIM-CHAR の
スコープ外だった p | gcd(j, h) を含む**全 j** で成立する。

## 補題 C（TB-SUM・精確な整数恒等式・全称）

**t + b − h = j·D**, D = 4h² + 2jh³ − (h+t)(h+b)。特に
**t + b ≡ h (mod j)**。

証明: F = k + jt = 1 + j(h+t)・G = 1 + j(h+b)・
N = kR = (1+jh)(1 + 2jh + 2j²h²) = 1 + 3jh + 4j²h² + 2j³h³
（R = k² + (k−1)² = (1+jh)² + (jh)² = 1 + 2jh + 2j²h²）。
FG = N を展開すると

  1 + j(2h + t + b) + j²(h+t)(h+b) = 1 + 3jh + 4j²h² + 2j³h³

→ j(t + b − h) = j²(4h² + 2jh³ − (h+t)(h+b)) → j で割って
t + b − h = j·D。∎

検算例: j=3, h=57, t=546, b=1806 → t+b−h = 2295 = 3·765 ✓。

## 系 D（p | gcd(j,h) の機構・K3463 未解決 1 の解決）

奇素数 p | gcd(j, h) とする。補題 C より t + b ≡ h ≡ 0 (mod p)、
すなわち **t ≡ −b (mod p)**。よって

  **p | t ⟺ p | b**（XOR は普遍的に存在しない）

また j | F − k と k = jh+1 ≡ 1 (mod p) より **F ≡ 1 (mod p) は
強制**（候補である限り自動）。定理 A と合わせて

  p | A1 ⟺ p | t ⟺ p | b。

K3463 の 13 不一致例（j=3: h=57,117,153,213,225・j=5: h=35・
j=6: h=42,108,204・j=7: h=217）はすべてこの機構で、実測でも
全例 divT = divB = true。旧予測（p ∤ j の素数のみ考慮）は
この領域で「過剰に通す」方向にだけ外れ、新しい閉形式で両方向
とも厳密になる。

## 系 E（p ∤ j への帰着）

p | h・p ∤ j のとき t ≡ (F−k)·j⁻¹ (mod p) なので p | t ⟺ F ≡ 1
(mod p)（b も同様・G ≡ F⁻¹ で同時）。よって定理 B は
PRIM-CHAR-1 / PRIM-CHAR-GENERAL（K3463）を部分場合として含む。
j = 1・h ≡ 3 (mod 4)（Family A）では gcd(tb, odd(h)) = gcd(tb, h)
（h 奇）かつ t = F − k, b = G − k なので従来の (X) gcd(F−1, h) = 1
と同値。

## F のみでの表示（備考）

p | j（e = v_p(j)）のとき p | t ⟺ v_p(F − k) ≥ e + 1。よって
primitivity の条件は F の合同条件の形にも書ける:
各奇素数 p | h について「p ∤ j なら F ≢ 1 (mod p)」「p | j なら
v_p(F − k) = e（剛好）」。MULT-STRUCT 系の pre-ladder 条件は
全 j で除数の明示条件になった。

## 機械検証（phase2adic キット prim-char2-check.js）

window+parity スコープの全候補（A1 奇を落とさない・A1 偶も含む）で
定理 B の右辺 (A1 奇) ∧ gcd(tb, odd(h)) = 1 が actual と完全一致:

| レンジ | 候補 | 定理 B 一致 | TB-SUM 違反 | 系 D 違反 |
|---|---|---|---|---|
| j ∈ 1..8, h ∈ 4..240 | 1749 | 1749/1749 | 0 | 0 |
| j ∈ 9..16, h ∈ 4..160 | 391 | 391/391 | 0 | 0 |
| j ∈ 1..8, h ∈ 241..320 | 823 | 823/823 | 0 | 0 |

- 補題 C（(t+b−h) ≡ 0 (mod j)）は全 2963 候補で違反 0。
- 系 D（p | gcd(j,h) で (p|t) = (p|b)）は全候補で違反 0。
- 旧予測（K3463）との不一致は A1 奇スコープで 34 例
  （K3463 の 13 + 拡張 21）、全例に機構記録付きで
  divT XOR divB = 0。

## 意義

- primitivity パイプライン段階が**全 j で閉形式**になった。
  Family A（j=1）パイプラインの残る未解決は幾何ラダー
  （ladderFails）のみ（K3463 MULT-STRUCT-2 の枠組みの一般 j 拡張は
  window/parity 段の PHASE-2ADIC と組み合わせれば閉じる）。
- TB-SUM（t + b ≡ h (mod j)）は独立の整数恒等式で、ラダー・
  多重度理論への新しい制約を与える可能性がある
  （t + b = h + jD は (t+h)(b+h) の MN 構造と整合）。

## 未解決・次課題

1. 幾何ラダー失敗（classSize + y3-int・16/280 at h ≤ 399）の理論
   （K3461 未解決 2・K3463 未解決 2 と共通）。primitivity の解決に
   よりこれが Family A パイプラインの最後の謎。
   → K3466 で解決: LADDER-CLASS。sgn+1 の y3 は常に整数
   （Y3-AUTO・num+ = h·W で W ≡ 0 (mod 4)・gcd(tb,h) = 1 には
   K3464 定理 A が本質的に使用）。失敗はすべてクラス過剰
   （inClass ≠ 3）で「幾何」条件はクラスサイズ計数に完全還元。
2. TB-SUM の幾何学的・MN 構造での役割（D の符号・大きさと
   ラダー成立の関係）。
3. 多重度の非有界性（K3452 未解決 2）: pre-ladder 条件の計数は
   全 j で明示可能になった。ラダー失敗の下界制御が鍵。
4. 11×11 空盤は UNKNOWN 不変・verdicts 不消費。
