---
id: K3054
title: "**立方曲面の zeta 関数 = cyclotomic Weil 多項式**: 25 Frobenius 類 C に対し χ_C(x)=det(x−g|E6)=∏Φ_n^{m_n}、L_C(u)=(1−u)u⁶χ_C(1/u)=(1−u)^{m₁+1}∏_{n>1}Φ_n(u)^{m_n} (次数 7, 自己相反 L_C(u)=−det(g)u⁷L_C(1/u))、Z_X(T)=[(1−T)(1−q²T)L_C(qT)]⁻¹。使用 cyclotomic 位数は {1,2,3,4,5,6,8,9,12} (lcm 360)、**25 個の L_C は全て相異なる**。det(g)=+1 (C1–C15) / −1 (C16–C25) は sign キャラクタと一致。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "zeta function of a smooth cubic surface over F_q is 1/((1-T)(1-q^2 T) L_C(qT)) with L_C a degree-7 product of cyclotomic polynomials"
- "all 25 Frobenius classes have distinct degree-7 unit-root Weil polynomials L_C"
- "E6 characteristic polynomials of W(E6) classes use cyclotomic levels 1,2,3,4,5,6,8,9,12 only; lcm 360"
- "L_C(u) = -det(g) u^7 L_C(1/u); det(g) = sign character"
relations:
- type: extends
  target: K3022
  note: "t(C)=1+χ6(C) (反射表現) から χ_C(x)=det(x−g|E6) と L_C を構成; 反射行は trace−1 で同定 (重要: 6 次既約は 2 つあり、もう一方は sign twist)"
- type: extends
  target: K3036
  note: "再構成キャラクタ表 (25 既約) の χ6 行と class_power_map から 25 類の charpoly を計算"
- type: related
  target: K3003
  note: "class(g^d) の gcd(d,360) 型と整合: χ_{C^d} の Φ_n ブロックは n/gcd(n,d) へ写る"
- type: related
  target: K3025
  note: "27 直線置換キャラクタ π=1+χ6+χ20 と整合 (直線数検証に使用)"
- type: related
  target: K3035
  note: "det(g|E6)=−1 は C16–C25 ちょうど; sign キャラクタ K3035 と一致"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/zeta_weil_polynomials.py
  role: solver
  note: "χ_C (Newton, べき和 χ6(g^k)) → cyclotomic 分解 → L_C → 25 類表; 自己相反・次数・distinct・lcm 検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/zeta_weil_polynomials.json
  role: data
  note: "class_results 25 (chi_coeffs, L_coeffs, cyclotomic, det_g, trace_word, order), n_distinct_L 25, cyclotomic_indices_used, minimal_prefix, tower_verification, isospectral, mass_extension, checks 18 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/zeta_weil_polynomials.log
  role: log
  note: "実行ログ: 25 類の L 多項式と cyclotomic profile、distinct 25、直接 field 8/288 行・formula-only 61/2196 行 不一致 0"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "ZETA/* ゲート (zeta_weil_polynomials 部)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/opencode_zeta_lit_muse_answer.md
  role: verifier
  note: "opencode muse-ember-1.1-free subagent による理論導出・文献照合 (Trepalin Table 3, Niblo–Plymen–Wright, Swinnerton-Dyer 1967 等); 原典は lead 未確認"
- path: research/experiments/w3q-sixer-stabilizer-20261218/opencode_brief_zeta_lit_20261223.md
  role: source
  note: "文献・理論・批判レビューの brief"
---

## 設定

X/F_q を滑らかな立方曲面、g ∈ W(E6) をその Frobenius の 27 直線への作用 (Frobenius 類 C)。
Pic(X̄) は rank 7 で K (標準類) ⊥ E6; g は K を固定し E6 上で反射表現 χ6 として作用する。
K3022: t(C) = 1 + χ6(C)、#X(F_q) = q² + 1 + q·t(C)。

**zeta 関数 (標準; Manin IV.5, Swinnerton-Dyer 1967)**:

    Z_X(T) = 1 / [(1−T)(1−q²T)·P(T)],
    P(T) = det(1 − qT g | Pic(X)) = L_C(qT),
    L_C(u) = (1−u)·det(1−u g | E6) = (1−u)·u⁶·χ_C(1/u),
    χ_C(x) = det(x − g | E6) = x⁶ + c₁x⁵ + … + c₆.

E6 上の g は有限位数なので χ_C は cyclotomic 多項式の積。χ_C = ∏Φ_n^{m_n} なら

    L_C(u) = (1−u)^{m₁+1} · ∏_{n>1} Φ_n(u)^{m_n},   deg L_C = 7, L_C(0)=1,
    L_C(u) = −det(g)·u⁷·L_C(1/u),
    P(T) = −det(g)·(qT)⁷·P(1/(q²T)).

## 結果 (zeta_weil_polynomials.py)

反射キャラクタは `w_e6_character_table.json` の **index 3 (4 行目, degree 6)** の行:
χ6(C)=t(C)−1 が全 25 類で成立する。**注意**: もう一つの 6 次元既約 (index 2) は
sign twist で、C16 で −4 (反射は +4); det は同じなので関数方程式では誤りを検出できない
(trace/点カウントへの anchoring が必要)。詳細は `opencode_zeta_lit_muse_answer.md` §4。

25 類の χ_C の cyclotomic profile (χ_C = det(x−g|E6); 位数 ord、det(g)=χ_C(0)):

| C | ord | det(g) | χ_C(x) on E6 |
|---|---|---|---|
| C1 | 1 | + | Φ1^6 |
| C2 | 2 | + | Φ1^4·Φ2^2 |
| C3 | 2 | + | Φ1^2·Φ2^4 |
| C4 | 4 | + | Φ1^2·Φ4^2 |
| C5 | 4 | + | Φ1^2·Φ2^2·Φ4 |
| C6 | 3 | + | Φ1^4·Φ3 |
| C7 | 6 | + | Φ1^2·Φ2^2·Φ6 |
| C8 | 6 | + | Φ1^2·Φ2^2·Φ3 |
| C9 | 3 | + | Φ1^2·Φ3^2 |
| C10 | 6 | + | Φ2^2·Φ3·Φ6 |
| C11 | 3 | + | Φ3^3 |
| C12 | 6 | + | Φ3·Φ6^2 |
| C13 | 12 | + | Φ3·Φ12 |
| C14 | 9 | + | Φ9 |
| C15 | 5 | + | Φ1^2·Φ5 |
| C16 | 2 | − | Φ1^5·Φ2 |
| C17 | 2 | − | Φ1^3·Φ2^3 |
| C18 | 4 | − | Φ1^3·Φ2·Φ4 |
| C19 | 4 | − | Φ1·Φ2^3·Φ4 |
| C20 | 8 | − | Φ1·Φ2·Φ8 |
| C21 | 6 | − | Φ1^3·Φ2·Φ3 |
| C22 | 6 | − | Φ1·Φ2·Φ3^2 |
| C23 | 6 | − | Φ1·Φ2·Φ3·Φ6 |
| C24 | 12 | − | Φ1·Φ2·Φ4·Φ6 |
| C25 | 10 | − | Φ1·Φ2·Φ5 |

- 使用 cyclotomic 位数: **{1,2,3,4,5,6,8,9,12}**, lcm = **360** (Φ10 は現れない)。
  従って全ての Frobenius 固有値 (H²) は q·ζ (ζ は 360 乗根) の形。位数の lcm が
  各クラスの元の位数 order(g) に一致 (25/25)。
- **25 個の L_C は全て相異なる** (distinct L = 25)。従って Z_X は C を決定する (K3055)。
- 自己相反: L_C(u)=−det(g)u⁷L_C(1/u) (25/25 全係数一致)。det(g)=+1 が C1–C15,
  −1 が C16–C25 で、K3035 の sign キャラクタ (−1 on C16–C25) と一致。
- 完全な L_C の係数リスト (u⁰..u⁷, 整数)・χ_C 係数・trace word は JSON の
  `class_results[C]` にある。例: C1: L=(1−u)^7; C16: L=(1−u)^6(1+u);
  C20 (χ=Φ1·Φ2·Φ8): L=(1−u)^2·(1+u)·(1+u⁴)、係数 [1,−1,−1,1,1,−1,−1,1];
  C14 (χ=Φ9): L=(1−u)·Φ9(u)。一般に L_C(u)=(1−u)^{m₁+1}∏_{n>1}Φ_n(u)^{m_n}。
- zeta 検証: 69 field (q=2^d, d=1..64 + d=72,90,120,180,360) × 36 軌道 = 2484 行で
  点カウント・クラス・直線数の全不一致 0 (詳細 K3057)。うち直接数え上げは d≤8
  (q=2..256 の 8 field, 288 行)。q≥512 と 5 追加 field は formula-only
  (N=q²+1+q·t から生成) なので整合チェックであり独立性はない。
- K3056 の点カウント 4 個による類決定、K3058 の base-change collision、
  K3059 の trace moments、K3060 の一般 q 形数も同じ JSON から導出。

## 先行研究 (opencode muse subagent の web 照合; 原典は lead 未確認)

- Swinnerton-Dyer 1967, "The zeta function of a cubic surface over a finite field",
  Proc. Cambridge Philos. Soc. **63**, 55–71, DOI 10.1017/S0305004100040895:
  zeta 関数の explicit formula。25 の Frobenius 作用 (a priori) は
  Swinnerton-Dyer/Manin/Carter の表 (Trepalin 2020, Table 3 に現代表) に一致。
- Manin, *Cubic Forms* IV.5 (zeta formula), IV.9 (minimal 5 types = C10–C14),
  §31 (1986 版の表)。Manin/SD の表には修正があり Banwait–Fité–Loughran 2019 が
  corrected table を与える (muse 照合)。
- Trepalin 2020, *Finite Fields Appl.* 68, 101741, Table 3 の E6 eigenvalue multiset と
  **本表 25 行は class ごとに一致** (muse 照合)。
- Niblo–Plymen–Wright, *J. Homotopy Relat. Struct.* 18 (2023) 219–264 (arXiv:2205.08230):
  W(E6) の 25 類は反射表現の固有値で特徴づけられる (muse 照合)。
  これは一般の Weyl 群では成立しない (Carter Lemma 27 の反例: E8 の A7 型 2 類など)。
- 本プロジェクトの L_C 表は、再構成キャラクタ表 (K3036) と class_power_map からの
  独立再導出であり、Trepalin 表・文献と整合する (新規性は「既知の 25 型を本プロジェクトの
  データで再構成し、tower・isospectral・点カウント決定性へ接続したこと」)。

## 検証

- ゲート `ZETA/*` (K3054 分を含む複数)、テスト `ZetaWeilPolynomialTests`。
- opencode muse-ember-1.1-free subagent が理論・機能方程式・文献・批判を独立レビュー
  (`output/opencode_zeta_lit_muse_answer.md`, 25 類 profile を独立再計算し一致)。
- opencode deepseek-v4.1-flash-free subagent が独立計算 (別ファイル; 完了後追記)。
- lead 計算 (subagent は検証・文献担当)。

## 限界

- Swinnerton-Dyer 1967 / Manin の原典本文は lead 未確認 (muse subagent の web 照合と
  引用論文ベース)。「25 型が相異なる」は E6 に固有の事実 (他 Weyl 群では反例あり)。
- zeta formula は標準定理 (Manin IV.5) であり、本項目の新規部分は 25 類の明示表・
  cyclotomic 分解・本プロジェクトデータとの照合。
- q は characteristic 2 の tower のみ直接計算; 一般 q の点カウントは文献/公式依存 (K3060)。
