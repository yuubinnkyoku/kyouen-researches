---
id: K2279
title: "s0放物線モーメント曲線 μ₉ 完全決定（d=2..100・10098レジッド）と完全値模型・3無限族 GA/GC/GB"
kind: proposition
status: computed
topics: [s0-parabola-moment-curve, mu-spectrum, multi-exchange, value-model]
aliases: [mu9-complete-determination, GA-GC-GB-families]
relations:
  - type: depends_on
    target: K2274
    note: "μ₈ 完全模型（Ê∪F_pub∪F_W2∪F_W3∪μ₈spor）と μ₈ 表を交叉検証と模型の下部構造として使用"
  - type: depends_on
    target: K2269
    note: "鏡映三角分解 Ê = T(k)∪T(2d−k)∪A（全称）により m≥5 の模型を T-merge に帰着"
  - type: depends_on
    target: K2266
    note: "単一交換分類（Type A/B/C）と parametric Ê 列挙"
  - type: depends_on
    target: K2267
    note: "F_pub 族（F_m4/F_m6/F_U1/F_U2/F_V1/F_V2/F_V3+sporadic6）の定義"
  - type: extends
    target: K2263
    note: "shallow 予想の j=9 拡張: 全10098レジッドで depth7==depth8"
  - type: generalizes
    target: K2274
    note: "μ₈ の F_X4/F_X5/F_X6/F_X7/F_X8/F_kd9 的散発族が GA/GC/GB の3無限族に統一され、μ₉ 模型が μ₈ 模型の上位層として構成"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-mu9-1430z-20261213
    role: experiment-kit
    note: "μ₉ 走査器・最終検証スイート・完全データ10098行・MANIFEST-sha256"
  - path: research/experiments/parabola-ddim-moment-curve-s0-mu9-1430z-20261213/output/mu9_table.tsv
    role: data
    note: "μ₉ 完全表 d=2..100・10098レジッド（データ正本・μ₈列/depth7/depth6/shallowつき）"
  - path: research/experiments/parabola-ddim-moment-curve-s0-mu9-1430z-20261213/scripts/mu9_final_check.py
    role: verifier
    note: "検査 F0..F9（模型10098/10098・多項式恒等式・A補題・非干渉・小d網羅列挙）"
---

# μ₉ 完全決定と完全値模型

放物線 s₀ モーメント曲線（d 次元・2d 個の相異整数座標・和 s₀=(d−k) mod 2d）の
ノルムスペクトル増分 μ₉（μ₉−μ₁ = 第8最小増分 = 第9 distinct ノルムのギャップ）を
d=2..100・全10098レジッドで完全決定し、値模型で完全に特徴づけた。

## 命題（有限厳密計算・d=2..100）

**P1（完全表）**: μ₉(d,k) を全 (d,k)（2≤d≤100, 0≤k≤2d−1）で確定。
手法は層別BFS depth-8 cap + 段階的深化（depth-t 閉包の第9 distinct は常に妥当上界）。
μ₈ 列は K2274 と 10098/10098 一致、公開 d≤15 表と 238/238 一致、
d=2..4 は網羅列挙（all_sets_norm_le）による独立検証 18/18。

**P2（完全値模型）**: 各レジッドで
μ₉ = 第8最小 of Ê(d,k) ∪ F_pub ∪ {F_W2, F_W3} ∪ μ₈spor ∪ {GA_m, GC_m, GB_m} ∪ μ₉spor
（m = min(k,2d−k)）。10098/10098 で検証。全構成値は真スペクトル値（構成の妥当性検証）
なので、P2 は「モデル∩[1,μ₉] = 真スペクトル∩[1,μ₉]」（下側完全・過剰なし）を含意。
μ₉spor は5つの明示的集合: (2,2):32 / (4,0):52 / (4,1):38・鏡映(4,7):38 / (6,6):42。

**P3（非干渉）**: 同じプールの第7最小 = μ₈ が 10098/10098
（GA/GB/GC 追加で μ₂..μ₈ の既存模型は不変）。

## 命題（全称・証明つき）

**T1（3無限族）**: 正準レジッド k（k≤d）に対し、window-minus-holes 構成
  GA_k: [−d−1,d+1]\{−d+1, −d+k−1, d}（3≤k≤d）, inc = 4d+2k
  GC_k: [−d−2,d+1]\{−d−1, −d, −d+k−1, d}（2≤k≤d）, inc = 4d+2k+4
  GB_k: [−d−2,d]\{−d, −d+1, −d+k−4}（6≤k≤d）, inc = 8k−12（d非依存）
は |X|=2d・相異・和=s₀(k) を満たし inc は閉形式どおり。
証明: 各固定 k で inc は d の高々3次多項式（Faulhaber 展開）。
Fraction 係数比較で恒等式 inc−閉形式 ≡ 0 を厳密確認（k=0..60）+ 数値検証
（k≤60, d≤200, 29100構成）。既存の散発族は
F_V2=GA₃, F_m4=GA₄, F_X5=GA₅, F_X6=GA₆ / F_V1=GC₂, F_V3=GC₃, F_X4=GC₄, F_kd9=GC_d /
F_X7=GB₇, F_X8=GB₈ として統一される。kd 分支では GA_d=6d=μ₈(kd), GC_d=6d+4=μ₉(kd)。

**T2（A補題）**: k≥1 のとき Type-A 単一交換値 ∩ [1,8d) = {4d+2}。
証明: inc = 2p(2d−a−b+p), p ≥ max(a+1,b+1)。p≥2 なら a+b≤2p−2 より
inc ≥ 2p(2d−p+2) ≥ min{f(2),f(2d)} = 8d。p=1 は a=b=0 を強制し inc=4d+2。
d=2..30 全 k≥1 で機械確認。

**T3（τ₈階段）**: T(m)={2sr: s<r≤m, s+r>m} の第8最小 τ₈(m) は
m=6:60, 7:48, 8:56, 9:60, 10:64, 11:70, 12:84, **m≥13: 8m−16**。
証明（m≥13）: T(m) の [1,8m−16) の値は (s,m+1−s) 型に限られ
{2m, 4m−4, 4m, 6m−12, 6m−6, 6m, 8m−24} の7値（s≥5 は 2s(m−s+1)≥10m−40≥8m−16、
衝突は m∈{3,6,8,12} のみ）。よって第8最小 = 8m−16。

## 命題（d=2..100 で検証・構造は全称）

**P4（領域条件）**: m≥6, m<d に対し
μ₉(d,m) = τ₈(m) ⟺ [T(2d−m)∩[1,τ₈) ⊆ T(m)] ∧ [4d+2 ≥ τ₈ ∨ 4d+2 ∈ T(m)]
∧ [GA_m, GC_m, GB_m, F_m6 の各値は ≥ τ₈ ∨ ∈ T(m)]。
双方向で3158レジッド検証。

**P5（安定化）**: 各固定 m≥6 で μ₉(d,m) は d について最終的に一定:
m=7: 44 (=GB₇, d≥14), m=8: 52 (=GB₈, d≥16), m=6: 60 (d≥18), m=9: 60 (d≥20),
m=10: 64 (d≥19), m=11: 70 (d≥22), m=12: 84 (d≥26), m=13..41: 8m−16 (d≥⌈2.5m−4⌉)。
m=7,8 は τ₈ でなく GB_m = 8m−12 に安定化する点が μ₈ 側（K2276 の定理R）と異なる。
系: m≥13, d ≥ 2.5m−4 ⟹ μ₉ = 8m−16（T(2d−m) の最小値 4d−2m ≥ 8m−16 による。
d≤100 で全称検証）。

**P6（中間レジスタ (2m,m)）**: μ₉(2m,m) = 8m−16 (m≥13)。
例外 m≤12: 32,36,48,50,50,44,52,60,64,70,84
（m=5:GA₅, m=6:4d+2, m≥7:GB_m/τ₈ で構造説明）。

**P7（shallow j=9）**: 全10098レジッドで depth-7 閉包の第9 distinct == μ₉
（K2263 の j=9 への拡張・d≤100）。

**P8（分支閉形式）**: k0: 12d+6 (d≥8; 例外 2,3,4,5,7) / m1: 8d+8 (d≥5; 例外 2,3,4,6) /
m2: 8d (d≥4; 例外 3,5) / m3: 8d−16 (d≥9; 例外 4..8) / m4: 4d+12=GC₄ (d≥9; 例外 4,5,8) /
kd: 6d+4=GC_d (d≥12, d≠13; d=13:80, d≤11 は目録化)。

## 現在の根拠と限界

- P1..P8 の有限部分は d=2..100 の機械検証（キット F0..F9 全PASS・
  MANIFEST-sha256 つき）。d>100 への外挿は主張しない。
- T1..T3 は全称（T1 は固定 k の d 多項式としての恒等式検証、T2/T3 は紙証明+機械確認）。
- d>100 で模型が破れるとすれば「μ₉ 以下の未知 multi-exchange 族」のみ（K2274 と同構造）。
  次の自然な課題: (a) d=101..150 程度の延伸で模型の d>100 検証、
  (b) GA/GC/GB の一般化（window 端と hole オフセットの2パラメータ系）の全系分類、
  (c) μ₁₀ への同じ手法の適用（τ₉ 階段は m≥13 で 8m−16 の次は何か）。
