---
id: K1844
title: K_circ(2,5,12)=25 の決定（b=5 列 m=12・修正予想 m≥b+3 等号の b=5 5点目・witnessプール1点拡張チェーン）・(2,5,12) カタログ独立検証・(2,5,13) T=26 安価ルート完全陰性（プール相対）
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, column-exact, budget-theorem, equality-conjecture, worklist-protocol]
aliases: [2512 decided, b5 column m=12 exact value, equality conjecture fifth point b5, witness pool extension chain, 2512 catalog verification, 2513 t26 cheap-route negatives]
relations:
- type: extends
  target: K1843
  note: b=5 列の決定を m=12 に拡張（16, 18, 19, 21, 22, 23, 24 に続き (2,5,12)=25）。修正予想（m≥b+3 で等号）は b=5 で m=8..12 の5点連続確認となった。拡張ソースは K1843 の 24点 witness プール（301件）そのもの
- type: depends_on
  target: K1755
  note: 上界は行対和予算定理 K_circ(2,b,m) ≤ min(m+3b−2, 6b) = min(12+15−2, 30) = 25（全称証明+機械検証済み）
- type: related
  target: K1788
  note: 1点拡張ルートの対照データ（(2,7,10)≥28 は成功・(2,6,10) は陰性）。本項はプール規模を増やした走査でチェーン m=11→m=12 が成功した例
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/witness_2_5_12_25.json
  role: data
  note: 25点 witness（K1843 の 24点 witness の B(2,5,12) 埋め込み + 唯一 addable 点 117=(1,3,11)・新 z=11 層）
- path: research/experiments/dimcirc-b7-round10-20261207/output/wcheck_2_5_12_25.json
  role: verifier
  note: catalog-free Fraction 検査 C(25,4)=12,650 組 0 違反・25点 distinct・safe
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/extend_2_5_12_from_2511_wext_report.json
  role: data
  note: extend_any.js による完全 k=1 検査（base safeFull 再検証・addable_points=1・DFS 完走）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/scan_addable_2_5_12_from_2511_pool.json
  role: data
  note: 24点プール（301件）の B(2,5,12) addable 走査: 5/301 拡張可能・addable 点はすべて新 z=11 層 {111,115,116,117}（有限観察）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/pool_2_5_11_24.jsonl
  role: data
  note: (2,5,11) の 24点 witness プール 301件（T23_2510 プールの拡張可能 296 witness + addable 点の全組合せ）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/cat_check_2_5_12.json
  role: verifier
  note: (2,5,12) カタログの独立全サブセット検証（C(120,4)=8,214,570・禁止 34,106・双方向差分 0・sets_equal）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/negative_2_5_13_t26_cheap_routes.json
  role: data
  note: (2,5,13) T=26 の安価ルート完全陰性の統合レポート（プール相対・5ルート）。K_circ(2,5,13) ∈ {25,26} 不変
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/batch_extend.js
  role: solver
  note: witness プールに対する k 点拡張 DFS の一括実行ツール（カタログ1回読み込み・extend_any.js と同一の step-1/step-2 論理）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/README.md
  role: data
  note: 分母表・判断規則・キューの更新（(2,5,12) T=25 決定・(2,5,13) ルート陰性の記録）
- path: research/log/2026-12-08-dimcirc-worklist-round16-2511-decided.md
  role: log
  note: ラウンド16追記: チェーン m=11→12 の適用と (2,5,13) のルート別陰性
scope: >-
  共円4点ゲームの 3D 箱 B(2,5,12) の容量の厳密確定 K_circ(2,5,12)=25
  （下界: catalog-free 検証済み 25点 witness・上界: 行対和予算定理）、
  b=5 列の確定値列 16,18,19,21,22,23,24,25、修正予想 K=min(m+3b−2,6b)
  (m≥b+3) の b=5 における5点連続確認、witness プール1点拡張チェーンの
  連続成功、(2,5,12) カタログの独立検証、および (2,5,13) T=26 に
  対する安価ルート（プール拡張・greedy）の完全陰性（プール相対）。
---

## 命題

1. **K_circ(2,5,12) = 25。**
   下界: K1843 の 24点 witness プール（301件・各 witness は
   (2,5,10)=23 decide プールの1点拡張で B(2,5,11) で safe）を
   B(2,5,12) に埋め込み（b 同士で id 保存）、scan_addable.js で
   5/301 件が拡張可能と判明（addable 点はすべて新 z=11 層
   {111,115,116,117}）。extend_any.js の完全 k=1 検査で
   唯一 addable 点 117=(1,3,11) を追加した **25点安全集合**。
   witness は catalog-free Fraction 検査で C(25,4)=12,650 組
   すべて非禁止（0 違反・25点 distinct）。base・候補とも safeFull
   （全カタログ再検査）済み。
   上界: 行対和予算定理 [K1755] により
   K ≤ min(m+3b−2, 6b) = min(12+15−2, 30) = 25。
   ゆえに等号が確定する。
2. **b=5 列の確定値（現時点の全列挙）**:
   K_circ(2,5,5)=16、(2,5,6)=18、(2,5,7)=19、(2,5,8)=21 [K1757]、
   (2,5,9)=22 [K1786]、(2,5,10)=23 [K1840]、(2,5,11)=24 [K1843]、
   **(2,5,12)=25（本項）**。
   修正予想「K_circ(2,b,m) = min(m+3b−2, 6b) ∀m ≥ b+3」は
   b=5 で m=8..12 の5点連続確認（反例なし）。
3. **witness プール拡張チェーンの連続成功（方法の観察）**:
   m=10 の decide プール → m=11 の 24点プール（301件）→ m=12 の
   25点 witness。1点拡張チェーンはセルごとにプールを更新しながら
   進む。ただし次セル m=13 では 5件のチェーン 25点プールは
   すべて B(2,5,13) で極大となりチェーンは停止した（下記 4）。
   チェーンの成否はセルごと（box ペアごと）に決まる。
4. **(2,5,13) T=26 の安価ルート完全陰性（プール相対・有限計算）**:
   - 5件の (2,5,12)=25 チェーン witness の B(2,5,13) 埋め込み:
     5/5 極大（addable 0）。
   - 301件の 24点プール: 30/301 が拡張可能（28件は1点・2件は2点）。
     2点候補の完全 k=2 DFS は 0 witness（両者の addable 点対は
     互いに非両立）。30件+2点の計 32件の 25点 witness は
     すべて B(2,5,13) で極大。
   - 2,158件の (2,5,10)=23 decide プール: 1,563 件が B(2,5,13) で
     拡張可能（addable 分布 1点:678・2点:473・3点:298・4点:89・
     5点:20・6点:5）。addable ≥3 の 412 基底すべてに対する
     完全 k=3 DFS（batch_extend.js）は 0 witness。
   - iterated greedy（warm start = (2,5,12)=25 witness・200,000
     restarts・seed 20261208・完走）: best=25。
   これらはすべて「所与の基底集合に対する完全列挙」の陰性であり、
   B(2,5,13) の 26点安全集合の不存在は主張しない。
   **K_circ(2,5,13) ∈ {25, 26}**（下界 25 = 埋め込み・上界 26 = 予算定理）。
   決定には T=26 decide 実行が必要（(2,5,11) OOM 教訓により
   node ヒープ増加が前提）。

## 方法と根拠

- カタログ: box_catalog.js で (2,5,12) を生成（n=120・禁止 34,106）し、
  catalog_check.py（独立幾何・Fraction 厳密）で全 C(120,4)=8,214,570
  サブセットを検査して双方向一致（sets_equal）。
- 拡張: 24点プール（pool_2_5_11_24.jsonl・301件）の走査
  （scan_addable.js）で 5件の拡張可能 witness を特定。最初の
  witness に対して extend_any.js が base を safeFull 再検証のうえ
  step-1（addable=117 の1点）・step-2（k=1 DFS・完走）を実行し、
  候補を safeFull で再検証。addable_points=1 なので 25点 witness は
  この base に対して一意。
- witness 検証: witness_check.py（catalog-free・Fraction 厳密）。
  25点・12,650 組・0 違反・distinct 25。
- 上界の依存関係: 予算定理 [K1755]（全称証明+機械検証済み）。
  本項の有限実験部分は witness の発見と検証のみで、上界は実験に依らない。
- (2,5,13) 陰性: negative_2_5_13_t26_cheap_routes.json に
  ルート別の証拠ファイルを統合。k=2/k=3 DFS は extend_any.js と
  同一論理（追加点は基底に対して個別に addable でなければならない
  − W∪S が安全なら S の各点は W に個別追加可能）により
  基底に対して完全。

## 限界

- (2,5,12) の census（25点安全集合の全数計数）は主張しない。
- (2,5,13) の陰性はプール相対（基底: T23_2510 プール 2,158件・
  その1点拡張 301件・チェーン 25点 5件）。これらを部分集合に
  含まない 26点安全集合の存在は排除していない。
- greedy best=25 はヒューリスティックの結果であり上界を与えない。
- (2,5,14) 以降は未確定（予算 27・埋め込み下界 25）。
- 埋め込み論法は b・m の座標慣習に依存する。
