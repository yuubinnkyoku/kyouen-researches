# Claim: fifth-value family identification (fast lane s11)

- claim_id: 2026-12-20-0055z-fifth-value-claim
- session: 2026-12-20 ~00:55Z fast lane s11
- status: CLOSED
- opened: 2026-12-20T00:55Z
- closed: 2026-12-20T02:30Z
- scope: K2688 (2355z) の次の順位構造: 第五値 (5th distinct achieved box value)。
  系 FOURTH で q0 族は第四値でないこと (rank ≥ 5) が s∈[8,30] で [PROVED] 済みだが、
  第五値以降の達成族・閉形式・block containment は未特定。
  本項の目標:
  (a) 第五値達成 5 点集合の構造特定 (canonical 形・族分類・s 依存性)、
  (b) 第五値の box 閉形式 (三角・整数形) の導出と span 恒等式の検証、
  (c) 第四値 < 第五値 < box_q0 chain の検証 (q0 rank ≥ 6 の候補証拠)、
  (d) first-5 block containment の検証 (第五値も corner block に局在するか)。
- approach (着手方針):
  (1) fourthrank.js (K2688 kit) の enum 機構を第五値まで拡張し、
      794 spot (s=6,8,10,12) 完全列挙で第五値達成集合を全列挙。
  (2) 達成集合の index 構造から原子分解を逆算し、閉形式を仮説化。
      float factor grid (576 点) で span 恒等式を確認後、
      BigInt 整数形で sweep (9154 spot) pin。
  (3) chain 不等式は機械区間認証 (certify) で四値 < 五値 < box_q0 を確認。
- kind: computation + proof
- result: (closed) 以下を達成 (kit: research/experiments/fifth-0055z-20261220/,
  item: K2689, log: research/log/2026-12-20-fifth-0055z.md):
  - (a) 第五値達成族: far 族 (E1set/E2set, EMIRROR で統一) と apex2 族
    ({apex+,a1,c1,a2,c2} ペア, 全 s 共通)。s=6 は近傍族 (near = 第四値の K2688 Y 族の
    鏡像構造) が第五値。s≥18 は cross/crossF 族が部分的に介入 (崩壊)。
  - (b) 閉形式: E1 = M[f((s+2)φ)−f((s−4)φ)], E2 = M[g((s−2)φ)−f((s−4)φ)],
    apex2 = 2M sin4φ, cross = M[g(sφ)−f((s−6)φ)], crossF = M[f(sφ)−f((s−6)φ)]。
    **EMIRROR [PROVED]: E1−E2 = −2·Re(z^s)·(A²−B²−2AB)** — far/near 分岐は
    Re(z^s) の符号 (= ep) で代数的に強制。far > near > 0 は窓項目不要で全称証明
    (Niven 型で Re(z^s) ≠ 0, φ < π/8)。
  - pairwise distinctness [PROVED-machine]: named 値 pair 差 156 斉次整数多項式が
    正の有理根 (t = A/B > 1) を持たないことを有理根定理で機械証明
    (s∈{6..30} 偶)。mod-p は A/B/(A+B) 因子で偽陰性のため廃止。
  - 第五値法則 [COMPUTED]: 5th = (s=6: near) / (s∈{8,10,12,14}: min(far, apex2))
    (enum 822 spot, violations 0)。s=16 も成立 (xspots+sweep)。
    s=8 は代数的閾値 ρ₈ ≈ 5.2304 (4 次式 R の正根) で far (274) / apex2 (54) が分岐。
    s=18 から部分崩壊 (54/705 spot), s=20 から本格崩壊、介入率は s とともに
    単調増加 (s=30: 41.5%)。
  - 第六値法則 [COMPUTED]: s=6: sr1 / s=8: ep+ sr2, ep− max(far,apex2) /
    s=10: ep+ min(cross,sr3,apex2), ep− max(far,apex2) / s=12: ep+ cross, ep− apex2 /
    s=14: cross/crossF 定着 / s≥16: 単純法則なし。
  - (c) q0 rank 観測下界: s=8: ≥12, s=10: ≥23, s=12: ≥38, s=14: ≥53,
    s=16: ≥71, s=18: ≥91, s=20: ≥114 [COMPUTED] (K2690 の rank ≥ 5 [PROVED] を
    大幅に上回る)。全称 rank ≥ 7 の窓認証 (certify) は次回課題として明示。
  - (d) block containment は今回未検証 (次回: cross 族の block 構造とともに)。
  - 検証: enum 822 spot 完全列挙 (cap 枝刈り、cap 以下の rank は厳密) +
    xspots 11 spot (s=16/18/20) + sweep 9154 spot (EMIRROR・順序・distinctness・
    多項式符号 vs 実根パリティ 11 万比較全一致)。決定性 2 回 md5 一致。
