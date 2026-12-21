---
id: K1521
title: "G0ペア安定化群位数表（全称系・全素数冪q）: K1516の|G0|=q⁴(q²−1)とkeyサイズ閉形式からorbit-stabilizerで導かれる各keyの無秩序ペア安定化群位数閉形式（P1=q(q−1), P2=2q(q−1), P3=2q³, P4=q, P5=2q, P6coll=q(q²−1)奇q/2q(q²−1)偶q, P6nc=q奇q/2q偶q）と点安定化群位数の再検証。q=2..13（拡大体込）でG0全要素列挙による独立機械検証ALL PASS。観察: swap∈{0,fix}則、P1/P4非swapの全称証明（G0点軌道{p0},A,Bの保存）、順序対安定化群位数の標数非依存閉形式"
kind: proposition
status: proved
topics: [geometry, group-theory, verification]
aliases: [w50, pair-stabilizer-orders]
relations:
  - {type: extends, target: K1516, note: "|G0|=q⁴(q²−1)・l·κ一意分解・keyサイズ閉形式（K1516-w49）をorbit-stabilizerに代入するだけで本表が出る。閉形式は全称（証明は形式的）。w50.jsは全要素列挙による独立数値検証。"}
  - {type: related, target: K1507, note: "key分類・t-class・A/B型点軌道（補題1）をそのまま使用。P1/P4ペアはA型+B型の組なのでG0要素は2点を交換できない（全称、w50 O2）。"}
  - {type: related, target: K1511, note: "点安定化群 Stab(e2)=q³(q−1), Stab(e1)=q(q²−1), Stab(p0)=q⁴(q²−1) を再検証（一致）。"}
  - {type: extended_by, target: K1522, note: "観察O1（swap∈{0,fix}と出現パターン）とO3（順序対位数）がw51で全称証明され定理化。swap集合は明示族として完全決定（P2/P3/P5常時、P1/P4なし、P6は標数2のみ）。"}
artifacts:
  - {path: research/experiments/w50-pair-stabilizer-orders-20261201/w50-PROOF.md, role: proof, note: "系の導出（形式的）、O1 swap則・O2 P1/P4非swap全称証明・O3 順序対位数表、大域整合Σ|G0|/|Stab|=C(q³+q²+q,2)、次候補。"}
  - {path: research/experiments/w50-pair-stabilizer-orders-20261201/w50.js, role: verifier, note: "依存なし単一ファイル検証器。G0全要素列挙で各key代表ペアのfix/swap・点stab・軌道サイズ総和を検証。Node.js。"}
  - {path: research/experiments/w50-pair-stabilizer-orders-20261201/README.md, role: manifest, note: "kit manifest・再現方法（node w50.js 2 3 4 5 7 8 9 11 13）・計算環境開示（Node v22.23.5, Vibe upgraded sandbox）"}
  - {path: research/experiments/w50-pair-stabilizer-orders-20261201/outputs/w50_q2.txt, role: output, note: "q=2 ALLSTAB=PASS"}
  - {path: research/experiments/w50-pair-stabilizer-orders-20261201/outputs/w50_q3.txt, role: output, note: "q=3 ALLSTAB=PASS"}
  - {path: research/experiments/w50-pair-stabilizer-orders-20261201/outputs/w50_q4.txt, role: output, note: "q=4（F_4）ALLSTAB=PASS"}
  - {path: research/experiments/w50-pair-stabilizer-orders-20261201/outputs/w50_q5.txt, role: output, note: "q=5 ALLSTAB=PASS"}
  - {path: research/experiments/w50-pair-stabilizer-orders-20261201/outputs/w50_q7.txt, role: output, note: "q=7 ALLSTAB=PASS"}
  - {path: research/experiments/w50-pair-stabilizer-orders-20261201/outputs/w50_q8.txt, role: output, note: "q=8（F_8）ALLSTAB=PASS"}
  - {path: research/experiments/w50-pair-stabilizer-orders-20261201/outputs/w50_q9.txt, role: output, note: "q=9（F_9）ALLSTAB=PASS"}
  - {path: research/experiments/w50-pair-stabilizer-orders-20261201/outputs/w50_q11.txt, role: output, note: "q=11 ALLSTAB=PASS"}
  - {path: research/experiments/w50-pair-stabilizer-orders-20261201/outputs/w50_q13.txt, role: output, note: "q=13 ALLSTAB=PASS（全4,798,248要素列挙）"}
---

# K1521: G0 ペア安定化群位数表

## 命題（全称・証明済み）

設定は K1505/K1507/K1511/K1516 と同一（V=F_q⁴, B(u,w)=u0w2+u1w3−u2w0−u3w1, p0=e3, G0=N=P0=K⋊L, |G0|=q⁴(q²−1)）。

orbit-stabilizer |Stab(x)| = |G0|/|orbit(x)| に K1516-w49 の key サイズ閉形式（全称）を代入:

無秩序ペア（p0 を含まない、a≢b）の key 別安定化群位数:

| key | |Stab|（奇 q） | |Stab|（偶 q） |
|---|---|---|
| P1 | q(q−1) | q(q−1) |
| P2 | 2q(q−1) | 2q(q−1) |
| P3 | 2q³ | 2q³ |
| P4 | q | q |
| P5 | 2q | 2q |
| P6 直線（t-class あたり） | q(q²−1) | 2q(q²−1) |
| P6 非直線（t-class あたり） | q | 2q |

点: Stab(p0)=q⁴(q²−1), Stab(A型点)=q³(q−1), Stab(B型点)=q(q²−1)（K1511 再検証・一致）。

大域整合: Σ_key |G0|/|Stab| = C(q³+q²+q, 2)、軌道個数 q+4（奇）/2q+3（偶）。

## 追加の全称結果（w50-PROOF O2）

P1・P4 ペアを交換する G0 要素は存在しない。G0 の点軌道は {p0}, A型, B型（K1507 補題1）で、P1/P4 ペアは A型+B型の組。軌道保存より交換不可能。∎

## 機械観察（未証明）

- O1: swap ∈ {0, fix} 則。出現: P2/P3/P5 常に swap=fix、P6（両方）は標数 2 のみ swap=fix、P1/P4 は swap=0（これは全称証明済み）。
- O3: 順序対安定化群位数 fix は標数非依存: P1=q(q−1), P2=q(q−1), P3=q³, P4=q, P5=q, P6coll=q(q²−1), P6nc=q。

いずれも q ∈ {2,3,4,5,7,8,9,11,13} で全要素列挙により確認。

## 現在の根拠

- 主表は K1516-w49 の全称定理からの形式的帰結（w50-PROOF.md）。
- 機械検証: w50.js が q=2..13（両標数・F_4/F_8/F_9 込み）で G0 全要素を列挙し代表ペアの fix/swap を直接数え、全閉形式・大域整合・点 stab と厳密一致（ALLSTAB PASS）。実行環境 Node v22.23.5（Vibe upgraded sandbox、時間制限なし。前回セッションの run_typescript 2秒制限で q=13 が未実行だった点は本実行で解消）。

## 限界・開示

- O1/O3 は機械観察であり全称定理ではない（O2 を除く）。昇格には swap 出現パターンの全称証明が必要。
- 代表ペアは key あたり 1 個（key 内推移性 K1516-w49 により残りは共役で従う）。
- repo の check.py/build.py は sandbox で未実行（repo 未clone）。
- 11×11標準盤・19 roots・二石root {60,27}・第三手 {100,108} の全closure classは全時点UNKNOWN・verdict不消費・WIN行裁定はchain owner待ち。
