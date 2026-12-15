---
id: K2471
title: "D4d族奇数mの真射影on-setの全称決定 (D4D-PROJ): 射影足の記号閉形式 P/(2Δ)（Cramer・Frac多項式）とSturm根計数による on-set(p_F(m²))==W*_F for ALL odd m≥3 の機械証明（全284面）。半径補題 ρ²(M)≤7/9 on [9,∞)（Sturm）から on-set⊆window・β'∈{−1,0,1}³。S∞≤0（全7668ペア）・有界ペア6950は帯空（H_num根ゼロ）・尾ペア718は拡大極限帯（ε₁+√(H∞+ε_A+ε₂)・M₀=max(9,⌈2C/lc⌉+1)・実測M₀=9）で候補5334件全てNum>0（Sturm・フォールバック0回）。W*メンバー754件はNum≡0（恒等・M>0普遍tight）。relint帰属のM非依存性: ⟸は制約多項式G_w>0 on [9,∞)（196面×rel\S全機械検証）・⟹は3行の平均値論法。真射影統計 {1d:1:64,1d:4:80,2d:2:24,2d:3:90,3d:2:26} の全称確定・relint 196面（80辺+90四角+26 facet）/非relint 88面（64辺+24三角形）。Delaunay胞f-vector (5,10,10,5)/(8,24,32,16) の明示的組合せ証明（単体: 重心座標φ_iで全31部分集合が露出顔・交叉: λ=G⁻¹(x−c)で80 (S,ε)顔・対蹠対平均値論法・cellFvector交差検証）。41,938 checks failures=0・3回byte-identical"
kind: proposition
status: proved
topics: [geometry, variants, verification, lattices]
aliases: [D4D-PROJ, D4D-TRUE-PROJECTION-ONSET-UNIVERSAL, D4D-PROJECTION-FOOT-RELINT-UNIVERSAL, D4D-CELL-FVECTOR-EXPLICIT]
relations:
  - {type: proves, target: K2469, note: "次課題(a)『真射影統計の全称化: 射影足のrelint帰属とon-set size {1d:1/4, 2d:2/3, 3d:2}の一般m証明』を決着。射影足p_F(M)=P/(2Δ)をM多項式の記号閉形式化（r=1 facetはΔ=c²+|b|²M・p=w_F/2直接構成・fi=320/321のb=0,c=±2面はΔ定数でJres/N2恒等ゼロ・次数−∞扱い）。on-set普遍性の証明は3段階: (1)半径補題 ρ²(M)=(M|P_β|²+P_j²)/(4Δ²M)≤7/9 for ALL M≥9（grho=28Δ²M−9M|P_β|²−9P_j²≥0・Sturm・全284面）⟹ on-setメンバーは|w'|≤2ρ<2でwindow内・β'∈{−1,0,1}³。(2)W*⊆on-set: tie多項式Num≡0（恒等・754メンバー全て・M>0で普遍tight）。(3)on-set⊆W*: S∞=|p∞−b₀|²−|p∞−b'|²≤0（全7668ペア機械検証）のもと有界ペア6950件（S∞<0 or S∞=0∧H∞<0）はH_numの(9,∞)根ゼロ（Sturm）で帯空・尾ペア718件（S∞=0∧H∞≥0）は拡大極限帯 |j'−q∞|≤ε₁+√(H∞+ε_A+ε₂)（ε₁=C₁/(lc·M₀)・ε_A=ε₁(2|j₀|+2|q∞|+ε₁)・ε₂=C₂/(lc²·M₀)・Δ≥(lc/2)M^deg評価・M₀=max(9,⌈2C_pp/lc⌉+1)・実測全面でM₀=9）+[9,M₀)奇数平方厳密帯の候補5334件（W*外・パリティ付き）全てNum>0 on [9,∞)（Sturm・Cauchy boundフォールバック0回）。⟹ on-set(p_F(m²))==W*_F for ALL odd m≥3（全284面）。relint帰属: ⟸（W*=={0}∪always(F)⟹足∈relint）はrel\S(F)各wのG_w=Δ(M|b|²+c²)−M(b·P_β)−cP_j>0 on [9,∞)（Sturm・196面全機械検証）・⟹（足∈relint at some M≥9⟹W*=={0}∪always(F)）は平均値論法3行（アフィン関数はconv上≤0・relint点で0なら全頂点で0）でrelint帰属はM非依存。分類: relint 196面=80辺+90四角+26 facet・非relint 88面=64辺+24三角形。真射影統計{1d:1:64,1d:4:80,2d:2:24,2d:3:90,3d:2:26}が全称確定（K2469の12値census・pinと同一値）"}
  - {type: proves, target: K2469, note: "次課題(c)『Delaunay胞f-vector (5,10,10,5)/(8,24,32,16)の明示的組合せ証明のkit内実装』を決着。単体胞40: 常時tie集合5点組の差4本det≠0（Frac行列式det4frac）でアフィン独立・重心座標関数φ_i（[v_j,1]x=e_i・5×5厳密解・φ_i(v_j)=δ_ij検証）でu_T=Σ_{i∉T}φ_iの頂点argmin==Tを全31非空部分集合で要素検証⟹全31が露出顔・affineDim分類でf=(5,10,10,5)・Euler 0。交叉多面体胞16: 重心cに関する4対の対蹠対+rank4・λ(x)=G⁻¹(x−c)（成分方程式の転置系をsolveN・λ(c±g_i)=±e_i検証）で16 facet（u_ε max=1・argmax={c+ε_ig_i}）と80 (S,ε)顔（f_{S,ε} max=1・argmax={c+ε_jg_j: j∈S}）を要素検証⟹f=(8,24,32,16)・Euler 0。対蹠対を含む部分集合はu(c)=avg(u(v))=max（平均値論法）で全8点argmaxとなりproperになり得ない。全56胞で独立実装cellFvectorとf-vector一致（交差検証）"}
  - {type: extends, target: K2423, note: "D4d族奇数mの面構造解析の完成: 頂点・面格子・f-vector（K2423/K2469）に加え真射影on-set・relint帰属・胞f-vectorが全て全称機械証明され、奇数側の残る全称課題が消滅（11×11は別軸・長期レーン）"}
  - {type: verifies, target: K2469, note: "per-m census m∈{3,5,...,25}奇数12値でper-face window on-setがW*と集合単位で一致（284面×12値）・ヒストグラムはK2469出版pin（12値同一値）と一致（相互検証・独立実装のfootAtM/windowDK経路）"}
artifacts:
  - {path: research/experiments/diag-d4d-proj-2218z-20261215/scripts/d4d_proj.js, role: verifier, note: "真射影on-set全称kit（純JS・依存なし・決定論的・BigInt Frac・float不使用・自己sha256）。K2469 base 1-776行verbatim+橋渡し部+Part S（Sturm）+Part P+Part V+Part C。41,938 checks failures=0・3回byte-identical・約16秒"}
  - {path: research/experiments/diag-d4d-proj-2218z-20261215/output/log.json, role: data, note: "正本（117,175 bytes・3回byte-identical・universal層partP per_face（W*・pinf・qinf・relint・cands）+partV cells+census 12値完全データ+pin照合）"}
  - {path: research/experiments/diag-d4d-proj-2218z-20261215/output/run1.log, role: data, note: "実行stdout（3回byte-identical・sha256 a5c764c3…・stderrは環境由来node警告のみ・PIDはrunごとに異なる）"}
  - {path: research/experiments/diag-d4d-proj-2218z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest（script・log.json・run{1,2,3}.{log,err}）"}
---

# D4d族奇数mの真射影on-setの全称決定 (D4D-PROJ)

K2469（D4D-FACE）は重心規約のrelint on-setスペクトラムを全称決定したが、
真射影統計 {1d:1:64, 1d:4:80, 2d:2:24, 2d:3:90, 3d:2:26} は12値census止まり
（次課題(a)）、Delaunay胞f-vectorは標準帰結の文書化のみ（次課題(c)）だった。
本itemは両方を1検証kitで決着し、D4d族奇数mの面構造解析を完成させる。

## 1. 記号射影足とon-set普遍性（K2469(a)決着）

各面F（dim≥1・284面）の0からaff(F)への射影足をM=m²の有理関数
p_F(M)=(P_β,P_j)/(2Δ(M))として記号閉形式化（Cramer・Frac多項式・
r=1 facetは直接構成）。on-set普遍性 on-set(p_F(m²))==W*_F（m=3基準）は:

- **半径補題**: ρ²(M)=|p_F(M)|² ≤ 7/9 for ALL M≥9
  （grho=28Δ²M−9M|P_β|²−9P_j²≥0をSturm・全284面）。
  帰結: on-setメンバーは|w'|≤2ρ<2ゆえwindow（|x|²≤4）内・β'∈{−1,0,1}³。
- **W*⊆on-set**: tie多項式Num≡0（恒等・754メンバー・M>0で普遍tight）。
- **on-set⊆W***: S∞≤0（全7668ペア）のもと、
  有界ペア6950件はH<0 on (9,∞)（H_num根ゼロ・Sturm）で帯空。
  尾ペア718件は拡大極限帯（ε₁+√(H∞+ε_A+ε₂)・M₀=max(9,⌈2C_pp/lc⌉+1)
  ・実測M₀=9で全領域被覆）+[9,M₀)奇数平方厳密帯の候補5334件全て
  Num>0 on [9,∞)（Sturm・フォールバック0回）。

⟹ **on-set(p_F(m²))==W*_F for ALL odd m≥3**（全284面・全称機械証明）。

## 2. relint帰属のM非依存性

- ⟸: W*=={0}∪always(F)の面（196面）でrel\S(F)各wの制約多項式
  G_w>0 on [9,∞)（Sturm）⟹ 足∈relint for ALL M≥9。
- ⟹: 足があるM≥9でrelintなら、W*のtie（w'·p=h_{w'}）とアフィン関数の
  平均値論法（conv上≤0・relint点で0なら全頂点で0）でw'∈always(F)
  ⟹ W*=={0}∪always(F)。
- 分類: **relint 196面=80辺+90四角+26 facet・非relint 88面=64辺+24三角形**
  （M非依存）。真射影統計 {1d:1:64, 1d:4:80, 2d:2:24, 2d:3:90, 3d:2:26}
  が全称確定。K2469の3規約対比（重心{1,2,3,4,5,8}・真射影{1,2,3,4}・
  混合{1,2,4,5,8}）のうち真射影規約が全称機械証明に格上げ。

## 3. Delaunay胞f-vectorの明示的組合せ証明（K2469(c)決着）

- **単体胞40**（f=(5,10,10,5)）: 重心座標関数φ_i（5×5厳密解）で
  u_T=Σ_{i∉T}φ_iのargmin==Tを全31非空部分集合で要素検証。
  全31部分集合が露出顔。
- **交叉多面体胞16**（f=(8,24,32,16)）: λ(x)=G⁻¹(x−c)で16 facetと
  80 (S,ε)顔を要素検証。対蹠対を含む部分集合はu(c)=avg(u(v))=max
  （平均値論法）でproperになり得ない。
- 全56胞で独立実装cellFvectorと一致（交差検証）・Euler 0。

## 4. 12値census相互検証

m∈{3..25}奇数12値でper-face on-setがW*と集合単位で一致・
ヒストグラムはK2469出版pinと一致（独立実装経路）。

## 5. スコープの区別（エピステミック）

- **全称機械証明**: on-set普遍性・半径補題・S∞≤0・帯分類・候補排除・
  relint制約G_w>0・Num≡0恒等・胞f-vector・cellFvector交差検証。
- **証明文（初等・機械検証外）**: relint⟹方向の平均値論法（3行）・
  対蹠対部分集合の非proper性・露出顔==顔の標準対応。
- **有限census**: 12値（相互検証）。
- 11×11空盤はUNKNOWN（不変）・verdicts不消費・check.py/build.py未実行
  （repo checkoutなし・fast-lane慣例・開示）。PC到達不可（scheduled task）。

## 6. 検証

kit: research/experiments/diag-d4d-proj-2218z-20261215/
（scripts/d4d_proj.js 76,231 bytes・output/log.json 117,175 bytes・
run{1,2,3}.{log,err}・MANIFEST-sha256・README.md）。
**41,938 checks failures=0**・3回実行stdout byte-identical
（sha256 a5c764c3…）・log.json決定論的（sha256 31a8adbd…）。
stderrは環境由来node [UNDICI-EHPA]警告のみ。約16秒。

## 7. 次課題

- (a) K2427（D4D-PARITY）の偶数m側に対応する真射影on-set解析
  （偶数mは4-box面がGram特異のため射影足の取り扱いが本体課題）。
- (b) 11×11接続は長期レーン（不変）。
