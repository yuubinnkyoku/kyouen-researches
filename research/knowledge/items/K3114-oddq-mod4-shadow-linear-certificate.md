---
id: K3114
title: "C'_even の mod-4 線形影: 偶数サイズ |S| = 2m の行方程式（整数で = 0）は GF(2) 線形の mod-4 影（z_i = (−1)^{u_i} のビット u に対する h + |S| 本の一次方程式）を導くことの全称証明（Theorem M4-L）。影の GF(2) 矛盾が行方程式系の解なし、すなわち S の kill の明示的線形証明書（左核ベクトル、行部分集合の XOR が 0 = 1）を与えること（Theorem M4）。q ∈ {3,...,31} の全偶数 S 52,068 個中 52,062 個が影で矛盾し、例外 6 個（q=11: [0,1,6,7], [0,2,6,8], [1,2,7,8]、q=17: [0,1,2,5,6,14], [0,1,3,4,6,15], [2,3,4,5,14,15]）は z 全数探索で kill 確認。|S| = 2 の 2 方程式証明書のタイプ (mainS,mainS)/(mainS,mainT) は even_kill_analysis.py の SS/ST kill パターンの線形代数的正体。K* 類シフト（λ ↦ λ+2u）は B(kx,ky) = Tr_{K/GF(q)}(k²·(…)) ゆえ相似でなく（k² ∈ GF(q) のときのみ相似、そのとき類作用は自明）、ペアの巡回帰着は不可能という否定的結果"
kind: theorem
status: proved
topics: [geometry, proof]
aliases:
- Theorem M4-L (linear mod-4 shadow, universal): for even |S| = 2m, each row equation over the integers implies GF(2)-linear conditions on the sign bits u_i (z_i = (-1)^{u_i}). SS row j (tau_j not in S): sum_{P in S} u_{c_P(j)} = m XOR #{P : delta_{P,j} = -1}. Tangent row j (tau_j = P_t in S): same-side u_a + u_b = [Delta_a=-1] XOR [Delta_b=-1] and main u_a + sum_{P != P_t} u_{c_P(j)} = m XOR [Delta_a=-1] XOR #{P != P_t : delta = -1}. Derivation: 2m values +-1 summing to 0 have exactly m negatives; a tangent row forces W = sum_{P != P_t} delta z = +-1 and z_a Delta_a = z_b Delta_b = -W (same side). Pure integer argument, q-independent.
- Theorem M4 (certificate implies kill): if the GF(2) shadow is inconsistent, the integer row system has no solution, i.e. S is killed. The certificate is a left-kernel vector (a subset of the h + |S| equations whose XOR is 0 = 1); verifying it is a single XOR recomputation.
- Finite verification (NOT a universal claim): all even S for q in {3,5,7,11,13,17,19,23,29,31}: 52,062 of 52,068 have an inconsistent shadow; the 6 exceptions (3 at q=11, |S|=4; 3 at q=17, |S|=6) are exactly killed by brute-force z enumeration. q=19,23,29,31 have zero exceptions.
- |S| = 2 certificate structure: for q >= 17 every S has a 2-equation certificate; dominant types (mainS,mainS) = the SS kill pattern (same class choice, opposite delta product) and (mainS,mainT) = the ST/TS pattern of even_kill_analysis.py. Only q=7 [0,6], q=11 [6,7], q=13 [0,2] need 3 equations.
- Negative result (equivariance): the K* multiplication x -> kx shifts labels by +2u mod 2(q+1) but is a similitude of B only when k^2 in GF(q), in which case the class action is trivial. No class-moving symmetry exists; pairs admit no cyclic reduction (the |S| = 2 distance-k approach is void). Frobenius x -> x^q sends the pair involution i -> d-i to i -> -d-i, so it does not preserve the pair structure either.
scope: 全称なのは M4-L（導出）と M4（含意）のみ。q <= 31 の列挙・証明書構造は有限検証であり、C'_even の全称証明（影の矛盾の全称性）は未解決。影の矛盾判定は GF(2) rank 計算で DFS の 2^{2|S|} より安い（11x11 長期レーンの枝刈りに使用可。ただし影可解でも kill はあり得る）。
evidence: research/experiments/oddq-zkill-oddcase-2210z-20261223/。証明ノート notes/mod4-shadow.md（導出・列挙表・証明書構造・等変性否定・検証手順）、scripts/mod4_shadow.py（影の構成）、scripts/mod4_fast.py（bitset 全列挙）、scripts/mod4_verify.py（V1 含意・V2 全列挙＋例外全数探索・V3 証明書 XOR 再計算、q <= 31 ALL PASS、約 4 分）、scripts/cert_stats.py（証明書タイプ統計）、scripts/equiv_test.py（等変性の数値検証）、outputs/mod4_verify.json。V1 は影系の実装バグ（ペア内 2 類のインデックス潰れ）を実際に捕捉した（潰れた系は偽陽性だらけ）。影系を変更する際は必ず V1 を先に走らせること。再現: cd scripts && python3 mod4_verify.py 3 5 7 11 13 17 19 23 29 31。
relations:
- type: builds-on
  target: K3108
  note: 奇数ケースの全称証明（Theorem OK/SK）・Lemma R（行形式）・記号設定を引き継ぎ、残課題 C'_even を処理
- type: proves-partial
  target: K3078
  note: C'(z-kill) の偶数サイズ S の kill を、q <= 31 の有限検証では GF(2) 線形証明書で認証（52,062/52,068）。全称証明は残課題
- type: related
  target: K3067
  note: 点側崩壊定理の z-体系。影の判定は DFS より安いので census 交差検証の高速化に使用可
- type: leaves-open
  target: K3114
  note: (1) 影の矛盾の全称証明（|S| = 2 では SS 行の類選択と δ 積の行間相関、2 方程式証明書の普遍存在が本質）。(2) 例外 6 個（q=11, 17）の理論。mod-8 影は線形でない（負の個数の mod 4 は u の非線形関数）ため次の線形レベルは存在しない
artifacts:
- path: research/experiments/oddq-zkill-oddcase-2210z-20261223/notes/mod4-shadow.md
  role: proof
  note: Theorem M4-L/M4 の導出、全列挙表、証明書構造、等変性否定、検証手順の全文
- path: research/experiments/oddq-zkill-oddcase-2210z-20261223/scripts/mod4_verify.py
  role: verifier
  note: V1-V3、q <= 31 ALL PASS
- path: research/experiments/oddq-zkill-oddcase-2210z-20261223/outputs/mod4_verify.json
  role: output
  note: q 毎の V1/V2/V3 記録（例外リスト含む）
---
# K3114: C'_even の mod-4 線形影（Theorem M4-L/M4）

## 主定理（全称）

**Theorem M4-L（mod-4 線形影）.** |S| = 2m（m ≥ 1）とし、
z_i = (−1)^{u_i}（u_i ∈ GF(2)）と置く。このとき各行 j の行方程式
Σ_{i ∈ classes(S)} z_i Δ_j(i) = 0（整数）は次を導く:

1. SS 行（τ_j ∉ S）: 2·Σ_{P∈S} δ_{P,j} z_{c_P(j)} = 0 なので
   2m 個の ±1 の和が 0、ちょうど m 個が負。負の個数の偶奇は
   [δ z = −1] = u ⊕ [δ = −1] の線形和だから
   **Σ_{P∈S} u_{c_P(j)} ≡ m ⊕ #{P : δ_{P,j} = −1} (mod 2)**。
2. T 行（τ_j = P_t ∈ S）: 接線部分 z_aΔ_a + z_bΔ_b ∈ {−2,0,2} と
   割線部分 2W（W = 2m−1 個の ±1 の和、奇数）より
   z_aΔ_a + z_bΔ_b = −2W ∈ {∓2}。ゆえ W = ±1 かつ
   z_aΔ_a = z_bΔ_b = −W（同側）。2m 個の値
   {z_aΔ_a} ∪ {δ_P z_{c_P}} の和は 0 なのでちょうど m 個が負:
   **(同側) u_a + u_b ≡ [Δ_a=−1] ⊕ [Δ_b=−1]**、
   **(主) u_a + Σ_{P≠P_t} u_{c_P(j)} ≡ m ⊕ [Δ_a=−1] ⊕ #{δ=−1}**。

**Theorem M4.** 影（h + |S| 本の GF(2) 方程式、未知数 2|S|）が
矛盾ならば S は kill される。証明書 = 左核ベクトル。

## 有限検証（q ≤ 31、全偶数 S）

52,062/52,068 が影で矛盾。例外 6 個は z 全数探索で kill 確認
（表は notes/mod4-shadow.md §3）。|S| = 2 の証明書は q ≥ 17 で
すべて 2 方程式、タイプ (mainS,mainS)/(mainS,mainT) は
even_kill_analysis.py の SS/ST kill パターンの正体。

## 検証

mod4_verify.py: V1（含意、違反 0）・V2（全列挙＋例外の全数探索）・
V3（証明書 XOR 再計算）、q ≤ 31 ALL PASS。V1 は実装バグ
（ペア内 2 類のインデックス潰れによる偽陽性）を実際に捕捉した。
