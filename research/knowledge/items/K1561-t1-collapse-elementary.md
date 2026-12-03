---
id: K1561
title: "N_T1(6,p) 素数崩壊形の記号導出(定理D′): 3次・2次・1次係数は全32剰余類で普遍、c12 = 312 + 45·(−1|p) + 20·(−3|p) の初等閉形式、周期60・多項式は8種、mod 8依存定数のG_split/splitSum相殺"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, k6-subsets, quasi-polynomial]
aliases: [w88, t1-collapse-elementary, c12-closed-form]
relations:
  - type: extends
    target: K1559
    note: "K1559 係D が機械抽出の観察として残した「3 次部分の類間共通性・c12 の 4 値の初等的導出」を解決。係D の数値補間(4 点 fit + 17981 素数検証)を、K1541/K1553/K1557/K1559 の全称閉形式の剰余類ごとの正確な記号多項式演算に置き換え、崩壊形を恒等的導出で確定。c12 の閉形式 312 + 45·(−1|p) + 20·(−3|p)・周期 60(120 でない)・1 次係数までの普遍性・多項式 8 種はいずれも本項の新規帰結。"
  - type: related
    target: K1557
    note: "splitSum の型別構成要素(N_C2s/n・N_V4A/B/M・S3 類別・吸収定数)は本項の記号導出で多項式として使用。g14/g34 排他(N_C2s か N_C2n のちょうど一方が splitSum に入る)が p² 係数の普遍性の機構。"
  - type: related
    target: K1553
    note: "S3 類別 nExact_c の全称閉形式を記号多項式として使用(cD/cS 調整の定数が mod 8 相殺の一部を担う)。"
  - type: related
    target: K1541
    note: "NPGL の Burnside 和を第 2 経路(residual)の記号導出に使用。各分子項の p³−p による整除性(剰余 0)を多項式として確認。"
  - type: related
    target: K1558
    note: "E0 残差経路(N_T1 = NPGL − Σ_{X≠T1}N_X)の記号版が twisted 経路と全 32 類で一致(2 経路の記号照合が導出の内部検証)。"
artifacts:
  - path: research/experiments/w88-c12-elementary-20261203/proof.md
    role: proof
    note: "§0 定理D′(主結果と 4 帰結)・§1 類分解表(可除条件と符号の r = p mod 120 による決定)・§2 整除性補題と Burnside 分子項の還元表(identity (p−2)(p−3)(p−4)/720・split/nonsplit d=2 の (p±1)(p−3)/96・d=3 の (p∓4)/18・d=4/5/6 の定数)・§3 係数普遍性の機構(p³ は identity のみ・p² は d=2 ペアの s2mp = −s2m 相殺と N_C2s/n の p²/48 排他・p¹ は機械検証)・§4 定数項(5|p−1 の +72・mod 8 相殺 [g14]·s4/2・c12 の {1,χ₄,χ₃,χ₄χ₃} 展開で χ₄χ₃ 係数 0)・§5 検証 5 系統・§6 限界。"
  - path: research/experiments/w88-c12-elementary-20261203/w88.js
    role: verifier
    note: "Part A は w86.js からの verbatim 転写(整数実装・数値照合先)。Part B 新規: BigInt 有理係数多項式エンジン(剰余 0 assert つき正確な割り算・線形引数 falling factorial)と 32 剰余類の記号導出。2 経路(twisted K1559・residual K1558)独立計算の一致 assert・32 類 × 8 素数 × 4 量の整数実装照合・17981 素数の崩壊形検証を自動実行。"
  - path: research/experiments/w88-c12-elementary-20261203/outputs/w88_derive.txt
    role: data
    note: "32 類の導出表(c と (−1|p)・(−3|p)・[5|p−1] の対応)と 5 系統検査の PASS ログ(1008ms)。"
  - path: research/experiments/w88-c12-elementary-20261203/outputs/w88_detail.txt
    role: data
    note: "r=1 の実例(各 Burnside 項・型計数の還元多項式・2 経路一致)・16 ペア (r, r+60) の mod 8 相殺表(G_split 差 = splitSum 差・N_T1 差 0)・(p mod 12, 5|p−1) 別の定数トレース。"
  - path: research/log/2026-12-03-w88-c12-elementary.md
    role: log
scope: "素数 p ≥ 7。PGL(2,p) の P¹(F_p) 6 点部分集合軌道のうち T1 型(安定化群自明)の軌道数 N_T1(6,p) の準多項式崩壊形の導出。検証は 7 ≤ p < 200000 の全素数と 32 剰余類 × 8 素数の記号/整数照合"
evidence: "全称導出(既刊の全称閉形式 K1541/K1553/K1557/K1559 を入力とする剰余類ごとの正確な BigInt 有理多項式演算。数値補間ではない)+ 機械検証 5 系統(2 経路一致: twisted と residual の記号多項式が全 32 類で一致・整除性: Σ_ε と NPGL の全分子項が p³−p を割り切る剰余 0 assert・記号 vs 整数実装: 32 類 × 8 素数 × 4 量 = 1024 評価一致・導出崩壊形: 17981 素数全検証・K1559 既刊値の再現: c12 4 値と素数箇所の数値表)"
---

# 系D 崩壊形の初等導出(定理D′)と c12 の閉形式

## 命題

p ≥ 7 を素数とするとき:

**N_T1(6,p) = (p³ − 24p² + 201p − 2c(p)) / 720、
c(p) = 312 + 45·(−1|p) + 20·(−3|p) + 72·[5 | p−1]**

((−1|p)・(−3|p) は Legendre 記号。p ≥ 7 で (−3|p) = 1 ⟺ p ≡ 1 mod 3。)

帰結:

1. p³・p²・p¹ 係数は p mod 120 の全 32 剰余類で完全に普遍
   (K1559 係D の「3 次部分の類間共通性」が導出で確定し、
   しかも 1 次部分まで普遍)。
2. c12(p mod 12) = 312 + 45·(−1|p) + 20·(−3|p):
   4 値 {1: 377, 5: 337, 7: 287, 11: 247} の初等閉形式
   (K1559 が残した課題。{1, χ₄, χ₃, χ₄χ₃} 展開で χ₄χ₃ 係数は 0)。
3. 準多項式の周期は 60(120 でない)。p mod 60 の 16 類だが
   多項式は 8 種のみ(c は 8 値 {247, 287, 319, 337, 359, 377, 409, 449})。
4. p mod 8 に依存する定数は G_split と splitSum の間で厳密に相殠
   (ペア (r, r+60) 全 16 組で N_T1 多項式が完全一致。
   差の正体は [g14]·s4/2: G_split 側は split d=4 項の符号反転、
   splitSum 側は S4 関係の吸収定数の総和)。

## 導出の機構(要点)

- p³ 係数は identity 項のみ(他の全類は 2 次以下)→ 1/720 普遍。
- split d=2 と nonsplit d=2 の p² 項は s2mp = −s2m で必ず相殠
  (d=2 ペアの和は 1 次の s2m(p−3)/48 に落ちる)。G_split の p² 係数は
  identity の −1/80 のみ。splitSum には N_C2s(g14)か N_C2n(g34)の
  ちょうど一方が入り、主項はどちらも p²/48。よって N_T1 の p² 係数は
  −1/80 − 1/48 = −24/720(全類共通)。
- 5|p−1 は G_split の split d=5 項(+4/5)と N_C5(=1)の差 −1/5 で
  c の +72 を生む。
- 各 Burnside 分子項は p³ − p を多項式として割り切れる(整除性補題。

## 現在の根拠と限界

- 証明(導出)は proof.md §0–§4。入力はすべて全称証明済みの既刊閉形式
  (K1541・K1553・K1557・K1559)。本項はその剰余類ごとの正確な
  多項式演算であり、閉形式自体の再証明ではない。
- 機械検証 5 系統(実装の正しさの確認): 2 経路一致(twisted/residual)・
  整除性剰余 0・記号 vs 整数実装 1024 評価・導出崩壊形 17981 素数・
  K1559 既刊値の再現。すべて ALL PASS(outputs/w88_derive.txt)。
- 限界: 素数 p ≥ 7 のみ(素数冪 q = p^f, f ≥ 2 は類条件が
  q ± 1 の約数構造・char/f 依存に変わるため別構造。係D と同範囲)。
  p¹ 係数の個別の拮抗機構の全称記述は機械検証(全類 assert)にとどまる。
- 11×11 は全時点 UNKNOWN・verdict 不消費・本実験は 11×11 に直接効く
  構造補題なし。check.py/build.py は sandbox に repo 全体がなく未実行
  (慣例的開示)。

