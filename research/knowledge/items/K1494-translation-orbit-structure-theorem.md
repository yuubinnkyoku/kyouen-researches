# K1494 — translation 軌道構造定理の全称証明 (全 h ≥ 3・偶奇無関係)

- **kind**: theorem (proof)
- **status**: proved
- **date**: 2026-12-01
- **aliases**: translation orbit structure theorem; N(h) = 3+6(phi(h)/2-1) proof; six-transform fixed point analysis; -1 not in <2>; powers-of-two sum lemma
- **depends_on**: K1485 (六変換の群作用), K1486, K1493
- **artifacts**: research/experiments/ag2q-mono-hyperoval-census-q8192-q16384-20261201/ (proof_translation_orbit_theorem.md・proof_check.js・out/proof_check.txt)
- **scope**: n = 2^h − 1 (h ≥ 3), q = 2^h, translation 指数 2^i (gcd(i,h)=1) の六変換 (S3) 軌道 — 全称
- **relations**: promotes K1486 (主張 1–5・偶数 h 有限検証) と K1493 (h=5..40 BigInt 有限検証・奇数 h 拡張) を全称定理へ昇格; K1486 予想E (census との一致) は対象外・引き続き予想

## 定理 (全称・証明済み)

h ≥ 3, n = 2^h − 1 とする。六変換 S3 = {x, 1/x, 1−x, 1/(1−x), x/(x−1), (x−1)/x}
の Z_n unit への作用 (K1485) に関し:

1. **orbit(2) = orbit(2^{h−1}) = {2, 2^{h−1} (≡1/2), −1}** のみがサイズ 3。
2. i ∉ {1, h−1} の orbit(2^i) はサイズ 6 で、軌道内の 2 べき要素は
   ちょうど {2^i, 2^{h−i}}。
3. 逆元類 {i, h−i} が異なる軌道は互いに disjoint。
4. **N(h) = 3 + 6(φ(h)/2 − 1)** (translation 部分の member 総数・全 h ≥ 3)。

## 証明の骨格

- **補題 A** (−1 ∉ ⟨2⟩): 2^r + 1 < n (0 ≤ r ≤ h−1, h ≥ 3) より 2^k ≢ −1。
- **補題 B** (和の補題): 2^a + 2^b ≡ 1 ⟺ a = b = h−1 (v2 引数)。
- **補題 C** (完全分類): g(2^i) が 2^j になるのは分類表の 6 行のみ
  (m ∈ {−1,0,1} 場合分け + v2)。位数 3 元の固定点 (x³ = −1) は補題 A で
  translation には起こらない。位数 2 元の固定点は x ∈ {±1, 1/2, 2} で、
  translation 2^i が固定されるのは i ∈ {1, h−1} のみ。
- 固定点解析 → サイズ 3/6、補題 C → disjointness・逆元類 merge、
  逆元類数 φ(h)/2 → N(h) 公式。

すべて初等 (合同式・v2・有限場合分け) で h の偶奇に非依存。
全文は proof_translation_orbit_theorem.md。

## 検証 (独立チャンネル)

proof_check.js (BigInt 正確算術) が補題 A/B/C と定理帰結を h = 3..40 で
全機械確認 ALL_OK (out/proof_check.txt)。K1486 (double, h=4..30)・
K1493 (BigInt, h=5..40) の有限検証と 3 チャンネルで整合。

## 境界と残課題

- 本定理は translation 軌道の構造のみ。「census = translation 軌道の和」
  (K1486 予想E) は別主張で未解決 (h=5..16 で計算支持・h ≥ 17 は予想)。
- Segre/Glynn 軌道の同種の構造定理 (帰属表の背景) が次の自然な目標。
