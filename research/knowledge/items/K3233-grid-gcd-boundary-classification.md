---
id: K3233
title: "gcd≠1境界の完全分類（奇数2因子grid）: 奇数m,n≥3に対し grid(E_m,E_n) がcyclic同値 ⟺ gcd(m,n)=1、かつ Aut(grid) = (S_m×S_n)⋊[C_2 iff m=n]。K3232がopenとして残した『gcd≠1境界でgridがcyclicになる条件の分類』を2因子奇数ケースで解決。証明は初等（Whitney不要）: G^⊥ = Z⊕span{J}（Z=K_{m,n}サイクル空間・J=全1語・m,n奇数なのでJは奇重量でZの外）→ mod-J引数で Aut(G) = {π : π(Z)=Z} → Zの重量4要素はちょうど2×2正方形 → 同行ペアm−1・同列ペアn−1・対角1の正方形計数で行列構造を復元しAutを確定 → (ρ,κ)のcell上軌道数はΣ_{c,d}gcd(c,d)なので単一mn-cycle ⟺ ρ,κフルサイクルかつgcd(m,n)=1（m=nの転置要素はσ²が純要素になりm奇では排除）。Aut定理と独立な計算ルート2本も添付: 次元ルート（(3,3),(3,9),(5,5),(7,7),(9,9),(5,15),(5,25)では[mn,m+n−2] cyclic符号がそもそも存在しない）・重量分布ルート（(3,15)全9符号・(3,21)全168符号がgridと不一致）。K3223側注の『cyclic』ラベル誤りを修正（x^9+1はsquarefree・[9,4] cyclic符号は存在しない）。k≥3因子はconjecture・偶数を含む一般分類はopen"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, grid, gcd-boundary, automorphism, cut-space, cycle-space, bipartite-graph, weight-distribution, permutation-equivalence
aliases: [gcd boundary classification, grid automorphism group, mod-J argument, square hypergraph reconstruction, dimension route, weight-distribution route, cyclic equivalence boundary]
relations:
  - type: resolves-open
    target: K3232
    note: "K3232がopenとして記録した『gcd≠1境界（K3223 E_3×E_3非cyclic・cyclicになる条件の分類）』の2因子奇数ケースの解決。CRT積フレームワークは互いに素側（K3227-K3232閉形式）と非互いに素奇数側（本項の正確な境界）の両側で閉じた"
  - type: related
    target: K3223
    note: "E_3×E_3非cyclicはm=n=3特殊化。Aut計算を9!全列挙で再検証（72要素・最大軌道6）。側注の『cyclic』ラベルを修正: x^9+1はsquarefreeで[9,4] cyclic符号は存在せず（cyclic dims={0,1,2,3,6,7,8,9}）、K3223が挙げた g=(x+1)^3Φ_3 の符号はcyclicでない多項式符号だがその重量分布{0:1,4:9,6:6}はgrid(3,3)と一致（機械確認）。非cyclicity結論自体は正しく定理の特殊化になる"
  - type: extends
    target: K3222
    note: "K3222の互いに素方向（⟸）に非互いに素方向（⟹）を補い、⟺で確定"
  - type: related
    target: K3225
    note: "m=2例外は定理の仮定が使われる3点（J奇重量・m,n≥3・m²奇の転置除外）の失敗点そのもの。(2,2)は反復符号でAut=S_4が(S_2×S_2):C_2より真に大きくτ要素が4-cycle、(2,偶数n)はS_2×S_nに2n-cycleがないのにcyclic（K3225の重複構造）。（2,2),(2,4)語レベルで再確認"
  - type: related
    target: K3226
    note: "52例外はすべてcyclic同値確定済み。定理より奇数2因子gcd>1のgridはどの例外とも同型になり得ない（同型はcyclic同値性を保存するため）→例外の構造分類における探索空間の制約"
  - type: related
    target: K3227
    note: "互いに素仮定が奇数2因子では必要条件でもあることが確定（十分性のみだったところを⟺に強化）"
  - type: related
    target: K3230
    note: "k≥3・偶数系では互いに素が必要条件かどうかは未確定（k≥3はconjecture・偶数系はopen）"
artifacts:
  - path: research/experiments/oddq-grid-gcd-boundary-0155z-20261225/scripts/grid_gcd_boundary_verify.py
    role: verifier
    note: "S1-S11全チェック（stdlibのみ・決定的・~88秒・exit 0）: S1構造15奇数ペア G=cut^even・G^⊥=Z⊕span J、S2 wt4(Z)=正方形、S3ペア正方形計数(m−1,n−1,1)、S4 (3,3)全9!列挙Aut=72、S5単一mn-cycle census 16ペア、S6 k因子純積census、S7次元ルート15ペア、S8重量分布ルート、S9 K3223側注修正、S10構成的陽性制御、S11混合/偶数系cut特徴付け+ペアごと非cyclicity+m=2語レベル再確認"
  - path: research/experiments/oddq-grid-gcd-boundary-0155z-20261225/outputs/grid_gcd_boundary_verify.json
    role: data
    note: "チェック別記録・ペア別次元/重量分布ルート結果・決定的（再実行でbyte-identical・runtimeはlogのみでJSONから除外）"
  - path: research/experiments/oddq-grid-gcd-boundary-0155z-20261225/README.md
    role: proof
    note: "定理の完全証明（Lemma 1-6: 構造補題・mod-J引数・最小サポート=正方形・正方形計数による行列復元・cyclic判定基準・軌道数公式と転置排除）・独立ルート2本の仕様・エピステミック状態"
date: 2026-12-25
---

# gcd≠1境界の完全分類（奇数2因子grid）

## 主張 (proved・全称)

奇数 m, n ≥ 3・N = mn・E_n = 偶重量符号とする。

**定理 (T)**: grid(E_m, E_n) = (1⊗E_n)+(E_m⊗1) が長さ mn の cyclic符号と
置換同値 ⟺ gcd(m, n) = 1。

さらに **Aut(grid) = (S_m×S_n)⋊[C_2 iff m=n]**（位数 m!n!・m=nのとき
倍増）。

## 証明（完全版は kit README・Lemma 1-6）

1. **構造**: G = cut(K_{m,n})^even（偶重量カット）・
   G^⊥ = Z ⊕ span{J}（Z = K_{m,n}のサイクル空間・J = 全1語）。
   m,n奇数なので cut δ(S_R,S_C) の重量 ≡ |S_R|+|S_C| (mod 2)・
   Jは奇重量でZ（偶重量空間内）の外。次元計算で両方とも等号が確定。
2. **mod-J引数**: 全座標置換はJを固定するので
   π(Z⊕span J) = π(Z)⊕span J。π(Z), Z ⊆ 偶重量空間・J ∉ 偶重量空間
   から π(Z)⊕span J = Z⊕span J ⟺ π(Z) = Z（z+Jの重量は mn−wt(z)
   で奇）。よって Aut(G) = Aut(G^⊥) = {π : π(Z) = Z}。
3. **最小サポート**: Zの重量4語はちょうどC(m,2)C(n,2)個の2×2正方形
   → π(Z)=Z ⟺ πが正方形集合を置換。
4. **正方形計数による復元**: 異なる2セルを同時に含む正方形の個数は
   同行 m−1・同列 n−1・対角 1。m≠n（ともに≥3奇数）なら3値が
   pairwise distinctで行・列の同値関係が正方形集合のみから定義可能
   → π=(ρ,κ)∈S_m×S_n。m=nなら「同行または同列」（個数 n−1≥2 vs 1）
   が定義可能で、rook graphの極大クリーク=行・列、同型の2直線は
   非交差・行と列は1セルで交わることから型の全局保存か全局交換
   （転置）のみ → Aut = (S_m×S_m)⋊⟨τ⟩。((3,3)で9!全列挙し
   72要素と一致)
5. **cyclic判定基準**: 長さNの符号がcyclic同値 ⟺ Aut がN-cycleを含む
   （標準relabeling）。
6. **軌道数公式**: (ρ,κ)のcell上の軌道数は Σ_{c∈cyc(ρ),d∈cyc(κ)}
   gcd(c,d)（各サイクル対でCRT）。単一mn軌道 ⟺ ρ,κともフル
   サイクルかつ gcd(m,n)=1。m=nの転置要素 σ=(ρ,κ)τ は
   σ²=(ρκ,κρ) が純要素で、m²奇よりσが単一m²-cycleならσ²もそう
   であるべきだが純要素でそれは不可能（gcd(m,m)=m≥2）→ 転置要素
   はm²-cycleでない。

**組み立て**: gcd=1 → (フル行cycle, フル列cycle) ∈ S_m×S_n ⊆ Aut(G)
が単一mn-cycle（構成的にgrid語集合を保存することも確認）→ cyclic同値。
gcd>1 → Aut内に単一mn-cycleなし → 非cyclic。∎

仮定「奇数・≥3」が使われる3点と、その外での失敗（すべてcensusで文書化）:
- J奇重量（mod-J引数）: 偶数mnで失敗。(2,2)は反復符号でAut=S_4。
- m,n≥3: m=2・n偶ではS_2×S_nに2n-cycleがないのにcyclic（K3225）。
- m²奇（転置排除）: m=2がちょうど例外で、(2,2)ではτ要素が4-cycle。

## Aut定理と独立な計算ルート（ペアごと有限完全）

- **次元ルート**: N奇では x^N+1 = ∏_{d|N} Φ_{2d}(x) でcyclic符号の
  次元は {φ(d) : d|N} の部分和。(3,3),(3,9),(5,5),(7,7),(9,9),(5,15),
  (5,25) では m+n−2 が部分和でない → **[mn, m+n−2] cyclic符号が
  存在しない**（Aut定理不使用の非cyclicity）。互いに素制御
  (3,5),(3,7),(5,7),(5,9) は到達可能（当然）。
- **重量分布ルート**: 次元が到達可能な (3,15)（9符号）・(3,21)
  （168符号）は全列挙してどれもgridの重量分布と不一致。陽性制御:
  互いに素ペアではgridの重量分布がCRT予測のcyclic符号と一致
  （grid構築がrepo慣例と整合）。(9,15),(15,15) は次元到達可能だが
  因子次数36/60で列挙不可（定理のみでカバー・その旨記録）。

## K3223側注の修正

x^9+1 = (x+1)(x²+x+1)(x⁶+x³+1) はsquarefree・長さ9のcyclic符号の
次元は {1,2,6} の部分和 = {0,1,2,3,6,7,8,9} → **[9,4] cyclic符号は
存在しない**。K3223の側注が挙げた g=(x+1)³Φ₃ の符号はcyclicでない
多項式符号（g ∤ x^9+1）だが、その重量分布 {0:1,4:9,6:6} はgrid(3,3)
と一致（機械確認）。よって側注の「cyclic」ラベルは誤り。E_3×E_3
非cyclicityの結論自体は正しく、定理のm=n=3特殊化。

## 混合/偶数系（computed・有限）

- cut特徴付け（包含+次元一致で検証・(3,4),(3,8),(5,4),(9,6),(4,4),
  (4,6),(6,8),(4,12)）: m奇n偶 → grid = {δ(S_R,S_C) : |S_C|偶}、
  両偶 → grid = {δ : |S_R|,|S_C|偶}（dim m+n−3）。
- ペアごと非cyclicity: (4,4) 4368符号・(4,6) 2472符号は重量分布
  ルート完全、(9,6),(6,9) は次元ルート完全。(6,8),(4,12) は次元
  到達可能だが~5M/~18M符号で未列挙（主張しない）。
- 偶数系の一般分類はopen（mod-J引数が失敗するためAutすら未確定）。

## k≥3（conjecture・定理として主張しない）

純積部分 Π S_{n_r} の単一N-cycle ⟺ pairwise coprime は軌道数公式
Σ∏c_i/lcm(c_i) とcensus（(3,3,3),(3,3,5),(3,5,5)陰性・(3,5,7)構成的
105-cycle陽性）で支持されるが、k部完全ハイパーグラフのサイクル空間
のAutがハイパーグラフ自己同型と一致するか（Lemma 2-4の類似）が
未確立のため、全体の分類はconjectureとして記録。

## 検証 (computed・有限)

S1-S11全PASS（仕様はartifacts参照）・決定的（再実行でJSON
byte-identical・sha256 21fadf60…）・~88秒・exit 0・stdlibのみ・
check.py/build.py未実施（repo checkoutなし・慣例開示）。

## エピステミック状態

(T)とAut公式は全称証明（Lemma 1-6・有限成分はすべて機械検証）。
次元/重量分布ルートはペアごと有限完全（Aut定理と独立）。(6,8),
(4,12) は未列挙・未主張。(9,15),(15,15) は定理のみでカバー。
k≥3はconjecture。偶数系一般分類はopen。11×11空盤はUNKNOWN不変・
verdicts不消費。K番号は仮番号扱い (AGENTS.md)。