---
id: K1848
title: 行対和予算定理の対和パッキング精密化は (2,b,m) バンド全域で空（(2,5,m) m=13..18・(2,6,m) m=10..20・(2,7,8..10) の予算値 N で Sum2 パッキングがすべて存在・予算−1 上界の証明には K1755 の対和条件だけでは不十分）・予算+1 が計数のみで禁止される等号セル 9 個の再確認と (2,5,7) での非過大主張の較正
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, budget-theorem, packing, column-bounds, negative-result, exact-search]
aliases: [sum-packing refinement, Sum2 packing feasibility, budget-minus-one not provable by pair sums, sumpack scan]
relations:
- type: depends_on
  target: K1755
  note: 精密化の対象となる行対和予算定理（Sum2 互いに素・[1,2m−3] 収容・行上限3・範囲の4補題）。本項はその必要条件だけでは予算−1 が導けないことを示す
- type: related
  target: K1757
  note: (2,5,7)=19 < 予算20 は予算−1 が実際に起きる既知例。本項のスキャンは (2,5,7) N=20 で packing-feasible を返し、予算−1 の原因が対和条件の外の幾何（P型円・一般方向 C型）にあることを示す
- type: related
  target: K1845
  note: b=5 列の予算−1帯 m=13..18 の各セル（{25,26}..{29,30}）。本項はこれらのセルで対和パッキングが存在することを示し、値確定には decide（またはより細かい構造論）が必要であることを確定づける
- type: related
  target: K1846
  note: b=6 列の帯 m=10..20 の各セル。同じく packing-feasible。m=18 の {33,34} は 08:18Z の下界更新 (K1846 v2) で開いた直近セル
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/sumpack_refine.js
  role: solver
  note: 対和パッキング実行可能性の完全 DFS（プロファイル列挙 + 最小未使用値規準の exact-cover・失敗メモ化・witness パッキング出力付き）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/sumpack_verify.py
  role: verifier
  note: 独立 Python 検証器（プロファイル算術の独立再列挙・witness パッキングの全対和検査・較正表照合。コード非共有）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/sumpack_scan_20261208.json
  role: data
  note: 30 セルのスキャン結果（10 較正 + 20 バンド）。全バンドセル packing-feasible・witness パッキング同梱
- path: research/log/2026-12-08-dimcirc-worklist-round18-sumpack-refinement.md
  role: log
  note: ラウンド18: 手法の発見順・較正・カタログ検証キュー・(2,6,17) 32点 witness の独立検証
---

## 命題

1. **対和パッキングの実行可能性（全バンドセルで可能・proved）。**
   行対和予算定理 [K1755] の必要条件は、サイズ N の安全集合の 2b 個の行
   （各行 z 値の multiset・サイズ≤3）に対して「全行対和が互いに素で
   [1, 2m−3] に収まる」ことである。N = 予算値 min(m+3b−2, 6b) における
   この条件の実行可能性（= 行サイズプロファイル (3^k3, 2^k2, 1^k1) の
   存在 + 対和の disjoint パッキングの存在）を完全探索で判定した結果:
   - **b=5 帯**: (2,5,m) m=13..18 の N=26..30 はすべて **packing-feasible**
     （例: (2,5,17) N=30 では 3^10 プロファイルで 30 個の対和が
     [1,31] の 30 スロットに disjoint に収まる witness パッキングが存在）。
   - **b=6 帯**: (2,6,m) m=10..20 の N=26..36 はすべて **packing-feasible**
     （m=18..20 は 08:18Z 出版の下界更新 [K1846 v2] で新たに開いた
     セル {33,34}・{33,34,35}・{33..36} にも対応）。
   - **b=7 例外帯**: (2,7,8) N=27・(2,7,9) N=28・(2,7,10) N=29 も
     すべて **packing-feasible**。
   **系: これらのセルで K_circ(2,b,m) ≤ 予算−1 を証明するには、
   K1755 の対和条件（(i)〜(iv)）だけでは不十分である。予算−1 が
   真ならば（b=5 m=13..18 ではそれが予想される）、その原因は対和条件の
   外にある finer geometry（スライス内 P 型の平面円・一般方向の C 型・
   共線）であり、証明は decide（有限完全列挙）か新しい構造論を要する。**

2. **等号セルでは予算+1 が計数のみで禁止される（再確認・proved）。**
   N = 予算+1 が行サイズ計数 Σ C(s_i,2) ≤ 2m−3 だけで禁止される
   セル（= 予算定理の計数部分がタイトな等号セル）:
   (2,3,5)・(2,3,9)・(2,4,6)・(2,4,7)・(2,5,8)・(2,5,9)・(2,5,12)・
   (2,6,9)・(2,7,7) の 9 セルで count-infeasible（いずれも N = 予算+1）。
   これは予算公式の導出（計数最大化）の再導出にあたり、新しい情報では
   ないが、ツール較正として意味する。(2,7,7) は予算 25（全公式形
   2b+min(2b,2m−3)=14+11・線形形は m<b+2 で不適用）に対し真値 23
   [K1838] で、計数は 25 を許す（decide の上界 ≤23 がさらに強い）。
   例外は (2,5,7)（真値 19 = 予算 20 − 1・m=b+2 例外の代表例・
   N=20 は packing-feasible）: **予算−1 が実際に起きているセルでも
   対和パッキングは可能であり、対和条件と真値の差は純粋に幾何に
   起因する**（較正として方法が過大主張しないことの確認）。

3. **探索の完全性（方法論・proved）。**
   各セルの判定は行サイズプロファイルの全列挙 + 各プロファイルでの
   完全 DFS による。DFS は値 s = 1..2m−3 を昇順に走査し、最小未使用値 s
   は「skip（slack 消費）」または「s を最小対和とする新しい行
   （pair {a, s−a} または triple {a, s−a, c}）」で覆うしかない
   （s 未満はすべて使用済みなので、s を第2・第3対和とする行は
   それより小さい対和の衝突を生む）。これで全パッキングを漏れなく
   列挙する。実行可能性の結論は witness パッキングの検査で二重確認
   （sumpack_verify.py・独立コード・ALL PASS）。

## エピステミック状態

- 命題1・2 は有限計算による厳密主張（witness パッキングは明示的オブ
  ジェクトで検査済み・count-infeasible は独立算術で再列挙済み）。
- 命題1 の「系」は論理的帰結（対和条件を満たす行配置が存在する以上、
  それらの条件のみから N 点不存在は導けない）であり、実測ではない。
- **本項はいずれのセルの K 値も確定しない**。バンドセルの値は
  decide（(2,5,13) T=26 進行中・r17 事前登録）か長期レーンに依る。
- (2,6,17) N=33・(2,6,18) N=34 の packing-feasible は、並走セッションの
  検証済み下界 K(2,6,17) ≥ 32・K(2,6,18) ≥ 33 [K1846 v2・08:18Z 出版] と
  整合し、残る上限側 (33・34) が対和条件と矛盾しないことを示す
  （値確定には decide が必要）。
- 標準 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  パソコン到達不可（scheduled task 実行）。

## 次の接続

- パッキング witness は行の z 構造のみを与える。次段階の精密化は
  「パッキングの slice 実現可能性」（行を 2 スライス×b 行に割り当て、
  各スライスの (y,z) 点集合が P-safe（2D カタログ検査）で C 型交差も
  安全であること）で、これは T=予算 の decide の探索空間そのもの。
  (2,5,17)/(2,5,18) T=30 decide は長期レーン候補。
- b≥8 列のバンド（予算 min(m+3b−2, 6b)）にも同じツールが適用できる
  （witness 列が整備され次第）。
