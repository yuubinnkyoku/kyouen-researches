# 2026-12-15：tiecert kit (K2367) — 一般ペアλ帯証明書エンジンの実装・K2364/K2366機械結果の完全再現検証・11×11盤面census

開始時状況: main head **8b3a87e**（放物線レーンが活発、race注意）。本sessionは K2364 次課題 (d) + K2366 次課題 (d)「F(a,b) 証明書・帯端点判定の 11×11 長期レーン実装」を [K2367](../knowledge/items/K2367-tiecert-fab-band-longlane.md) として決着した。mount（bank・ledger・done-marker）は scheduled task 実行のため到達不可。repo への反映のみで完結する課題を選定。

## 成果1：tiecert.py — 定義域非依存の exact 2-tie 証明書エンジン

一般ペア {q1, q2} ⊂ Z² × 任意有理 λ × 定義域パラメータ（metallic half-plane H / box）。float 不使用（Fraction + Q(√D)）。設計:

- disk identity |p−s|²−R² = A_p − 2λB_p を基底に、K2364 定理A の F(a,b) は λ = λ₀・B_p = a−1 の特別ケースとして包含
- 行パラメータ化（B_p = t ∈ gZ、行上 A_p は整数2次式、実数最小 t²/d²−d²/4 は恒等式）+ 実窓（surd floor）+ 片側定義域の境界窓（QS-2次）で、帯端点 T± と disk 列挙が巨大 metallic instance でも数行で完結
- g ≥ 2 は中間点が A < 0, B = 0 で全 disk 内側 → 凸定義域では帯空（midrow）

**TIECERT_OK checks=32958 failures=0、3回実行 byte-identical**（out JSON sha256 `0aa78eb5…` 一致・stderr 空・~6-7s/run）。

開発中バグ3件（開示・修正済み、すべて kit 自身の交叉検証パートが検出）: (i) QS.sign の符号ケース漏れ、(ii) Board.brange 下端の ceil 誤り、(iii) mirror amax_hi の固定オフセット変換を (e1,e2) 直接求解に修正。

## 成果2：既出版機械結果の第三実装による完全再現検証（X1-X3）

- X1: K2364 の 22 brute instance、ties/violators 両リスト完全一致
- X2: K2366 の 180 band 行、t_low/t_high/nonempty/lam0_in/margin + mirror amax_hi 44 行、完全一致
- X3: K2366 の 350 disk-scan 行、verdict 350/350、complete 328 行は tie/strict 数まで一致、incomplete 22 行は O(1) witness 直接検証

## 成果3：11×11 盤面 census の新知見（B1-B3）

- B1: 全 7260 ペア。g=1 は 4492（band 非空 220・λ₀∈band 20、いずれも det≥0 ペアのみ）。g≥2 は 2768 ペア全て midrow 違反で帯空。margin>0 は 5912。
- B2: **ORIGIN-EDGE 率は監面で極小**（T₋ 側 2/4993・T₊ 側 1/1968）、**λ₀-MARGIN 則は 1364/7260 (= 31/165) のみ成立**。K2366 の「λ₀∈band ⟺ margin>0」は metallic domain 特有で、11×11 盤面では成り立たないことを実測で確定。盤面証明書は帯端点の直接計算が必須。
- B3: 303 ペア固定サンプルで engine==brute verdict 303/303。評価回数比 4909/3333 ≈ 1.47 で、**有界盤面では行証明は点評価より高コスト**。価値は独立性・非有界 domain・事前判定。

## 解釈境界（重要）

- 本 kit は witness 円盤の 2-tie 幾何の証明書であり、いかなる局面の game-theoretic 値も消費・生成しない。
- **標準11×11空盤は引き続き UNKNOWN**。B1-B3 の盤面 census は nearest-lattice 解析の素材であって勝敗判定ではない。

## その他の状況記録

- b31 kit は head 5aa730c58c1 時点で未出版のまま。mount 不可のため orphan-reclaim 判断はできず、記録のみ残す（次回 mount 後に判断）。
- X5-lite next-6（b32候補）は選定時に要再導出・測定は mount 待ち。

## 今後

- K2367 次課題 (a) 220 非空帯ペアの幾何分類、(b) df-pn/coordinator への interface 設計と実効測定、(c) λ₀-MARGIN 則の成立条件の理論化。
- kit: [n11-tiecert-fab-band-0155z-20261215](../experiments/n11-tiecert-fab-band-0155z-20261215/)（MANIFEST-sha256 付き）。
