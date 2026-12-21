---
id: K1855
title: b=6 列 m=13..17 が予算等号で決着 29,30,31,32,33（構造強制 SA witness・三重検査）・K1846 予算−1帯の m=13..17 部分が反転（greedy/チェーンアーティファクト）・m=16 の −2 も解消・(2,5,17) 第二 witness による独立傍証
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, column-bounds, budget-theorem, witness, structure-forced-annealing, worklist-protocol]
aliases: [b6 column m13-17 decided, circ 2 6 budget equality, b6 deficit band overturned, 2613-2617 cap witnesses]
relations:
- type: extends
  target: K1846
  note: b=6 列 m=10..18 の下界（25,26,27,28,29,30,30,32,33）のうち m=13..17 の 5 セルを予算等号 witness で決着。K1846 命題3 の予算−1帯観測の m=13..17 部分と m=16 の −2 特異点がともに greedy/チェーンの限界だったことが確定
- type: depends_on
  target: K1755
  note: 上界は行対和予算定理 K_circ(2,6,m) ≤ min(m+16, 36)
- type: related
  target: K1845
  note: b=5 列 m=14..16（round23・anneal_2bm_gen.js）と同一手法・同一ツールの b=6 適用
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_6_13_29cap.json
  role: data
  note: 29点 witness（SA seed 424242・iter 512,941・12.0s）→ K_circ(2,6,13) = 29
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_6_14_30cap.json
  role: data
  note: 30点 witness（SA seed 12345・iter 885,859・20.4s）→ K_circ(2,6,14) = 30
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_6_15_31cap.json
  role: data
  note: 31点 witness（SA seed 777・iter 840,548・23.1s）→ K_circ(2,6,15) = 31
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_6_16_31cap.json
  role: data
  note: 31点 witness（SA seed 12345・iter 463,541・17.0s）→ K_circ(2,6,16) ≥ 31（{31,32} に狭める中間成果）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_6_16_32cap.json
  role: data
  note: 32点 witness（SA seed 424242・iter 617,765・19.8s）→ K_circ(2,6,16) = 32（予算等号・K1846 の −2 特異点を解消）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_6_17_33cap.json
  role: data
  note: 33点 witness（SA seed 424242・iter 748,144・30.9s）→ K_circ(2,6,17) = 33
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_5_17_30.json
  role: data
  note: (2,5,17) 30点の第二 witness（本セッション・seed 91001・r22 witness と別物・三重検査済み）。決着の帰属は r22 [K1845 更新版]・本 witness は独立傍証
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2_6_13_17_witnesses.json
  role: verifier
  note: 7 witness の catalog-free Fraction 検査（全 4-subset・0 違反）+ カタログ交差検査（0 contained）+ 構造検査（行サイズ・Sum2 disjoint・上限 [1,2m-3]）の統合記録
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/anneal_2bm_gen.js
  role: solver
  note: r23 出版の行サイズ {2,3} 一般化構造強制 SA（move A-E・2語 Sum2 mask）をそのまま使用（本項はツール改変なし）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/README.md
  role: data
  note: round24 事前登録（11:12Z・予測登録済み）+ 結果セクション
- path: research/log/2026-12-08-dimcirc-round24-b6-m1317-cap-witnesses.md
  role: log
  note: round24 実行ログ（予測対結果・seed・検証記録）
scope: >-
  共円4点ゲームの 3D 箱 B(2,6,m) の容量について、m=13..17 の 5 セルが
  予算等号 witness と予算定理上界 [K1755] により K_circ(2,6,m) =
  29, 30, 31, 32, 33 と決着したこと（いずれも三重検査済み）、
  K1846 命題3 の予算−1帯観測（greedy/チェーン基準）の m=13..17 部分
  と m=16 の −2 特異点がヒューリスティックの限界だったことの確定、
  および (2,5,17)=30 の第二 witness による独立傍証。
---

## 命題

1. **b=6 列 m=13..17 の決着（いずれも厳密・witness + 予算上界）。**
   - K_circ(2,6,13) = 29（29点 witness・下界 / 予算 min(13+16,36)=29・上界）
   - K_circ(2,6,14) = 30（30点 witness / 予算 30）
   - K_circ(2,6,15) = 31（31点 witness / 予算 31）
   - K_circ(2,6,16) = 32（32点 witness / 予算 32）
   - K_circ(2,6,17) = 33（33点 witness / 予算 33）
   各 witness は三重検査済み: (a) catalog-free Fraction 検査
   （全 4-subset・23,751 / 27,405 / 31,465 / 31,465 / 35,960 / 40,920 組・
   0 違反・safe）・(b) カタログ交差検査
   （71,375 / 87,540 / 106,015 / 127,136 / 127,136 / 150,967 quads・
   contained=0・カタログは cat_check_*.json.out で独立 Python 全列挙と
   sets_equal 済み）・(c) 構造検査（行サイズ {2,3}・全行内対和 Sum2 が
   [1, 2m-3] 内で disjoint・K1755 予算必要条件を満たす）。
   b=6 列の確定状態: m=6..9 = 20,22,23,25 [K1786]・m=10 {25,26}・
   m=11 {26,27}・m=12 {27,28}・**m=13..17 = 29,30,31,32,33（本項）**・
   m=18 {33,34}・m=19 {34,35}・m=20 {33..36}（いずれも r23 所有セル）。

2. **K1846 予算−1帯観測の m=13..17 部分の反転（観測の修正）。**
   K1846 命題3 は「b=6 列は m=10..18 でおおむね予算−1（m=16 のみ −2）」
   と観測した。本項の witness により m=13..17 は全て予算等号であり、
   この帯観測（greedy/チェーンに基づく）の m=13..17 部分と m=16 の −2
   特異点はヒューリスティックの限界だったことが確定した。b=5 列
   m=14..16 [K1845 更新版・round23] に続く2例目の「greedy deficit 一斉
   反転」であり、残る deficit 帯は b=6 では m=10..12 のみ
   （greedy 陰性 (2,6,10) は埋め込み極大と併せ特に強い）。
   修正予想: K_circ(2,6,m) = min(m+16, 36) は m≥13 で成立する可能性が
   高い（m=13..17 で確定・m=18..20 は r23 所有の未解決セル）。

3. **(2,5,17)=30 の第二 witness（独立傍証・帰属は r22）。**
   本セッションは r22 出版（cdeff57d・10:56Z）と独立に (2,5,17) の
   30点 witness を発見していた（anneal_2bm_cap.js・seed 91001・
   iter 230,363・4.6s・r22 の seed 999 witness と異なる点集合）。
   三重検査済み（Fraction 27,405 組 0 違反・カタログ 0/94,238・
   構造 全行3点・Sum2 30個 disjoint・max 31）。値の決定は r22 が
   先行しており本 witness は決着に不可欠でない（第二 witness として
   再現性の傍証）。

## 事前登録と予測対結果

round24 事前登録（2026-12-08 11:12Z・commit 0d228661・全 run 実行前）:
一次予測「m=14..17 の T=30..33 に予算等号 witness が存在し SA が発見」
→ **結果: 的中（さらに m=13 も的中し 5/5 全部発見）**。
m=13 は「不確実・失敗なら deficit-1 帯継続と整合」と登録していたが
T=29 witness が存在した（Sum2 packing 22/23 はタイトだが実行可能）。
対抗仮説（deficit-1 帯が本物・全 hunt 不発）は反証された。
各 hunt の計量: m=17 は seed 12345/777 の 2M iters で best=1/2
（発見まで seed 424242・748k iters）・m=13 は seed 12345/777 で
best=1 の後 seed 424242 で 513k iters で発見・m=16 T=32 は
seed 12345/777 の 1.5M iters で best=1 の後 seed 424242 で 618k iters
で発見。best=1 停滞が複数 seed で観測された後に別 seed で突破する
パターンは b=5 m=14..16（round23）と同一。

## エピステミック状態

- 命題1 は witness（完全4組検査・Fraction 厳密・カタログ交差・構造検査）
  と出版済み予算定理 [K1755] による厳密決定。SA は発見手段
  （ヒューリスティック）であって証明の一部ではない。
- 命題2 は有限観測の修正であり、m=10..12 の値の主張を含まない
  （(2,6,10) ∈ {25,26} 等は不変）。修正予想は予想であり全称主張ではない。
- 命題3 は第二 witness の記録であり、(2,5,17)=30 の決定自体は
  r22 [K1845 更新版] に帰属する。
- 標準 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（repo checkout なし・SCHEMA.md と既刊
  K-item 型に手動準拠・慣例開示）。パソコン到達不可（scheduled task 実行）。
