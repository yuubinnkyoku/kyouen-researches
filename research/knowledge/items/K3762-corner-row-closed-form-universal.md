---
id: K3762
title: 角行 (c=1) 完全閉形式の全称定理 — 任意の組成 X (s≥1) の角行 Row_1(X,y) = H(y+B(X)−1, X, y) は t = 2·max(X) − B(X) と σ = s mod 2 のみで決まる: t<0 なら全行 σ、t≥0 なら「1−σ を t 個、y=t で 2、以降 σ」。強帰納 (s 外側・y 内側) で証明。系として K3760 シャープネス予想 (C1)+(C2) が全称定理に昇格 (g(X) = σ/2/1−σ の閉形式も確定)
kind: theorem
status: proved
date: 2026-12-29
topics:
  - grundy
  - stabilization
  - diagonal-coordinates
  - all-compositions
  - closed-form
aliases:
  - corner row closed form
  - corner-row theorem
  - surplus t = 2n - B
  - sharpness theorem
relations:
  - type: proves
    target: K3760
    note: シャープネス予想 (C1) w0=B ⟺ 2n≥B と (C2) g≠σ ⟺ 2n≥B を本定理の系として全称証明。g(X) の精確値 (t<0: σ, t=0: 2, t≥1: 1−σ) と「非シャープなら角行全体が σ」「シャープなら y=0 が最初の失敗点」も確定
  - type: extends
    target: K3758
    note: K3758 は c≤0 帯 (w≥B) の全称安定化。本項は c=1 の角行を完全に閉形式化し、帯の直下 1 行まで支配を拡大
  - type: related
    target: K3759
    note: K3759 は全 c 行の y 方向最終安定化 (閾値 Y(X,c) は未解決のまま)。本項は c=1 では Y(X,1) = t+1 (t≥0) / 0 (t<0) であることを示す (K3759 の再帰的 bound と整合)
  - type: related
    target: K3757
    note: 塔スライス (n,1^m): t = n−2m なので「sharp ⟺ n≥2m」(K3757 X8 経験則) が本定理の系として全称証明される
artifacts:
  - research/experiments/corner-row-closedform-0745z-20261229/engine.py
  - research/experiments/corner-row-closedform-0745z-20261229/rowengine.py
  - research/experiments/corner-row-closedform-0745z-20261229/cornerform.py
  - research/experiments/corner-row-closedform-0745z-20261229/verify_corner_row.py
  - research/experiments/corner-row-closedform-0745z-20261229/NOTES.md
  - research/experiments/corner-row-closedform-0745z-20261229/output/verify_corner_row.txt
  - research/experiments/corner-row-closedform-0745z-20261229/MANIFEST-sha256
experiment: research/experiments/corner-row-closedform-0745z-20261229/
---

# K3762: 角行 (c=1) 完全閉形式の全称定理

**スコープ**: pinned engine model 447f639d のセマンティクス内の全称命題。
量化は**全組成 s≥1** (石数・部数・y に有限上界なし)。空組成は除外
(行は定数 0、(1) の除去子として基底ケースで処理)。
11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定理 (角行閉形式・全称)

組成 X (s 石・k 部)、B(X) = s+k−1、n = max(X)、σ = s mod 2、
**余剰 t = 2n − B(X)** とおく。角行 (対角座標 w = B−1、c = B−w = 1):

$$\mathrm{Row}_1(X, y) = H(y + B(X) - 1,\ X,\ y) \qquad (y \ge 0)$$

は次の P(t, σ, y) に等しい (**全 y ≥ 0**):

- t < 0 (非シャープ、2n < B): **行全体が σ**
- t ≥ 0 (シャープ): **y < t では 1−σ、y = t で 2、y > t では σ**

行の値は (t, σ) のみ (つまり (max, s, k) のみ) で決まる。

## 証明 (完全証明・kit NOTES.md に全文)

**補題 1 (c 不変性)**: 対角座標 c = B−w では全 engine 手が c を保存
(石子: w−1・B−1 / 除去: w−2・B−2・y+1 / トグル: w 不変・y−1)。
R = y+B−c = 0 のときだけ engine は 0 を返して分解しない。
導出再帰は生 engine と 3,783 セルで一致 (X1)。

**補題 2 (子のパラメータ)**: s≥2 では全パイル子は σ_c = 1−σ。
一意最大値を減らす石子は t_c = t−1、それ以外の石子 (非最大石 or
重複最大値の 1 本) は t_c = t+1、除去子は t_c = t+2 で y+1 評価
(δ = y−t 座標で 2 位置は δ=1)。

**補題 R (実現可能性)**: コンボ (dm, dp, r) 別の (t, σ) 実現領域を
完全特徴づけ (例: dm=0 コンボは t≤−1 しか実現不可、t=−1 は (n,n) と
1² のみで σ=0、t=−2 は dm=1 のみ、(1,0,0) は t≥2 のみ)。
s≤40 全 215,306 組成が領域内 (機械検証 R)。

**主帰納**: s に関する強帰納。基底 s∈{0,1} は直接計算 (X4)。
s≥2 では X を固定して y に関する内側帰納で行を確定。各セルの選択肢
集合は (σ, コンボ, δ) のみで決まり、被覆は次の 3 領域:

- **尾 T1 (δ≥3)**: 全パイル子の値は 1−σ (シャープ子は δ>d で尾部値
  σ_c、非シャープ子は定数 σ_c、除去子の 2 は δ=1)、トグルは内側帰納
  から 1^σ。選択肢 ⊆ {1−σ} 非空 → mex = σ。t≤−3 の全セルを含む。
- **尾 T2 (t≥2, δ≤−2)**: 全子シャープ、全パイル子は前置値
  1−σ_c = σ、トグルは 1^(1−σ) = σ → mex = 1−σ。
- **窓 W (δ∈[max(−t,−1), 2])**: t≥1 では全子シャープで選択肢は
  シフト不変の f 形に落ち、検査は (σ, コンボ, δ, トグル有無) の
  有限表 (G2: 38 ケース、実現可能コンボのみ、t≥1 全域を一挙に被覆)。
  t∈{−2,−1,0} は真の P で直接検査 (G1: 1,312 ケース)。

t≥1 は G2+T1+T2、t∈{0,−1,−2} は G1+T1、t≤−3 は T1 で全セル被覆。∎

## 系 (すべて全称・証明済み)

1. **K3760 (C2-exact)**: g(X) = Row_1(X,0) = σ (t<0) / 2 (t=0) / 1−σ (t≥1)。
   特に g(X) ≠ σ ⟺ 2n ≥ B(X)。g(X) ∈ {0,1,2,σ} で 3 は決して現れない
   (K3760 g-センサスの全称化)。
2. **K3760 (C1)**: w0(X) = B(X) ⟺ 2n ≥ B(X) — シャープネス予想が定理に
   昇格。d(X) = 0 ⟺ t ≥ 0、d(X) ≥ 1 ⟺ t < 0。非シャープなら角行全体が
   σ、シャープなら最初の失敗点は常に y=0 (K3760 の目撃者主張も証明)。
3. **K3757 X8 塔則の証明**: (n,1^m) は t = n−2m なので sharp ⟺ n ≥ 2m。
   2 パイル則 (n,b): t = n−b−1 なので sharp ⟺ n > b も系。
4. **K3759 の c=1 閾値**: Y(X,1) = t+1 (t≥0) / 0 (t<0) が閉形式で確定
   (K3759 X5 の単一パイル Y((n),1)=n+1 と整合: t=n)。

## 検証 (kit: research/experiments/corner-row-closedform-0745z-20261229/)

verify_corner_row.py 全層 PASS:
- X0 pin (git blob 447f639d byte-exact)。
- X1 導出再帰 vs 生 engine 3,783 セル BAD=0。
- X2 閉形式 vs 生 engine 7,859 セル (全組成 s≤12・y≤28) BAD=0。
- X3 閉形式 vs 導出再帰 97,356 セル (s≤18・y≤60) BAD=0。
- X4 基底 ()・(1) (y≤60) BAD=0。
- R 実現可能性 s≤40 全 215,306 組成 BAD=0。
- G1 帰納ステップ厳密グリッド 1,312 ケース BAD=0。
- G2 シフト形式グリッド (t≥1 全域) 38 ケース BAD=0。
- T1/T2 尾部 19,744 ケース BAD=0。
- X6 系センサス (g 閉形式 + シャープネス目撃者) 271 組成 BAD=0。
- X7 深部サンプル 43,240 セル BAD=0。
- TAMPER 4/4 検出。

## 未解決のまま (本項では主張しない)

t<0 の欠損 d(X) の精確値 (c≥2 の行)、d mod 4 ≠ 3 の経験則、一般の
閾値 Y(X,c) (c≥2)。本定理が確定するのは d(X)=0 の特徴づけと d≥1 の
境界 t<0 のみ。

## エピステミック定型

pinned engine model 447f639d 内の全称命題 (完全帰納証明・機械層は
基底・実現可能性・帰納ステップ・尾部の検証)。11×11 空盤は管轄外
(UNKNOWN 不変)。verdicts 不消費。全行 adoption-pending scratch。
WIN/LOSS 判定は chain-owner 専権。check.py / build.py 未実行
(PC 到達不可・scheduled task)。
