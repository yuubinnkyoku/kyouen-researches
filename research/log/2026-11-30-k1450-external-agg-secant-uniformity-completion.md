# K1450 完了: external チャート集計閉形式 PROVEN・K1444 残務（external 側）閉鎖

日付: 2026-11-30 / kit: research/experiments/ag2q-external-agg-secant-uniformity-20261130/
宣言行との偏差: **ゼロ**（事前登録した全主張がそのまま成立）。

## 結果

1. **補題U [PROVEN・全称・任意 hyperoval]**: hyperoval は接線を持たず、
   任意の D∉H に対し σ(D)=(q+2)/2。C1（全直線が H と 0/2 点で交わる、
   q≤16 全数）・C2（全外部点 q≤16、決定的サンプル q≤128）・
   C3（λ-ラベル全 q=2..128）で機械確認。
2. **定理X [PROVEN・全称]**: external チャート R=q(q+1)(q+2)/8、
   N5=q(q+1)(q+2)/8−3·N3、N6=q(q+1)(q+2)(q−4)/24+2·N3。
   正則 hyperoval 正規形チャートの閉形式:
   - h 奇数: N5=(q+1)(q−2)(q+4)/8、N6=q(q+1)(q+2)(q−4)/24+2(q+1)/3。
   - h 偶数: N5=q(q+1)(q+2)/8、N6=q(q+1)(q+2)(q−4)/24。
   **K1449 出版の全列挙データ 7 点（q=2..128）に厳密一致**（C8）。
   生総当たりで q≤64 を再現（C4・verify V1/V1b）。
3. **補題U' [PROVEN・全称]**: ℓ∞∩H が 2 点のチャート（conic-secant・
   tangent とも）で σ_C(D)=q/2（q−1 方向）・R_C=q(q−1)(q−2)/8。
   K1449 secant/tangent 集計閉形式の R 恒等式を場合分解と独立に
   全称証明（C9/C9b・verify V3/V4、q≤64 生対照）。σ_C 分布の一様性
   は secant/tangent でも生データで確認。
4. **観察E [EXHAUSTIVE q≤16]**: 全 external 直線（X+Y+cZ 族以外を
   含む全 q(q−1)/2 本）でヒストグラム (N3,N5,N6) が一定
   （q=4: 6/6、q=8: 28/28、q=16: 120/120 本）。Tr(c)=1 族は全体の
   ごく一部なので、K1442 の N3 が族を超えて一定である新観察。
   全称主張はしない。
5. **K1449 観察「27·(1,15,231)」解明**: N5/((q+1)/3)=3(q−2)(q+4)/8。

## 検証

- probe_extagg.py: **57/57 PASS**・2 走 byte 同一
  （out/probe_extagg.json sha256 `979693e1…`・乱数不使用）。
- verify_k1450.py（独立実装: 逆既約多項式・比構成方向点・Fermat 逆元・
  グループ化 R）: **33/33 ALL_OK**・2 走 byte 同一
  （out/verify_k1450.json sha256 `c2358e7f…`）。
- 開発バグ 4 件は PROOF.md §8 に開示（いずれも出版前に検出・修正）。
- K1444 残務「external の u-ヒストグラム {5,6} 内訳閉形式」は本項で
  閉鎖。K1444 の集計セルは全チャート族で閉形式が揃った。

## 残務（次候補）

- (a) 観察E（全 external 直線で N3 一定）の全称化: Stab(H) の
  external 直線軌道構造の確定。
- (b) LS・monomial hyperoval への補題U/定理X の適用（N3(ℓ) の値が
  hyperoval クラス依存するか）。
- (c) K1449 secant/tangent の {5,6} 内訳自体の U' 型（σ_C 分布の
  構造）による再導出（内訳は現状 K1449 の場合分解に依存）。
- (d) ≥5 点部分集合への u-ヒストグラム拡張（K1449 レジューム候補
  (b) から継続）。

## 標準 11×11 に関する規約

標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・S2・
全 closure class は全時点 UNKNOWN・verdict 不消費。nodes/wall は
bookkeeping。本成果は有限幾何 bookkeeping のみ。
