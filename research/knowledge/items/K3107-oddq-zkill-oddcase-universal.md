---
id: K3107
title: "C'(z-kill) 奇数サイズ全称証明: 奇素数 q ノルム模型の点側 z-体系について、|S| が奇数かつ S ≠ 全ペアのすべての空でない混合ペア集合 S が単一行機構で kill されることの全称証明（Theorem OK）。行 j が単独で S を kill するのは |S| 奇数かつ τ_j ∉ S の場合に限ることの完全特徴付け（Theorem SK）。d 奇数の一行証明 χ_{GF(q²)}(τ²) = τ^{q²−1} = −1（τ ∈ K⁻）。K3078 の single/multi 帰属の訂正（vset 基準は偶数 |S| では kill を意味しない; single = 2^{h−1} − [h 奇数]、multi = 偶数サイズ S と全ペア; killed_all 判定は不変）。C' は偶数サイズの S（C'_even）に帰着"
kind: theorem
status: proved
topics: [geometry, proof]
aliases:
- Theorem OK (odd-case universal z-kill): for every odd prime q and every nonempty mixed set S of quadric pairs with |S| odd and S != full, any row j* = tau^{-1}(P*) with P* not in S kills S alone; killing rows are exactly the h - |S| rows {j : tau_j not in S}. Hence C'(z-kill) holds universally for all odd-size proper S.
- Theorem SK (single-row kill characterization): an asymmetric row j alone kills S iff |S| is odd and tau_j not in S; equivalently the row equation is zeroable iff (|S| even or tau_j in S). Even-size S can never be killed by a single row.
- d odd (one line): chi_{GF(q^2)}(tau^2) = tau^{q^2-1} = -1 since tau^{q^2} = -tau (tau in K^-), and mu^{(q+1)/2} = (zeta^d)^{(q+1)/2} = (-1)^d; hence d = Klog(tau^2) mod (q+1) is odd and the class pairs {i, d-i} partition Z_{q+1} (fixed-point-free involution).
- Lemma R (row form): for an asymmetric row j, pair tau_j contributes Delta = +-1 at both its classes, every other pair P contributes Delta = +-2 at exactly one class c_P(j) and 0 at the other (Theorem 2.3 profile character formula + Theorem S/SZ split rigidity), and the involved classes are pairwise distinct (class-pair partition).
- K3078 correction: the 2015z/2115z 'single-row kill 2^h - 2' count used the vset criterion (some row where every pair of S contributes nonzero, i.e. tau_j not in S), which is a genuine kill only for odd |S|; correct attribution: single = 2^{h-1} - [h odd], multi = even-size S plus the full set. The killed_all=True verdicts are unaffected (the DFS itself is exact and matches the K3067 census cross-check).
- reduction: C' is now reduced to C'_even (nonempty even-size S, proper or full); even kills are necessarily multi-row (>= 2 rows), |S|=2 case analysis SS/ST/TS/TT all occur (q=7,11,13 complete enumeration, kit even_kill_analysis.py)
scope: 全称（すべての奇素数 q）。既証明成分のみで構成: K3071 Lem 2.1 (t_P distinct) / Lem 2.2 (tangency iff t=t_P) / Cor 2.4 (t-bijection) / Thm 2.3 (profile character formula)、K3077 Theorem S (split uniformity) / SZ (sigma dichotomy)、K3052 Thm B。残る未解決は C'_even（偶数サイズ S の multi-row kill の全称証明、δ_{P,j} 半ビットの行間相関が本質）。
evidence: research/experiments/oddq-zkill-oddcase-2210z-20261223/。証明ノート notes/odd-kill-proof.md、検証器 scripts/verify_odd_kill.py（K1-K6、q ∈ {3,5,7,11,13,17,19,23,29,31} ALL PASS、約2.5分）、結果 outputs/odd_kill.json・outputs/odd_kill_run.log。K4 は奇数 |S| の真の S × P* ∉ S の全組合せ（q=31 で 262144 検査）で機構（関与類の互いに素性と ±2 性）を検証、K5 は Theorem SK の特徴付けを |S| ≤ 4（全 q）と q ≤ 13（全 S）は総当たり、q ≥ 17 はシード付きサンプルで照合、K6 は single/multi 訂正カウントを q ≤ 23 全列挙・q=29/31 導出+サンプル照合。再現: cd scripts && python3 verify_odd_kill.py 3 5 7 11 13 17 19 23 29 31。
relations:
- type: proves-partial
  target: K3078
  note: C'(z-kill) の |S| 奇数の場合を全称的に証明（K3078 の有限検証 q≤31 の奇数部分の全称化）
- type: corrects
  target: K3078
  note: single/multi 帰属の訂正。vset 基準（全ペアの寄与がノンベロ）は偶数 |S| では kill を意味しない。single = 2^{h-1} - [h odd]（奇数サイズ真の S）、multi = 偶数サイズ S + 全ペア。killed_all 判定・DFS 本体・census 交差検証には影響なし
- type: builds-on
  target: K3077
  note: Theorem S（分割均一性）・SZ（σ 二分法・非対称行 σ=+1）が Lemma R の行形式の基盤
- type: builds-on
  target: K3071
  note: t-パラメータ化・Lem 2.1/2.2/Cor 2.4（t 全単射・接線判定）・Thm 2.3（profile 文字公式）が τ_j の定義と行形式の基盤
- type: related
  target: K3067
  note: 点側崩壊定理の z-体系。C' の奇数ケースが閉じたので、census 交差検証の対象は偶数サイズ S に集中できる
- type: leaves-open
  target: K3107
  note: C'_even: 偶数サイズ S（真の S と全ペア）の multi-row kill の全称証明。|S|=2 は SS/ST/TS/TT 全ケースが出現し単一パターンでない（q=7,11,13 全列挙）。δ_{P,j} の行間相関構造が必要
artifacts:
- path: research/experiments/oddq-zkill-oddcase-2210z-20261223/notes/odd-kill-proof.md
  role: proof
  note: Theorem OK/SK・Lemma R・d 奇数の一行証明・K3078 訂正の全文証明ノート
- path: research/experiments/oddq-zkill-oddcase-2210z-20261223/scripts/verify_odd_kill.py
  role: verifier
  note: K1-K6 構造検証（q ≤ 31 ALL PASS）
- path: research/experiments/oddq-zkill-oddcase-2210z-20261223/outputs/odd_kill.json
  role: raw-results
  note: 全 q の K1-K6 結果（all_pass=true）
- path: research/experiments/oddq-zkill-oddcase-2210z-20261223/scripts/even_kill_analysis.py
  role: analysis
  note: |S|=2 の 2 行 kill のケース分類（SS/ST/TS/TT、q=7,11,13 全列挙）— C'_even の素材
---

# K3107: C'(z-kill) 奇数サイズ全称証明・単一行 kill 完全特徴付け

## 定理

**Theorem SK（単一行 kill の完全特徴付け）** 非対称行 j が混合集合 S
を単独で kill する（行方程式がどの符号割り当てでも満たされない）のは
**|S| 奇数かつ τ_j ∉ S** の場合に限る。

**Theorem OK（奇数サイズ全称 kill）** |S| 奇数・S ≠ 全ペアのとき、
任意の P* ∉ S に対し j* = τ^{−1}(P*) が S を単独で kill する
（kill する行はちょうど h − |S| 本）。よって **C' は |S| 奇数の
すべての真の S で全称的に成立**。

**d 奇数（一行証明）** χ_{GF(q²)}(τ²) = τ^{q²−1} = −1（τ^{q²} = −τ）と
μ^{(q+1)/2} = (−1)^d の比較で d は奇数。類対 {i, d−i} は Z_{q+1} を
h 個の対に分割。

## 証明の骨格

1. **Lemma R（行形式）**: 非対称行 j では、接線ペア τ_j は両類に
   Δ = ±1、他の全ペア P は類対の一方に Δ = ±2（c_P(j)）、他方に 0。
   根拠: profile 文字公式（K3071 Thm 2.3）で profile は (1,1)/(2,0)/(0,2)
   に限り（外部ペア (0,0) は存在しない）、Theorem S + SZ（K3077）で
   非対称行の割線クラスはすべて分割（|Δ| = 2）。類対の分割（d 奇数）で
   関与類は互いに素。
2. **Theorem SK**: 割線ペアの寄与は {±2}（0 を含まない）、接線ペアの
   寄与は {−2,0,2}。割線 s 本 + 接線 t ∈ {0,1} の和がゼロになるのは
   (t = 0 かつ s 偶数) または t = 1 のみ。整理すると
   ゼロ可能 ⟺ (|S| 偶数 または τ_j ∈ S)。
3. **Theorem OK**: τ は全単射（K3071 Cor 2.4）なので S ≠ 全ペアなら
   τ_j ∉ S なる行が存在し、Theorem SK でそれが kill する。

## K3078 の訂正

2015z/2115z の「単一行 kill 2^h − 2・multi は全ペアのみ」は vset 基準
（S の全ペアがある行でノンベロ寄与、⟺ τ_j ∉ S）の誤解釈。偶数個の
±2 の和はゼロになり得るので、偶数 |S| では kill でない。正しくは
single = 2^{h−1} − [h 奇数]、multi = 偶数サイズ S + 全ペア。
**killed_all = True の判定には影響しない**（DFS 本体は正確、
K3067 census 交差検証とも一致）。

## 残課題（C'_even）

C' は偶数サイズの S に帰着。偶数 S の kill は必然的に複数行の
組合せ（|S| = 2 で 2 行 kill、ケース SS/ST/TS/TT すべて出現、
q = 7,11,13 全列挙）。δ_{P,j}（半ビット）の行間相関が本質で、
GF(q) レベルの文字では決まらない（δ = κ_P·χ_q(t_j − t_P) は
q = 7,11,13,17,19 の全 (P,j) で不成立）。

## 検証

verify_odd_kill.py で K1（d 奇数・類対分割・τ^{q²} = −τ）、K2（τ 全単射・
接線類 = τ_j の類対）、K3（Lemma R）、K4（奇数機構、q=31 で 262144
検査）、K5（Theorem SK の総当たり照合）、K6（single/multi 訂正
カウント）を q ∈ {3,...,31} で ALL PASS。
