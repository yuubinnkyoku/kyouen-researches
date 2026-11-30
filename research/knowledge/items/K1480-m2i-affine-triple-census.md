# K1480 — M_{2^i} アフィン共線3点組の全称理論 (定理R・定理T'・arc判定)

- **kind**: proposition
- **status**: proved
- **date**: 2026-11-30
- **aliases**: M_{2^i} triple census; affine collinear triples of monomial arc; Theorem R line parametrization; Theorem T' nonzero-t corrected count; gcd(i,h)=1 arc criterion
- **depends_on**: K1459, K1460, K1469, K1477
- **artifacts**: research/experiments/ag2q-m2i-affine-triple-census-20261130/
- **scope**: char-2 PG(2,q), q=2^h; monomial set M_{2^i} = {(t^{2^i},t,1)} ∪ {N,INF}; universal statements over all h and all i mod h; corrections are conjecture-free proofs
- **relations**: extends K1477 (arc map observation → full proof); gives-second-proof-of K1460 (Theorem M via parametrization); extends K1459 (Theorem T); connects-to K1469 (q−2 hyperoval as d=2^i, i≡−1 mod h case of gcd criterion)

## 主張

### 定理R (直線のパラメトライズ・全称)

g := gcd(i,h)、F_{2^g} ⊂ GF(q) は Frobenius 固定体として:

1. c ≠ 0, a に対し ℓ(a,c) := {P(a+cu) : u ∈ F_{2^g}} ∪ {方向点} は
   射影直線で、ℓ(a,c) ∩ A = {P(a+cu) : u ∈ F_{2^g}}、交点数はちょうど 2^g。
2. A の 2 点を含む直線はすべて ℓ(a,c) 形; 直線と A の交点数は 0/1/2^g のみ。
3. ℓ(a,c) = ℓ(a',c') ⟺ c' ∈ cF_{2^g}^*, a' ∈ a + cF_{2^g}。
4. N・INF はどの ℓ(a,c) にも乗らない; A の共線3点組はすべてアフィン点。
5. 多重点直線数 L = q(q−1)/(2^g(2^g−1)) (K1460 定理M の L_{2^g} と一致)。
6. P(0) を含む多重点直線は L0 = (q−1)/(2^g−1) 本。

### 定理T' (非零 t 規約の精密計数)

  T_nonzero = q(q−1)(2^g−2)/6 − (q−1)/(2^g−1)·C(2^g−1,2)
            = (q−1)(2^g−2)(q−3)/6

これは K1477 が有限実験で示した「P(0) 補正後の非零3点組計数」の全称閉形式。
K1459 定理T (T_all = q(q−1)(2^g−2)/6) からの差分が P(0) を含む組。

### 系A (arc 判定・全称)

A の非零 t 部分が arc ⟺ gcd(i,h) = 1。
Segre 型 gcd 条件 (d=8 カラム) と偶奇二分法 (d=4 カラム) を統一全称証明。

### 系B

K1477 の d ∈ {2,4,8} カラム全値 (h=3..8) が閉形式で再現。
d=16 カラム予言: h=3..8 → 0, 455, 0, 1281, 0, 150535。
d=32 カラム予言: h=3..8 → 0, 0, 4495, 0, 0, 0 (EXHAUSTIVE 一致確認)。
455 = C(15,3)、4495 = C(31,3) は 2^i ≡ 1 (mod q−1) 縮退 (L=1, 2^g=q) の場合。

### 系C

i ≡ 0 (mod h) の縮退も含む全 (i,h) で成立 (2^g = q のとき L=1・T_nonzero = C(q−1,3))。

## 証明・検証

- 証明: Frobenius 加法性 x ↦ x^{2^i} の GF(2)-線形性のみの初等議論
  (PROOF.md §1-2)。外部引用なし。
- 検証: probe_k1478.py (216 checks・2走 byte 同一・out sha 19bfd15d…)、
  verify_k1478.py (独立第二実装: 第二原始多項式、carryless GF、μ-first
  正規化、各行直接再構成、全指数完全3点列挙; 168 checks・2走 byte 同一・
  out sha 6d0c3232…)。
- 環境開示: 実行環境リセットにより verify は再構成 (detail 文字列簡約で
  sha 変化、数値不変; PROOF.md §6.6)。repo check.py/build.py 未実施 (§6.7)。

## 帰結

- K1477 の d=4 カラム「偶奇二分法」・d=8 カラム「Segre gcd」観察が全称
  証明に昇格 (K1477 限界の閉鎖)。
- 定理T' は今後の A_{2^i} 系計数問題 (P(0) 規約) の基準値を与える。
