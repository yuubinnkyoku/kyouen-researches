---
id: K2945
title: "S6 類の特徴づけ: sixer (互いに素な 6 直線) を固定する類がちょうど S6 の 11 類。72 sixers・|W|=51840 の全数計算で 25 類の #fixed sixers を求めた (非 S6 は 0、S6 は 2–72 の一定値、恒等類のみ 72)。Σ_g #fix = 51840 = |G|"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- S6 classes are exactly the classes that fix a sixer
- fixed-sixer counts per W(E6) class (permutation character on the 72 sixers)
relations:
- type: supports
  target: K2593
  note: "S6 11 類 (orbits) のリストと sixer 固定による特徴づけが全数一致"
- type: related
  target: K2940
  note: "総括の一部: S6/非 S6 の区別の群論的特徴づけ"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/sixer_fixed_counts.py
  role: solver
  note: "72 sixers を列挙し、全 51840 元で trace (TraceOracle)・27直線 cycle type・#fixed sixers を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/sixer_fixed_counts.json
  role: data
  note: "25 類ごとの n, with_fixed_sixer, fixed_hist, is_s6_from_orbits, has_fixed_sixer"
---

## ことば

**sixer** = 互いに素な 6 本の直線の集合。72 個ある。sixer の stabiliser は S6 (位数 720)。
「S6 類」= S6 部分群の元の共役類 (11 類)。

## 計算

- `e6.lines()` / `meet_matrix()` から 72 sixers を全数列挙 (互いに素な 6 本の集合)。
- `e6.enumerate_group(e6.generators())` で W(E6) の全 51840 元を列挙。
- 各元について: trace (TraceOracle・NS 上の指標)、27 直線の cycle type、**固定 sixer の個数**。

## 結果 (25 類、全数)

- **`#fixed sixers > 0` ⟺ S6 類 (11)** が全数で成り立つ (model["orbits"] の S6 リストと一致)。
  非 S6 の 14 類はすべて 0。S6 類では類の全元が同じ固定数をもつ (置換指標)。
- 固定 sixer 数 (S6 類): 恒等 72; (2,2^12 1^3,t1) 2; (2,2^10 1^7,t3) 12; (2,2^8 1^11,t5) 30;
  (3,3^9,t1) 6; (3,3^6 1^9,t4) 12; (4,4^5 2^3 1,t1) 2; (4,4^4 2 1^7,t3) 4;
  (5,5^5 1^2,t2) 2; (6,6^4 3,t1) 2; (6,6 3^3 2^2 2 1^3,t2) 6。
- 合計 Σ_g #fix(g) = **51840 = |G|** (= 72 sixers × 720 = |G| の二重数え)。
- 固定 sixer をもつ元の数 = 17371。
- (order, cycle type, trace) が同じで S6/非 S6 に分かれる組 (例: (6,6^4 3) は t=1 [S6, 2 個] と
  t=−1, t=2 [非 S6, 0 個]) でも、#fixed sixers が 0 か否かで完全に分かれる。

## 意義

- 「S6 類」の定義 (sixer を固定する ⇔ S6 の共役部分群に入る) を全群 51840 元で検証し、
  6 点配置から得た 11 類のリスト (`K2593`) と完全一致させた。
- 25 類の "sixer 置換指標" (χ_72) の表が `output/sixer_fixed_counts.json` に入った。
- 非 S6 類の構成問題 (未解決) への足がかり: 非 S6 類は「どの sixer も固定しない」元である。

## 検証

- ゲート `SIXFIX/*`、テスト `SixerFixedTests`。
