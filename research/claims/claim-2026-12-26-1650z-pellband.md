---
claim_id: claim-2026-12-26-1650z-pellband
session: 2026-12-26 1650z fastlane
status: CLOSED
created: 2026-12-26
items: [K3472]
---

# claim: PELL-BAND — Q=p² 帯の完全代数構造と R ≥ 16 への還元（K3472）

## 目標

K3470 未解決 (2)「Q = p² 帯での R ≥ 16」。帯メンバーの完全列挙
（負 Pell）と候補の強制パラメータ化で、帯の R ≥ 16 を
「p 合成数 ⟶ 一般還元と同一」「p 素数 ⟶ 危険 3 形の非存在」
に分解する。

## 主張

1. **PELL-BAND（全称・手証明）**: Q = p² ⟺ (2h+1)²−2p² = −1。
   帯メンバー（h ≡ 3 mod 4 ⟺ x ≡ 7 mod 8）は (7,5) から
   (x,y) → (17x+24y, 12x+17y) で完全列挙。
2. **BAND-FORCE（全称・手証明・p 素数）**: 帯内候補は必ず
   d = p, F = cp, G = mp, k = cm（2 ≤ c < m）、
   t = c(p−m), b = m(p−c)、u = p·q₀, v = p·q₁
   （q₀ = c²(p−2m)+p, q₁ = m²(p−2c)+p）。window は
   c | k, 2 ≤ c, c² < k, 1 ≤ v₂(c) ≤ v₂(k)−1,
   gcd(cp−1,h) = 1 に純化。
3. **BAND-GENERIC / BAND-SHARED（全称・手証明）**:
   v_p(u) = v_p(v) = 1, v_p(M) = 2, B = 1, R(M) = 3X
   （X = R(q₀q₁)）。帯内候補はすべて shared-split。
4. **BAND-NEQ / BAND-NOP / BAND-XFLOOR（全称・手証明）**:
   q₀ ≠ q₁、p ∤ q₀q₁、X ≥ 4。
5. **BAND-DANGER（全称・手証明）**: R(M) < 16 ⟺ (q₀,q₁) が
   {q,q'}, {q,q²}, {q,q³} のいずれか（R = 12 または 15）。
   危険形判定は素数判定 + 等式比較で分解不要に厳密。
6. **COMPOSITE-FLOOR（全称・手証明・p 合成数）**: R(Q) ≥ 5 ⟹
   R < 16 ⟹ R < 4R(Q) ⟹ K3470 定理 8 D-class に帰着。
   p 合成数メンバーは一般問題と同じ還元を共有。
7. **系: K3470 未解決 (2) の完全分解**: p 合成数 ⟶ 未解決 (1) と同一、
   p 素数 ⟶ 危険 3 形の非存在、残りは Pell 末尾。

## 1755Z 追加主張（BAND-KILL）

8. **BAND-KILL（全称・手証明・p 素数）**: 危険形 {q,q²}・{q,q³} は
   全称的に不可能。q₀ < q₁（BAND-NEQ）より q₀ = q（素数）・
   q₁ ∈ {q², q³} と定まり、q | q₀ ∧ q | q₁ ⟹ q | g。
   SHARED-SOURCE + EXACT-ONE-OF より q | t+b ⟹ q | Q = p² ⟹ q = p
   （BAND-NOP で除外）なので q | t−b = p(c−m) ⟹ q | m−c ⟹
   q ≤ m−c < m < k = cm < p。一方 q = q₀ = p + c²(p−2m) で
   p > k = cm ≥ 2m より q > p。矛盾。
   **したがって R(M) < 16 ⟹ R(M) = 12 ⟹ q₀, q₁ ともに素数
   （{q,q'} のみ。R = 15 は全称的に起こらない）。**
9. **BAND-4RQ（全称・手証明）**: R(M) = 3X ≥ 12 = 4R(Q)。
   Q = p² 帯は R ≥ 4R(Q) 全称化（K3470 未解決 (1)）の障害でない。
10. **最終純化**: 帯の R ≥ 16 は「q₀ = c²(p−2m)+p と
    q₁ = m²(p−2c)+p がともに素数になることはない」
    （R = 12 = 4R(Q) ちょうど）+ Pell 末尾に純化。
    **エピステミック注記: {q,q'} は Bunyakovsky 型条件で、
    巨大メンバーで真に発生する可能性が残る。発生すれば
    shared-split R ≥ 16 予想の反例（R = 12）である一方、
    R ≥ 4R(Q) 法則は破れない。**

## 検証

- pellband-check.js（新規・BigInt、lib-extra.js は出版済み kit と
  blob sha1 照合無変更）。HMAX = 10³⁹・26 メンバー・
  全候補 1,419,529 件・41.6 秒。
- 恒等式（BAND-FORCE 全係数・window 純化・BAND-GENERIC・
  BAND-NEQ・BAND-NOP・BAND-XFLOOR）違反 0。2,034 件は精確 R で
  R = 3X を直接照合。危険形 0 件・D-class 0 件。
- h ≤ 10⁹・650 候補は全件精確 R、すべて R ≥ 16
  （min 20 = h = 119 = 4R(Q)、h = 4059 は R = 192 = 3·64 で
  K3469 既知値と一致）。
- **新 p-素数メンバー**: h = 9587501471344016464299,
  p = 13558774610046711780701（決定的 MR・Python 独立検証）。
  58 候補すべて危険形なし ⟹ R ≥ 16。p-素数帯の実質的検証が
  1 件（h=4059）から 59 件に拡大。
- Pell リストと h ≤ 99999 総当たり Q = □ スキャン照合一致。
- pellband-selftest.js: 危険分類ロジックの単体テスト
  （手計算 16 ケース + 2 ≤ q₀ ≠ q₁ ≤ 350 全組の
  danger ⟺ X ≤ 5 精確同値 + 2 実装一致）24 件全 PASS。
- **bandgcd-check.js（1755Z）**: p 素数メンバー 3 個の全候補
  59 件を JSON 上限に依らず再全列挙。q₀ > p 59/59・
  gcd(q₀,q₁) > 1 が 0 件・{q,q²}/{q,q³} 0 件・{q,q'} 0 件。
  ニアミス q₀ 素数 2 件・q₁ 素数 3 件を記録。
- 出力: outputs/（MANIFEST-sha256 同梱）。

## エピステミック状態

- 主張 1–10 は Family A・j = 1・h ≡ 3 mod 4 での全称・初等証明付き。
  機械検証は転写ミスに対する独立検証であり、有限計算を
  全称の根拠にはしていない。
- {q,q'} の全称排除は未達（Bunyakovsky 型・次回課題）。
  h ≤ 10³⁹ の 59 p-素数候補で 0 件という有限法則のみ。
  反例の可能性（R = 12 で shared-split R ≥ 16 予想の反例になる）
  を明示的に記録する。
- 素数判定は p < 3.3×10²⁴ まで決定的、超過は 28-base MR
  （確率的）。ただし「合成数」判定は常に確実で真の素数は
  必ず MR を通るため、危険形検出の健全性には影響なし。
- 慣例開示: branch/PR は作らず main に直接反映（repo 方針）。
  push 直前に最新 main を再取得し、K 番号の衝突
  （1545z セッションが K3471 を出版済み）を検出・K3472 に修正。

## スコープ

- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。
