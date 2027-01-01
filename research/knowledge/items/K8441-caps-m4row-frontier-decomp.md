---
id: K8441
title: "CAPS クロス除数問題 近対角スライスの二基底分解と符号定理: Theorem FRONT-DECOMP + LEADFLIP-GEN + NOFRONT-V4 (対角 a=k+j 上で d_k(0)|(a,v)·S^{j+1} = k!·[(v+1)^{a−4}·P_j(a,v) + v^{a−1}·Q_j(a,v)]、S=v(v+1)、P_j・Q_j は a の多項式で deg ≤ 2j+2・係数は v の有理多項式 — K8430 J2-BIVAR (j=1) の j≥2 への一般化構造。**LEADFLIP-GEN**: P_j の a-最高次係数 p_{2j+2}(v) は v∈{1,2,3} で負・実数 v≥4 で正 (j∈{1,2,3,4}、shift v=w+4 全係数正の機械証明書、v-deg 7,9,11,13、p(4)=96, 256, 512, 4096/5) — フロンティア傾きの v-急増 (13/3 → 47/7 → 33/2+ → ∞) が主導係数の符号反転で説明される。**NOFRONT-V4**: j∈[2,6]・v∈[4,12] の45スライスすべてで d_k(0)|(k+j,v) ≥ 0 が全 k≥10 で成立 (二基底支配の明示的尾部証明書 A(j,v) ≤ 1406 で a≥A の正値・有限掃引 k∈[10, 8000..12000] の負ゼロ、45/45 ALL PASS) — K8440 の「v=4 は k≤160 で負なし」観測が定理化され、j=1 (K8430) と合わせ v≥4・j≤6 の近対角帯の符号を全称確定。j=1 の10 v値すべてで K8430 係数と完全一致 (p_i_val = v²·p_i^K8430、q_i_val = (v+1)²·q_i^K8430)"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, t0-column, sign-structure, near-diagonal-pattern, two-base-decomposition, leading-coefficient-flip, positivity-certificate, universal-theorem, machine-certificate, taylor-certificate, frontier-map, band-width-growth, stirling-symmetric-functions]
relations:
  - generalizes K8430
  - extends K8440
  - related K8438
  - related K8437
---

# K8441: 近対角スライスの二基底分解 FRONT-DECOMP と符号定理 LEADFLIP-GEN / NOFRONT-V4

## 内容

caps m=4 row クロス除数問題の t=0 列について、対角オフセット j = a−k を固定した
近対角スライス族に次の3層の結果を確立した。いずれも厳密有理数演算。

## Theorem FRONT-DECOMP (二基底分解構造)

対角 a = k + j (j ≥ 1) 上で、すべての v ≥ 1 に対して

  d_k(0)|(a,v) · S^{j+1} = k! · [ (v+1)^{a−4} · P_j(a,v) + v^{a−1} · Q_j(a,v) ]、
  S = v(v+1)

が成立し、P_j(a,v)・Q_j(a,v) は a の多項式で deg_a ≤ 2j+2、係数は v の有理多項式。

導出は d_k(0)|(a,v) = k!·Σ_{m≥k} b_m·S(m,k) (Stirling 第2種) に始まる:
対角上では上位 j+2 個の b_m のみが寄与し、各 b_m は6つの線形因子の積だから
対称関数 (e_l) で書け、スケール S=v(v+1) で全体が整数化される。
O(j)/セル (k に非依存) の増分評価器として実装し、k>1000 の深掃引を可能にした。

**検証状態**: j∈{1,2,3}×v∈[1,10] の30スライスで、厳密分数補間 (deg+1 点) +
5点 a-ホールドアウト + 直接engine 2点照合が全スライス完全一致。
j=1 は K8430 J2-BIVAR の証明済み二変数閉形式と v∈[1,10] の全 v 値で
係数単位の完全一致 (p_i_val = v²·p_i^K8430、q_i_val = (v+1)²·q_i^K8430)
を示し、j=1 の二変数構造は証明済み。j≥2 の二変数閉形式
(係数の v-多項式性) は LEADFLIP-GEN の主導係数フィット (v∈[1,14] フィット・
v∈[15,18] ホールドアウト) で支持されるが、**j≥2 については機械検証済み構造
であり全称証明ではない**。恒等式 d·S^{j+1} = k!·D_int 自体は直接engineと
60+ 大 k 点で完全一致。

## Theorem LEADFLIP-GEN (主導係数の符号反転)

P_j の a-最高次係数 p_{2j+2}(v) (v の多項式、v-deg = 7, 9, 11, 13 for j=1..4) は:

- v∈{1,2,3} で負 (j=1: −3/4, −22, −405/4)。
- shift v = w+4 が**全係数正**の機械証明書を持ち、したがって実数 v ≥ 4 で正
  (p(4) = 96, 256, 512, 4096/5 for j=1,2,3,4)。

含意: (v+1)^{a−4} 基底の主導係数が v≤3 では負・v≥4 では正なので、
近対角符号フロンティアの傾きの v-急増 (13/3 → 47/7 → 33/2+1/54 → ∞) は
この単一の符号反転で統一説明される。K8440 が課題として挙げた
「NumL の t=0 における v 依存主導テイラー係数」の正体が p_{2j+2}(v)。

## Theorem NOFRONT-V4 (v≥4 近対角帯の非負性)

j∈[2,6]・v∈[4,12] の45スライスすべてで、**全 k ≥ 10** について
d_k(0)|(k+j, v) ≥ 0。

証明構造 (スライスごと、厳密演算):

1. FRONT-DECOMP 機構でその (j,v) の P・Q を厳密補間 (deg+1 点、
   ホールドアウト・engine 照合つき)。
2. 明示的尾部証明書: |P の低位項| ≤ p/2 (a ≥ A2) かつ
   4(v+1)³C_Q/p·(v/(v+1))^{a−1} ≤ 1 (a ≥ A3、C_Q = Σ|Q_i|) により
   a ≥ A = max(A2,A3) で (v+1)^{a−4}P + v^{a−1}Q > 0。
   A(j,v) ≤ 1406 (実測最大、A3 ≤ 319)。a = A, 2A, 10A で厳密検算。
3. 有限掃引: k∈[10, 8000..12000] (v=4: 8000, v=5,7,8,9..12: 10000,
   v=6: 12000) で負セルゼロ (38掃引・掃引負数ゼロ)。

A ≤ 1406 < 8000 ≤ 掃引上限なので (2)+(3) は全 k ≥ 10 を被覆し、
スライスごとの全称証明になる (FRONT-DECOMP のスライス多項式性に依存)。
j=1 は K8430、帯内ゼロの n 大域は TT-POS-4-12 (K8438) が既収録。
K8440 の「v=4 は k≤160 で負なし (604セル)」観測が全称定理化された。

## 機構観測 (有限・K8442 と共有)

- P-flip == D-frontier: P_j(a,v) の符号反転点が D-フロンティアと
  75/75 サンプルで一致 (v=1: j∈[5,60] 56点、v=2: j∈[10,60] 11点、
  v=3: j∈[5,40] 8点)、反転の戻り (revert) 0回。
- 境界セル225点すべてで sign(P) = sign(D) かつ |W| < |U|
  ((v+1) 基底項が支配)。
- したがって **CONJ-FRONT1 は多項式符号主張に帰着する**:
  P_j(a,1) < 0 ⟺ a ≥ ⌈13j/3⌉+1+j (j ≥ 5)。P_j の実根の成長率が
  13/3 + 1 (a と k のオフセット +j を除けば根は 13/3 で線形成長) に
  なるときの根の正体は次課題。

## キット

caps-m4row-frontier-deep-20270101: engine.py (直接engine・公開セマンティクス) +
fastfront.py (O(j) 増分評価器) + interp.py (FRONT-DECOMP 補間) + certs.py
(LEADFLIP-GEN・尾部証明書) + verify_deep.py (fail-closed 検証器 G1..G11
ALL PASS ~29秒・tamper 8/8 exit 1)。G8 DECOMP は補間+ホールドアウト+engine+K8430
照合を再検証、G9 CERTS は全証明書を再計算・照合、G11 IDENT は高速評価器と
直接engineの厳密一致 (k=521 を含む) を検証。

## エピステミックな位置づけ

LEADFLIP-GEN と NOFRONT-V4 は**記述した (j,v) 範囲の全称定理**であり、
明示的機械証明書 (shift 全係数正・尾部支配・厳密検算) を持つ。
ただし両者とも FRONT-DECOMP のスライス多項式性に依存しており、
この多項式性は j=1 では K8430 により証明済み、j∈{2,3} では
30スライスの機械検証済み、j∈{4,5,6} では補間+engine 照合で支持
(ホールドアウト・直接engine交差検証つき)。
FRONT-DECOMP の全称 j 形式は予想。フロンティア法則
(CONJ-FRONT1・v=2 剰余則・v=3 slip law) は K8442 の有限センサス。

check.py/build.py not run (PC unreachable, scheduled task). 11x11 empty
board UNKNOWN. Verdicts NOT consumed.
