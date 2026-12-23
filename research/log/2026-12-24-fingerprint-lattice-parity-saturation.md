# fingerprint lattice の parity と saturation (新ゴール round 16 / 丸 352–354, 2026-12-24)

round 16 は K3089 の 25×10 fingerprint matrix の **(Z/2)² torsion** の由来を
parity と explicit saturation で説明した (K3090)。

## K3090: fingerprint saturation (fingerprint_saturation.py)

- **rank_F2(M) = 5**; pivot columns = lines27, ds36, tri45, int135, skew216。
- **全固定点数が偶数** (mod2 0) の column はちょうど
  **sixers72, sixerline432, dsline432** (sixers 値 {0,2,4,6,12,30,72}; sixerline 値
  {0,2,6,8,24,36,120,432})。
- mod2: sixers72≡0, sixerline432≡0 (dsline=sixerline), pairs351≡int135+skew216,
  flags135≡int135。整数関係 3 本に加えて mod2-only 関係 2 本
  (sixers72≡0, sixerline432≡0) が (Z/2)² の源。
- **explicit torsion generators**:
  - w1=π_sixers/2, w2=π_sixerline/2 は整数ベクトル (all-even)。
  - B=(lines,ds,tri,sixers,int,skew,sixerline) の座標で
    w1=(0,0,0,1/2,0,0,0), w2=(0,0,0,0,0,0,1/2)。
  - w1,w2 ∉ L=Z-span(columns), 2w1,2w2 ∈ L; 別 basis column の半分なので独立;
    SNF torsion order4 ⇒ **[w1],[w2] が (Z/2)² を生成**。
- **saturated basis**: (lines27, ds36, tri45, int135, skew216,
  sixers72/2, sixerline432/2) は整数 basis で **SNF 1⁷**; [Sat:L]=4。
  元の 10 columns は全てこの basis の整数結合。
- 検証: mod2 pivot/zero/relations, all-even columns, w_i integral/not-in-L/
  independent, SNF B 1⁵2², saturated basis SNF1⁷, columns combos — checks all True。

## 検証・数値

- **857 ゲート 0 失敗** (前回 854 + SATUR 3)、**534 テスト OK** (前回 531 + 3)。
- K3090 validation エラー 0。
- 新規 K: **K3090**。
- 新規 script: `fingerprint_saturation.py`;
  出力: `output/fingerprint_saturation.{json,log}`, `output/run_round16_checks.log`。
- opencode deepseek/muse は free usage limit 継続; 独立検証は未依頼
  (K3089 の fingerprint-verifier 検証済みデータに対する lead exact 計算)。

## 残る問い・次の方向

1. **偶数性の幾何的理由**: なぜ sixers72/sixerline432 の固定点数は常に偶数か。
2. **torsion (Z/2)² の W-加群 / lattice 解釈**; K3087 の torsion との統一。
3. Hecke 代数全体・image 1+χ20 条件; 分布漸近の次項; g45/g20/40。
4. F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `fingerprint_saturation.py`
- `output/fingerprint_saturation.{json,log}`, `output/run_round16_checks.log`
- K: `research/knowledge/items/K3090-fingerprint-lattice-parity-saturation.md`
