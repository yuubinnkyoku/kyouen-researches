# 2026-12-25 witness extend6b UMAX=31 frontier sweep（高速レーン・2351z開始）

## 概要

固定幅 witness 前線の extend6 系一斉掃引。K0815 extend6 の documented incomplete skip
（u>24）を 32 ビットマスク上限の u≤31 まで引き上げた extend6b.js を新規作成し
（UMAX=24 では extend6 と bit-exact 同一挙動を対照で確認）、4 フロンティアを走査した。
**全タスク witness 0 件（限定的陰性・不在主張ではない）**。下界・上界ともに不変:

- (6,5) 6×32: K1216 6×31 base から r≤6・u≤31・両off（subsets 308,050+313,421）→ 0 件
- (6,6) 6×26: K1217 6×25 base から r≤6・u≤31・両off（subsets 8,086,393+8,537,041）→ 0 件、
  K1215系 6×24 base×2 から 2列拡張 r≤4・off0..2 → 0 件
- (6,7) 6×23: 6×22/21/20 base から r≤4（6×22 は u≤31 でも）→ 0 件、r≤5・u≤31 → 0 件
- (5,6) 5×23: 5×22/21/20 base から r≤6・u≤31（5×22 は subsets 62,998,345×2）→ 0 件
- base 増強: 6×24→6×25・6×21→6×22 の witness 生成も 0 件（中間幅 base は増えず）

較正は全 PASS（census アンカー7件・プール witness 検証・K1216 6×31 witness の
JS/Python 両系統再検証・6×22→6×23 q6 陽性対照 73 件再現＋Python 全件 PASS）。
実験一式: [witness-extend-frontier-2351z-20261225](../experiments/witness-extend-frontier-2351z-20261225/README.md)。

## 教訓（次回セッション必読）

1. **前線は repo の K item で確認する**: セッション序盤、前回要約の
   「M_{6,5}≥31・前線 6×31」を信用して 6×30→6×31 を走査したが、K1216（11-22 出版）で
   6×31 witness が既に存在し、真の前線は 6×32 だった。約 40 分の冗長計算。
2. (6,8) 6×18→6×19 の extend6 r≤4 陰性も moot（K0818/K0819/K0829 で 6×19/20/21
   非存在証明済み・M_{6,8}=19 exact）。以降この幅は走査不要。
3. extend6b の u>31 葉が依然大多数（uOverflow 参照）。次段は 64 ビットマスク化。
   u≤31 引き上げで subsets は (6,6) で 63 倍・(5,6) で 210 倍増えたが candPass=0 のまま。
4. K1216 の 6×32 t2（rem3add2 targeted-complete）は c009@off3 のみ完走で
   残り 23 base が resume 可能な状態。extend6b r≤6/add≤6/u≤31 はこの t2 空間を
   包含しつつより広い（add≥2 の全列挙）が、u>31 と基底プール外は未走査のまま。

## 境界

- すべての 0 件は基底プール相対の限定陰性。11×11 空盤 UNKNOWN・verdicts 不消費・
  claims なし・K item 新設なし（K1216/K1217 など既存 item の status 変更もなし）。
