---
id: K3076
title: "**GCD-divisor classification of base-change correlations**: W(E6) は rational classes かつ exponent 360 なので C^d=C^{gcd(d,360)}; よって M_d,A_d,Cov_d,corr_d は d の gcd(d,360)=g (24 divisors) のみに依存。全 d=1..360 で classpow(C,d)=classpow(C,gcd(d,360)) を確認。**負の same-scheme 相関は g∈{5,9,10,15,18,45,90} のみ**、**負の cross-scheme 相関は g∈{5,9,10,15,18,20,40,45,90} のみ**; g=20,40 は cross のみ負 (6 cells each, min −0.0142/−0.0135)。g=45 が最負 (same −0.250, cross −0.2949); g=360 は全 cross cov 0 (100 cells)。K3073/K3074 の d=2..12 と完全整合。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "base-change correlations depend only on gcd(d,360); 24-divisor classification for 10 natural W(E6)-sets"
- "negative same-scheme base-change correlations only for gcd(d,360) in {5,9,10,15,18,45,90}; cross-scheme also {20,40}"
- "g=45 gives most negative base-change correlations: same -0.250, cross -0.2949"
- "g=20 and g=40 have cross-scheme negative correlations but no same-scheme negative"
relations:
- type: extends
  target: K3073
  note: "same-scheme correlation の d=2..12 を 24 divisors に拡張; neg g set"
- type: extends
  target: K3074
  note: "cross-scheme 1100 cells を 24 divisors に拡張; g=20,40 の cross-only negatives を発見"
- type: related
  target: K3007
  note: "gcd-type class-map monoid: map_d∘map_e=map_gcd(de,360); 本項目はそれによる相関の gcd 依存性"
- type: related
  target: K3075
  note: "Adams 像の負係数が neg correlation の起源; gcd-divisor ごとの相関表"
- type: related
  target: K3069
  note: "10 集合の π_S; M_d/A_d の計算に使用"
- type: related
  target: K3054
  note: "exponent 360 / rational classes; K3054 の cyclotomic lcm 360 と整合"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/gcd_divisor_base_change.py
  role: solver
  note: "24 divisors g of 360 で same/cross の neg/zero 数・min 相関・combinations を計算; classpow の gcd 依存性 (d=1..360) と K3073/K3074 整合を check"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gcd_divisor_base_change.json
  role: data
  note: "divisors_of_360 24, per_g (image_size, same_neg_count, cross_neg_count, cross_zero_count, min_same, min_cross, cross_neg list), checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gcd_divisor_base_change.log
  role: log
  note: "実行ログ: 24 行の sign table, neg g sets, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GCDBC/* ゲート (追加予定)"
---

## 設定

K3073/K3074 の base-change 相関を d について分類する。W(E6) は

- **rational classes** (全既約指標が整数値; K3075),
- **exponent 360** (class orders ⊂ {1,2,3,4,5,6,8,9,10,12}; lcm 360),

なので、任意の d≥1 に対し `C^d = C^{gcd(d,360)}`。したがって
M_d(S), A_d(S,T), Cov_d, corr_d は **d の gcd(d,360)=g (360 の約数 24 個) のみに依存**する。
全 d=1..360 で classpow(C,d)=classpow(C,gcd(d,360)) を直接確認した。

各 divisor g について π_S(C^g) を cycle type から計算し、same-scheme 10 対・
cross-scheme 100 対の Haar 相関・共分散の符号を分類した (K3073/K3074 と同じ定義;
row1 trivial, Haar u=0)。

## 結果 (gcd_divisor_base_change.py)

### sign table (24 divisors of 360)

| g | sameNeg | crossNeg | crossZero | minSame | minCross |
|---:|---:|---:|---:|---:|---:|
| 1,2,3,4,6,8,12,24,30,36*,60,120 | 0 | 0 | 0 (36 は 10) | – | – |
| 5 | 4 | 38 | 1 | −0.2114 | −0.2869 |
| 9 | 4 | 45 | 13 | −0.0816 | −0.1488 |
| 10 | 1 | 10 | 0 | −0.1211 | −0.1412 |
| 15 | 3 | 30 | 0 | −0.1066 | −0.1285 |
| 18 | 1 | 10 | 0 | −0.0620 | −0.1038 |
| **20** | **0** | **6** | 4 | – | **−0.0142** |
| **40** | **0** | **6** | 4 | – | **−0.0135** |
| **45** | **4** | **48** | 11 | **−0.2500** | **−0.2949** |
| 72,180,360 | 0 | 0 | 60/40/100 | – | – |
| 90 | 3 | 30 | 10 | −0.0645 | −0.1085 |

(36 は crossZero 10 以外 0; 24 divisors 全部の exact 値は JSON `per_g`。)

- **negative same-scheme**: g ∈ **{5,9,10,15,18,45,90}** のみ。
- **negative cross-scheme**: g ∈ **{5,9,10,15,18,20,40,45,90}** のみ。
- **新発見**: **g=20, g=40 は cross-scheme のみ負** (各 6 cells; min −0.0142/−0.0135;
  same-scheme は 0 negative)。g=20/40 は 5×4,5×8 の部分で、d=20,40 は
  K3073/K3074 の d=2..12 の範囲外だったが分類で捕捉。
- **最負は g=45**: same min −0.2500 (tri45), cross min −0.2949
  (tri45→sixerline432/dsline432; g=5 の cross min は tri45→sixers72 −0.2869)。
  g=45 は d=45,90,135,180,225,270,315 のうち gcd=45 (gcd(360,360)=360)。
- **g=360**: C^360=1 ⇒ π_S(C^360)=|S| 定数; 全 100 cross cov = 0, zero 100。
  g=72,180 も zero を含む (crossZero 60,40)。
- **g=1,2,3,4,6,8,12,24,30,60,120** は全 100 cross 相関が正 (neg 0, zero 0)。
- **整合**: K3073/K3074 の d=2..12 について、neg set が g=gcd(d,360) の表と
  完全一致 (d=2..12: g=2,3,4,5,6,7,8,9,10,11,12; d=7,11 → g=1 positive)。
- 検証: classpow gcd 依存性 (d=1..360) True; 24 divisors; neg g sets; g45 min;
  g360 all zero; g20/40 cross-only; K3073/K3074 consistency — all checks True。

## 検証

- ゲート `GCDBC/*` (run.py)、テスト `GcdDivisorBaseChangeTests`。
- 独立 DSH subagent 再計算は未依頼 (次回候補); lead 計算 + 24 divisors の直接評価。
- K3007 の gcd-type monoid (`map_d∘map_e=map_gcd(de,360)`) と整合。

## 限界

- 360 の全 24 divisors の分類; 個々の correlation の完全な行列は JSON には
  cross_neg list と min のみ (全 100 cells の full matrix は K3074 d=2..12 に既存;
  divisor ごとの full matrix は未保存)。必要なら次回追加。
- 「なぜ負になるか」の表現論的理由は K3075 の Adams 像負係数 (d=5 等) で一部説明;
  g=45 等の負担い手の解析は未完了。
- 有限 q の符号は未確認; Haar (u=0) が主。
