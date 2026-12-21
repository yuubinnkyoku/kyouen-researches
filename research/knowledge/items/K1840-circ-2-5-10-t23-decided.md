---
id: K1840
title: K_circ(2,5,10)=23 の決定（b=5 列 m=10・修正予想 m≥b+3 等号の b=5 3点目）、(2,5,10)/(2,6,10) カタログの独立全サブセット検証、worklist 誤目標 T=21 の訂正（埋め込みによる T≤22 自明陽性）
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, column-exact, budget-theorem, equality-conjecture, worklist-protocol]
aliases: [2510 decided, b5 column m=10 exact value, equality conjecture third point b5, worklist target correction embedding argument, 2610 catalog verification]
relations:
- type: extends
  target: K1757
  note: b=5 列の決定を m=10 に拡張（16, 18, 19, 21 に続き m=9=22 [K1786]・m=10=23）。本項の修正予想（m≥b+3 で等号）は b=5 で m=8,9,10 の3点連続確認となった
- type: depends_on
  target: K1755
  note: 上界は行対和予算定理 K_circ(2,b,m) ≤ min(m+3b−2, 6b) = 23（全称証明+機械検証済み）
- type: depends_on
  target: K1786
  note: 埋め込みによる下界連鎖の源 K_circ(2,5,9)=22、および decide_2bm_v4 チャインドワークリスト運用（本項はラウンド13）
- type: related
  target: K1838
  note: 同一ワークリスト機構の前回決定 K_circ(2,7,7)=23（ラウンド12・0解による上界確定）。本項は逆向き（解ありによる下界確定）の初例
artifacts:
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cat_check_2_5_10.json
  role: verifier
  note: (2,5,10) カタログの独立全サブセット検証 (C(100,4)=3,921,225・禁止 20,465・双方向差分 0・sets_equal)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cat_check_2_6_10.json
  role: verifier
  note: (2,6,10) カタログの独立全サブセット検証 (C(120,4)=8,214,570・禁止 35,060・sets_equal)。将来の T=26 長期レーン用に本ラウンドで先行検証
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/witness_2_5_10_23_decide.json
  role: data
  note: 23点 witness（decide_2bm_v4 が type {3^3,2^7} の arrangement 1 で発見・catalog-free Fraction 検査 C(23,4)=8,855 組 0 違反）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/T23_2510.decide.json
  role: data
  note: 決定記録（解存在・3 witness 抽検すべて safe・分母 690/1,380・誤目標 T=21 の訂正記述）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/T23_2510.state.json
  role: data
  note: census（23点安全集合の全数計数）続行用 state。決定自体は census 完了を前提としない
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/README.md
  role: data
  note: 分母表・判断規則・キューの更新（(2,5,10) T=23 決定・(2,6,10) 長期格下げ・T=21 誤目標訂正）
- path: research/log/2026-12-08-dimcirc-worklist-round13-2510-decided.md
  role: log
  note: ラウンド13の発見順序・(2,6,10) 実測ペース・K1838 ID衝突修復の記録
scope: >-
  共円4点ゲームの 3D 箱 B(2,5,10) の容量の厳密確定 K_circ(2,5,10)=23
  （下界: catalog-free 検証済み 23点 witness・上界: 行対和予算定理）、
  b=5 列の確定値列 16,18,19,21,22,23、修正予想 K=min(m+3b−2,6b) (m≥b+3) の
  b=5 における3点連続確認、(2,5,10)/(2,6,10) カタログの独立検証、
  およびワークリスト目標の誤り（T=21）の埋め込み論法による訂正。
---

## 命題

1. **K_circ(2,5,10) = 23。**
   下界: decide_2bm_v4.js が type {3,3,3,2^7} の arrangement 1
   （c0=1,550 スライス設定）で発見した 23点安全集合。
   witness は catalog-free Fraction 検査（rank + 3x3 minors・JS
   ツールチェーン非依存）で C(23,4)=8,855 組すべて非禁止
   （0 違反）。最初・中間 (700番目)・最新の 3 witness 抽検はすべて safe。
   上界: 行対和予算定理 [K1755] により
   K ≤ min(m+3b−2, 6b) = min(10+15−2, 30) = 23。
   ゆえに等号が確定する。
2. **b=5 列の確定値（現時点の全列挙）**:
   K_circ(2,5,5)=16、(2,5,6)=18、(2,5,7)=19、(2,5,8)=21 [K1757]、
   (2,5,9)=22 [K1786]、**(2,5,10)=23（本項）**、(2,5,11)=24 [K1843]。
   修正予想「K_circ(2,b,m) = min(m+3b−2, 6b) ∀m ≥ b+3」は
   b=5 で m=8, 9, 10, 11 の4点連続確認（反例なし）。
3. **ワークリスト目標の訂正（埋め込み論法）**:
   round10-12 のワークリスト README は (2,5,10) の決定目標を T=21
   （分母 11,525）としていたが、これは誤り。
   B(2,5,9) ⊂ B(2,5,10)（座標包含: z∈[0,8] ⊂ [0,9]）であり、
   K_circ(2,5,9)=22 [K1786] の 22点安全集合はそのまま B(2,5,10) で
   安全（禁止組は小箱でも禁止）。ゆえに **T ≤ 22 は自明に陽性**で
   実行不要。決定に必要な目標は T=23 のみ（0解なら K=22 で修正予想の
   m≥b+3 最初の反例・解ありなら K=23）。実行結果は後者。
   一般則: 列 m の決定目標は「既知の下界 +1」であり、埋め込みで
   自明になる目標をキューに載せないこと。

## 方法と根拠

- カタログ: box_catalog.js で (2,5,10) を生成（n=100・禁止 20,465・
  円 ≥4: 10,961・直線 ≥4: 94）し、catalog_check.py（独立幾何:
  外積による共線・三重積による共面・Cramer 型外心の明示解・
  Fraction 厳密）で全 C(100,4)=3,921,225 サブセットを検査して
  双方向一致（only_in_python=0・only_in_catalog=0）。
  cat_check_2_5_10.json。同じ手順で (2,6,10)（n=120・禁止 35,060・
  全 8,214,570 サブセット）も検証（cat_check_2_6_10.json）。
- 分母の確定: count_arrangements.js（v4 の arrangements() 生成器 +
  x-swap 前置き + 予算前置きの純列挙複製）により T=23 は
  kept_after_sw=690・total_patterns=1,380・type {3^3,2^7} 60 +
  {3^4,2^5,1} 630（arrangement_counts.json に T=21 行と併記）。
- 決定実行: decide_2bm_v4.js（ラウンド12 の (2,7,7) 決定と同一機構・
  (2,6,6) T=20 で v3 較正済み・chunk resume は yielded のみ使用）。
  1 core 環境で background driver + 15s 原子 state 保存 +
  FLUSH_FILE 即時 witness 退避で実行。arrangement 1 のペア検査
  約 9 分で **1,344 解**を発見した時点で決定完了
  （解の存在自体が結果・census 完了不要）。
- witness 検証: witness_check.py（catalog-free・Fraction 厳密）。
  23点・8,855 組・0 違反。3 witness 抽検すべて safe。
- 上界の依存関係: 予算定理 [K1755]（全称証明+機械検証済み）への
  依存を明示する。本項の有限実験部分は witness の発見と検証のみで、
  上界は実験に依らない。

## 限界

- census（23点安全集合の全数計数）は本項では主張しない
  （未完・state 保存で継続可能。arrangement 1 で 1,344 解は
  下界としての事実のみ記録）。
- (2,5,12) 以降と (2,6,10)（T=26・実測で arrangement 1 が約20分
  未完の長期レーン）、(2,7,10) T=29 は未確定。(2,5,11)=24 は
  witness プール1点拡張ルートで K1843 として確定済み。
- 埋め込み論法は b・m の座標慣習（B(2,b,m)={0,1}×[0,b−1]×[0,m−1]、
  禁止組=4共線 or 4共円）に依存する。サブボックス包含が
  禁止組を保存する限りで一般に成立する観察である。
