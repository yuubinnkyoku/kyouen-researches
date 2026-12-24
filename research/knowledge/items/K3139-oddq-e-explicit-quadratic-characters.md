---
id: K3139
title: "E 行列の明示的平方剰余記号表現 V5(奇数 q ノルム模型、HB の系として全称、抽出は q ∈ {5,...,19} で計算): 偶数ケースの ±1 係数行列 E(K3133)の全成分は GF(q) の明示的な元の平方剰余記号 E[j][P] = χ_q(X[j][P]) と書ける。X[j][τ_j] = N(接線点)/g2^{τ_j}、X[j][P] = xsec(j,P)·xu(P)^{[c_P(j)=i2_P]}(xsec = N(割線点)/g2^{c_P(j)}、xu = N(r0)N(r0′)/g2^{i1+i2} は根なし Vieta)で、いずれも GF(q)* に属する(HB の証明が示す g2^{λ−c}·(GF(q)*)² 分解から)。これにより Gram 行列 G = E^T E の成分は行にわたる平方剰余特徴和 G[Q][P] = Σ_j χ_q(X[j][Q]·X[j][P]) になる。構造観察(計算): 行不変量 t_j とペア不変量 t_P は同一の集合 T ⊂ GF(q)(|T| = h)を動き、τ は t を保存(t_{τ_j} = t_j)。行・列因子で正規化した R は Toeplitz(t_j − t_P)/Hankel(t_j + t_P)/乗法(t_j/t_P)のいずれの構造も持たない(全 q ∈ {5,...,19} で否定、group-determinant 因子分解への単純な道は閉じている)"
kind: proposition
status: proved
topics: [geometry, algebra]
aliases:
- Corollary of Lemma HB (K3136, universal): every E entry is the quadratic character of an EXPLICIT GF(q) element. N/g2^c = g2^(lambda-c) * (GF(q)*)^2 with lambda - c in {0, q+1} and g2^(q+1) in GF(q)*, so N/g2^c is in GF(q)*; hence E[j][tau_j] = chi_q(N(tangent point)/g2^tau_j) and E[j][P] = chi_q(xsec(j,P) * xu(P)^[c_P(j)=i2_P]) with xsec = N(secant point)/g2^{c_P(j)}, xu(P) = N(r0)N(r0')/g2^{i1+i2} (root-free Vieta, Lemma VI)
- V5 verification (computed, q in {5,...,19}): all (j,P) extracted, X in GF(q)* confirmed by the split (b-component 0), chi_q(X) equals the model half-bit products everywhere - ALL PASS
- consequence: G = E^T E entries are quadratic character sums over rows, G[Q][P] = sum_j chi_q(X[j][Q] X[j][P]) - the direct input for the Jacobi-sum route to (U1) det(E_q) != 0
- structure observations (computed, q in {5,...,19}): the row invariant t_j (line_t of cprime_data.py) and the pair invariant t_P range over the SAME set T subset GF(q) with |T| = h, and tau preserves t (t_pair[tau_j] = t_row[j] for every row); after removing row/column factors (which only twist E by diagonal sign matrices, changing det E by +-1), the normalized R has NO Toeplitz (t_j - t_P), Hankel (t_j + t_P), or multiplicative (t_j / t_P) structure at any q
evidence: HB(K3136、proved)の系として全称。抽出・照合は cprime_chars.py(V5、q ∈ {5,...,19} ALL PASS、outputs/chars_small.json + chars_big.json、X 行列・xu・t_row・t_pair の全データ収録)。模型データは oddq_norm_model.py 系(q ≤ 19 は高速構築)。
relations:
- type: derived_from
  target: K3136
  note: "HB の g2^{λ−c}·(GF(q)*)² 分解の直接の系。E の成分が GF(q) 明示元の χ_q になることが言える"
- type: supports
  target: K3134
  note: "G の成分 = 平方剰余特徴和という U1 への Jacobi 和路線の入力データ(X 行列を q ≤ 19 で全文収録)"
- type: related
  target: K3133
  note: "E の成分構造(δ·w)をそのまま明示元に変換"
---

## 主張

1. **HB の系(status: proved、全称)**: E の全成分は明示的な
   GF(q)* 元の平方剰余記号。
2. **V5(status: computed、q ∈ {5,...,19})**: 抽出した X が
   GF(q)* に入り、χ_q(X) が模型値と全点一致。
3. **構造観察(status: computed)**: T_row = T_pair、τ は t 保存、
   正規化後に Toeplitz/Hankel/乗法構造なし。

## 意義

- U1(det E_q ≠ 0 の全称証明)への Jacobi 和路線の入力が
  「模型の幾何データ」から「GF(q) の明示的な元の族」に変わった。
  G[Q][P] = Σ_j χ_q(X[j][Q]X[j][P]) を特徴和として評価する
  次段の土台。
- 負の結果も記録: 行・列因子の除去後も t_j − t_P 型の
  group-determinant 構造はない。E の非対角の小ささ
  (q=37 で |G| ≤ 5)の説明は、単純な行列構造ではなく
  特徴和の評価(Weil 型境界や Jacobi 和の明示評価)に求めるべき。

## 根拠

- 全称部分: HB(K3136)の証明から即座(λ−c ∈ {0, q+1} と
  g2^{q+1} ∈ GF(q)*)。
- 計算部分: cprime_chars.py による抽出と独立照合(q ≤ 19、
  全 (j,P))。X・xu・t_row・t_pair の全データは
  outputs/chars_small.json・chars_big.json。

## 限界・今後

- X の族 {X[j][Q]·X[j][P]}_j の特徴和としての同定(Jacobi 和
  または有理関数の χ_q 和への帰着)が次段。t_j 依存性の
  有理関数表現は単純な形でないことが観察されている。
- q ≥ 23 への抽出拡大は構築時間の制約(数分/q)で未実施。
