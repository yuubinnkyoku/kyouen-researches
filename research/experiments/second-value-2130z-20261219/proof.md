# D の第 2 値の法則: second(D) = min{minV, F4box} と F4 族の閉形式・閾値 (fast lane s11, 2130z)

K2680 (1930z) が [OBSERVED] として記録した「D の第 2 値は
min{minV, g[p1] − f[s/2−2]} (F4 族)」観察を、s 偶数 >= 6 の
581 spot で全数検証し、F4 族の box の閉形式 (両 eps 分岐) を
手証明し、ep > 0 における閾値則 (e/φ > τ_s) を確定する。

判定ラベル: **[PROVED]** = 手証明 (本文)、**[COMPUTED]** = 有限範囲の
厳密計算、**[OBSERVED]** = 数値・運用記録。

## 0. 結果

記法は K2680/K2681 kit を踏襲: t = A/B > 1 有理、φ = atan(B/A)、
s = round(π/(2φ)) 偶数 >= 6、k = s/2+1、M = (A²+B²)^k、
p1 = s/2、{p2, p3} = {s/2±1} (β 昇順)、ep = sφ − π/2、e = |ep|、
β_r = dist(2rφ, π/2+πℤ)、f̃(β) = cosβ − sinβ、g̃(β) = cosβ + sinβ、
u = (x−y)/M、v = (x+y)/M、box = max(u-span, v-span)、
D = min box over C(n,5)、D(T) = M·Δ、minV = 2M sin(2φ+e)。
rF := s/2−2 (>= 1 for s >= 6)。

**F4 族**: 5 点集合
F4 = {X@rF, X@p1, X@p2, X@p3, Y@p1}
(X@r = (u,v) 値 (f̃_r, g̃_r) の点、Y@r = (g̃_r, f̃_r) の点、
すなわち K2680 の記述 {Pa@(s/2−2), Pa@p1, Pa@p2, Pa@p3, Pb@p1}。
σ (u↔v)・ν (鏡映) で 4 変形。model.js の idxOf 表記では
ep > 0 で {Pa@rF, Pa@p2, Pa@p1, Pb@p1, Pb@p3} (3+2 形)。
両表記は同族 (σν 像、§2)。)

**定理 A (第 2 値の法則) [COMPUTED]**: 581 spot
(有理 B <= 30, A <= 130, s ∈ {6,8,10,12,14,16} の 526 spot +
整数 t ∈ [4,120] の s 偶数 >= 6 全 60 spot、重複 5 を除く)
すべてで

  **second(D) = min{minV, F4box}**

(second(D) = box > D(T) を達成する最小 box 値、探索窓 box < 2·minV)。
達成集合は F4 のときちょうど 4 個 (σ/ν の 4 変形)、
minV のときちょうど 8 個 (minV 鏡像、K2679 nearmiss と同じ)。
581/581 で D = D(T)・minV > D も再確認。

**定理 B (F4 族の閉形式) [PROVED]**: s 偶数 >= 6 の family spot で

- **ep > 0**: F4box = M·2 sin2φ·g̃(2φ−e)
  (v-span。u-span = M·2sin2φ·f̃(2φ−e) < v-span。§3。K2680 記述と同一閉形式。)
- **ep < 0**: F4box = M·2 sin(3φ+e)·g̃(φ)
  (v-span。u-span = M·2sin(3φ+e)·f̃(φ) < v-span。§3。新規。)

**命題 C (ep < 0 で F4 は第 2 値にならない) [PROVED]**:
ep < 0 のとき F4box > minV (厳密)。§4。
(実際の第 2 値が minV であることは定理 A [COMPUTED] の一部。)

**定理 D (閾値則) [COMPUTED]**: ep > 0 のとき
F4box < minV ⟺ e/φ > τ_s であり、τ_s は分岐
φ ∈ (π/(2s), π/(2s−1)) 上の

  h(φ) = sin2φ·g̃(2φ−e) − sin(2φ+e),  e = sφ − π/2

の唯一の根 (e/φ 換算)。s = 6, 8 は根なし (h > 0 全分岐、
F4 は minV に勝てない)。s >= 10 で根が存在し、h は
200 点グリッドで単調減少 [COMPUTED]。581 spot 全行で
second = F4 ⟺ (ep > 0 かつ e/φ > τ_s) が成立 (crosscheck allOK)。
τ_s·s は s とともに増加し 2π へ近づく (s=200 で 6.1401、
1 次モデル τ_s ≈ [(s+π) − √((s+π)² − 8π)]/2 ~ 2π/(s+π)、§5)。

主結果表 (census 581 spot):

| 指標 | 値 |
|---|---|
| second = min{minV, F4box} | 581/581 |
| second = minV (達成 8 集合) | 533 |
| second = F4 (達成 4 集合 = σ/ν 4 変形) | 48 |
| F4box < minV | 48 (すべて ep > 0) |
| ep < 0 で F4box > minV | 280/280 (命題 C) |
| 閉形式 formulaMatch (<= 1e-12) | 581/581 |
| ep > 0 spot | 301 (うち F4 48) |

## 1. 対象ドメイン

- 有理域: B = 1..30、A = B+1..130、gcd(A,B)=1、s 偶数 ∈ [6,16]。
  s=6: 180、s=8: 131、s=10: 84、s=12: 59、s=14: 41、s=16: 31 spot
  (K2681 kit の新ドメイン 526 spot と同一)。
- 整数族: t = 4..120、s 偶数 >= 6 (60 spot、うち 5 は有理域と重複)。
- 計 581 spot。n = 4k+2 点、k = s/2+1。

すべての計算 (D・DT・minV・F4box・second・達成集合) は BigInt 厳密。
float は φ・e・β の診断と閉形式照合 (formulaMatch、<= 1e-12) のみ。

## 2. 点の表記と F4 族の同定性

model.js の model_points は rung r の 4 点を (sx·x_r, sy·H_r)、
(sx,sy) ∈ {(1,1),(1,−1),(−1,−1),(−1,−1)} の順 (idxOf(type,r) =
2+4(r−1)+type) で並べる。x_r = −M sin2rφ、H_r = M cos2rφ。
ε_r := 2rφ − π/2 とおくと正規化座標は

  u/M = −sx·cos ε_r − sy·(−sin ε_r)... 具体形は ε_r の符号で:
  ε_r < 0 (2rφ ∈ (0, π/2)): (u,v)/M = (−g̃_r, −f̃_r) [(1,1)]、
    (−f̃_r, −g̃_r) [(1,−1)]、(g̃_r, f̃_r) [(−1,1)]、(f̃_r, g̃_r) [(−1,−1)]
  ε_r > 0 (2rφ ∈ (π/2, π)): (u,v)/M = (−f̃_r, −g̃_r) [(1,1)]、
    (−g̃_r, −f̃_r) [(1,−1)]、(f̃_r, g̃_r) [(−1,1)]、(g̃_r, f̃_r) [(−1,−1)]

(f̃_r = f̃(β_r)、g̃_r = g̃(β_r)、β_r = |ε_r|。sin2rφ = cos ε_r、
cos2rφ = −sin ε_r を代入して直ちに確認できる。)

K2680 の表記 Pa@r = (u,v) 値 (f̃_r, g̃_r) の点、Pb@r = (g̃_r, f̃_r)
は (u,v) 値で点を指定する (idxOf タイプとは rung の ε 符号ごとに
異なる写像)。F4 族 (u,v) 値表記 {X@rF, X@p1, X@p2, X@p3, Y@p1})
の ep > 0 での idxOf 表記: rF, p2 は ε < 0、p1, p3 は ε > 0
(§3 の特定) なので

  X@rF = idxOf(2, rF) 相当... 総合すると 4 変形は
  {idxOf(a,rF), idxOf(a,p2), idxOf(a,p1), idxOf(b,p1), idxOf(b,p3)},
  (a,b) ∈ {(0,1),(1,0),(2,3),(3,2)}

(t = 15 で達成 4 集合と byte 一致、census の
allF4second_achieversAre4variants = true 48/48)。
σ (u↔v) と ν ((x,y)→(−x,−y)) は box を保存するので 4 変形は
同値 box を持つ。K2680 の記述はこの 4 変形の σν 像にあたる
(t = 15 で {Pc@rF, Pc@p2, Pc@p1, Pd@p1, Pd@p3} = 変形 (2,3) と一致)。

## 3. F4 族の閉形式 [PROVED]

### 3.1 span 恒等式

f̃/g̃ について次が成り立つ (積和公式から直ち):

  g̃(x) − f̃(y) = 2 sin((x+y)/2)·f̃((x−y)/2)   ... [I]

([I] の右辺の f̃((x−y)/2) は (x−y)/2 < 0 でも f̃(−w) = g̃(w) として
読む。cosx−cosy = −2sin((x+y)/2)sin((x−y)/2)、
sinx+siny = 2sin((x+y)/2)cos((x−y)/2) の和。)

### 3.2 ep > 0 (e = sφ − π/2)

rung の ε 符号: 2rF φ = π/2 + e − 4φ < π/2 (e < 4φ)、
2p2φ = π/2 + e − 2φ < π/2 (e < 2φ)、2p1φ = π/2 + e > π/2、
2p3φ = π/2 + e + 2φ > π/2。よって idxOf 表記で
Pa@rF = (−g̃(4φ−e), −f̃(4φ−e))、Pa@p2 = (−g̃(2φ−e), −f̃(2φ−e))、
Pa@p1 = (−f̃(e), −g̃(e))、Pb@p1 = (−g̃(e), −f̃(e))、
Pb@p3 = (−g̃(2φ+e), −f̃(2φ+e))。

u 値 = {−g̃(4φ−e), −g̃(2φ−e), −f̃(e), −g̃(e), −g̃(2φ+e)}:
max u = −f̃(e) (f̃(e) < g̃(e) < g̃(2φ−e) 等は
f̃(e) − g̃(w) = −2sin((e+w)/2)·g̃(|e−w|/2) < 0 で w ∈ {2φ−e, 4φ−e}
についても同様)、min u = −max{g̃(4φ−e), g̃(2φ−e), g̃(e), g̃(2φ+e)}。

v 値 = {−f̃(4φ−e), −f̃(2φ−e), −g̃(e), −f̃(e), −f̃(2φ+e)}:
min v = −g̃(e)。なぜなら g̃(e) − f̃(w) = 2sin((e+w)/2)·g̃(|e−w|/2) > 0
(w = 4φ−e, 2φ−e, 2φ+e) および g̃(e) > f̃(e)。max v = −f̃(4φ−e)
(f̃ は減少、4φ−e は f̃ の引数 {4φ−e, 2φ−e, e, 2φ+e} の最大、
4φ−e > 2φ+e ⟺ φ > e)。

よって **v-span = g̃(e) − f̃(4φ−e) = [I] (x=e, y=4φ−e) =
2 sin2φ·f̃(e−2φ) = 2 sin2φ·g̃(2φ−e)**。

u-span は 2 場合:
- (A) 3φ <= π/4 (s >= 8): min u = −g̃(4φ−e)
  (g̃(4φ−e) − g̃(2φ+e) = 2sin(φ−e)·f̃(3φ) >= 0、
  g̃(4φ−e) − g̃(2φ−e) = 2sinφ·f̃(3φ−e) > 0、
  g̃(4φ−e) − g̃(e) = 2sin2φ·f̃(2φ−e) > 0)。
  u-span = g̃(4φ−e) − f̃(e) = [I] = 2 sin2φ·f̃(2φ−e) < v-span。
- (B) s = 6 かつ 3φ > π/4: min u = −g̃(2φ+e)、
  u-span = g̃(2φ+e) − f̃(e) = [I] (x=2φ+e, y=e) =
  2 sin(φ+e)·f̃(φ)。
  v-span > u-span: 2sin2φ > 2sin(φ+e) (φ > e、両方 < π/2) かつ
  g̃(2φ−e) > f̃(φ) (g̃(2φ−e) >= cos(2φ−e) >= cos(2π/11) > 0.84 >
  cos(π/13) − sin(π/13) >= f̃(φ))。

いずれも **box = v-span = M·2 sin2φ·g̃(2φ−e)**。∎

### 3.3 ep < 0 (e = π/2 − sφ)

rung の ε 符号: 2rFφ = π/2 − e − 4φ < π/2、2p1φ = π/2 − e < π/2、
2p3φ = π/2 − e − 2φ < π/2 (p3 = s/2−1)、
2p2φ = π/2 − e + 2φ > π/2 (p2 = s/2+1)。β: β_rF = 4φ+e、
β_p2 = 2φ−e、β_p1 = e、β_p3 = 2φ+e。

idxOf 表記: Pa@rF = (−g̃(4φ+e), −f̃(4φ+e))、
Pa@p2 = (−f̃(2φ−e), −g̃(2φ−e))、Pa@p1 = (−g̃(e), −f̃(e))、
Pb@p1 = (−f̃(e), −g̃(e))、Pb@p3 = (−f̃(2φ+e), −g̃(2φ+e))。

u 値 = {−g̃(4φ+e), −f̃(2φ−e), −g̃(e), −f̃(e), −f̃(2φ+e)}:
max u = −f̃(2φ+e) (f̃ 減少、2φ+e が f̃ 引数最大、かつ
f̃(2φ+e) < 1 <= g̃)、min u = −g̃(4φ+e)
(g̃(4φ+e) − g̃(e) = 2sin2φ·f̃(2φ+e) > 0、
g̃(4φ+e) >= 1 >= f̃(2φ−e), f̃(e))。
u-span = g̃(4φ+e) − f̃(2φ+e) = [I] (x=4φ+e, y=2φ+e) =
2 sin(3φ+e)·f̃(φ)。

v 値 = {−f̃(4φ+e), −g̃(2φ−e), −f̃(e), −g̃(e), −g̃(2φ+e)}:
min v = −g̃(2φ+e) (g̃(2φ+e) > g̃(e) > f̃ 各点、2φ+e <= 5π/22 < π/4
で g̃ 増加)、max v = −f̃(4φ+e) (f̃ 減少、4φ+e が最大)。
v-span = g̃(2φ+e) − f̃(4φ+e) = [I] (x=2φ+e, y=4φ+e) =
2 sin(3φ+e)·g̃(φ)。

**box = v-span = M·2 sin(3φ+e)·g̃(φ)** (g̃(φ) > f̃(φ))。∎

機械照合: 581/581 で formulaMatch (|F4box/M − 閉形式| <= 1e-12、
t = 15 で 1e-17 一致)。

## 4. 命題 C: ep < 0 ⟹ F4box > minV [PROVED]

ep < 0 で 3φ+e = π/2 − (s−3)φ、2φ+e = π/2 − (s−2)φ なので

  F4box/minV = [2cos((s−3)φ)·g̃(φ)] / [2cos((s−2)φ)]
            = g̃(φ)·cos((s−3)φ)/cos((s−2)φ)。

0 < (s−3)φ < (s−2)φ < π/2 (ep < 0 ⟹ sφ < π/2) で cos は
(0, π/2) で減少、g̃(φ) = cosφ+sinφ > 1 より F4box > minV 厳密。∎

(定理 B ep<0 閉形式と K2679 LAW minV = 2M sin(2φ+e) を使用。
s >= 6 で (s−2)φ < π/2 は sφ < π/2 から従う。)

## 5. 閾値則 (ep > 0) [COMPUTED]

ep > 0 では (定理 B) F4box < minV ⟺

  h(φ) := sin2φ·g̃(2φ−e) − sin(2φ+e) < 0、e = sφ − π/2。

分岐 φ ∈ (π/(2s), π/(2s−1)) (e ∈ (0, φ/2]、e/φ ∈ (0, 1/2))。
端点: h(π/(2s)+) = sin2φ·g̃(2φ) − sin2φ = sin2φ(g̃(2φ)−1) > 0。
右端 (e = φ/2): h = sin2φ·g̃(3φ/2) − sin(5φ/2) は s = 6, 8 で正
(s=8: φ = π/15 で 0.5125 − 0.5 = 0.0125 > 0)、s >= 10 で負。
よって s ∈ {6,8} は根なし (F4 は minV に勝てない)、s >= 10 は
根 τ_s が存在 (bisection 80 段、threshold.json)。
h は 200 点グリッドで単調減少 (monoOK 全 s) [COMPUTED]。

1 次漸近: φ → 0、e = τφ とおくと
h < 0 ⟺ 2(2−τ)φ < τ + O(φ²)、φ = π/(2(s−τ)) を代入して
τ² − (s+π)τ + 2π < 0、小根
**τ_s ≈ [(s+π) − √((s+π)² − 8π)]/2 ~ 2π/(s+π)**。
数値: τ_s·s は s=10 で 4.606 から s=200 で 6.1401 へ単調増加、
2π = 6.2832 へ収束の様子 [OBSERVED] (s=200 で 1 次モデル
2π/(s+π) = 0.030933 vs 厳密 0.030700、0.7% 差)。

実測との整合: 581 spot で second = F4 ⟺ (ep > 0 ∧ e/φ > τ_s)
(crosscheck allOK)。s=10 の F4 spot は e/φ ∈ (0.4145, 0.4886)
(τ_10 = 0.4606 を挟む)、s=12: (0.3792, 0.4098) (τ_12 = 0.3966)、
s=14: (0.3262, 0.3635) (τ_14 = 0.3495)、s=16: (0.2398, 0.3602)
(τ_16 = 0.3130)。s=6, 8 の 93+66 = 169 ep>0 spot はすべて
second = minV (τ なしと整合)。

## 6. 機械検証 [COMPUTED]

- **census** (outputs/census.json): 581 spot。全行 D = D(T)・
  minV > D・second = min{minV, F4box}・formulaMatch・
  secondCount (F4: 4 = σ/ν 4 変形、minV: 8)。
- **crosscheck** (outputs/crosscheck.json): 581/581 で
  second_is_F4 ⟺ (eps > 0 ∧ e/φ > τ_s)。
- **threshold** (outputs/threshold.json): s = 6..200 偶数の τ_s
  (bisection) と monoOK。s=6,8 根なし。
- **決定性**: 3 モードとも 2 回実行バイト一致 [OBSERVED]。
- K2680 観察との整合: 1930z 整数族 60 spot は本 census に包含
  (domain = family)、F4 spot (t = 15/24/33 等) は
  ep > 0 ∧ e/φ > τ_s で完全に説明される。

## 7. 残課題

- second = min{minV, F4box} の全称証明: F4 以外の 5 点集合が
  min{minV, F4box} を下回らないことの等号強制解析
  (C5b と同型の窓解析)。本 kit は 581 spot の [COMPUTED] 支持。
- τ_s·s → 2π の厳密な漸近 (h の展開の均一誤差評価)。
- s ∈ {2,4} への拡張 (s < 6 では D = D(T) が偽: K2681 s24probe)。

## 8. 制約と未実施

- repo checkout なし (check.py / build.py 未実施、慣例開示)。
- PC 到達不可 (scheduled task)。GitHub は github_app コネクタ経由。
- 11×11 空盤 UNKNOWN 不変。verdicts 不消費。
- 手証明 (§2-§4) の形式検証 (Lean 等) は未実施。
- [COMPUTED] は有限範囲の厳密検証であり、定理 A・D の全称性は
  手証明されていない (定理 B・命題 C のみ [PROVED])。
