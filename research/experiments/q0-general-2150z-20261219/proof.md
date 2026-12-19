# q0 族の box の全称閉形式と順位 (fast lane s11, 2150z)

K2683 (s ∈ {2,4} の 3 分類・q0 族閉形式) と同日 addendum
(s=4 ep<0: box_q0 = cot2φ·D(T)) を**全偶数 s に一般化**する。
q0 族 {q0+, rung1 x 鏡像対, rung k x 鏡像対} の box が
4 種の閉形式のいずれかに落ちることを示し、その選択が
単一の位相 (cos Θ の符号, Θ = (s+4)φ/2) と ep 符号で完全決定されることを
証明する。さらに **q0 族は「勝者 (s=2, s=4 ep>0)」か
「第二値より厳密に上 (それ以外)」のどちらかであり、
どの偶数 s でも第二値にならない**ことを示す。

記号は K2680-K2683 と共通: t = A/B > 1 有理、φ = atan(B/A)、
s = round(π/(2φ)) 偶数、k = s/2+1、M = N^k、N = A²+B²、
ep = sφ − π/2、e = |ep|、f̃₁ = sin2φ−cos2φ、g̃₁ = sin2φ+cos2φ。

## 0. 主結果

**定理 QG [PROVED]** (§1-§4): δ := (s+2)φ − π/2 = ep + 2φ、
Θ := (s+4)φ/2 とおくと、q0 族の box は

| 領域 | (cosΘ, ep) | box_q0 |
|---|---|---|
| s=2 | (−, −) | M(f̃₁ + f̃_k) = 2Mcosφ(sin3φ−cos3φ) |
| s=4, ep>0 | (−, +) | M(f̃₁ + g̃₁) = 2Msin2φ |
| s=4 ep<0 ∪ s≥6 ep<0 | (+, −) | M(g̃_k + g̃₁) = M[(cosδ−sinδ)+(sin2φ+cos2φ)] |
| s≥6, ep>0 | (+, +) | M(g̃_k + f̃_k) = 2Mcosδ = 2Msin((s+2)φ) |

ただし f̃_k = cosδ+sinδ、g̃_k = cosδ−sinδ。
s=2・s=4 の行は K2683・addendum の既知結果と一致
(s=4 ep<0 行は addendum の cot2φ·D(T) と同一式)。
**新規は s≥6 の両行と、4 行が単一位相図で統一されること**。

**定理 RANK [PROVED]** (§5): 偶数 s ≥ 6 (両分岐) および s=4 ep<0 で
**box_q0 > minV** (厳密)。よって (minV 族の box ≥ D と合わせ)
q0 族はこれらの領域で決して勝者にならない。
K2682 の第二値法則 second = min{minV, F4box} [COMPUTED] と合わせると
**q0 族はどの偶数 s でも第二値達成集合に属さない**:
- s=2, s=4 ep>0: q0 族 = 勝者 (K2683)。
- s=4 ep<0: D(T) < second = minV < box_q0 (本書)。
- s≥6: D = D(T) (K2681) < second = min{minV, F4box} ≤ minV < box_q0 (本書 + K2682)。

## 1. 準備: rung 補題

rung_coords より rc[r] = (A−Bi)^{k+r}(A+Bi)^{k−r}。
(A±Bi) = √N·e^{±iφ} より

  rc[r] = N^{(k+r+k−r)/2} e^{i((k−r)−(k+r))φ} = M e^{−2irφ i}

(複素数 H_r + i·x_r として)。よって **H_r = Mcos2rφ、x_r = −Msin2rφ**。

## 2. q0 族の u 値集合 [PROVED]

q0 族 = {q0+ = (0,M), (x₁,H₁), (−x₁,H₁), (x_k,−H_k), (−x_k,−H_k)}
(idxOf 表記: {0, idxOf(0,1), idxOf(2,1), idxOf(1,k), idxOf(3,k)})。
u = x−y として §1 を代入すると:

  u 値多重集合 = M·{−1, −g̃₁, f̃₁, −f̃_k, g̃_k}

(q0+: −M、(x₁,H₁): −M(sin2φ+cos2φ)、(−x₁,H₁): M(sin2φ−cos2φ)、
(x_k,−H_k): −M(cosδ+sinδ)、(−x_k,−H_k): M(cosδ−sinδ))。
ここで 2kφ = (s+2)φ = π/2 + δ を使った
(sin2kφ = cosδ、cos2kφ = −sinδ)。

x 鏡映 (x,y)→(−x,y) は (u,v)→(−v,−u) を誘導し、q0+ は不動、
2 つの x 鏡像対は交換する (K2683 §「q0 族と反対角線対称」。
この議論は s に依らない)。よって v 値多重集合 = −u 値多重集合、
**v-span = u-span、box_q0 = M·(max u − min u)**。

## 3. 位相図 [PROVED]

**補題 P (比較恒等式)**: δ = 2φ + σe (σ = +1 for ep>0, −1 for ep<0) に対し

- g̃_k − f̃₁ = 2√2·cos(e/2)·cosΘ
- f̃_k − g̃₁ = 2σ√2·sin(e/2)·cosΘ

(積和公式による直接計算。2φ+σe/2 = Θ − π/4 を使用)。

**分岐範囲** (round(π/(2φ)) = s ⟺ φ ∈ (π/(2s+1), π/(2s−1)]):
- ep<0: φ ∈ (π/(2s+1), π/(2s)]、δ ∈ (3π/(4s+2), π/s]
- ep>0: φ ∈ (π/(2s), π/(2s−1)]、δ ∈ (π/s, 5π/(4s−2)]

**Θ の符号** (cosΘ の符号が全構造を決める):
- s=2: Θ = 3φ ∈ (3π/5, 3π/4] ⟹ cosΘ < 0
- s=4: Θ = 4φ ∈ (4π/9, 4π/7]、π/2 (φ = π/8 = ep=0) を跨ぐ
- s≥6: Θ ≤ (s+4)π/(2(2s+1)) < π/2 (⟺ 2(s+4) < 4s+2 ⟺ s > 3) ⟹ cosΘ > 0

**max u の決定** (補題 P 第一式、cos(e/2) > 0):
- cosΘ < 0 ⟹ g̃_k < f̃₁: max = f̃₁ (s=2 で f̃₁ ∈ (0.219, 1] > 0、
  s=4 ep>0 で f̃₁ ∈ (0, 0.159] > 0 ≥ g̃_k)。
- cosΘ > 0 ⟹ g̃_k > f̃₁: s=4 ep<0 と s≥6 では f̃₁ ≤ 0 (2φ ≤ π/4)、
  g̃_k = cosδ−sinδ > 0 (δ < π/4) ⟹ max = g̃_k。
  (s≥6 ep>0 は δ ≤ 5π/(4s−2) ≤ 5π/22 < π/4、ep<0 は δ ≤ π/s ≤ π/6。)

**min u の決定** (min = −max{g̃₁, f̃_k}、g̃₁ > 1 > −g̃₁·(−1)·... は常に最候補):
補題 P 第二式より:
- s=2 (ep<0, cosΘ<0): f̃_k > g̃₁ ⟹ min = −f̃_k
  (K2683 の恒等式 (s₄−c₄)−g̃₁ = −2cos3φ(cosφ−sinφ) と同値:
  −2√2 sin(e/2)cos3φ = −2cos3φ·(cosφ−sinφ) ∵ sin(e/2) = sin(π/4−φ))。
- s=4 ep>0 (cosΘ<0, σ=+1): f̃_k < g̃₁ ⟹ min = −g̃₁
- s=4 ep<0 ∪ s≥6 ep<0 (cosΘ>0, σ=−1): f̃_k < g̃₁ ⟹ min = −g̃₁
- s≥6 ep>0 (cosΘ>0, σ=+1): f̃_k > g̃₁ ⟹ min = −f̃_k

**交叉点の位置**: cosΘ = 0 ⟺ φ = π/(s+4)。
s=4 では π/8 = ep=0 点そのもの、s≥6 では π/(s+4) ≥ π/(2s−1)
(分岐の上端より上、等号なし) で分岐内に交叉はない。
すなわち **min-u のスイッチ (−g̃₁ ↔ −f̃_k) は s=4 → s=6 の境界で
ちょうど 1 回起きる**。これが SHARP-core の s≥6 境界 (K2681) の
q0 族側からの機構である。

## 4. 閉形式 [PROVED]

§2-§3 の max/min を u-span に代入:

1. **s=2**: f̃₁ + f̃_k = (sin2φ−cos2φ)+(sin4φ−cos4φ) = 2cosφ(sin3φ−cos3φ)
   (積和公式 2cosφsin3φ = sin4φ+sin2φ、2cosφcos3φ = cos4φ+cos2φ)。
   整数式: 2A·N^{k−2}(A+B)(2AB−(A−B)²) (K2683 と同一)。
2. **s=4 ep>0**: f̃₁ + g̃₁ = 2sin2φ。整数式: 4AB·N^{k−1} (K2683)。
3. **ep<0 (s=4 ∪ s≥6)**: g̃_k + g̃₁ = (cosδ−sinδ)+(sin2φ+cos2φ)。
   整数式: [Re+Im]((A+Bi)^{s+2}) + N^{k−1}(A²−B²+2AB)
   (∵ M·sin((s+2)φ) = Im((A+Bi)^{s+2})·N^{k−(s+2)/2}、k = (s+2)/2)。
   s=4 では 2Mcos2φ(sin4φ+cos4φ) = cot2φ·D(T) (addendum と同一)。
4. **s≥6 ep>0**: g̃_k + f̃_k = 2cosδ = 2sin((s+2)φ)。
   整数式: **2·Im((A+Bi)^{s+2})**。
   (K2681 §7.1 C0 の候補 {q0,A1,D1,A4,D4} の u-span 下界
   f̃₄+g̃₄ = 2cos(2φ+e) = 2cosδ と一致。本書はこれが全 s≥6 で
   box の正確値であること、および (A4,D4) 対が max/min を
   ちょうど達成することを確定する。)

## 5. 順位定理 [PROVED]

minV (K2679 LAW、K2682 §1): ep>0 で 2Msin(2φ+e) = 2Msinδ、
ep<0 で 2Mcos((s−2)φ)。

**(a) s≥6 ep>0**: box = 2Mcosδ、minV = 2Msinδ。
δ ≤ 5π/(4s−2) ≤ 5π/22 < π/4 (s≥6) より cosδ > sinδ。
∴ **box_q0 > minV**。

**(b) s≥6 ep<0**: box/M = (cosδ−sinδ) + g̃₁。
δ ≤ π/s ≤ π/6、cos−sin は (0, π/2) で減少より
cosδ−sinδ ≥ cos(π/s)−sin(π/s) ≥ cos(π/6)−sin(π/6) = (√3−1)/2。
2φ ∈ (2π/(2s+1), π/s] ⊂ (0, π/4) より g̃₁ = sin2φ+cos2φ > 1。
∴ box/M > (√3−1)/2 + 1 > 1.366 (c1, c4: 1.732² < 3)。
一方 minV/M = 2cos((s−2)φ) < 2cos((s−2)π/(2s+1)):
- s=6: < 2cos(4π/13) < 1.14 (c3: 交項級数上界と π の収束分数
  333/106 < π < 22/7 で 4π/13 ∈ (666/689, 88/91)、
  cos x < 1−x²/2+x⁴/24 < 0.57)。
- s≥8: (s−2)/(2s+1) > 1/3 (c5) より < 2cos(π/3) = 1。
∴ **box_q0 > minV** (1.366 > 1.14 > minV/M、1.366 > 1 > minV/M)。

**(c) s=4 ep<0**: box = 2Mcos2φ(sin4φ+cos4φ)、minV = 2Mcos2φ。
4φ ∈ (4π/9, π/2) ⊂ (0, π/2) で sin4φ+cos4φ = √2sin(4φ+π/4) > 1。
∴ **box_q0 > minV**。addendum の box_q0 = cot2φ·D(T) > D(T) と合わせ
D(T) < minV = second (K2683 census) < box_q0。

**(d) 帰結**: minV はある 5 点集合の box なので minV ≥ D。
(a)(b)(c) より q0 族は s≥6 全域と s=4 ep<0 で D より厳密に上。
K2682 の second = min{minV, F4box} [COMPUTED 581 spot、本書 §6 で
拡張ドメイン再検証] と合わせ、second ≤ minV < box_q0。
**q0 族はどの偶数 s でも勝者 (s=2, s=4 ep>0) または第二値より上であり、
第二値達成集合に属することはない。**

## 6. 機械検証 [COMPUTED]

すべて BigInt 厳密、決定性 2 回バイト一致 (md5 記録)。

- **sweep** (outputs/q0-sweep.json): B≤60, A≤1200, gcd=1 の
  偶数 s∈[2,30] 全 10310 spot (s2 413 / s4p 374 / s4n 369 /
  s≥6 ep>0 4581 / s≥6 ep<0 4573)。
  - box5(q0 族) == 閉形式 (BigInt): **10310/10310**。
  - 順位: s≥6 で box > minV かつ box > F4 (両分岐全 spot)、
    s=4 ep<0 で box > minV、s=4 ep>0 で box = D < minV、
    s=2 で box > 形式的 minV = 2M: **10310/10310**。
  - s≥6 での最小マージン: box−minV = 65542、box−F4 = 155710 (絶対値)。
- **enum-small** (outputs/q0-enum-small.json): C(n,5) 完全列挙
  (s=6,8: B≤40 A≤400、s=10: B≤25 A≤250、gcd=1) 全 762 spot。
  - **D < second < box_q0: 762/762** (q0 族は第二値未満の値を取らない)。
  - **second = min{minV, F4}: 762/762** (K2682 法則の独立再検証・
    拡張ドメイン。s=6: 319、s=8: 316、s=10: 127)。
- **enum-big** (outputs/q0-enum-big.json): s=12 (8 spot), s=14 (8),
  s=16 (6) の完全列挙。D < second < box_q0・second = min{minV,F4}:
  **22/22**。
- **certify** (outputs/q0-certify.json): §5 の定数の厳密有理数検証
  (c1: 1.732²<3、c2: π 収束分数、c3: cos(4π/13)<0.57、c4: 1.14<1.366、
  c5: s≥8 で (s−2)/(2s+1)>1/3、c6: 5/(4s−2)<1/4)。**allOK**。

## 7. 既存成果との関係

- **K2683** (s∈{2,4} 3 分類・q0 族): 定理 QG の s=2・s=4 行はその
  一般化。q0 族の反対角線対称の議論を s 非依存として再使用。
- **addendum (ccc4207)** (s=4 ep<0 box = cot2φ·D(T)): 定理 QG の
  ep<0 行に包含。c3 項の box < minV ではなく **box > minV** が正しい
  順位 (4φ ∈ (4π/9, π/2) で sin4φ+cos4φ > 1。addendum は
  D(T) との比較のみを主張しており影響なし)。
- **K2681** (SHARP-core s≥6): s=6 ep>0 の C0 候補
  {q0,A1,D1,A4,D4} = q0 族、u-span 下界 2cos(2φ+e) = 2cosδ は
  定理 QG の s≥6 ep>0 行の正確値。本書は全 s≥6・両分岐へ一般化し、
  box の完全確定 (max/min 達成) と順位を与える。
- **K2682** (第二値法則): 定理 RANK は minV との比較で閉じる。
  enum で second = min{minV,F4} を 784 spot で独立再検証
  (K2682 の 581 spot より広い B≤40 A≤400 / B≤25 A≤250 ドメイン)。
- **K2680** (SHARP-core 本体・T±): D = D(T) (s≥6) が順位の左端。

## 8. 残課題

- box_q0 > F4 (s≥6) の証明 (sweep で 9154/9154 [COMPUTED]。
  s=6 ep>0 は cosδ ≥ cos(5π/22) ≈ 0.756 vs F4/M ≤ 0.732 で
  認証可能定数による証明が見えるが未実施)。
- Θ = (s+4)φ/2 の位相図の「T 族・F4 族・minV 族」への拡張
  (他の族も 1-2 角度で制御されるか)。
- 11×11 接続: q0 族 box の閉形式は D 側探索の追加枝刈り候補
  (box_q0 < 現行窓なら q0 族を窓に残す必要がある) として
  長期レーンに情報接続可能。

## 9. 制約 (慣例開示)

- repo checkout なし: check.py / build.py 未実施。
- PC 到達不可 (scheduled task)。GitHub は github_app コネクタ経由。
- 11×11 空盤 UNKNOWN 不変。verdicts 不消費。
- 手証明の形式検証 (Lean 等) は未実施。§5 の定数のみ機械認証済み。
