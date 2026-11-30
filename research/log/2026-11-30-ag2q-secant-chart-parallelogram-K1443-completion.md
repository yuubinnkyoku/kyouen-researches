# K1443 完了: 内部チャート（hinf=2）のチャート平行四辺形の完全分類

日付: 2026-11-30 / 宣言 `a88e7d02`（HEAD pin `15ffa970`・事前登録表つき）→
kit `9ed3c729`（8 file・fetch-back 全部 byte-exact）→ 本完了log + K1443 item +
K1442 item 更新（残務「内部チャートの平行四辺形分類」を閉鎖）。

## 結果

- **定理 T [PROVEN・全称]**: tangent chart（ℓ∞ = P(t₀) 接線）では
  u-座標（u(P(t))=1/(t+t₀)、u(INF)=0）で平行四辺形 ⟺ u 値の零和 4-集合。
  **計数 q(q−1)(q−2)/24（全 h）**。型内訳 4 有限点 (q−1)(q−2)(q−4)/24 +
  INF+3 有限点 (q−1)(q−2)/6。
- **定理 S [PROVEN・全称]**: conic-secant chart（正規形 X+Y=0）では
  A-座標（A(P(t))=(t+1)/t、A(INF)=1）で平行四辺形 = **{A ∈ λμ₃} ∪ {N}**
  （3 乗根群 μ₃ の乗法コセット λ ごとに 1 個）。**h 偶数なら (q−1)/3、
  h 奇数なら 0**。INF を含むのはただ一つ {P(ω),P(ω²),INF,N}。
  4 有限点・INF+3 有限点は解なし（すべての平行四辺形が N を含む）。
- **相補性**: external chart は h 奇数 (q+1)/3（K1442）、conic-secant 内部は
  h 偶数 (q−1)/3。正規形 H の全チャートクラスの平行四辺形分類が完結
  （|ℓ∞∩H|∈{0,2} の 3 クラス全部）。
- **bookkeeping**: min 決定方向数は tangent（q≥4）3（max_u(4)=q−2）・
  secant h 偶数 3（q−2）・**secant h 奇数 5（max_u(4)=q−4・q=8,32 有限実測;
  external h 偶数 q=64 の 60=q−4 と同値）**。

## 検証

- 宣言の事前登録表と実測の**偏差ゼロ**（brute 計数 q=2..128・型内訳・
  コセット計数 q≤2048・ヒストグラム計数・minDet bookkeeping すべて）。
- probe 2 走 byte 一致（out/probe_k1443.json sha256 `dc34fc2d…`）。
- 独立検証器 verify_k1443.py（桁ごと多項式環 GF・行簡約幾何・別実装 brute）
  V1..V11 計 22+ checks **ALL_OK**・2 走 byte 同一（sha256 `543a34b2…`）。
- fresh_run.sh: FRESH-RUN OK（probe 2 走 + verifier 2 走・計約 12 秒・全決定性）。
- kit 8 file の fetch-back byte-exact 確認済み。

## 開発バグ開示（宣言どおり）

- (a) probe 初版の射影点正規化で GF 除法の代わりに実数除法を使用
  （GF-比例な同一射影点が別キーになり brute 計数が閉形式と不一致 → 検出・修正）。
- (b) verifier V8 の h 奇数剰余チェックの誤記（(q−1)%3==2 → 正しく 1。
  初回 FAIL で検出・修正）。

## レジューム（次回の高速レーン候補）

- LS・monomial hyperoval のチャート平行四辺形分類（K1441 の LS q=16
  観察 8 個/14 個への型分類）。
- external/conic-secant の相補性（h 奇偶で (q±1)/3）の全称的説明。
- secant h 奇数の min 決定方向数 5（max_u(4)=q−4）の一般化・証明。
- K1442/K1435 レジューム（Ball–Lavrauw Thm 50 原典照合・中間層ゼロの一般偶数 q 証明）も引き続き有効。
- 標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は
  全時点 UNKNOWN・verdict 不消費（本成果は有限幾何 bookkeeping のみ）。
