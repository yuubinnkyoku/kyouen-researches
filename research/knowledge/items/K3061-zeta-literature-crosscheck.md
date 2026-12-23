---
id: K3061
title: "**zeta 表の文献照合**: 本プロジェクトの 25 個の L_C (K3054) は Swinnerton-Dyer 1967 / Manin / Carter の 25 Frobenius 型 (Trepalin 2020 Table 3 の E6 eigenvalue multiset) と **class ごとに一致** (opencode muse-ember-1.1-free subagent の web 照合)。25 型が相異なることは Niblo–Plymen–Wright 2023 が W(E6) で確認 (一般 Weyl 群では Carter Lemma 27 の反例); 実現可能性は Loughran–Trepalin 2020: q=2,3,5 で C1 欠, q=2,3 で C2,C3 欠, q=2 で C4,C5,C9,C10 欠 (local field_spectrum の present 数 18,22,25,24 と一致)。5 minimal 型は C10–C14。※ lead は原典未確認 (subagent の web 照合・引用論文ベース)。"
kind: verification
status: verified
topics: [geometry, verification]
aliases:
- "our 25 cyclotomic L_C profiles match Trepalin 2020 Table 3 (Swinnerton-Dyer/Manin/Carter eigenvalue types) class by class"
- "25 a priori zeta types; 5 minimal classes C10-C14; realizability exceptions by Loughran-Trepalin"
- "W(E6) classes are separated by reflection eigenvalues (Niblo-Plymen-Wright 2023), but this is E6-specific (Carter Lemma 27 counterexamples in E7/E8/D4)"
- "literature: Swinnerton-Dyer 1967 pp.55-71 DOI 10.1017/S0305004100040895; Manin IV.5/IV.9; Das 2020; BFL 2019"
relations:
- type: verifies
  target: K3054
  note: "L_C 表・25 distinct・cyclotomic profile を Trepalin Table 3・Niblo–Plymen–Wright と照合"
- type: related
  target: K3055
  note: "zeta 関数は Frobenius 類を決める (25 型相異) の文献的裏付け; F_q-同型類は決めない"
- type: related
  target: K3057
  note: "Trepalin/Manin/SD の理論と本プロジェクトの直接点カウント検証の関係"
- type: related
  target: K3060
  note: "Das 2020 Table 1 の P_C(q) 公式が field_spectrum の出典 (muse 照合)"
- type: related
  target: K3019
  note: "文献ベースの決着 (W(E8) rationality) と同様、二次情報には限界の注記を付す"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/opencode_zeta_lit_muse_answer.md
  role: verifier
  note: "opencode muse-ember-1.1-free subagent による理論導出・文献・批判レビュー (411 行); 原典の [verified]/[unverified] フラグ付き"
- path: research/experiments/w3q-sixer-stabilizer-20261218/opencode_brief_zeta_lit_20261223.md
  role: method
  note: "文献・理論・批判レビューの brief"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/opencode_zeta_ds_answer.md
  role: verifier
  note: "deepseek 独立計算の answer (31 checks pass); 文献照合は muse 担当"
---

## 方法

opencode CLI の subagent (muse-ember-1.1-free) に、zeta 公式の第一原理導出・文献検索・
本プロジェクトの L_C 表との照合・批判・フォローアップ提案を依頼した
(`output/opencode_zeta_lit_muse_answer.md`, 411 行; web アクセスあり, 2026-12-23)。
**lead は原典 PDF/書籍を直接確認していない**。muse は [verified] (web で確認) と
[unverified] (記憶/引用論文経由) を明示している。以下の記述は muse のレビュー要約。

## 文献照合の結果

1. **zeta 公式**: Z_X(T)=1/[(1−T)(1−q²T)L_C(qT)] は Manin, *Cubic Forms* IV.5 と
   Swinnerton-Dyer (1967) に一致 (muse [verified] via citing text)。
   - H. P. F. Swinnerton-Dyer, "The zeta function of a cubic surface over a finite field",
     *Math. Proc. Cambridge Philos. Soc.* **63** (1967), **55–71**,
     DOI 10.1017/S0305004100040895 (muse: Cambridge/Crossref で書誌確認;
     原 PDF は未確認)。
   - Manin, *Cubic Forms* (1974; 2nd ed. 1986) IV.5 (zeta), IV.9 (minimal 5 types),
     §31 (1986 版の表)。Manin/SD の表には誤りがあり、Banwait–Fité–Loughran 2019
     (arXiv:1606.00300) が corrected table を与える (muse [verified] via citing papers)。
2. **25 型と eigenvalue 表**: 25 個の L_C は Swinnerton-Dyer/Manin/Carter の
   25 Frobenius 型 (Trepalin 2020 Table 3 の E6 eigenvalue multiset) と
   **class ごとに一致** (muse が全 25 行を照合)。
   - A. Trepalin, "Del Pezzo surfaces over finite fields", *Finite Fields Appl.* 68
     (2020) 101741, DOI 10.1016/j.ffa.2020.101741, arXiv:1803.07421, Table 3。
   - S. Rybakov, A. Trepalin, "Minimal cubic surfaces over finite fields",
     arXiv:1611.02475: 25 cyclic-subgroup classes, 5 minimal types, Appendix eigenvalue table。
3. **25 型の相異性**: Niblo–Plymen–Wright, *J. Homotopy Relat. Struct.* **18**
   (2023) 219–264, DOI 10.1007/s40062-023-00326-1, arXiv:2205.08230 が W(E6) の
   25 類を反射表現の固有値で特徴づけられることを確認 (muse [verified])。
   ただし **一般の Weyl 群では成立しない**: Carter Lemma 27 は Carter diagram が
   一意な類を決めない例を与え (E8 の A7 型 2 類、D4 の A3 型 3 類など; muse は
   二次文献で確認)、同じ diagram ⇒ 同じ charpoly なので、他群では相異なる類が
   同じ反射 charpoly を持ちうる。E6 の分離は E6 固有の有限事実。
4. **実現可能性 (存在する q)**: Loughran–Trepalin, "Inverse Galois problem for del Pezzo
   surfaces over finite fields", *Math. Res. Lett.* **27**(3) (2020) 845–853,
   DOI 10.4310/MRL.2020.v27.n3.a11, arXiv:1811.06785。muse が arXiv HTML Thm 1.1 を
   確認: 例外は C1 が q=2,3,5; C2,C3 が q=2,3; C4,C5,C9,C10 が q=2。
   これは `field_spectrum.json` の present 数 (q=2:18, q=3:22, q=4:25, q=5:24) と一致。
   5 個の minimal 型は **C10–C14** (ρ(X̄)^Γ=1; Manin IV.9, Rybakov–Trepalin Prop. 2.8)。
5. **Das の P_C(q)**: R. Das, "Arithmetic statistics on cubic surfaces",
   *Res. Math. Sci.* **7** (2020), DOI 10.1007/s40687-020-00220-9, arXiv:2002.11183 が
   (Bergvall–Gounelas の後) 25 類の形数公式 P_C(q) を Table 1 に与える。
   本プロジェクトの `field_spectrum.json` の abcd はこの Table 1 系。
   `output/das_table1_muse.txt` (K29xx で照合) とも整合。
6. **その他**: Banwait–Fité–Loughran 2019 は trace range
   {−2,−1,0,1,2,3,4,5,7} 等を扱う (muse [verified])。Frame 1951 (27-line group)、
   Zhang–Wang–Cheng–Yang arXiv:0804.1983、Das Table 7 等の W(E6) キャラクタ表も
   文献にあるが、GAP/ATLAS 原典は muse 未確認。

## 批判・注意 (muse §4)

- **反射行の罠**: w_e6_character_table の 6 次元既約は 2 つあり、index 2 は
  sign twist。正しい反射行は index 3 (χ(C)=t(C)−1; C16 で +4; 誤行は −4)。
  det は同じなので関数方程式では誤りを検出できない → point count/trace への
  anchoring が必要 (本プロジェクトは K3022 の trace で同定)。
- **Frobenius は W(E6) にいる**: Frobenius は intersection form・整数格子
  Pic ≅ I_{1,6}・K を保つ。K を固定する O(Pic) の stabilizer は W(E6) に同型
  (Manin IV.1.1; glide/discriminant 議論)。sign-twist coset は入らない
  (t=1−χ6 は C1 で −5 など既知の trace range 外; muse の検証)。
- **zeta が決めるのは Frobenius 類 C だけ**: F_q-同型類・Aut・最小定義体は決めない。
  36 F2 形 / 18 zeta 型、最大 6 形が同 zeta (K3055)。base change では型は合流 (K3058)。
- **tower の独立性**: q≥512 と追加 5 field の点カウントは N=q²+1+q·t から生成
  (formula-only)。69 field の一致は zeta 公式の独立検証ではない (K3057 で明記)。
  direct は q=2..256 の 8 field (288 行)。odd q は本プロジェクトで直接計算していない。
- **用語**: すべての滑らかな立方曲面は幾何的 Picard rank 7=b2 で H² が全代数;
  Frobenius は有限群 W(E6) を通るので H² 固有値は q×1 の根。「supersingular」は
  K3 の用語と混同しやすく、本プロジェクトでは使わない。

## 検証

- opencode muse が本プロジェクトの 25 profile を独立再計算し、Trepalin Table 3 と
  class ごとに一致、Niblo–Plymen–Wright の分離結果と一致することを確認。
- opencode muse は本プロジェクトの L_C 表を (K3054 の JSON とは独立に)
  character table + power map から再導出 (25 profiles 一致)。
- lead は文献の原典を読んでいない; 主張は muse の web 照合に依拠。
  **[verified]/[unverified] の区別は muse answer に明記**。

## 限界

- 原典 (SD 1967, Manin, Trepalin 2020, Niblo–Plymen–Wright, Loughran–Trepalin) の
  PDF/本文は lead 未確認。muse が [unverified] とした項目 (Manin/SD の個別誤り,
  GAP/ATLAS 原典など) は本項目でも未確認のまま。
- 「25 型の相異性」は既知 (Niblo–Plymen–Wright; Trepalin 表) であり、本プロジェクトの
  新規性は独立再導出と tower/isospectral/点カウント決定性への接続。
- 文献の書誌 (巻号ページ) は web 検索結果に基づく; 引用時は原典確認を推奨。
