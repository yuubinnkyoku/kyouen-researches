---
id: K2405
title: "対角cyclic族の全m一括census LAT4-DIAG-ALLM: Z4d_m = Z4+Z(1/m)(1,1,1,1) を guard 上限の26値（odd≤17・m≡2(4)≤22・4|m≤44）で、D4d_m を 2冪4値で完全census——Theorem A（relevant set の閉形式: {±δ}∪e_i型∪pair型・個数 16/24/30 は m mod 4 のみで決定）を代数側（Lemma A1: relevant は 2Λ_m コセットの厳密最小・Lemma A2: relevant は v=v1+v2, v1·v2≥0 なる分解なし、共に手証明）と幾何側（census L1-L4）の両方向で確定、Theorem B（4|m: ach={2,3,4,6,8}・f=(48,96,64,16)・rho2=5/16+1/m²・48四面体プリズム胞・Voronoi 48頂点は全て距離²ちょうど5m²/16+1 の iso-vertex で 2x_i=c+(m/2)j_i 型）を手証明+2重機械検証、rho2 閉形式4本（odd (5m⁴+6m²+5)/16m⁴・≡2(4) (5m⁴+8m²+16)/16m⁴・4|m 5/16+1/m²・D4d 2冪 3/4+1/m²）を全点で2独立計算が一致、m-parity 3分類を26点に拡大、平衡基底（双対余因子構成・adjG を m⁶ から m⁶/4 へ）で 4|m を 36→44 に延長、3つの xm guard サイトの境界（odd≤17・≡2(4)≤22・4|m≤44 は内2つが基底非依存・m=48 は Cauchy-Schwarz 下界で如何なる基底でも不可能）を特定"
kind: computation
status: computed
topics: [geometry, variants, verification, lattices]
aliases: [LAT4-DIAG-ALLM, THEOREM-A-RELEVANT-SET, THEOREM-B-DIAG-RHO2, BALANCED-BASIS, GUARD-BOUNDARY-ANALYSIS]
relations:
  - {type: extends, target: K2400, note: "K2400次課題(b)『diagonal族 m-parity 3分類の一般 m 定理化』を決着。K2400 は Z4d m∈{6,7,8,9,10,12,16}・D4d m∈{8,16} の9点のみだったのを guard 上限まで拡大（Z4d 26値+D4d 4値）。3分類は signature（ach・f・rel・胞型）単位で確定し、≡2(4) の m=2 のみ例外（D4* と同型の別 signature）"}
  - {type: verifies, target: K2393, note: "repro12（修正窓 c*=2D·num/den）を同梱再現・全行一致（D4G は K2395 訂正値）。Z4d1=Z4・Z4d2=D4*・D4d2=D4i2-10・D4d4=D4G は出版表と pin 照合"}
  - {type: extends, target: K2395, note: "K2395/K2400 の negative census（rank-4 open {11,13,14,15}）に対角族の全 m を追加：ACH_UNION [2,3,4,5,6,7,8,9,10,12,16]・MISSING {11,13,14,15}・13∈ach(4) は対角族のどの m でも不成立"}
artifacts:
  - {path: research/experiments/lat4-diag-allm-1658z-20261215/scripts/diag_allm_census.js, role: verifier, note: "census本体（機構部はK2400 kitからverbatim・sha256 da0d8b06…・開示変更2件: relevant_set返却+平衡基底driver）・3回byte-identical・checks=236224 failures=0"}
  - {path: research/experiments/lat4-diag-allm-1658z-20261215/scripts/rho2_vertex_xcheck.js, role: verifier, note: "独立検証器1: 代数relevant集合からBigInt Cramerで厳密Voronoi頂点列挙・rho2・頂点数をcensusと照合・1222 checks failures=0"}
  - {path: research/experiments/lat4-diag-allm-1658z-20261215/scripts/coset_minima_xcheck.js, role: verifier, note: "独立検証器2: 2Λ_m の16コセット最小値をrounding計算で独立算出・Theorem A代数導出（A1+A2で予測集合がちょうど残る）を26値で検証・failures=0"}
  - {path: research/experiments/lat4-diag-allm-1658z-20261215/output/diagallm-log.json, role: data, note: "run1正本（42格子・JSON sha256 58b69d77…・per-latticeにbasis・relevant_set・ach・rho2・胞型等）"}
  - {path: research/experiments/lat4-diag-allm-1658z-20261215/output/receipts.txt, role: data, note: "3回run receipt・閉形式rho2全点照合・分類signature・guard境界の記録"}
  - {path: research/experiments/lat4-diag-allm-1658z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# 対角cyclic族の全 m 一括census (LAT4-DIAG-ALLM)

## 設定

L_m = Z⁴ + Z·(1/m)(1,1,1,1)（Z4d 族）・L'_m = D4 + Z·(1/m)(1,1,1,1)
（D4d 族）。ambient 表現 Λ_m = m·L_m = {y ∈ Z⁴ : y_i ≡ y_j (mod m)}
（det = m³）。census は K2393/K2400 と同一機構（L1-L4 認証・全積 2^52
xm() guard・決定論的LCG・sha256 自己検査）で relevant set・ach(L)・
f-vector・rho2（=被覆半径²・Voronoi 頂点の最大 norm²）・Delaunay 胞型を
計算する。スコープ: Z4d m ∈ {1..18, 20, 22, 24, 28, 32, 36, 40, 44, 48}
+ D4d m ∈ {2, 4, 8, 16} + repro12。RAN 42・SKIPPED 1（Z4d48・後述）・
checks=236224・failures=0・3回 byte-identical。

## Theorem A（relevant set の閉形式）

**主張（スコープ内全 m で機械検証済・一般 m は下記証明状況）**:
Λ_m (m≥2) の Voronoi relevant set は

- {±δ}, δ = (1,1,1,1)
- e_i 型: ±(m e_i − gδ), g ∈ {⌊m/4⌋, ⌈m/4⌉}（4|m では g = m/4 のみ）
- pair 型: m 偶数は ±((m/2)δ − m e_a − m e_b) (a<b)、
  m 奇数は ±(hδ − m e_a − m e_b), h ∈ {(m−1)/2, (m+1)/2}

で、個数は 4|m→16・m≡2(4)→24・odd→30（m=1 は Z⁴ で ±e_i）。

**代数側（包含: relevant ⊆ 上の集合・全 m で一様に手証明可能）**:

- **Lemma A1**: v が relevant なら v ∉ 2Λ_m かつ v はコセット v+2Λ_m の
  厳密最小。証明: v = 2u とすると facet 点 x に対し |x−u|² = |x|²−|v|²/4
  < |x|² で矛盾。また facet の相対内部点 x（t := x − v/2 ⊥ v）と
  w = v+2u, w' = −2u に平行四辺形恒等式を使うと
  2|t|² + 2|v/2+u|² = |x−v−2u|² + |x+2u|² > 2|x|² = 2|v/2|² + 2|t|²
  （相対内部なので厳密）より |v+2u| > |v|。
- **Lemma A2**: v が relevant なら任意の分解 v = v1+v2
  （v_i ∈ Λ_m \ {0,v}）で v1·v2 < 0。証明: 同じく相対内部点 x で
  |x−v1|² + |x−v2|² > 2|x|² を平行四辺形で展開すると
  2|t|² + 2|v/2−v1|² > 2|v/2|² + 2|t|² より |v2−v/2|² > |v/2|²、
  すなわち v1·v2 < 0。系: relevant は直交和 v1+v2 (v1·v2=0) でない。
- **コセット計算**: 2Λ_m の16コセットの最小ベクトルは各コセットで
  rounding（dist(rep_i+2c, 2mZ)² の c∈{0..m−1} 最小化）で閉形式に
  出る。odd m ではコセット最小値 = 予測集合（30=30）。偶数 m では
  余分（≡2(4): 12個・4|m: 28個）が現れるが、**全て予測 relevant
  2ベクトルの直交和**（例: 4|m で m e_i −(m/4−1)δ = (m e_i −(m/4)δ) + δ
  で (m e_i −(m/4)δ)·δ = m − m = 0）であり Lemma A2 で除外される。
  よって relevant ⊆ 予測集合（全 m≥2 で一様）。
  検証: coset_minima_xcheck.js が26値全てで failures=0。

**幾何側（逆包含: 予測 ⊆ relevant）**: census が L1-L4 認証付きで
relevant set を幾何的に（Voronoi 成長）導出し、予測集合とベクトル単位で
一致することを全 m で照合。δ の relevance は全 m≥2 で手証明できる:
x = δ/2 とすると |x−w|² − |x|² = |w|² − w·δ = Σ(w_i² − w_i) ≥ 0
で、等号は w_i ∈ {0,1} 全て、すなわち Λ_m ∋ w ∈ {0,1}⁴ は w = 0 か
w = δ（m≥2）のみ。e_i 型・pair 型も同様の per-c rounding 有限検証で
一般 m に拡張可能（本回は機械検証のみ・開示）。

## Theorem B（4|m の完全記述・手証明+2重機械検証）

**主張**: 4|m（m≥4）に対し ach(L_m) = {2,3,4,6,8}・
f = (48, 96, 64, 16)・rho2 = 5/16 + 1/m²・relevant 16・
Delaunay 48胞は四面体プリズム (8,16,14,6)。

**rho2 の導出**: relevant set（Theorem A・16ベクトル）の張る16半空間の
交わりとして Voronoi 胞を厳密に解く（16C4 = 1820 組の Cramer・BigInt）
と、胞の頂点はちょうど48個で、**全て**原点から距離² ちょうど
5m²/16 + 1 にあり（iso-vertex）、座標は
2x_i = c + (m/2)j_i（j = 連続4整数・c = m/4 ± 1）の S4 順列と符号。
norm² は f(c) = (4c² − 2cm + 3m²/2)/4 を c で最小化する実数 c = m/4
の整数歪み c = m/4 ∓ 1 で 5m²/16 + 1 となる（+1 は整数丸めペナルティ）。
|·|² は凸なので胞上の最大は頂点で達成され、被覆半径² = rho2 は
m²(5/16 + 1/m²) = 5m²/16+1（ambient）→ 真座標で 5/16 + 1/m²。
機械検証: rho2_vertex_xcheck.js が 4|m 全11値（4..44）で
頂点数48・全頂点 norm² = 5m²/16+1・AP パターン48/48・rho2 一致を確認。
ach・f・胞型は census（L1-L4）が Theorem B pin として全11値で照合。

**m = 48 の intrinsic 不可能性**: candidates() の guard サイト
t2 = numT·adjG[j][j] について、任意の基底の双対行 w は Σw = m を
満たすので Cauchy-Schwarz で |w|² ≥ m²/4、よって
adjG ≥ m⁶/4 が基底に無関係に強制される。m=48 では
numT·m⁶/4 = 6644736·3057647616 ≈ 2.03e16 > 2^52 であり、
如何なる基底でも 2^52 guard を通らない。実測の skip も
この下界どおりの値で発生（JSON に記録）。

## rho2 閉形式4本（全点2独立計算一致）

| クラス | rho2 | 検証点 | ステータス |
|---|---|---|---|
| odd | (5m⁴+6m²+5)/(16m⁴) = 5/16 + 3/(8m²) + 5/(16m⁴) | 8点 | 予想（有限検証・2独立計算） |
| m≡2(4) | (5m⁴+8m²+16)/(16m⁴) = 5/16 + 1/(2m²) + 1/m⁴ | 6点 | 予想（同上） |
| 4\|m | 5/16 + 1/m² | 11点 | Theorem B（手証明） |
| D4d 2^k | 3/4 + 1/m² | 4点 | 予想（同上） |

2独立計算 = census 成長機構と、代数 relevant 集合からの厳密頂点列挙
（rho2_vertex_xcheck.js・BigInt Cramer・30格子1222 checks failures=0）。

## 分類（K2400 の7点観察の決着）

| クラス | n | signature |
|---|---|---|
| odd (m≥3) | 8 | ach=[2,3,4,5]・f=[120,240,150,30]・rel=30・胞{5,10,10,5:120} |
| m≡2(4), m=2 | 1 | ach=[2,3,4,8]・f=[24,96,96,24]・rel=24・胞{8,24,32,16:24}（D4* 型） |
| m≡2(4), m≥6 | 5 | ach=[2,3,4,5,6]・f=[72,156,108,24]・rel=24・胞{6,13,13,6:72} |
| 4\|m | 11 | ach=[2,3,4,6,8]・f=[48,96,64,16]・rel=16・胞{8,16,14,6:48} |
| D4d 2^k | 4 | ach=[2,4,8,16]・f=[16,32,24,8]・rel=8・胞{16,32,24,8:16} |

ach(L_m) は m mod 4 のみで決まる（有限census・一般 m は予想）。
ACH_UNION [2,3,4,5,6,7,8,9,10,12,16]（7,9,10 は repro12 側）・
MISSING {11,13,14,15}・rank-4 open 不変。

## 平衡基底（driver側の開示変更）

Z4d 族の def を Hermite 基底 {m e_1, m e_2, m e_3, δ}（双対ノルム²
{1,1,1,m²}・adjG_44 = m⁶）から、双対行
N = {(1,−1,0,0), (0,1,−1,0), (0,0,1,−1), w}（w = ⌊m/4⌋/⌈m/4⌉ 平坦・
Σw = m・|w|² = m²/4 + O(1) は Cauchy-Schwarz 最小）の余因子行列
B = cof(N) に変更。B·Nᵀ = m·I から B 行の Λ_m 所属と det B = m³ が
自動的に保証され、adjG_jj = m⁶·|N_j|²/m² は {2m⁴, 2m⁴, 2m⁴, ~m⁶/4}
に下がる。t2 サイトは numT·m⁶/4 となり 4|m ≤ 44 まで通る
（Hermite では 36 まで）。全 census 量は基底非依存で、pin（m≤16 出版行）
と Theorem A 等式（全 m）で交叉検証。

## guard 境界（SKIPPED の原因・3サイト）

- onset() R2d = xd²·4m²（xd = 16m⁴・真座標量・基底非依存）:
  odd m ≤ 17（m=19: 1024·19¹⁰ ≈ 6.3e15 > 2^52）。
- candidates() d2 = denT·detG（detG = m⁶・中間成長頂点分母 ~0.16m⁶・
  基底非依存）: m≡2(4) ≤ 22。
- candidates() t2 = numT·adjG（基底依存・平衡基底で m⁶/4）: 4|m ≤ 44。
  m=48 は上記の通り本質的不可能。

## 検証と制限

- 3回 byte-identical・stderr 空・JSON sha256 58b69d77…。
- pin: repro12・K2400 出版 diagonal 行・Theorem B pin（4|m 全値）。
- 有限census と全称の区別: 各格子の ach は L1-L4 認証で全称。族の掃引は
  有限。Theorem A の包含方向は全 m で手証明可能、逆方向はスコープ内
  全 m で機械検証（δ は全 m で手証明）。Theorem B rho2 は手証明。
  odd/≡2(4)/D4d の rho2 公式は予想（2独立計算による有限検証）。
- 11×11 空盤は UNKNOWN（不変）。PC 到達不可（scheduled task 実行）のため
  repo checkout なし・check.py/build.py 未実行（fast-lane 慣例・開示）。

## 次課題

- (a) Theorem A 逆包含の一般 m 手証明（e_i 型・pair 型の facet 点を
  per-c rounding で構成）。
- (b) odd/≡2(4) の rho2 頂点構造の一般化（4|m と同様の iso-vertex
  パターンがあるか・rho2 公式の導出）。
- (c) D4d 族の relevant set 代数導出（本回は census 値を利用）と
  3/4 + 1/m² の証明。
- (d) A2d/A3d への拡張（2次対角族との接続）。
