---
id: K2427
title: "D4d族の奇偶パリティ全称構造 (D4D-PARITY): 奇数m直交既約性の全称化（676 ordered pairsの交叉積零集合をnone/all/単一点u*に剛体分類・u*は1/m²になり得ない・0 splits for ALL odd m≥3・K2423(d)決着）+ 偶数m面構造の全称化（rel=8パターン・f=(16,32,24,8)・頂点on-set=16 cell corners・relint on-set 2^(4-dim)・spectrum {1,2,4,8,16}・64 splits全て交叉積恒等零・K2469(b)決着）+ 偶数14値census（K2466出版pin全一致）+ パリティ定理（D4d_mが直交積⟺m偶数・rho²=3/4+1/lcm(2,m)²統一式）——K2423ベースkitをverbatim包含し461 checks failures=0・3回byte-identical"
kind: proposition
status: proved
topics: [geometry, variants, verification, lattices]
aliases: [D4D-PARITY, D4D-ODD-ORTH-IRREDUCIBILITY-UNIVERSAL, D4D-EVEN-STRUCTURE-UNIVERSAL, D4D-PARITY-THEOREM]
relations:
  - {type: proves, target: K2423, note: "次課題(d)『直交既約性（0 splits）の一般奇数m拡張』を決着。Part O: 26パターンの676 ordered pairs (v,w)について、S/Rest所属（整数行列[rb|c]のrank・m非依存・h≠0列スケーリングでrank不変）と交叉積 A+B·u（A=rb·rb'∈Z・B=c·c'∈Z・u=1/m²∈(0,1/9]）が全て整数データでm非依存であることを利用。各ペアのRest交叉積のu∈(0,1/9]共通零集合をnone/all/単一点u*に剛体分類（Frac厳密演算）すると、全676ペアでident_all=0件・u*が1/m²（奇数m²の逆数・n=1∧d奇平方数）となるsplit_ms=0件。⟹ どのペアもいかなる奇数m≥3でもsplitしない=0 orth splits for ALL odd m≥3（K2423の12値census→全称格上げ・K2415継承openの決着）"}
  - {type: proves, target: K2469, note: "次課題(b)『偶数m側との面構造の対比・統一記述（Delaunay胞・relintスペクトラムの偶数m版）』を決着。Part E（全偶数m≥2で同一(b,t)座標・同一手法）: S1E rel=8パターン{±b_i}∪{±(2/m)u}（E型 q=K+j'²u・K=|b_w|²−b_w·rb≥0補題（t²−|t|≥0・grid検証）・j'偶≠0ならq≥4u>0・j'=0ならK≥1（w∈{0,v}以外）。T型 q=|b_w|²+u·j'(j'−c)・j'(j'−c)=4k(k∓1)≥0補題・等号はw∈{0,v}のみ）。S3E逆包含: 81点grid（β∈{−1,0,1}³×j∈{−2,0,2}）でu∈(0,1/4]区間実行可能性→feasible==8パターン。E2: V=box・16頂点のtight maskはm非依存（14値でmask multiset完全同一）→f=(16,32,24,8)。E4: 頂点on-set=16 cell corners閉形式{Σ ε_i g_i}（g_i=σ_i b_i・g_4=σ'(2/m)u）・dist²=rho²=3/4+1/m²（補題: (σ/2−b)²≥1/4等号iff b∈{0,σ}・(σ'−j)²=1 iff j∈{σ'±1}・9/4>rho²≤1）。E5: dim-d面relint（重心）on-set=2^(4−d)（product補題: pinned β_iは{0,2c_i}・pinned τは{0,2c_τ}（j∈{0,±2}）・freeは0）・face hist {1d:8:32,2d:4:24,3d:2:8}・内部1→spectrum {1,2,4,8,16}。E6: 64 ordered pairs全てsplit・交叉積恒等零（A=B=0・m非依存）→64 splits for ALL even m。Delaunay胞=4-box (16,32,24,8)×16"}
  - {type: verifies, target: K2466, note: "偶数m∈{2..28}の14値per-m census（Part C・完全window・exact BigInt Frac）がK2466（D4D-ALLM）出版logと全項目一致: rho²（m=6の7/9を含む全14値・3/4+1/m²）・f=(16,32,24,8)・rel=8・ach [2,4,8,16]・cells {16,32,24,8:16}・onset_hist {facet:2:8,face2:4:24,edge:8:32,vertex:16:16}・orth 64。相互検証として機能（本kitは(b,t)座標・K2466はHadamard T座標の独立経路）"}
  - {type: extends, target: K2415, note: "パリティ定理（Part U）: rho²=3/4+1/lcm(2,m)²（26 census値で機械検証・奇数l=2m・偶数l=m）。『D4d_mが直交積（orthogonal product）⟺ m偶数』が全称定理に格上げ（K2415のcensus-range観察→全称。奇数側0 splits（Part O）・偶数側64 splits（E6）・いずれも全称機械証明）"}
artifacts:
  - {path: research/experiments/diag-d4d-parity-2130z-20261215/scripts/d4d_parity.js, role: verifier, note: "奇偶パリティkit（純JS・依存なし・決定論的・BigInt Frac・float不使用・自己sha256）。K2423ベース（S0〜S6・奇数12値census）をverbatim包含+Part O/E/C/U。461 checks failures=0・3回実行stdout・log.jsonともbyte-identical"}
  - {path: research/experiments/diag-d4d-parity-2130z-20261215/output/log.json, role: data, note: "run3正本（69,367 bytes・universal層 partO/partE/partU+奇数12値+偶数14値census完全データ+pin照合結果）"}
  - {path: research/experiments/diag-d4d-parity-2130z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest（script・log.json・run{1,2,3}.{log,err}）"}
---

# D4d族の奇偶パリティ全称構造: 奇数直交既約性の全称化・偶数面構造の全称化・パリティ定理 (D4D-PARITY)

K2423（D4D-ODD-SYM・奇数m側）とK2469（D4D-FACE・奇数面構造）・K2466
（D4D-ALLM・偶数14値census）を踏まえ、D4d_m = D4 + Z(1/m)δ の
**奇偶両側の構造を同一(b,t)座標・同一手法で全称決定**し、パリティの対比を
定理化する。本kitはK2423の検証コードをverbatimで包含（回帰検証を兼ねる）。

## 1. Part O: 奇数m直交既約性の全称化（K2423(d)・K2415継承openの決着）

K2423の直交既約性は「m∈{3..25}の12値censusで0 splits」に留まっていた。
観察: ペア(v,w)のS/Rest所属は整数行列[rb|c]のrankで決まり（τ=c·h列の
スケーリングh≠0でrank不変・m非依存）、交叉積は A+B·u（A=rb·rb'∈Z・
B=c·c'∈Z・u=1/m²∈(0,1/9]）で**全て整数データ**。よってsplit条件
「Rest全ての交叉積がu=1/m²で零」はuに関する剛体問題になる:

- 各Rest要素の零集合: B=0→A=0ならall/A≠0ならnone。B≠0→u*=−A/Bが
  (0,1/9]に入るなら単一点、否则none。
- ペア全体の共通零集合: none / all / 単一点u* のいずれか。
- 676 ordered pairs全てを剛体分類（Frac厳密演算）:
  **ident_all=0件・u*が1/m²（奇数m²の逆数）となるペア=0件**。

⟹ **0 orth splits for ALL odd m ≥ 3**（12値census→全称）。
奇数mではD4d_mはいかなる2パターンも直交分割しない。

## 2. Part E: 偶数m面構造の全称化（K2469(b)の決着）

偶数m≥2の格子特徴づけ: x ∈ D4d_m ⟺ β∈Z³, τ=j/m, **j偶**
（m非依存・単一パターン）。u=1/m²∈(0,1/4]でrelevance制約はu線形。

- **S1E/S3E（rel=8）**: E型6+T型2パターンが全偶数mでrelevant
  （K≥0補題・j'(j'−c)=4k(k∓1)≥0補題・臨界grid解析）。逆は81点gridの
  区間実行可能性でfeasible==8。⟹ rel(D4d_m)=8 for ALL even m≥2。
- **E2（f-vector）**: V=box {|β_i|≤1/2}∩{|τ|≤1/m}・16頂点のtight mask
  は符号整合4制約でm非依存（14値でmask multiset完全同一を機械検証）。
  ⟹ f=(16,32,24,8) for ALL even m。
- **E4（頂点on-set）**: 各頂点(σ/2, σ'/m)のon-set=16 cell corners
  {Σ ε_i g_i}・dist²=rho²=3/4+1/m²。補題3件をFrac/整数で機械検証
  （(σ/2−b)²≥1/4等号iff b∈{0,σ}・(σ'−j)²=1 iff j∈{σ'±1}・9/4>rho²≤1）。
- **E5（relint on-set）**: dim-d面の重心（=box面中心・pinned一定・
  free ±対称を検証）のon-set=2^(4−d)（product補題: pinned β_iは
  {0,2c_i}（整数・距離1/2対）・pinned τは{0,2c_τ}（j∈{0,±2}）・freeは0。
  閉形式とのvsetEqを全64面×14値で検証）。face hist {1d:8:32, 2d:4:24,
  3d:2:8}・内部点on-set=1。⟹ **spectrum {1,2,4,8,16} for ALL even m**。
- **E6（直交split）**: 8パターンの64 ordered pairs全てがsplitし交叉積は
  **恒等的零**（A=B=0・m非依存）。⟹ **64 splits for ALL even m**。
- Delaunay胞: 各頂点のon-set=4-box（f=(16,32,24,8)）・16胞。

## 3. Part C: 偶数14値census（K2466相互検証）

m∈{2,4,...,28}の完全window・exact列挙。rho²=3/4+1/m²（m=2:1・m=4:13/16・
m=6:7/9・…・m=28:589/784）・f=(16,32,24,8)・rel=8・ach [2,4,8,16]・
cells {16,32,24,8:16}・onset_hist・orth 64の全項目がK2466出版logと
pin一致（独立経路: 本kitは(b,t)座標・K2466はHadamard T座標）。

## 4. Part U: パリティ定理

- **rho²統一式**: rho² = 3/4 + 1/lcm(2,m)²（26 census値で機械検証。
  奇数m: l=2m・偶数m: l=m）。
- **直交積パリティ定理**: D4d_mが直交積（orthogonal product）⟺ m偶数。
  偶数（⇐）: E6の64 splits（全称）。奇数（⇒）: Part Oの0 splits（全称）。
  K2415のcensus-range観察が全称定理に格上げ。

| | 奇数m≥3 | 偶数m≥2 |
|---|---|---|
| rel | 26 | 8 |
| f-vector | (56,144,114,26) | (16,32,24,8) |
| rho² | 3/4+1/(4m²) | 3/4+1/m² |
| relint spectrum | {1,2,3,4,5,8}（K2469出版値） | {1,2,4,8,16}（本kit） |
| orth splits | 0（Part O） | 64（E6） |
| cells | 40単体+16交叉多面体 | 4-box×16 |

## 5. 実装上の注意（K2469の指摘との整合）

K2423の`affineHullCenter`はGram特異（k≥dim+2）時に先頭頂点へフォールバック
する（K2469が奇数側で発見・文書化済み）。偶数側のbox面（8頂点facet等）は
全てこのケースに該当するため、本kitの偶数面中心は**重心**（(β,τ)座標で
pinned一定・free ±対称を検証の上）で別計算した。奇数側は全て単体面のため
ベースのまま正しい。product閉形式のpinned座標は{0, 2c}（βは整数・τはj=±2）
であり{0, c}ではない（開発中に発見・修正: 距離1/2の整数対は0と2c）。

## 6. スコープの区別（エピステミック）

- **全称機械証明**: 奇数rel=26・rho²=3/4+1/(4m²)・頂点on-set {5:40,8:16}
  （K2423・verbatim再実行）・**奇数直交既約性0 splits（Part O）**・
  偶数rel=8・f=(16,32,24,8)・頂点on-set 16 cell corners・relint on-set
  2^(4−d)・spectrum {1,2,4,8,16}・64 splits（Part E）・rho²統一式・
  パリティ定理（Part U）。
- **有限census**: 奇数12値（K2423）+偶数14値（Part C・全値K2466 pin一致）。
- **per-mのみ（全称未主張）**: 奇数側のf-vector・cells・ach・face-center
  hist（K2423と同じ残置・K2469が別経路で全称化済みの項目を含む）。
  奇数側spectrum {1,2,3,4,5,8}はK2469出版値の引用（本kitでは機械検証せず）。
- 11×11空盤はUNKNOWN（不変）・verdicts不消費・check.py/build.py未実行
  （repo checkoutなし・fast-lane慣例・開示）。PC到達不可（scheduled task）。

## 7. 検証

kit: research/experiments/diag-d4d-parity-2130z-20261215/
（scripts/d4d_parity.js 79,261 bytes・output/log.json 69,367 bytes・
run{1,2,3}.{log,err}・MANIFEST-sha256・README.md）。
**461 checks failures=0**・3回実行stdout byte-identical
（sha256 e00f6107…）・log.json決定論的（sha256 d037cfd4…）。
stderrは環境由来node [UNDICI-EHPA]警告のみ（PIDはrunごとに異なる・
内容は警告のみ）。純JS・依存なし・BigInt Frac・float不使用・自己sha256。

## 8. 次課題

- (a) K2469(a) 真射影統計の全称化（奇数側・本kitでは扱わず）。
- (b) K2469(c) 胞f-vectorの明示的組合せ証明のkit内実装。
- (c) D4dH変種（K2466のcensusにあり）への(b,t)座標適用（K2423(e)継承）。
  【→ 決着: K2475（D4DH-ISOM）: T=H/2でT(D4dH_m)=D4d_m（全m・格子同値）。本itemの全偶数m構造（rel=8・f・頂点on-set・relint spectrum・64 splits・パリティ定理）とPart Oの奇数m構造がD4dH_mに移送】
- (d) 11×11接続は長期レーン（不変）。
