---
id: K2922
title: "残る 3 類も明示化 → 25 類すべてに明示的な三次方程式 — identity は Fermat/F4 (#X=45, 27 直線)、 (4·2) は F3 探索 (F9 直線 7)、 (2^2 1^2) は F5 探索 (#X=41, 801)。内訳 F2 18・F3 4・F4 1・F5 1・F9 1"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- all 25 classes now have explicit cubic equations
- Fermat over F4 is the identity class; F3 (4,2) and F5 (2^2 1^2) witnesses
relations:
- type: extends
  target: K2920
  note: "existence-only だった 3 類 (1^6, 2^2 1^2, 4·2) をすべて明示化"
- type: extends
  target: K2921
  note: "(3,3) に続く最後の 3 類"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/fermat_identity.py
  role: solver
  note: "Fermat over F4: smooth, #X(F4)=45, trace 7, 27 F4-lines → 実行して fermat_identity.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/fermat_identity.json
  role: certificate
  note: "identity class の明示的実現"
- path: research/experiments/w3q-sixer-stabilizer-20261218/search_class_42.py
  role: solver
  note: "F3 探索: bucket (1,3) を #F9 直線数 (7 vs 3) で弁別"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f3_witness_4_2.json
  role: certificate
  note: "(4·2) の F3 witness: #X(F3)=13, #X(F9)=109, #F9-lines=7"
- path: research/experiments/w3q-sixer-stabilizer-20261218/search_class_2211.py
  role: solver
  note: "F5 探索: bucket (3,7) は単一類"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/f5_witness_2_2_1_1.json
  role: certificate
  note: "(2^2 1^2) の F5 witness: #X(F5)=41, #X(F25)=801"
---

## 1. identity `1^27` (trace 7, size 1) — Fermat over F_4

`F = x³ + y³ + z³ + w³` over `F_4`:
- smooth (`gf4_smooth`), **#X(F4) = 45** → trace = (45−1−16)/4 = **7**, **27 F4-rational lines**.
- trace 7 は 25 類のうち identity だけ → この曲面は identity 類。
（F4 で 27 直線は `K2908` の sanity で見ていたが、類としての同定は見落としていた。）

## 2. `(4·2)` = `(4, 4^5 2^3 1, trace 1, size 3240)` — F_3 探索

q=3 の bucket (t1,t2)=(1,3) には 2 類がいる:
- target `(4, 4^5 2^3 1, 1)` (size 3240) — **#F9 直線 = #Fix(g²) = 7**
- `(8, 8^3 2 1, 1)` (size 6480) — #F9 直線 = 3

t1=1, t2=3, **t3=1 は共通**なので、#F9 直線が必要。`search_class_42.py` (seed 6666):
40 tried → 20 滑らか → bucket (1,3) 候補 3 個、#F9 直線数 `{3: 2, 7: 1}` → **witness 発見**。

- `output/f3_witness_4_2.json`: coefficients `[1,1,1,2,1,1,1,1,2,0,0,1,2,0,0,2,0,0,0,2]`
- 再計算: smooth、**#X(F3)=13, #X(F9)=109, #F9 直線=7** → (4·2) 類。

## 3. `(2^2 1^2)` = `(2, 2^10 1^7, trace 3, size 270)` — F_5 探索

bucket (t1,t2)=(3,7) はこの 1 類だけ（`census_f3.class_prefix_table`）。
q=5 での確率 ~0.0018（exact formula）なので探索可能。`search_class_2211.py` (seed 7777):
134 tried → 101 滑らか → t1=3 候補 3 → **#X(F5)=41, #X(F25)=801** の witness を発見
（bucket (3,7) は単一類なので (t1,t2)=(3,7) でそのまま確定）。

- `output/f5_witness_2_2_1_1.json`: coefficients `[2,2,4,1,1,3,0,2,1,4,0,1,4,4,0,2,0,1,2,0]`
- 再計算: smooth、#X(F5)=41, #X(F25)=801。
- 最小の体は q=4（`K2593`）だが、明示式は q=5 で得た（最小性の主張は変えない）。

## 結果: 25/25 明示

`output/realisation_status.json`: **明示的な三次方程式 25 類** =
**F2 18, F3 4 (2 old + (3,3) + (4·2)), F4 1 (identity, Fermat), F5 1 ((2^2 1^2)), F9 1 (底変換)**。
existence-only は **0**。

## 検証

- ゲート `K2922/*`・`REALSTAT/*`（25/0 に更新）、テスト `FinalWitnessesTests`。
- Fermat: smooth・#X=45・trace 7・27 直線。F3 (4·2): smooth・13/109・F9 直線 7。
  F5 (2^2 1^2): smooth・41/801。
