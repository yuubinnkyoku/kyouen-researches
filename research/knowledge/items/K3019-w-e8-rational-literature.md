---
id: K3019
title: "**W(E8) rationality の文献による決着**: 『(結晶的) Weyl 群はすべて rational』— MathOverflow 134581 の Steven Sam 回答 (「All Weyl groups have this property」), Geoff Robinson のコメントは Humphreys, *Reflection groups and Coxeter groups* §8.10 を引用, 判定基準は Serre, *Topics in Galois Theory* §7.1.1 (χ(g)∈Q ∀χ ⇔ g~g^m for gcd(m,|g|)=1) — により **W(E8) は rational**。整合: 我々の全数計算で結晶的 Weyl 群 (S_n n≤6, W(B_n) n≤7, W(D_n) n≤7, F4, E6, E7) は全て rational、非結晶的 H2=I2(5), H3, H4 は非 rational (H 型は『Weyl 群』の結晶的意味から外れる)。※ 二次情報 (web, 2026-12-23 取得) に基づく決着で原典は未確認。"
kind: verification
status: verified
topics: [geometry, verification]
aliases:
- "W(E8) is rational by the literature theorem 'all (crystallographic) Weyl groups are rational'"
- "MathOverflow 134581: all Weyl groups have all characters rational; Humphreys 8.10; Serre criterion"
- "crystallographic Weyl groups are rational; non-crystallographic H2,H3,H4 are not"
relations:
- type: extends
  target: K3009
  note: "rationality criterion (χ(g)∈Q ∀χ ⇔ g~g^m) の文献的裏付け (Serre 7.1.1; MO 134581)"
- type: extends
  target: K3012
  note: "E7 まで全数計算 → 残る E8 を文献定理で解決 (crystallographic Weyl 群は全て rational)"
- type: related
  target: K3011
  note: "H4 非 rational と整合 (H 型は非結晶的; 文献の 'Weyl 群' は結晶的 root system を指すと解釈)"
- type: related
  target: K3008
  note: "Q5 (gcd 依存性の一般化) の残り E8 を決着。残るは他クラス Aut, bounds, twist"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/e8_literature_resolution.py
  role: solver
  note: "文献定理と我々の計算データの整合を検査: 結晶的 10 件が全て rational, 非結晶的 3 件 (H3,H4,I2(5)=D5) が非 rational; 出典 URL を記録"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/e8_literature_resolution.json
  role: data
  note: "claim, criterion, sources (MO 134581, MO 460515), crystallographic_tested (10 all True), noncrystallographic_tested (3 all False), E8 resolved rational, caveat, checks 4 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/e8_literature_resolution.log
  role: log
  note: "実行ログ: crystallographic 10 True, noncrystallographic 3 False, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "E8LIT/* 2 ゲート"
---

## 文献

1. MathOverflow 134581 "Groups in which all characters are rational"
   <https://mathoverflow.net/questions/134581/groups-in-which-all-characters-are-rational>
   - Noam Elkies の回答: Serre *Topics in Galois Theory* 7.1.1 の判定基準
     「g について全ての χ で χ(g)∈Q ⇔ gcd(m,|g|)=1 なる全ての m で g~g^m」。
   - Steven Sam の回答: **「All Weyl groups have this property.」**
2. MathOverflow 460515 "When are these irreducible complex representations for the Type D Weyl group self-dual?"
   <https://mathoverflow.net/questions/460515/>
   - Geoff Robinson のコメント: 「I thought that all Weyl groups were rational … see the answers
     to the question MR134581」; 質問者は Humphreys, *Reflection groups and Coxeter groups* §8.10
     に言及されていると確認。
3. 判定基準は K3009 の criterion (rationality ⇔ gcd 型性) と同じもの。

## 帰結

- (結晶的) Weyl 群はすべて rational ⇒ **W(E8) は rational** (位数 696,729,600; 全数計算は不可だが
  定理で決着)。
- 我々の全数計算との整合 (`e8_literature_resolution.py`):
  - **結晶的 Weyl 群 10 件すべて rational**: S_2..S_6, W(B_2..B_4), W(D_4),
    W(B_5), W(B_6), W(D_5), W(D_6), W(B_7), W(D_7), W(F4), W(E6), W(E7)。
  - **非結晶的 3 件すべて非 rational**: W(H3) (≅A5×C2), W(H4), W(I2(5)) = D_5 (位数 10)。
  - → 文献の「all Weyl groups」は **結晶的 root system の Weyl 群** を指すと解釈するのが
    我々の H 型の計算と整合的 (H 型は finite Coxeter だが非結晶的)。
- Q5 の残り (E8) は文献で決着。結晶的 Weyl 群の rationality は全て確定。

## 検証

- ゲート `E8LIT/*` 2 個、テスト E8LiteratureTests 2 個; checks 4 個 all True。
- 注意: 出典は **web の二次情報** (2026-12-23 取得)。Humphreys の原典本文・定理証明は未確認。
  「all Weyl groups」の結晶的限定は我々の H 型計算からの解釈。
- H3 (A5×C2) 非 rational は A5 の 5-サイクル c と c² が A5 で非共役であることを再確認済み。

## 限界

- 文献依存の決着 (定理の証明は本項目に含まない)。
- 非結晶的 Weyl 群 (H2,H3,H4) が非 rational なことは文献の言う 'Weyl group' の範囲の
  解釈を要する。
