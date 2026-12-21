---
id: K1843
title: K_circ(2,5,11)=24 の決定（b=5 列 m=11・修正予想 m≥b+3 等号の b=5 4点目・witnessプール1点拡張ルート・(2,5,11) カタログ独立検証・T24_2511 decide の OOM 記録）
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, column-exact, budget-theorem, equality-conjecture, worklist-protocol]
aliases: [2511 decided, b5 column m=11 exact value, equality conjecture fourth point b5, witness pool one-point extension route, 2511 catalog verification, 2511 t24 oom record]
relations:
- type: extends
  target: K1840
  note: b=5 列の決定を m=11 に拡張（16, 18, 19, 21, 22, 23 に続き (2,5,11)=24）。修正予想（m≥b+3 で等号）は b=5 で m=8,9,10,11 の4点連続確認となった
- type: depends_on
  target: K1755
  note: 上界は行対和予算定理 K_circ(2,b,m) ≤ min(m+3b−2, 6b) = min(11+15−2, 30) = 24（全称証明+機械検証済み）
- type: depends_on
  target: K1840
  note: 拡張源の witness プール（T23_2510 decide/census の 23点安全集合 2,158件・B(2,5,10)⊂B(2,5,11) の座標包含で id 保存）
- type: related
  target: K1788
  note: 1点拡張ルートの先行例 K_circ(2,7,10)≥28（27点witnessの唯一 addable 点 139 を追加）。本項は同ルートの2例目で、値の完全確定（=24）まで到達した初例
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/witness_2_5_11_24.json
  role: data
  note: 24点 witness（(2,5,10)=23 decide プール witness の B(2,5,11) 埋め込み + 唯一 addable 点 105=(1,2,10)・新 z=10 層）
- path: research/experiments/dimcirc-b7-round10-20261207/output/wcheck_2_5_11_24.json
  role: verifier
  note: catalog-free Fraction 検査（rank + 3x3 minors・JS ツールチェーン非依存）C(24,4)=10,626 組すべて非禁止・0 違反・24点 distinct・safe
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/extend_2_5_11_from_2510_wext_report.json
  role: data
  note: extend_any.js による完全 k=1 検査（base safeFull 再検証・addable_points=1・DFS 完走・候補 safeFull 再検証）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/scan_addable_2_5_11_from_2510_pool.json
  role: data
  note: プール走査（有限観察）: 2,158 witness 中 296 件が B(2,5,11) で1点拡張可能・addable 点はすべて新 z=10 層 {101,103,104,105,106,107,108,109}（100・102 は不出現）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/scan_addable.js
  role: solver
  note: witness プール対する addable 点走査ツール（extend_any.js step-1 のPool版・catalog 読み込み1回で全 pool を走査）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/cat_check_2_5_11.json
  role: verifier
  note: (2,5,11) カタログの独立全サブセット検証（C(110,4)=5,773,185・禁止 26,669・双方向差分 0・sets_equal）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/README.md
  role: data
  note: 分母表・判断規則・キューの更新（(2,5,11) T=24 の決定記録・T24_2511 decide driver の OOM 記録・driver 死亡判定と T28_279 再開）
- path: research/log/2026-12-08-dimcirc-worklist-round16-2511-decided.md
  role: log
  note: ラウンド16の発見順序・並走B死亡判定・OOM 2回の記録・1点拡張ルートの提案と適用
scope: >-
  共円4点ゲームの 3D 箱 B(2,5,11) の容量の厳密確定 K_circ(2,5,11)=24
  （下界: catalog-free 検証済み 24点 witness・上界: 行対和予算定理）、
  b=5 列の確定値列 16,18,19,21,22,23,24、修正予想 K=min(m+3b−2,6b) (m≥b+3) の
  b=5 における4点連続確認、witness プール1点拡張ルートの一般化、
  (2,5,11) カタログの独立検証、および (2,5,11) T=24 decide 実行の
  既定ヒープ超過（OOM）の記録。
---

## 命題

1. **K_circ(2,5,11) = 24。**
   下界: T23_2510 decide/census プールの 23点安全集合
   （B(2,5,10) で safe・B(2,5,10)⊂B(2,5,11) の座標包含で id 保存埋め込み）
   を B(2,5,11) に埋め込み、extend_any.js の完全 k=1 検査で
   唯一の addable 点 105=(1,2,10)（新 z=10 層）を追加した
   **24点安全集合**。witness は catalog-free Fraction 検査
   （rank + 3x3 minors・JS ツールチェーン非依存）で C(24,4)=10,626 組
   すべて非禁止（0 違反・24点 distinct）。base・候補とも safeFull
   （全カタログ再検査）済み。
   上界: 行対和予算定理 [K1755] により
   K ≤ min(m+3b−2, 6b) = min(11+15−2, 30) = 24。
   ゆえに等号が確定する。
2. **b=5 列の確定値（現時点の全列挙）**:
   K_circ(2,5,5)=16、(2,5,6)=18、(2,5,7)=19、(2,5,8)=21 [K1757]、
   (2,5,9)=22 [K1786]、(2,5,10)=23 [K1840]、**(2,5,11)=24（本項）**。
   修正予想「K_circ(2,b,m) = min(m+3b−2, 6b) ∀m ≥ b+3」は
   b=5 で m=8, 9, 10, 11 の4点連続確認（反例なし）。
3. **witness プール1点拡張ルート（方式の観察・一般則）**:
   列 m の決定済みセルが witness プール（decide/census の FLUSH_FILE）を
   持つとき、次のセル m+1 の下界は「プール全体を B(2,b,m+1) に埋め込み
   （b 同士なら id 保存）、各 witness の addable 点を走査する」ことで
   O(プール×N×quads) の安価な走査で得られる場合がある
   （scan_addable.js）。本項では 2,158 件中 296 件が拡張可能であった。
   先行例は K1788 follow-up（(2,7,9) 27点witness → (2,7,10) 28点）。
   対照: (2,6,9) 25点witness の B(2,6,10) 埋め込みは極大（addable 0）で
   このルートは陰性 [K1788 follow-up]。ルートの成否は box ペアごとに決まる。
4. **プール走査の有限観察**:
   addable 点はすべて新 z=10 層（ids 100..109）に出現し、
   {101,103,104,105,106,107,108,109} のみ（出現回数
   105:94・103:60・107:59・101:36・109:30・104:7・106:7・108:8）。
   100=(0,0,10)・102=(0,1,10) はどのプール witness にも addable でない。
   拡張可能 witness 296 件の addable 数は 1点 292 件・2点 3 件・3点 1 件。
   （有限観察であり一般則として主張しない。）

## 方法と根拠

- カタログ: box_catalog.js で (2,5,11) を生成（n=110・禁止 26,669・
  円 ≥4: 14,085・直線 ≥4: 112）し、catalog_check.py（独立幾何:
  外積による共線・三重積による共面・Cramer 型外心の明示解・
  Fraction 厳密）で全 C(110,4)=5,773,185 サブセットを検査して
  双方向一致（only_in_python=0・only_in_catalog=0・sets_equal）。
  cat_check_2_5_11.json。事前検証を r15 が残務として明示しており、
  本項の結果出版前に完了させた。
- 拡張: base はプール 2,158 件の走査（scan_addable.js）で選んだ
  拡張可能 witness（23点）。extend_any.js は base を safeFull で
  再検証してから step-1（addable 点の完全列挙: 105 の1点）と
  step-2（k=1 DFS・完走）を実行し、候補を safeFull で再検証する。
  addable_points=1 なので 24点 witness はこの base に対して一意。
- witness 検証: witness_check.py（catalog-free・Fraction 厳密）。
  24点・10,626 組・0 違反・distinct 24。
- 上界の依存関係: 予算定理 [K1755]（全称証明+機械検証済み）への
  依存を明示する。本項の有限実験部分は witness の発見と検証のみで、
  上界は実験に依らない。
- **T24_2511 decide 実行の OOM 記録（限界の記録）**:
  (2,5,11) T=24 の decide_2bm_v5.js SYM_REDUCE=1 実行
  （kept=740・代表元 378）は arrangement 1 の c0=830 完了後、
  c1（lazy）列挙で node 既定ヒープ（約 512MB）を超過し OOM 死亡。
  2 回発生（round13 03:18Z・round16 05:58Z・ともに開始後
  約 480-526s・最終ヒープ約 516MB・GC 無効）。
  本項の値確定は witness ルートであって decide 完走に依らないが、
  T=24 census（全解計数）を取る場合は
  NODE_OPTIONS=--max-old-space-size 増加または c1 列挙の
  ストリーミング化が必要。

## 限界

- census（24点安全集合の全数計数）は本項では主張しない
  （未実施・OOM 記録参照）。
- (2,5,12) 以降（予算 25・埋め込み下界 24）と (2,6,10)（T=26・
  arrangement 1 が重い）、(2,7,8)（T26_278 進行中 27/1,036・0解）、
  (2,7,9)（T28_279 進行中・区間 {27,28}）、(2,7,10)（区間 {28,29}）は
  未確定。
- プール走査の統計（296/2,158・addable 点の偏り）は
  T23_2510 プール（arrangement 1 中心の 2,158 件）に対する有限観察で
  あり、(2,5,10) の全 23点安全集合に対する主張ではない。
- 埋め込み論法は b・m の座標慣習（B(2,b,m)={0,1}×[0,b−1]×[0,m−1]、
  禁止組=4共線 or 4共円）に依存する。
