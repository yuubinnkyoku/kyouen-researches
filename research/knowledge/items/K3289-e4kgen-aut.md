---
id: K3289-e4kgen-aut
kind: theorem-package
status: proved
topics: permutation-group, automorphism-group, product-code, minimum-weight, weight-formula, parity-correction, slice-recovery, diagonal-kernel, wreath-product, full-cycle, cell-canonicity, complete-classification, dimension-formula, bilinear-decomposition, hadamard-degeneracy
aliases: [E4KW-AUT, LEM-KDIM dim(ΠE_{d_i}) = Σd_i−k−max(e−1,0) kernel = F_2^e even-sum constants size 2^{e−1} general k machine-verified k=2..6, LEM-KWP general-k intrinsic weight formula wt = (Πd_i − (−1)^{(k−1)·x(0)}·Πα'_i)/2 with α'_i = Σ_j (−1)^{x(0..j..0)} k odd cancels (K3288 LEM-E3W = k=3 special case) k even keeps the (−1)^{x(0)} correction (new), LEM-E4BILIN k=4 wt(x) = g1(s,t)·G0(a,b) + g0(s,t)·G1(a,b) depends only on component weights (s,t,a,b), LEM-E4MIN one-axis words wt = min(wt(u), d−wt(u))·cross(i) min = single (d odd wt(u)=d−1) or double (wt(u)=2 or d−2) support-forced single exists iff axis odd and even-among-others ≥ 1 double always mixed never minimal in clean regime (tuple-complete verification incl. (7,9,6,10)), THM-E4AUT-EVEN Aut(E_m×E_n×E_p×E_q) = (S_m×S_n×S_p×S_q) ⋊ equal-dim axis perms clean regime via K3288 adaptation min-slice recovery + in-slice 3-subtuple Aut (K3235 all-odd / K3288 even-factor both apply since 4 ∉ dims) + separator diagonalization, COR-K6GEN Aut(E_2^a×E_m×E_n×E_p×E_q) = S_{2^a} ≀ Aut(Q'') Q'' = ⟨1⟩+4-fold product #full = (2^a−1)!·((2^a)!)^{mnpq−1}·ν_4 ν_4 = (m−1)!(n−1)!(p−1)!(q−1)!·[pairwise coprime] single orbit ⟺ lcm = mnpq (proved) mult-exclusion = CONJ-MULT4 (85536-element complete enumeration 0 full cycles, general-dim inequality not transferred from k=3), OBS-E4-HAD (4,4,4,4) all 510 nonzero words have wt 128 (H-type degeneracy enters the min-word layer at k=4, unlike k=3 obs4), OBS-E4-ODD (3,3,3,3) min 36 < slice-pred 54 with 54 mixed min words (all-odd regime)]
relations:
  - type: resolves-open
    target: K3288
    note: "open_questions「E_2^a×E_m×E_n×E_p×E_q (k = a+4) は未着手」を COR-K6GEN で解決 (細胞正準性 a ∈ {1,2} 機械検証・#full・ν_4・cyclic 条件)。mult 型除外は CONJ-MULT4 として有限列挙証拠付きで明示分離。"
  - type: depends_on
    target: K3288
    note: "LEM-KWP の k=3 特例 = LEM-E3W (符号相殠)。THM-E4AUT-EVEN の面内ステップで制限符号 ⟨1⟩+E_×E_×E_ の Aut (THM-E3AUT-EVEN) を引用。4 ∉ dims により 3-subtuple は全て K3235 (全奇) or K3288 (偶数因子クリーン) の既証レジームに落ちる。"
  - type: depends_on
    target: K3235
    note: "面内制限符号が全奇のときの Aut を引用 (4 因子クリーンレジームの 3-subtuple は 4 を含まないため H 型ギャップに入らない)。"
  - type: depends_on
    target: K3284
    note: "WREATH-FULL 全称定理の m = 2^a 適用で #full = (2^a−1)!·((2^a)!)^{mnpq−1}·ν_4。"
  - type: depends_on
    target: K3287
    note: "E_2^a 因子の細胞正準性パターン (分離語の a 非依存性) を k = a+4 に拡張・a ∈ {1,2} 機械検証 (E_2^a = a 個の E_2 因子の積 = 長さ 2^a の反復符号である点に注意・E_{2^a} とは別物)。"
  - type: depends_on
    target: K3223
    note: "criterion (cyclic ⟺ Aut ∋ full cycle)。"
  - type: depends_on
    target: K3276
    note: "THM-GCD-NONCYC: 非 coprime 枝の整合 (ν_4 = 0)。"
  - type: related
    target: K3275
    note: "OBS-E4-HAD: (4,4,4,4) では 510 個の非ゼロ語が全て wt 128 でスライス族 24 語を大きく上回る混合 min 語となる。k=3 の obs4 (4 を含んでも min 分類はスライス予測どおり) と対照的に、k=4 では 4 例外が min 語層そのものに現れる。H 型 Aut 側は K3275 引用のまま open。"
artifacts:
  - research/experiments/e4kgen-2145z-20261225/README.md
  - research/experiments/e4kgen-2145z-20261225/scripts/verify_e4kgen.py
  - research/experiments/e4kgen-2145z-20261225/outputs/verify_e4kgen.json
  - research/experiments/e4kgen-2145z-20261225/outputs/verify_e4kgen.log
open_questions: "CONJ-MULT4: k=4 の mult 型 (等次元軸転置 τ ≠ 1 を含む元) の全次元での full-cycle 不成立は k=3 の π² 軌道長不等式の移植をせず有限完全列挙 ((3,3,3,3) 7776 + (3,3,3,5) 77760 = 85536 個・0 件) のみで裏付け (cyclic ⟺ pairwise coprime の ⇒ 側が推測扱い)。全奇 k=4 の混合 min 語の一般則 ((3,3,3,3) min 36・54 語は K3235 レジームの観察)。4 を含む k=4 の Aut (H 型・(4,4,4,4) の min 語層退化との関係)。一般 k ≥ 5 の任意因子 Aut。下側 G wreath 一般 S_m≀G 未項目化 (K3284 から継続)。"
date: 2026-12-25
session: 2026-12-25 2145z fastlane
---

# E4KW-AUT: 一般 k 重量公式の偶奇補正と 4 因子積符号の Aut（K3289）

4 重積符号 E_m×E_n×E_p×E_q (E_d = 偶数重量符号) の Aut を完全分類し、その基礎として一般 k 因子の次元公式と**語内在重量公式の k 偶奇補正**を確立する。K3288 open「E_2^a×E_m×E_n×E_p×E_q (k = a+4)」を解決する。

## 一般 k の次元公式

**LEM-KDIM** (全称): dim(Π_{i=1}^k E_{d_i}) = **Σd_i − k − max(e−1, 0)**
(e = 偶数次元の個数)。カーネルは定数ベクトル (c_i·1)（c_i = 1 は
d_i 偶数のみ・Σc_i = 0）で F_2^e の偶数和ベクトルと対応し、
サイズ 2^{e−1} (e ≥ 1)。k=3 は K3288 LEM-E3DIM の回帰。
機械検証: 28 案例 (k=2..6・echelon ランク)。

## 一般 k の重量公式と偶奇補正（本項目の新規核）

**LEM-KWP** (全称):
**wt(x) = (Πd_i − (−1)^{(k−1)·x(0)}·Πα'_i)/2**、
α'_i = Σ_j (−1)^{x(0..j..0)} は語 x だけから定まる。

証明: Σ_{全点} (−1)^{x} = Πα_i (α_i = d_i − 2wt(u_i)) より
wt = (N − Πα_i)/2。語内在化: α'_i = (−1)^{Σ_{l≠i}u_l(0)}·α_i で、
積をとると指数は (k−1)·Σ_l u_l(0) = (k−1)·x(0)。
**k 奇では (k−1) 偶で符号が相殠** (K3288 LEM-E3W は k=3 特例)、
**k 偶では (−1)^{x(0)} 補正が残る**。K3288 の「符号差は積で相殠」
は k=3 現象であり、k=4 では補正付き公式が正しい。
機械検証: 96,160 語 (k=2..6・0 不一致)。

## 4 因子の重量分解と最小語分類

**LEM-E4BILIN**: k=4 では wt は成分重量 (s,t,a,b) = (wt(u_i))_i
だけに依存し、**wt = g₁(s,t)·G₀(a,b) + g₀(s,t)·G₁(a,b)**
(g₁ = s(n−t)+(m−s)t・g₀ = st+(m−s)(n−t)・G₁ = a(q−b)+(p−a)b・
G₀ = ab+(p−a)(q−b))。c(j₂,j₃) = u₂(j₂)+u₃(j₃) で (j₀,j₁)-断面
の重量が決まり、その分布が (a,b) で決まる導出。

**LEM-E4MIN** (k=4・クリーンレジーム: d_i ≥ 3・4 ∉・e ≥ 1・
偶数次元 ≥ 6): min 語はちょうどスライス族。

- 1 軸語 (証明・レジーム不要): wt = min(wt(u), d−wt(u))·cross(i)。
  d 偶なら両偶で min ≥ 2・d 奇なら d−wt(u) 奇で min = 1 ⟺
  wt(u) = d−1。よって min は シングル (d 奇・wt(u) = d−1・
  support = 1 枚・u = 1+e_c 型) か ダブル (wt(u) = 2 または
  偶 d の補集合型 d−2・support = 2 枚) で support は強制される。
  **シングルは軸奇 ∧ 他 3 軸に偶 ≥ 1 のとき存在** (定数 1 を
  偶軸に担わせて実現)・ダブルは常に存在。
- 混合語 (≥2 軸非自明) は min にならない: LEM-E4BILIN により
  混合排除は (s,t,a,b) 全域の有限検証に帰着し、大きい次元でも
  完全に検証できる (mixbound4: 12 案例・(7,9,6,10) 等の列挙不能
  次元を含む・全有効タプルで wt ≤ minval ⟹ スライス型)。
  全語完全列挙でも 22 案例中 20 案例が min 集合 = スライス族
  予測と完全一致 (tie 構造まで: (3,3,3,6) は single 9 + double
  15 = 24 語)。

**OBS-E4-HAD**: (4,4,4,4) では 510 個の非ゼロ語が**全て** wt 128
(スライス族はそのうち 24 語)。k=3 では 4 を含む案例でも min 分類
はスライス予測どおりだった (K3288 obs4) のに対し、k=4 では
H 型退化が min 語層そのものに現れる。
**OBS-E4-ODD**: (3,3,3,3) は min 36 < スライス予測 54・54 語
(全奇混合レジーム・K3235 観察の k=4 版)。

## Aut の完全分類

**THM-E4AUT-EVEN** (クリーンレジーム・全称):
**Aut(E_m×E_n×E_p×E_q) = (S_m×S_n×S_p×S_q) ⋊ (等次元軸置換)**。

証明 (K3288 THM-E3AUT-EVEN の適応):
(1) min 語 = スライス族 → Aut は min 語集合を保つ。シングルは
支持集合 = 超平面そのもの・ダブルは ∩ トリック
(D_{ab} ∩ D_{ac} = H_a・d_i ≥ 3) で超平面分割が復元できる
(slicerecov4: 5 案例)。クリーンレジームでは min 族が少なくとも
1 軸の超平面分割を決定する (シングルは奇軸すべて・なければ
min-cross 軸のダブル)。
(2) カーネル K はその軸の超平面族を保ち、各超平面 H 内では
制限符号 ⟨1⟩+Π_{j≠i}E_{d_j} (3 因子) を保つ。4 ∉ dims により
3-subtuple は全奇 (K3235 既証) か偶数因子クリーン
(K3288 既証) に落ち、Aut(制限) = (ΠS)⋊mult。
(3) wt-2 分離語 (軸 j のダブルスライス語・大域符号語) の
K による像が大域符号語であることから、超平面ごとの in-slice
置換 σ^H_j{a,b} が H 非依存 (j 独立性) → σ^H_j ≡ σ_j (対角)。
m = 4 の補集合逃れは 4 ∉ dims で除外される。等次元は
mult 側 (軸置換) で別処理。∎

機械検証: autgens4 (49 生成元の基底所属・軸内隣接交換 +
等次元軸転置)・nondiag4 (非対角カーネルの負例・対角正例)。

## k = a+4 族への拡張

**COR-K6GEN** (a ≥ 1・クリーンレジーム):
**Aut(E_2^a×E_m×E_n×E_p×E_q) = S_{2^a} ≀ Aut(Q'')**・
Q'' = ⟨1⟩+E_m×E_n×E_p×E_q (e ≥ 1 なら 1 ∈ 積符号で Q'' = 積符号)。
E_2^a = a 個の E_2 因子の積 = 長さ 2^a の反復符号 (E_{2^a} とは
別物である点が k6cell 実装で判明・修正)。細胞正準性・細胞符号
一致・重量 hist[2^a·w] = hist_Q''[w]・dim 公式を a ∈ {1,2}・
6 案例で機械検証。

**#full = (2^a−1)!·((2^a)!)^{mnpq−1}·ν_4** (K3284 適用)・
**ν_4 = (m−1)!(n−1)!(p−1)!(q−1)!·[pairwise coprime]**。
grid (σ,ρ,κ,λ) の軌道長 = lcm(座標軌道長) なので full cycle
なら単一軌道 ⟺ lcm(m,n,p,q) = mnpq ⟺ pairwise coprime
(全称証明・nu4 で 320 タプル機械確認)。

**CONJ-MULT4** (推測・有限証拠): mult 型 (τ ≠ 1) は full cycle
にならない。(3,3,3,3) 全 6 τ × 1296 grid = 7776 個・
(3,3,3,5) 3 τ × 25920 grid = 77760 個の**完全列挙で 0 件**。
k=3 の π² 軌道長不等式の k=4 移植は本項目では行っていないため、
cyclic ⟺ pairwise coprime の ⇒ 側は有限列挙証拠付きの推測として
明示分離する (⇐ 側は証明済み)。

## 検証 (verify_e4kgen.py・決定的・ALL PASS・85.9s)

9 チェック: dimk (28 案例 k=2..6) / wk (96,160 語・0 不一致) /
minclass4 (22 案例・20 一致 + 2 観察) / mixbound4 (12 案例・
タプル完全検証・大次元込み) / slicerecov4 (5 案例) / autgens4
(49 生成元) / nondiag4 / k6cell (a ∈ {1,2}・6 案例) / nu4
(320 タプル) / numult4 (85,536 個完全列挙・0 件)。

決定性: 別 cwd 再実行で log byte-identical・JSON は
meta.elapsed_sec 以外一致 (85.88s / 90.69s)。

## エピステミック状態

LEM-KDIM・LEM-KWP・LEM-E4BILIN・LEM-E4MIN の 1 軸部分・
ν_4 (lcm 論法) は全称証明 + 機械検証。LEM-E4MIN の混合語
非競合は (s,t,a,b) 有限帰着で案例完全 (12 案例・大次元込み) +
全語列挙一致 (20 案例)・一般次元は双線形分解による場合分けで
成立するが本項目の検証はタプル完全検証まで。THM-E4AUT-EVEN は
K3288 適応の全称証明 (機械部品: slicerecov4・autgens4・nondiag4)。
COR-K6GEN の細胞正準性は a ∈ {1,2} 機械検証 + a 非依存性。
CONJ-MULT4 は推測 (85,536 個完全列挙で 0 件・一般次元未証明)。
OBS-E4-HAD・OBS-E4-ODD は観察記録。11×11 空盤 UNKNOWN 不変・
verdicts 不消費。
