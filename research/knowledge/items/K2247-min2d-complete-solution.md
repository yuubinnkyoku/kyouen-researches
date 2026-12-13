---
id: K2247
title: "G_d(0,min+2d) の完全解（全 d≥2・全称証明）: 禁止集合はちょうど A,B（K2245）であり、n≥d+1 の飽和 safe 集合は board∖D で valid D は A∩B のシングルトン（2d−3 個）と (A∖B)×(B∖A) のペア（9 個）にちょうど一致 ⟹ D∞=2・d∞=1・s(n)=2n+1 (n≤d) / 2n−1 (n≥d+1)・K(n)=2n+1 (n≤d) / 2n (n≥d+1)・真の安定化長は両側ともちょうど d+1。A∖B={−(d+1),1,d}・B∖A={−d,−1,d+1}・|A∩B|=2d−3。スロット論法（各 q∈D は witness 一意性から A-alone または B-alone・各スロット高々1点・両スロット占拠は |D|=1 を強制）で |D|≤2"
kind: proposition
status: proved
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-0800z-20261213/
topics: [geometry, maximal-safe, parabola, d-dimensional, stabilization-length, counting-bounds]
aliases:
- complete solution of the second-minimal-norm game G_d(0,min+2d) for all d>=2: exactly two forbidden sets A,B (K2245); for n>=d+1 the saturated safe sets are exactly board\D with D a singleton {q}, q in A∩B (2d-3 of them), or a pair {x,y} in (A\B)x(B\A) (9 of them)
- hence D_inf=2 and d_inf=1 for all d>=2; s(n)=2n+1 for n<=d and 2n-1 for n>=d+1; K(n)=2n+1 for n<=d and 2n for n>=d+1; the true stabilization length is exactly d+1 on both the s and K sides
- structural identities for all d>=2: A\B={-(d+1),1,d}, B\A={-d,-1,d+1}, |A∩B|=2d-3
- slot argument: every q in a valid D is A-alone (D∩A={q}) or B-alone (D∩B={q}) because the only witness of q in A\B is A\{q}; at most one A-alone and one B-alone point, and a point occupying both slots forces |D|=1, so |D|<=2
relations:
- type: extends
  target: K2245
  note: "第2最小ノルム定理（禁止集合=ちょうどA,B）をゲームの完全解へ昇格。K2245 が残した次回候補「G_d(0,min+2d) の D∞ の一般 d 決定」を閉じ、d∞（K側）も同時に確定"
- type: related
  target: K2240
  note: "骨格定理の具体ゲームへの全適用例。s(n)=2n+1−D∞（最小飽和側）に加え双対 K(n)=2n+1−d∞（最大safe側）も同じ骨格対応（飽和safe集合↔valid D）から出る"
- type: related
  target: K2241
  note: "d=3（c=34・D∞=2・s=2n−1 for n≥4）と d=4（c=68）の走査値が本定理の一般式と一致"
- type: related
  target: K2243
  note: "d=4 の c=68（min+2d=68）が本定理の対象。K2243 の走査で禁止2組・D∞=2 と出ている値の全称化"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-0800z-20261213/scripts/min2d_complete_theorem.py
  role: verifier
  note: "V1–V5（d=2..7）: 禁止集合全数列挙・構造恒等式 d=2..30・census 全数列挙 n∈{d−1..d+2}・独立 valid-D 列挙・個数検証 ALL PASS"
- path: research/experiments/parabola-ddim-moment-curve-0800z-20261213/output/min2d_theorem_check.log
  role: data
  note: "V1–V5 ログ（fails=0 ALL PASS）"
- path: research/experiments/parabola-ddim-moment-curve-0800z-20261213/output/naive_xcheck.log
  role: data
  note: "枝刈り列挙 vs naive 全数列挙の交叉（不一致0）"
---

## 命題・範囲

固定ノルムゲーム G_d(s₀,c)（盤面 B_n={−n..n}・禁止 = Σt=s₀ ∧ Σt²=c なる 2d 点組・
s(n)=飽和 safe 集合の最小サイズ・K(n)=safe 集合の最大サイズ）のうち
s₀=0・c=min+2d（min=d(d+1)(2d+1)/3・K2244）のゲームを**全 d≥2** で完全に解く。

minset={±1,…,±d}・A=minset∖{−d,−1}∪{−(d+1),0}・B=minset∖{1,d}∪{0,d+1}（K2245）。

## 結果

1. 禁止集合はちょうど A, B の2組（K2245・全 d≥2）。
2. A∖B={−(d+1),1,d}・B∖A={−d,−1,d+1}・|A∩B|=2d−3（全 d≥2）。
3. n≤d: 盤面に禁止配置が入らないため飽和 safe 集合は盤面全体のみ。
   **s(n)=K(n)=2n+1**。
4. n≥d+1: 飽和 safe 集合はちょうど board∖D（D は valid）で、valid D は
   **{ {q} : q∈A∩B }（2d−3 個）と { {x,y} : x∈A∖B, y∈B∖A }（9 個）**。
   よって **D∞=2・d∞=1**（全 d≥2）で
   **s(n)=2n−1・K(n)=2n（n≥d+1）**。真の安定化長は両側ともちょうど d+1。

## 証明

n≥d+1 とする。飽和 safe 集合 S と D=board∖S は一対一で、
(a) 全禁止 F が D と交わる（safety）(b) 各 q∈D に証人 τ_q ⊆ board∖D（saturation）
に対応する（K2240 骨格対応・閾値不要の直接版）。

(b) から各 q∈D はある禁止集合に属す（τ∪{q} が禁止）ので q∈A∪B。
q∈A∖B の場合、q を含む禁止集合は A のみなので証人は A∖{q} に確定し、
(A∖{q})∩D=∅ ⟺ **D∩A={q}（A-alone）**。同様に q∈B∖A なら **B-alone**。
q∈A∩B なら A-alone または B-alone。

A-alone の点は高々1個（2点あれば D∩A が両方を含み矛盾）、B-alone も同様。
よって |D|≤2。また q が両スロットを占めれば D∩(A∪B)={q} なので D={q}。

- |D|=1: (a)より q∈A∩B。逆に任意の q∈A∩B は証人 A∖{q} を持ち valid。
- |D|=2: A-alone の x と B-alone の y。x の A-alone 性から y∉A、(a)の
  B 側から y∈B。よって x∈A∖B・y∈B∖A。逆に任意のそのような組は
  証人 A∖{x}, B∖{y}（y∉A・x∉B なので D を避ける）を持ち valid。

(a)は |D|≥1 で D∩A≠∅・D∩B≠∅ を要求し、上の分類で全て尽くされる。
n≤d では A,B とも盤面に入らない（A は −(d+1)、B は d+1 を含む）ので
禁止配置が盤内に存在せず、飽和は盤面全体のみ。∎

## 機械検証（d=2..7）

- V1: 禁止集合の枝刈り全数列挙（|t|≤⌊√c⌋）がちょうど {A,B}（naive 交叉つき）。
- V2: 構造恒等式（d=2..30）。
- V3: n∈{d−1,d,d+1,d+2} の各盤面で飽和 safe 集合を bitmask 全数列挙:
  n≤d は {2n+1:1}、n≥d+1 は {2n−1:9, 2n:2d−3} が定理予測と一致。
- V4: valid D の直接全列挙（census と独立系統）が V3 の補ヒストグラムと一致。
- V5: |D|=1 の個数 2d−3・|D|=2 の個数 9。
- ALL PASS（`output/min2d_theorem_check.log`・fails=0）。

## 現在の根拠と限界

- 本項は全称（紙証明+機械検証 d=2..7）。d≥8 は証明がカバー（機械検証外挿ではない）。
- K2245（禁止=ちょうどA,B）に依存する。s(n)/K(n) の定義は 0735z キットの
  慣例（s=最小飽和・K=最大safe）。
- 11×11 空盤・標準盤には無関係。verdicts 不消費。
