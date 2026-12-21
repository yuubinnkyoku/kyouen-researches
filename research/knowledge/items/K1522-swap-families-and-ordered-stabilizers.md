---
id: K1522
title: "swap要素の全称族定理と順序対安定化群位数の定理化: G0のペアkeyごとの交換要素集合を明示族として完全決定（P2: κ(0,0,x3)とM=[[0,b],[c,0]], bc=−1, 位数q(q−1); P3: κ(c0,−1,x3)とM=[[−1,0],[c,−1]], 位数q³; P5: κ(−1,0,0)と同M, 位数q; P6直線・標数2: κ(0,0,t)と任意M∈SL(2,q), 位数q(q²−1); P6非直線・標数2: κ(−1,0,t)と同M, 位数q; P1/P4は空）。系: swap出現パターン（P2/P3/P5常時、P1/P4なし、P6は標数2のみ）と順序対安定化群位数の標数非依存閉形式（P1,P2=q(q−1), P3=q³, P4,P5,P6nc=q, P6coll=q(q²−1)）が全称定理化。K1521の観察O1/O3を全称証明"
kind: theorem
status: proved
topics: [geometry, group-theory, verification]
aliases: [w51, swap-families, ordered-pair-stabilizers]
relations:
  - {type: extends, target: K1521, note: "K1521の機械観察O1（swap∈{0,fix}則と出現パターン）とO3（順序対位数の標数非依存閉形式）を全称証明して定理化。補題A（Stab_ord ⊴ Stab_unord、指数≤2）はswap則の前半を全称化、各keyの線形条件解析でswap集合を明示族として完全決定、K1521の無秩序位数表と合わせて順序対位数表が系として出る。w50の実測swap値と族サイズは全qで一致。"}
  - {type: extends, target: K1516, note: "G0=K⋊L構造・l·κ一意分解・κとliftLの明示作用（e0↦e0+c0p0, e1↦e1−c2e0+c0e2+x3p0, e2↦e2+c2p0）を成分比較に使用。"}
  - {type: related, target: K1507, note: "点軌道{p0},A,B（補題1）によるP1/P4非swapの論法（K1521 O2）を引用。"}
  - {type: extended_by, target: K1525, note: "順序対安定化群を明示族として完全決定し構造を同定（次候補(a) P4/P6nc構造と(b) P6collのL射影像=SL(2,q)全体を解決）。P3は可換q³群・P5=P6nc=U⁻・補題Z(G0)={κ(0,0,x3)}。"}
  - {type: extended_by, target: K1529, note: "e2-族側のswap族表の統一: flip存在は第2点のe1係数 v1=0 と同値（g(e2)のe1係数は常に0）。P2 swap族はケースC明示flip族のv2=v3=0特殊形（μ=1でWeyl元s）・P3 swap族はケースD明示flip族そのもの（K1526のt0を含む）・P1/P4 swapなしはv1≠0から。|Stab_unord|=|Stab_ord|+|flip|で無秩序位数表を再生。e1-族側はK1527定理Gが既に統一しており、両族でswap族表の全行が閉じた。"}
artifacts:
  - {path: research/experiments/w51-swap-families-20261201/w51-PROOF.md, role: proof, note: "補題A、各keyのswap集合の完全決定（線形条件の解、全称）、系1（出現パターン）、系2（順序対位数表の定理化）。"}
  - {path: research/experiments/w51-swap-families-20261201/w51.js, role: verifier, note: "族の全要素が代表ペアを交換することと、G0全要素列挙のswap個数=族サイズ（集合一致）をq=2..13で検証。全SWAPFAM=PASS。"}
  - {path: research/experiments/w51-swap-families-20261201/README.md, role: manifest, note: "kit manifest・再現方法・実行環境開示"}
  - {path: research/experiments/w51-swap-families-20261201/outputs/w51_q2.txt, role: output, note: "q=2 SWAPFAM=PASS"}
  - {path: research/experiments/w51-swap-families-20261201/outputs/w51_q3.txt, role: output, note: "q=3 SWAPFAM=PASS（P6はswapなし=奇標数パターン確認）"}
  - {path: research/experiments/w51-swap-families-20261201/outputs/w51_q4.txt, role: output, note: "q=4（F_4）SWAPFAM=PASS（P6coll swap=60=q(q²−1)=|SL(2,4)|）"}
  - {path: research/experiments/w51-swap-families-20261201/outputs/w51_q5.txt, role: output, note: "q=5 SWAPFAM=PASS"}
  - {path: research/experiments/w51-swap-families-20261201/outputs/w51_q7.txt, role: output, note: "q=7 SWAPFAM=PASS"}
  - {path: research/experiments/w51-swap-families-20261201/outputs/w51_q8.txt, role: output, note: "q=8（F_8）SWAPFAM=PASS"}
  - {path: research/experiments/w51-swap-families-20261201/outputs/w51_q9.txt, role: output, note: "q=9（F_9）SWAPFAM=PASS"}
  - {path: research/experiments/w51-swap-families-20261201/outputs/w51_q11.txt, role: output, note: "q=11 SWAPFAM=PASS"}
  - {path: research/experiments/w51-swap-families-20261201/outputs/w51_q13.txt, role: output, note: "q=13 SWAPFAM=PASS"}
---

# K1522: swap要素の全称族と順序対安定化群位数

## 命題（全称・証明済み）

設定は K1505/K1507/K1511/K1516/K1521 と同一。ペア {u,v}（key の代表）に対し、交換要素 g（g(u) ~ v, g(v) ~ u）の集合は以下の明示族として完全決定される:

| key | swap 集合 | 位数 | 出現 |
|---|---|---|---|
| P1 | ∅ | 0 | なし（全称、点軌道保存） |
| P2 | l_{[[0,b],[c,0]]} κ(0,0,x3), bc = −1 | q(q−1) | 常に |
| P3 | l_{[[−1,0],[c,−1]]} κ(c0,−1,x3) | q³ | 常に |
| P4 | ∅ | 0 | なし（全称） |
| P5 | l_{[[−1,0],[c,−1]]} κ(−1,0,0) | q | 常に |
| P6 直線 | l_M κ(0,0,t), M ∈ SL(2,q) | q(q²−1) | 標数 2 のみ |
| P6 非直線 | l_{[[−1,0],[c,−1]]} κ(−1,0,t) | q | 標数 2 のみ |

補題A（Stab_ord ⊴ Stab_unord、指数 ≤ 2）と K1521 の無秩序位数表から、順序対安定化群位数は標数に依らず P1/P2 = q(q−1), P3 = q³, P4/P5/P6nc = q, P6coll = q(q²−1)（全称）。

K1525 により各 key の順序対安定化群は明示族として完全決定され、構造（B⁻・F_q^*×F_q^+・(F_q,+)³・F_q^+×2種・SL(2,q)）まで同定された。w51-PROOF の次候補 (a)(b) は K1525 で解決。

## 現在の根拠

- 証明: w51-PROOF.md（各 key で g = l κ の基本式に成分比較を課し、線形条件を解くケース解析。全標数で有効）。
- 機械検証: w51.js が q ∈ {2,3,4,5,7,8,9,11,13} で (1) 族の全要素が代表ペアを交換すること、(2) G0 全要素列挙の swap 個数 = 族サイズ を検証し全 PASS。族サイズは w50 の実測 swap 値とも全一致。

## 限界・開示

- swap 集合の決定は代表ペアについて。key 内推移性（K1516-w49）により他のペアは共役像。
- repo の check.py/build.py は sandbox で未実行（repo 未clone）。
- 11×11標準盤・19 roots・二石root {60,27}・第三手 {100,108} の全closure classは全時点UNKNOWN・verdict不消費・WIN行裁定はchain owner待ち。
