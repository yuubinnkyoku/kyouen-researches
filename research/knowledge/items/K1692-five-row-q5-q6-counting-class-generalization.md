---
id: K1692
title: "q>=5 計数クラス一般化 — K1202 需給不等式の q>=5 への拡張と (4,5) 4x22 / (5,5) 5x28 / (5,6) 5x23 前線のクラス除外 (22/26/30 クラス死滅、生存クラスへの主張なし)"
kind: proposition
status: computed
topics: [rectangles, maximal-safe]
aliases: []
relations:
- type: depends_on
  target: K1202
  note: "w=3 q=4 blocking-counting 需給機構の機構先行。q>=5 への一般化は本項目が初めて (K1202 は q=4 限定)"
- type: depends_on
  target: K1207
  note: "w-general q=4 計数クラス表 (w=3..7) の出版値 68/236/566/1112/1928 と w=4 m=35 生存15クラスを較正ゲートとして使用"
- type: depends_on
  target: K0852
  note: "(5,6) 前線 5x23 の文脈 (m=22 witness により M_{5,6} >= 23)"
- type: depends_on
  target: K0833
  note: "(5,5) 前線 5x28 の文脈 (m=27 witness により M_{5,5} >= 28)"
artifacts:
- path: research/experiments/five-row-q5-q6-frontier-sa-counting-20261205/README.md
  role: proof
  note: "主張 C1/C2 の記述・2実装 assert-equal・較正ゲート・fail-closed 実行の開示"
- path: research/experiments/five-row-q5-q6-frontier-sa-counting-20261205/scripts/caps_table_qgeneral.py
  role: proof
  note: "閉形式合成和 (実装A) vs ラベル付き (q-1)-部分集合列挙 (実装B) の2実装、全クラス assert 一致、較正ゲート全通過時のみ exit 0"
- path: research/experiments/five-row-q5-q6-frontier-sa-counting-20261205/output/caps_table_q5_q6.json
  role: data
  note: "w4q5 69 / w5q5 125 / w5q6 251 クラスの完全表 (profile, k, B, CAPS, d) と前線デッドリスト"
- path: research/experiments/five-row-q5-q6-frontier-sa-counting-20261205/output/records.jsonl
  role: data
  note: "同レーンの SA witness 探索 (honest negative)・E=1 壁構造観察・move-repair 否定・正の対照 (5x22 witness 26s 発見) の記録"
---

## 主張

行欠損極大安全配置 (w x m, q 点、m >= q) に対し、K1202 の blocking-counting
需給機構は q >= 5 にそのまま拡張される:

1. 安全性より任意の census 曲線は高々 q-1 石。欠損行 (r_i <= q-2) の空セルは
   すべて blocking 曲線 (ちょうど q-1 石) 上になければならず、行自身の水平線は
   r_i <= q-2 石なので blocking になりえない → 各 blocking は円または非水平直線。
2. 円は任意の行と高々 2 点、非水平直線は高々 1 点で交わる → blocking C の
   欠損行 i の空セル被覆数は max(0, 2 - u_i(C)) 以下 (u_i(C) = C の行 i 内の石数)。
3. blocking の石集合は (q-1)-部分集合として互いに異なる (q-1 >= 3 点が円・直線を
   一意に決める; 3 点共線は円をもたない; 4 点以上の共線は直線を一意に決める)。
   水平 (q-1)-部分集合は飽和行 (r_j = q-1) 自身の水平線で欠損行を覆わないため除外。
   よって被覆発生数の総和は
   `CAPS_q(r) = sum over 非水平 (q-1)-部分集合 Q of sum_{i in D} max(0, 2-u_i(Q))`
   以下であり、これは行プロファイル r (多重集合) のみで決まる。
4. 需給不等式: `d*m - sum_{i in D} r_i <= CAPS_q(r)` (d = |D|)。ゆえにプロファイル
   r の witness は `m <= B_q(r) = (CAPS_q(r) + sum_{i in D} r_i) // d` を満たす必要がある。

## 計算結果 (2実装・較正ゲート・fail-closed)

- 較正: q=4 で w=3..7 のトップ B = 68 / 236 / 566 / 1112 / 1928 (K1202・K1207 レーン
  出版値と一致)、w=4 m=35 生存クラス 15 (同レーン C3 表と一致)。
- 前線デッドリスト (B_q(r) < m のクラスは witness 不可能、プロファイルのみによる厳密除外):

| 前線 | クラス総数 | 死滅 | 生存 | 死滅クラスの最大石数 |
|---|---|---|---|---|
| (4,5) 4x22 | 69 | 22 | 47 | 6 |
| (5,5) 5x28 | 125 | 26 | 99 | 6 |
| (5,6) 5x23 | 251 | 30 | 221 | 7 |

- 生存クラスへの不在主張は行わない。集計上界 max(B)+1 (例: (5,6) で 50385) は
  K0318 curve-packing 上界 (249) より弱く、上界改善としては主張しない。
- 実装: composition 閉形式和 vs ラベル付き部分集合列挙の 2 実装が全クラスで
  assert 一致。ゲート全通過時のみ exit 0・JSON 出力 (fail-closed)。

## 限界と次課題

- 死滅クラスは少数石 (k <= 7) に限られ、トップクラス ((4,5^4) 型・(3,4^4) 型) は
  この機構では除外できない。前線の決着には class-split 掃引か別の構造定理が必要。
- w=6 (q=6/q=7) 表は literal 実装の計算量 (C(36,6) 列挙) のため今回未収録。
- 同レーンの SA 探索 (5.6 億ステップ) は witness 0 件・bestE=1 の壁
  (未遮断セルが全捕獲例で欠損行内) を観察したが、これは honest negative であり
  本項目の命題には含めない (実験 README・log 参照)。