---
id: K3223
title: "k 個 CRT 積符号補題 (proved): E_{m_1} × … × E_{m_k} (m_r は pairwise coprime な奇数・N = Πm_r) は CRT relabel で長さ N の cyclic 符号で、定義集合は S = {0} ∪ {t ≠ 0 : #{r : t mod m_r = 0} ≤ k−2} (dim = Σ(m_r−1) = N−|S|)。双対 = {v : 各方向 r の fiber 和が i_r にわたり一定} (dim |S|)。k=2 は K3222 に帰着、k=1 は E_n 自身 (S={0}・生成多項式 x+1) に帰着し、K3221 の x+1 場合と一致する。境界 (computed・完全): gcd≠1 の E_3×E_3 は Aut = (S_3×S_3)⋊C_2 (位数 72・full 9-cycle なし) によりどの relabel でも cyclic 同値でない。偶数因子 E_2×E_n (n 奇数) は生成多項式 x^n+1 の cyclic [2n,n] 符号 (antipodal-constant)"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, grid, crt, dual-code, boundary, automorphism, even-weight-code
aliases: [k-fold product lemma, triple product code, fiber-sum dual, E3xE3 not cyclic, E2xEn doubling code, defining set at most k-2 zeros]
relations:
  - type: extends
    target: K3222
    note: "2 因子の CRT 積符号補題 (S = 軸の補集合 ∪ {0}) を k 因子へ一般化。k=2 でちょうど K3222 の S に帰着することを (5,3) で回帰検証"
  - type: related
    target: K3221
    note: "cyclic 性の機構の理論化: 直和 (E_n)^k → x^k+1 (K3221)・積 → 軸の補集合 (K3222)・k 因子積 → zero-residue 計数 (本項)・E_2 因子 → x^n+1 (本項・偶数境界)。k=1 ではすべて x+1 に合流"
  - type: related
    target: K3219
    note: "q=89 のグリッド積 E_5×E_3 は k=2 の場合。将来 m = 3·5·7 = 105 級の影例外が出れば k=3 場合の候補になる (予測的・conjectured)"
artifacts:
  - path: research/experiments/oddq-product-kfold-lemma-2250z-20261224/scripts/product_kfold_lemma.py
    role: verifier
    note: "GF(2^L) を既約多項式探索から独立構成し、積符号の第一原理構成 → CRT relabel → shift 不変性 → 零点集合 (基底評価+全語 belt-and-braces) → 独立 RREF による双対特徴づけ → 境界プローブ 3 種 (E_3×E_3 Aut 全列挙・E_2×E_n・E_2×E_2)"
  - path: research/experiments/oddq-product-kfold-lemma-2250z-20261224/outputs/product_kfold_lemma.json
    role: data
    note: "(5,3), (3,5,7), (3,5,11), (3,) の検証結果と境界プローブ結果"
  - path: research/experiments/oddq-product-kfold-lemma-2250z-20261224/README.md
    role: log
    note: "証明骨子・検証表・境界プローブの詳細"
date: 2026-12-24
---

# k 個 CRT 積符号補題

## 主張 (proved・全称)

**m_1, …, m_k を pairwise coprime な奇数・N = Πm_r とする。k 個の
グリッド積符号
C = {x(i_1,…,i_k) = a^1_{i_1} ⊕ … ⊕ a^k_{i_k} : a^r ∈ E_{m_r}}
(E_m = 長さ m の偶重量符号) は CRT relabel
t = Σ_r M_r M̄_r i_r (M_r = N/m_r・M̄_r = M_r⁻¹ mod m_r)
で長さ N の cyclic 符号になり、定義集合は
S = {0} ∪ {t ≠ 0 : #{r : t ≡ 0 (mod m_r)} ≤ k−2}
である (dim C = Σ(m_r−1) = N − |S|)。**

双対は C^⊥ = {v : 各方向 r について、他の k−1 座標で和を取った
fiber 和 s_r(i_r) = Σ_{(i_s)_{s≠r}} v が i_r にわたり一定}
(dim = |S|)。

- **k=2**: 「zero-residue ≤ 0」= 両座標とも 0 以外 → K3222 の
  S = 軸の補集合 ∪ {0} にちょうど一致。
- **k=1**: S = {0} → E_n 自身 = 生成多項式 x+1 の cyclic 符号
  (K3221 の x+1 場合と一致)。
- **k=3 の新しい内容**: 「ちょうど 1 個の剰余が 0」(軸平行
  (k−1) 次元スライス) でも消滅。「k−1 個の剰余が 0」(対角線に
  平行な 1 次元 fiber) では消滅しない (証人語を確認)。

## 証明

1. **単射性**: x ≡ 0 ⟺ 各 a^r は定数 c_r かつ c_1⊕…⊕c_k = 0。
   c_r·1_{m_r} ∈ E_{m_r} と m_r 奇より全 c_r = 0。
   dim C = Σ(m_r−1)。
2. **cyclic 性**: CRT で対角シフト (i_1,…,i_k) ↦ (i_1+1,…,i_k+1)
   は t ↦ t+1 に共役される (対角線は Z_N ≅ ΠZ_{m_r} の生成元)。
3. **S 上の消滅**: ω_r = α^{M_r M̄_r} (位数 m_r) とすると
   χ_t(x) = Σ_r [Σ_{i_r} a^r_{i_r} ω_r^{t i_r}] Π_{s≠r} [Σ_{i_s} ω_s^{t i_s}]。
   t の zero-residue 個数を j ≤ k−2 とすると、各 r について
   s ≠ r の中に t ≢ 0 (mod m_s) となるものが少なくとも
   (k−1) − (j − [r が zero]) ≥ k−1−j ≥ 1 個あり、その幾何級数は 0
   → 全ての項が vanishing factor を持ち χ_t(x) = 0。
   t = 0 は総重量 = Σ_r wt(a^r)·Π_{s≠r} m_s ≡ Σ_r wt(a^r) = 0
   (mod 2) (m_r 奇・a^r 偶重量)。
4. **締め**: S は 2-cyclotomic 閉 (2t ≡ 0 (mod m) ⟺ t ≡ 0、m 奇)。
   補集合の計数: {t : ちょうど k−1 個 zero} = ⊔_r {t : t ≡ 0
   (s≠r)・t ≢ 0 (mod m_r)} は CRT により各々 m_r−1 個で disjoint
   → |Z_N∖S| = Σ(m_r−1) → dim C(S) = N−|S| = dim C。
   C ⊆ C(S) と次元一致で C = C(S)。∎
5. **双対**: Σ_i v(i)x(i) = Σ_r Σ_{i_r} a^r_{i_r} s_r(i_r) が
   任意の (a^r) ∈ ΠE_{m_r} で 0 ⟺ 各 (s_r(i_r))_{i_r} ∈
   (E_{m_r})^⊥ = 定数ベクトル。

## 境界 (computed・完全・有限)

1. **gcd ≠ 1**: E_3×E_3 (長さ 9・dim 4) — Aut を 9! 全置換で完全
   列挙: **|Aut| = 72 = (S_3×S_3)⋊C_2・full 9-cycle は 0 個 →
   どの relabel でも cyclic 同値でない** (cyclic 同値 ⟺ Aut(C) が
   full cycle を含む。9 ∤ 72 とも整合)。補助観察: E_3×E_3 の
   重量分布 {0:1, 4:9, 6:6} は cyclic [9,4] g=(x+1)³(x²+x+1) と
   同一だが同値ではない (「重量分布どまり」の新実例)。
2. **偶数因子**: E_2×E_n (n 奇数) — E_2 = {00,11} は定数語なので
   像は「列一定」符号 = CRT 座標で antipodal-constant
   {w : w_t = w_{t+n}} = **生成多項式 x^n+1 の cyclic [2n,n] 符号**
   (n=3,5 で集合完全一致・(c,b) ↦ c⊕b は全単射 GF(2)×E_n →
   GF(2)^n・dim n)。K3221 の直和 (E_n)² (生成 x²+1) と対をなす。
3. **両方偶数**: E_2×E_2 — kernel = {(11,11)} → 像 = 反復符号
   {0000, 1111}。

## 検証 (computed・有限)

(5,3)・(3,5,7)・(3,5,11)・(3,) で: 積符号の第一原理構成 →
CRT 全単射 → shift 不変 ✓ → 零点集合が予測 S と一致 ✓
((5,3)(3,5,7) は全語 belt-and-braces で S 上消滅・S 外に証人) →
双対を独立 RREF で計算し fiber 特徴づけ + 次元一致 ✓。
評価は語について GF(2)-線形なので基底評価で零点集合決定は完全。

## エピステミック状態

補題と双対特徴づけは全称証明 (量化範囲: m_r は pairwise
coprime な奇数)。検証は構成側の有限確認。境界 1 (E_3×E_3) は
有限完全列挙による厳密な否定。境界 2 (E_2×E_n) は n=3,5 の
computed 検証 (証明も本文に記載・全称)。将来の影例外への適用
(m=105 級の k=3 候補) は conjectured。
