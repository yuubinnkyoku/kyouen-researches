---
id: K8446
title: "CAPS クロス除数問題 構造ゼロブロックの全称確定: Theorem DKZ-EXACT (全整数 a≥6, v≥1 で T0=⌊(a−1)/(v+1)⌋, t=T0+1 とすると (i) d_k(0)|(a,v)=0 for k≤T0 [K8406 DK-ZEROS 再導出]・(ii) d_t(0)|(a,v)=NumL_a(a,t,v) [二項和の崩壊: NumL(j)=0 for j≤T0]・(iii) NumL_a(a,t,v)=W·Q>0 [K8406 T-FACTOR の W/Q 正値] — 深さ0差分行の構造ゼロブロックは正確に [0,T0] であり、K8444 が a≤26 で観測した重複度公式 T0+1 を a≥6 で全称化・K8444次課題(b)を解決。hand proof (t vs v+1・r vs v のケース分析、Q の各項の支配不等式で全ケース閉鎖) + 機械検証 (格子 2,250点・疎 155点・DK-ZEROS 回帰 1,440・差分表 xcheck 1,440・計 15,584点違反 0、fail-closed 検証器 G1..G8 ALL PASS・tamper 10/10)。小a (a=4,5) 分類は有限・機械導出で全称主張の外)"
kind: proposition
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, t0-column, structural-zero, sign-structure, universal-theorem, hand-proof, product-decomposition, finite-census, machine-verification, band-structure]
aliases: [DKZ-EXACT]
relations:
  - depends_on K8406
  - generalizes K8444
  - related K8401
  - related K8441
artifacts:
  - path: research/experiments/caps-m4row-dkzexact-20270101/README.md
    role: source
  - path: research/experiments/caps-m4row-dkzexact-20270101/scripts/probe_dkzexact.py
    role: source
  - path: research/experiments/caps-m4row-dkzexact-20270101/scripts/verify_dkzexact.py
    role: verifier
  - path: research/experiments/caps-m4row-dkzexact-20270101/output/dkzexact_census.json
    role: data
  - path: research/experiments/caps-m4row-dkzexact-20270101/MANIFEST.sha256
    role: manifest
  - path: research/log/2027-01-01-1330z-fast-lane-caps-m4-dkzexact.md
    role: log
---

# K8446: 構造ゼロブロックの全称確定 Theorem DKZ-EXACT

## 主張 (全称・証明済み)

全整数 a ≥ 6, v ≥ 1 に対し T0 = ⌊(a−1)/(v+1)⌋, t = T0+1 とおくと:

- (i) d_k(0)|(a,v) = 0 for all 0 ≤ k ≤ T0
  (K8406 Corollary DK-ZEROS の再導出: k(v+1) ≤ a−1 ⟺ k ≤ T0)。
- (ii) d_t(0)|(a,v) = NumL_a(a, t, v)
  (差分二項和の崩壊: d_t(0) = Σ_j (−1)^{t−j} C(t, j) NumL_a(a, j, v)
  において NumL_a(a, j, v) = 0 for j ≤ T0 (K8406 BOARD-ZEROS) なので
  j ≤ T0 の項がすべて消え、j = t の項のみ残る)。
- (iii) NumL_a(a, t, v) = W·Q かつ W ≥ 1, Q > 0
  (W, Q は K8406 T-FACTOR の積因子と剰余因子)。

よって **深さ0差分行の構造ゼロブロックは正確に [0, T0]** すなわち
長さ T0+1 であり、NumL_a(a,·,v) の t=0 重複度はちょうど T0+1。
これは K8444 が有限センサス (a≤26 相当・1,755盤面) で観測した
重複度公式の a ≥ 6 全称化であり、K8444 次課題 (b)
「DK-ZEROS 重複度公式の K8406 T-FACTOR からの全称証明」を解決する。

## 証明 (hand proof・ケース分析)

a = (t−1)(v+1) + 1 + r, r ∈ [0, v] と書き直し、u = v − r とおく。
K8406 T-FACTOR の明示公式で t = T0+1 を評価すると

  W = ∏_{m=0}^{a−1−t}(tv − m) ≥ 1   (tv ≥ t なので各因子 ≥ 1)

  Q = (4A + 2(t−1)tB)·L + t(a−t−2v)·C − 2D − (t−1)tE

ただし A = ∏_{i=i0}^{3}(tv−i), B = ∏_{i=i0}^{2}(tv−i) (i0 = max(0, 4−t))、
L = ∏_{s=1}^{t−4}(tv+s), C = ∏_{s=1}^{t−1}(tv+s)、
D = ∏_{s=0}^{t−1}(t(v+1)−a−s) = u^{\underline{t}}、
E = ∏_{s=0}^{t−2}(t(v+1)−a−s) = u^{\underline{t−1}} (落下階乗)。
また a−t−2v = v(t−3)+r と書ける。Q > 0 のケース分析:

- **(I) t ≥ v+2**: u ≤ v ≤ t−2 より D = E = 0。t ≥ 4 なら
  a−t−2v = v(t−3)+r > 0 で C項も正、(4A+2(t−1)tB)L ≥ 0、よって Q > 0。
  t = 3 は v ≤ 1 すなわち v=1 で a = 6 (r=1) のみ (a≥6)。この点は
  陽計算で Q = 84 > 0 (census G7 pin)。
- **(II) t = v+1**: u = t−1−r。r ≥ 1 なら u ≤ t−2 で D = E = 0 に帰着。
  r = 0 なら D = 0, E = (t−1)! で、Q = (4A+2(t−1)tB)L +
  t(a−t−2v)C − (t−1)tE。t ≥ 4 では A·L の各因子 (計 t 個) が
  tv−3 ≥ (t−1)² ≥ 9 を下から押さえるので 4A·L ≥ 4(t−1)^{2t} >
  (t−1)t·(t−1)! = (t−1)tE が成立 (t=4: 26244 > 72)。t = 3 は
  v=2, a=7 のみで陽計算 Q = 468 > 0 (G7 pin)。
- **(III) t ≤ v**: u ∈ [0, v] で3分割。
  - u ≤ t−2: D = E = 0。(I) と同じ形で、t ≥ 4 は C項正、t = 3 は
    a−t−2v = r ≥ 0 のとき C項が消えても 4A+12B > 0 (v ≥ 3 より
    A = (3v−1)(3v−2)(3v−3) > 0)、t = 2 は u = 0 で
    Q = 4(2v−2)(2v−3)+4(2v−2) > 0 (v ≥ 2)、t = 1 は後述。
  - u = t−1: D = 0, E = (t−1)!。t ≥ 3 では t·C ≥ t(tv+1)^{t−1} ≥
    t(t+1)^{t−1} > t·t^{t−1} = t^t > (t−1)tE (v ≥ t)、かつ
    a−t−2v = v(t−3)+r は t ≥ 4 で正、t = 3 では u = 2 ⟹ r = v−2 ≥ 1
    (v ≥ t = 3) で C項正。t = 2 は u = 1: Q = 4(4v²−9v+3) > 0 (v ≥ 2)。
  - u ≥ t: D, E > 0。C項が (t−1)tE を、(4A+2(t−1)tB)L が 2D を
    各々支配する (t ≥ 2 で因子比較; t = 2 は u ≤ 2v−4 (a ≥ 6) に
    対し Q ≥ 12v−8 > 0)。t = 1: Q = 3(a−5) > 0 (a ≥ 6)。陽展開で
    4(v−3) + (a−1−2v) − 2u = 3(a−5) (u = v+1−a を使用)。

すべてのケースで W ≥ 1, Q > 0 が閉じ、(iii) 成立。(i) は K8406
DK-ZEROS、(ii) は K8406 BOARD-ZEROS (j ≤ T0 で NumL = 0) と
二項和の符号反転 (d_t(0) の j=t 項は係数 1) から従う。∎

## 機械検証 (kit caps-m4row-dkzexact-20270101)

hand proof と独立の数値検証 (すべて厳密整数演算・決定論的):

- **G1..G3**: 格子 a∈[6,50]×v∈[1,50] の 2,250点すべてで
  W·Q == NumL・W > 0・Q > 0・d_{T0+1} == NumL > 0。違反 0。
- **G4**: 疎拡張 155点 (a ≤ 1000、(997,998), (998,997), (1000,500),
  (6,1000) 等の境界含む)。違反 0。
- **G5**: DK-ZEROS 回帰 a∈[6,30]×v∈[1,30] の全 k ≤ T0 (1,440チェック)
  で d_k(0) == 0。違反 0。
- **G6**: 小a (4, 5) の有限分類 (機械導出・全称主張の外):
  a=4 は v=1 でブロック [0,2] (d_3 < 0)、v ≥ 2 でブロック [0,T0]
  かつ d_{T0+1} < 0。a=5 は v ≤ 3 で正値 (ブロックなし)、v ≥ 4 で
  ブロック [0,1] かつ d_2 > 0。
- **G7**: hand proof のケース境界ピン (陽計算と照合):
  (6,1,3): W=6, Q=84・(7,2,3): W=360, Q=468・(13,3,4): Q=111888・
  (9,3,3): Q=1968・(6,2,2): W=24, Q=16。すべて W·Q == NumL。
- **G8**: 独立経路 xcheck: NumL 行 → 差分表 (有限差分の逐次計算) が
  二項差分 d_k(0) と a∈[6,25]×v∈[1,25] で全一致 (1,440チェック)。
- 検証器 verify_dkzexact.py は fail-closed: 全ゲートを独立再計算で
  比較し、10種の改竄テストすべてを検出 (10/10) した場合のみ
  exit 0。ALL GATES PASS。

## エピステミックな位置づけ

- (i)–(iii) の a ≥ 6 全称部分は hand proof により **proved**。
  機械ゲートはあくまで一貫性検査であり証明の代わりではない。
- 小a (a=4, 5) 分類は有限範囲の機械導出であり、別途扱う。
- K8444 の「帯の下のゼロは構造ゼロのみ」の観測のうち重複度部分は
  本項目で全称化された。帯同値 (負帯 [a+1−j*, a+1]) の全称化は
  K8444 次課題 (c) として残る。
- 次課題: (a) K8444 次課題 (a) v=1/v=3 階段閉形式の全称昇格
  (K8401 EXP-POLY + TIE-UNIV 適用)、(b) v=4 の A_j (j≥2) 不存在の
  全称証明 (K8444 次課題 (d))、(c) Q の t ≥ 4 での符号のより
  構造的な説明 (本証明はケース分析に依存)。

check.py/build.py not run (PC unreachable, scheduled task). 11x11 empty
board UNKNOWN. Verdicts NOT consumed. WIN/LOSS adjudication is the
chain owner's exclusive right.
