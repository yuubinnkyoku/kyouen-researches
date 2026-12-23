---
id: K3089
title: "**25×10 fixed-point fingerprint matrix**: 10 自然 W(E6)-集合の π_S(C) 行列 (行=25 類, 列=10 集合) の rank は **7**、SNF は **[1⁵, 2², 0³]** で cokernel torsion **(Z/2)²**。10 列の間の独立な整数関係はちょうど 3 本: **pairs351=int135+skew216, flags135=int135, dsline432=sixerline432** (relation space dim3=10−7)。7 列 basis (lines,ds,tri,sixers,int,skew,sixerline) も同じ SNF 1⁵2²。重複度行列 (10 irreps×10 schemes) は rank7・SNF 1⁷; rank mod2=5, mod3,5,7,11,13=7。10 個の既約指標が現れるが列の張る空間は 7 次元。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "25x10 fixed-point fingerprint matrix of the 10 natural W(E6)-sets: rank 7, Smith normal form 1^5,2^2,0^3, torsion (Z/2)^2"
- "exactly three integer relations among the 10 permutation characters: pairs=int+skew, flags=int, dsline=sixerline"
- "multiplicity matrix of the 10 permutation characters has rank 7 and torsion-free SNF 1^7"
relations:
- type: extends
  target: K3069
  note: "10 集合の π_S(C) と char 分解から fingerprint matrix / multiplicity matrix を構成"
- type: extends
  target: K3087
  note: "incidence SNF の手法 (invariant_factors) を 25×10 fingerprint matrix に適用"
- type: related
  target: K3070
  note: "π_S の span / Hom 次元; 重複列 (flags=int, dsline=sixerline) と pairs=int+skew の Haar 行列と整合"
- type: related
  target: K3086
  note: "10 集合の incidence operators の underlying permutation characters"
- type: related
  target: K3088
  note: "同 round の別方向; 統計 TV 漸近と代数的 span"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/character_fingerprint_matrix.py
  role: solver
  note: "25×10 π_S(C) 行列、SNF、3 relations、7-column basis SNF、multiplicity matrix の rank/SNF、rank mod p を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/character_fingerprint_matrix.json
  role: data
  note: "matrix, rank_Q 7, snf_nonzero [1^5,2,2], relations, basis_snf, multiplicity_snf, ranks_mod_p, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/character_fingerprint_matrix.log
  role: log
  note: "実行ログ: rank/SNF/relations/mult/ranks mod p/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "FINGERPRINT/* 3 ゲート (実装済み)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_character_fingerprint_matrix.py
  role: verifier
  note: "DSH subagent fingerprint-verifier の独立再計算 script (sympy SNF/rank/nullspace)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_fingerprint_verify_results.json
  role: verifier
  note: "fingerprint-verifier の独立検証: verdict CONFIRM; all five claims & data checks true"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_fingerprint_verify_report.md
  role: verifier
  note: "fingerprint-verifier 最終レポート: CONFIRM; relation span=full nullspace; basis/unimodular; extra primes rank7"
---

## 設定

K3069 の 10 自然集合 S について、25 類 C 上の固定点数 π_S(C) を並べた
**25×10 fingerprint matrix** M を考える (行=classes C1..C25, 列=schemes)。

    M_{C,S} = π_S(C) = #fixed points of class C element on S.

M の rank, 整数 Smith normal form (SNF), 列の間の整数関係、7-column basis、
重複度行列 (既約指標×scheme) の rank/SNF、rank mod p を計算した。

## 結果 (character_fingerprint_matrix.py)

- **rank_Q(M) = 7**。
- **SNF (nonzero) = [1,1,1,1,1,2,2]**; すなわち
  `coker(Z^10 → Z^25) ≅ Z^18 ⊕ (Z/2)^2`, 列の張る lattice の saturation index は 4。
- **列の間の独立な整数関係はちょうど 3 本** (relation space dim = 10−7 = 3):
  1. `pairs351 = int135 + skew216` (disjoint union; K3069)
  2. `flags135 = int135` (W-同変同型; K3069)
  3. `dsline432 = sixerline432` (W-同変同型; K3069)
  - 各関係は全 25 行で厳密成立; relation matrix の rank = 3。
  - 10 列のうち异なる列は 8 本 (2 重複) で、pairs の関係を除くと 7 本が独立。
- **7-column basis**: 列 (lines27, ds36, tri45, sixers72, int135, skew216,
  sixerline432) を取ると SNF はやはり **[1⁵,2²]** (rank7)。残り 3 列はこの basis の
  整数結合 (flags=int, pairs=int+skew, dsline=sixerline) で表される。
- **重複度行列** (10 irreps 行 × 10 schemes 列; K3069 の char 分解から):
  rank 7、SNF は **1⁷** (torsion-free); すなわち「列の span の格子」の torsion は
  重複度行列側には現れない。
- **rank mod p**: p=2 で 5 (rank_Q 7 から 2 落ちる = even invariant factors 2 個);
  p=3,5,7,11,13 で 7。SNF の (Z/2)² と整合。
- **現れる既約指標は 10 個** (rows {1,3,6,8,11,13,15,17,20,23}) だが、10 個の
  permutation character の張る空間は 7 次元 — 1+3+... の合計ではなく、
  上記 3 つの整数関係で次元が落ちる。
- 検証: rank7, SNF [1⁵,2²], relations hold & rank3, basis SNF, mult rank7/SNF1⁷,
  union irreps 10, rank mod p — checks all True。

## 検証

- ゲート `FINGERPRINT/*` (run.py)、テスト `CharacterFingerprintTests`。
- `invariant_factors` / `rank_mod` は K3087 の pure Python 実装を import。
- **独立 DSH subagent fingerprint-verifier が再計算** (`verify_character_fingerprint_matrix.py`,
  `output/subagent_fingerprint_verify_results.json`,
  `output/subagent_fingerprint_verify_report.md`): **CONFIRM — all five claims &
  data checks true**。rank_Q=7 (sympy & Fraction; 7×7 minor det 6718464 witness),
  SNF [1⁵,2²] (sympy + own SNF), nullity3 で 3 relations が full nullspace を span、
  basis SNF 一致, nonbasis columns は integer combos, multiplicity matrix rank7 SNF1⁷,
  distinct columns 8・duplicates {dsline=sixerline, flags=int}, rank mod extra primes
  (up to 97) も 7; 3 relations は integer kernel の Z-basis (3×3 minors gcd1);
  all 8 JSON checks recomputed true。

## 限界

- 10 自然集合 (K3069) の fingerprint matrix のみ; 他の W(E6)-集合は含まない。
- 3 relations が完全 (relation space dim3) は rank7 と rank(relation)=3 から。
- 3 relations が integer kernel の Z-basis であることは verifier が 3×3 minors gcd=1 で確認。
- torsion (Z/2)² の幾何的・表現論的解釈は未着手 (parity of fixed counts?).
