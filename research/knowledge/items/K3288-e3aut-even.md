---
id: K3288-e3aut-even
kind: theorem-package
status: proved
topics: permutation-group, automorphism-group, product-code, minimum-weight, slice-recovery, diagonal-kernel, wreath-product, full-cycle, cell-canonicity, complete-classification, parity-case-analysis, dimension-formula, gcd
aliases: [E3AUT-EVEN, LEM-E3DIM dim(E_m x E_n x E_p) = m+n+p-3-max(e-1,0) kernel = even-sum constant triples size 2^{e-1}, LEM-E3W wt(x) = (mnp - alpha'beta'gamma')/2 with alpha' = sum_j (-1)^{x(j,0,0)} word-intrinsic sign cancellation alpha'beta'gamma' = alpha beta gamma, LEM-E3MIN min words = exactly slice families in clean regime singles exist iff axis odd and other axis even doubles always, mixed words never minimal via bilinear corner bound, E1 min = min(mn,np,2mp) E2 min = min(mn,2np,2mp) E3 min = 2 min(np,mp,mn) ties only among slice families, THM-E3AUT-EVEN Aut(E_m x E_n x E_p) = (S_m x S_n x S_p) semidirect equal-dim axis swaps for m,n,p >= 3, 4 notin dims, even factor >= 1, even dims >= 6, proof via min-word slice recovery + K3234 in-slice + wt-2 separator diagonalization with m=4 complement escape excluded, COR-K5GEN Aut(E_2^a x E_m x E_n x E_p) = S_{2^a} wreath Aut(Q'') Q'' = <1> + product, #full = (2^a-1)!((2^a)!)^{mnp-1} nu, nu = (m-1)!(n-1)!(p-1)! iff pairwise coprime else 0, mult-type elements never full cycles (pi^2 orbit-length bound / odd-N coprime contradiction), cyclic iff pairwise coprime, single class #full = |Aut|/(2^a mnp), all-odd mixed min-word observations (3,3,3) 12/27 words (3,5,5) 24/25 words (3,3,5)/(3,5,7)/(5,5,7) extras 30/35/70, obs4 min classification extends to 4-containing cases with no extras (Aut side remains H-type open)]
relations:
  - type: resolves-open
    target: K3235
    note: "open「偶数因子を含む E-code 3 因子の Aut」を THM-E3AUT-EVEN で解決 (クリーンレジーム: m,n,p >= 3・4 不在・偶数因子 >= 1・偶数次元 >= 6)。全奇側は K3235 既証のまま回帰包含で整合。"
  - type: resolves-open
    target: K3282
    note: "open_questions「k >= 5 E_2 族」の E_2^a×E_m×E_n×E_p 型 (k = a+3) を COR-K5GEN で解決: Aut = S_{2^a}≀((S_m×S_n×S_p)⋊mult)・#full = (2^a−1)!·((2^a)!)^{mnp−1}·ν・ν = (m−1)!(n−1)!(p−1)!·[pairwise coprime]・cyclic ⟺ pairwise coprime。"
  - type: depends_on
    target: K3235
    note: "全奇ケースの Aut 既証結果を回帰として引用 (min 語の予測包含 4 案例で機械整合)。全奇の混合 min 語 ((3,3,3) 27 語・(3,5,5) 25 語・(3,3,5)/(3,5,7)/(5,5,7) の extra 30/35/70) は観察記録。"
  - type: depends_on
    target: K3234
    note: "カーネルの面内作用が ⟨1⟩+E_×E_ の Aut = S×S (4 不在) であることを引用 (THM-E3AUT-EVEN の面内分類ステップ)。"
  - type: depends_on
    target: K3281
    note: "2 重商 ⟨1⟩+E_m×E_n の構造と k=3 細胞パターンを継承 (COR-K5GEN の細胞符号 Q'' 解析)。"
  - type: depends_on
    target: K3284
    note: "WREATH-FULL 全称定理の m = 2^a 適用で #full = (2^a−1)!·((2^a)!)^{mnp−1}·ν・類対応・C(c) = ⟨c⟩ を引用。"
  - type: depends_on
    target: K3287
    note: "E_2^a 因子の細胞正準性パターン (分離語の a 非依存性) を k = a+3 に拡張・a ∈ {1,2} 機械検証。"
  - type: depends_on
    target: K3223
    note: "criterion (cyclic ⟺ Aut ∋ full cycle)。"
  - type: depends_on
    target: K3276
    note: "THM-GCD-NONCYC: 非 coprime 枝で ν = 0 (grid 単一軌道計数と mult 型除外で機械確認)。"
  - type: related
    target: K3280
    note: "THM-PRODA-R と整合: N = 2^a·mnp は常に偶なので full は全て奇置換で R(∩A) = ∅。"
  - type: related
    target: K3275
    note: "4 ∈ {m,n,p} 枝の Aut 側 (H 型) は引用のまま open。obs4 機械観察: min 分類自体は 4 を含む 6 案例でもスライス予測と完全一致 (extra 0)・4 例外は Aut に現れる現象。"
artifacts:
  - research/experiments/e3auteven-2125z-20261225/README.md
  - research/experiments/e3auteven-2125z-20261225/scripts/verify_e3auteven.py
  - research/experiments/e3auteven-2125z-20261225/outputs/verify_e3auteven.json
  - research/experiments/e3auteven-2125z-20261225/outputs/verify_e3auteven.log
open_questions: "4 ∈ {m,n,p} の Aut 側 (H 型・E_4 ≅ RM(1,2) の GL(2,2) 作用) は K3275 引用のまま未解決 (min 分類は 4 込みでもスライス予測どおりであることを obs4 6 案例で観察済み)。偶数次元 = 4 のとき混合 dd 語が反対軸ダブルと tie する境界 (m=4 で σ{a,b} の補集合逃れ・対角化証明の除外条件の実体) の H 型での扱い。全奇混合 min 語の一般則 ((3,3,3)/(3,5,5) 型がスライス予測を下回る条件式) は K3235 レジームの観察のみで未整理。E_2^a×E_m×E_n×E_p×E_q (k = a+4) は未着手。下側 G wreath 一般 S_m≀G 未項目化 (K3284 から継続)。"
date: 2026-12-25
session: 2026-12-25 2100z fastlane
---

# E3AUT-EVEN: E_m×E_n×E_p 偶数因子ケースの Aut と k=a+3 族（K3288）

3 重積符号 E_m×E_n×E_p (E_d = 偶数重量符号) の偶数因子ケースの
Aut を完全分類し、E_2^a 因子を加えた k = a+3 族へ拡張する。
K3235 open (K3282 繰越) と K3282 open「k ≥ 5 E_2 族」の
E_2^a×E_m×E_n×E_p 型を解決する。

## 設定と次元

E_m×E_n×E_p: 点 (j,k,l) ∈ [m]×[n]×[p]、語
x = u⊗1⊗1 + 1⊗v⊗1 + 1⊗1⊗w (u ∈ E_m, v ∈ E_n, w ∈ E_p)。

**LEM-E3DIM**: パラメータ化のカーネルは定数トリプル
(c_m, c_n, c_p)（各 c_d = 1 は 1_d ∈ E_d ⟺ d 偶数でのみ可・
c_m+c_n+c_p = 0）で F_2^e の偶数和ベクトルと対応し、
**dim = m+n+p−3−max(e−1, 0)** (e = 偶数次元の個数)。
claim 時点の旧案 m+n+p−3−[e≥1]−[e≥2] は e ∈ {0,3} でのみ
正しく、初回機械検証が e = 1, 2 で反例を検出して修正した
((3,6,5): dim 11 = 14−3・(6,8,3): dim 13 = 17−4・(4,4,4):
7 = 12−5 は旧案と偶然一致)。系: E_2^a×E_m×E_n×E_p の
細胞符号 Q'' = ⟨1⟩+E_m×E_n×E_p の dim は
m+n+p−2−e (e ≥ 1) / m+n+p−2 (e = 0)。

## 重量公式

**LEM-E3W**: **wt(x) = (mnp − α'β'γ')/2**。ただし
α' = Σ_j (−1)^{x(j,0,0)}・β' = Σ_k (−1)^{x(0,k,0)}・
γ' = Σ_l (−1)^{x(0,0,l)} は語 x だけから定まる。各因数は
パラメータ表示の α = m−2wt(u) 等と符号差
(−1)^{v(0)+w(0)} を持つが、積では相殠して
α'β'γ' = αβγ。31 案例・全 1,522,496 語で 0 不一致。

## 最小重量語の完全分類

**LEM-E3MIN**: min 語はちょうどスライス族。

- シングルスライス (軸 d の 1 枚・wt = cross(d)、
  cross(m) = np 等): **d 奇数 ∧ (他 2 次元のいずれか偶数)**
  のとき存在 (語 (1_m, 0, 1_p+e_c) 型)。
- ダブルスライス (軸 d の 2 枚・wt = 2·cross(d)): 常に存在。
- クリーンレジーム (m,n,p ≥ 3・4 ∉・偶数因子 ≥ 1・
  偶数次元 ≥ 6) で**混合語は決して min にならない**:
  (i) 1 軸非自明 (wt(u) = s ≥ 4): wt = s·cross(d) >
  2·cross(d) ≥ min。(ii) 2 軸 (s,t ≥ 2): wt =
  p(sn+mt−2st) は双線形で許容矩形の角で最小化され
  min(2p(m+n−4), p·mn/2) に達し、各レジームの min
  (E1 (n 偶・m ≤ p): min(mn, np, 2mp)・E2 (m,n 偶):
  min(mn, 2np, 2mp)・E3 (全部偶数): 2·min(np, mp, mn))
  を上回る (n ≥ 6・m,p ≥ 3 を使用)。(iii) 3 軸:
  スライス分解 wt = p·wt₂ + r(mn−2·wt₂) ≥ p·wt₂ で (ii) に帰着。
- tie は全てスライス族同士: E1 n=2p (シングル vs ダブル)・
  E2 m=2p / n=2p / m=n (mult)・E3 等次元 (mult)。
  偶数次元 = 4 では混合 dd = 反対軸ダブルの tie、全奇小次元
  では混合語がスライスを下回る ((3,3,3) 12 < 18・
  (3,5,5) 24 < 30) 境界が存在する。

19 偶数因子案例 (dim ≤ 19) で最小語支持集合が予測と**完全一致**
(tie 構造まで: (3,10,5) 50 語 = 5+45・(3,6,3) 21 語 = 3+3+15・
(6,6,3) 33 語・(10,10,3) 90 語 = 45+45・(5,6,5) 10 語 = 5+5)。
4 を含む 6 案例でも min 集合はスライス予測どおり (extra 0・
4 例外は Aut 側のみの現象である観察)。全奇回帰 4 案例は
包含 + 値一致。

## Aut の完全分類

**THM-E3AUT-EVEN** (クリーンレジーム・全称):
**Aut(E_m×E_n×E_p) = (S_m×S_n×S_p) ⋊ (等次元軸置換)**。

証明: (1) Aut は min 語集合を保つ → スライス族を保つ。
シングルは支持集合 = スライスそのもの、ダブルは
∩_{b≠a} S_{ab} でスライス分割が復元できる (機械検証) ので、
Aut は軸スライス分割たちを置換し、誘導作用は軸置換の積。
(2) カーネル K (回復可能な全スライスを集合ごと保存) は
面内で ⟨1⟩+E_×E_ 制限符号を保ち、K3234 より各スライス内の
作用は π_l = (σ_l, τ_l) ∈ S×S (4 ∉ で H 型なし・等次元は
mult 側で別処理)。wt-2 分離語 u = e_a+e_b に対し
K(u⊗1⊗1) ∈ C を全対 {a,b} に課すと、
u(σ_l^{-1}j) + u(σ_{l'}^{-1}j) の j 独立性から
σ_l{a,b} = σ_{l'}{a,b} (∀ 対) → **σ_l ≡ σ (対角)**。
m = 4 でのみ σ_l{a,b} = [m]∖{a,b} (XOR = 1_4) の補集合逃れが
存在する (4 例外の構造的原因)。τ 側も同様。よって K は対角
(σ, τ) ∈ S_m×S_n。(3) 逆に軸内隣接交換・等次元軸転置は Aut
生成元 (機械検証)。非対角 (スライスごとに異なる置換) は
負例どおり Aut を破る。∎

全奇ケースは K3235 既証 (回帰包含で機械整合)。

## k = a+3 族への拡張

**COR-K5GEN** (a ≥ 1・m,n,p ≥ 3・クリーンレジーム):
E_2^a×E_m×E_n×E_p (2^a·mnp 点): E_2^a = 反復符号なので全語は
2^a 点細胞上定数。分離語は a 非依存 (K3287 と同一パターン) で
細胞正準性より **Aut = S_{2^a} ≀ Aut(Q'')**・Q'' = ⟨1⟩+
E_m×E_n×E_p は e ≥ 1 なら積符号と一致し Aut(Q'') =
(Π S)⋊mult (全奇は K3235)。**#full = (2^a−1)!·((2^a)!)^{mnp−1}·ν**
(K3284 WREATH-FULL の m = 2^a 適用)。

**ν の決定**: grid (σ,ρ,κ) が単一軌道 ⟺ σ,ρ,κ が全て
full cycle かつ lcm(m,n,p) = mnp ⟺ pairwise coprime、より
**ν = (m−1)!(n−1)!(p−1)!·[pairwise coprime]** (機械計数
(3,4,5) = 288・非 coprime 0)。**mult 型 (τ ≠ 1) は full
cycle にならない**: π = (σ,ρ,κ)·τ (τ = 等次元 d の軸転置)
で π² = (σ², ρκ, κρ) ∈ ΠS であり、N 偶なら π² は 2 個の
N/2-cycle を持つべきだが π² の軌道長 ≤ lcm(|σ²|, d) ≤
m·d < md²/2 = N/2 (d ≥ 3)、N 奇なら π² が N-cycle となり
pairwise coprime が必要だが等次元で gcd = d > 1 (完全列挙
216+4320+86400 個で 0 件)。よって **cyclic ⟺ pairwise
coprime** (K3223 + K3276)。pairwise coprime では
**#full = (2^a−1)!·((2^a)!)^{mnp−1}·(m−1)!(n−1)!(p−1)!
= |Aut|/(2^a·mnp) 単一類**・C(c) = ⟨c⟩・N 偶より
R(∩A) = ∅ (K3280 型)。

## 検証 (verify_e3auteven.py・決定的・ALL PASS・15.3s)

8 チェック: wformula+minclass (31 案例・全語完全列挙 1,522,496
語で wt·2+α'β'γ' = mnp・19 偶数因子案例の min 集合完全一致・
obs4 6 案例 extra 0・全奇回帰・obsmix 観察) / slicerecov /
autgens / nondiag (負例) / dimformula (12 案例) / nu (計数) /
numult (mult 型完全列挙 0 件) / k5cell (7 案例: 細胞正準性・
細胞符号 = Q''・重量 hist[2^a·w] = hist_Q''[w]・dim 公式・
Aut 生成元)。

決定性: 別 cwd 再実行で log byte-identical・JSON は
meta.elapsed_sec 以外一致 (15.29s / 15.87s)。

## エピステミック状態

LEM-E3DIM・LEM-E3W は全称証明 + 全語機械検証。LEM-E3MIN の
混合語非競合は双線形角最小化の場合分け証明 + 19 案例完全一致
(有限検証は補強で、全称性は証明による)。THM-E3AUT-EVEN は
スライス回復 + K3234 面内 + wt-2 分離語対角化の全称証明
(前提を機械検証・m=4 補集合逃れがクリーンレジーム除外の本体)。
COR-K5GEN の細胞正準性は a ∈ {1,2} 機械検証 + a 非依存性。
#full・類対応は K3284 全称定理の適用 (引用)。全奇混合 min 語は
K3235 レジームの観察記録 (K3235 の証明は引用・再証明せず)。
4 ∈ {m,n,p} の Aut 側 (H 型) は K3275 引用のまま open。
11×11 空盤 UNKNOWN 不変・verdicts 不消費。
