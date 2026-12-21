---
id: K1857
title: b=8 列の初期データ — cross-b 単調補題（K_circ(2,b',m) ≥ K_circ(2,b,m) for b ≤ b'）と埋め込み下界 (2,8,8)≥25・(2,8,9)≥27・(2,8,10)≥28・(2,8,11)≥29・(2,8,12)≥32（SA 発見）・(2,8,13)≥31、b=8 カタログ 5 箱の独立検証、cap セル m=8..12 の構造強制 SA・(2,8,12) ≥ 32 の SA 発見（2 件・異プロファイル）
kind: proposition
status: proved
topics: [circle-4, 3d-box, column-bounds, cross-b-embedding, budget-theorem, witness, structure-forced-annealing, negative-search, catalog-verification, worklist-protocol]
aliases: [b8 column init, cross-b monotonicity, 2 8 m lower bounds, b8 catalog check, b8 sa resistance]
relations:
- type: depends_on
  target: K1755
  note: 予算定理（上界 cap = min(m+3b−2, 6b)。b=8 では m=8..13 は全て m+22 側で 48 未満）
- type: related
  target: K1852
  note: (2,7,9)=27 の証明済み deficit と b=7 m=10..13 の予算ターゲット SA 耐性 [K1856] を受けて、b=8 が b≤6 型（等号回復）か b=7 型（拡張 deficit）かの最初の判定材料を提供
- type: extends
  target: K1786
  note: (2,6,8)=23 decide witness を B(2,8,8) に埋め込み (2,8,8) ≥ 23（round22b の (2,7,8) 25点 witness 埋め込み ≥ 25 に更新された下位互換の基底）
- type: related
  target: K1787
  note: (2,7,8) T=26 decide (T26_278) と (2,7,8) 25点極大 witness [round22b 12:28Z]。その B(2,8,8) 埋め込みが本 item の (2,8,8) ≥ 25
- type: extends
  target: K1856
  note: (2,7,11)≥29・(2,7,12)≥30・(2,7,13)≥31 witness を B(2,8,11/12/13) に埋め込み
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/base_2_8_8_from_278_25.json
  role: data
  note: (2,7,8) 25点 witness [round22b] の B(2,8,8) 埋め込み（並走セッション出版・本セッションが catalog-free Fraction 12,650 組 0 違反で独立再検証）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/base_2_8_8_23.json
  role: data
  note: (2,6,8)=23 decide witness [K1786] の B(2,8,8) 埋め込み（23点・witness_check.py catalog-free Fraction 8,855 組 0 違反）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/base_2_8_9_27.json
  role: data
  note: (2,7,9)=27 witness-01 [K1852] の B(2,8,9) 埋め込み（27点・17,550 組 0 違反）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/base_2_8_10_28.json
  role: data
  note: (2,7,10)≥28 witness [round14] の B(2,8,10) 埋め込み（28点・20,475 組 0 違反）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/base_2_8_11_29.json
  role: data
  note: (2,7,11)≥29 witness [K1856] の B(2,8,11) 埋め込み（29点・23,751 組 0 違反）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/base_2_8_12_30.json
  role: data
  note: (2,7,12)≥30 witness [round24b addendum-2] の B(2,8,12) 埋め込み（30点・27,405 組 0 違反）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/base_2_8_13_31.json
  role: data
  note: (2,7,13)≥31 witness [K1856] の B(2,8,13) 埋め込み（31点・31,465 組 0 違反）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_8_12_32.json
  role: data
  note: (2,8,12) 32点 witness #1（SA anneal_2bm_any2.js seed 777・iter 1,054,857・プロファイル (3,10,3) は 1-行 3 本を含む・catalog-free Fraction 35,960 組 0 違反）→ K_circ(2,8,12) ≥ 32
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_8_12_32b.json
  role: data
  note: (2,8,12) 32点 witness #2（anneal_2bm_gen.js seed 121212・4M run 中 iter 1,821,502・プロファイル (0,16,0) 全 2-行・#1 と独立な点集合・35,960 組 0 違反）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_b8_bases.json
  role: verifier
  note: 7 埋め込み基底（25/23/27/28/29/30/31 点）の catalog-free Fraction 検査統合記録（全 safe・0 違反）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/catalog_check2.js
  role: verifier
  note: catalog_check.py（Fraction・外心陽解）の整数演算 JS 移植。box_catalog.js（rank+minor 法）と独立。b=8 の 5 カタログで双方向 sets_equal、m=8 は catalog_check.py とも三方一致で較正
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/cat_check_2_8_8.json.out
  role: verifier
  note: (2,8,8) カタログの catalog_check.py（Python/Fraction）による独立全列挙検査（10,668,000 subset・45,792 = 45,792・双方向差分 0・sets_equal）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/cat_check_2_8_9.json.out
  role: verifier
  note: (2,8,9) カタログの catalog_check.py による独立検査（17,178,876 subset・63,484 = 63,484・sets_equal）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/cat_check_2_8_10.json.out
  role: verifier
  note: (2,8,10) カタログの catalog_check.py による独立検査（26,294,360 subset・84,680 = 84,680・sets_equal・campaign4）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/cat_check_2_8_11.json.out
  role: verifier
  note: (2,8,11) カタログの catalog_check.py による独立検査（38,630,900 subset・109,268 = 109,268・sets_equal・campaign4）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/cat_check_2_8_12.json.out
  role: verifier
  note: (2,8,12) カタログの catalog_check.py による独立検査（54,870,480 subset・137,544 = 137,544・sets_equal・campaign4）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/cat_check2_b8_all.json
  role: verifier
  note: catalog_check2.js による b=8 の 5 カタログ (m=8..12) の独立検査統合記録（全 sets_equal・双方向差分 0）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/anneal_2bm_any2.js
  role: code
  note: anneal_2bm_any.js の initRandom バグ修正版（予算実行可能サイズパターン (a,c,d) の直接サンプリング）。元版は tight budget で 400/400 init 失敗（b=7 m=12 T=30 でも再現）。{2,3} 制限版 anneal_2bm_gen.js が扱えない 1-行パターン（例: T=33 の (2,13,1)・ΣC(s,2)=19=U）を含む全 0..3 パターン空間を探索
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/sa_negative_b8.json
  role: data
  note: b=8 cap・中間セルの SA 探索統合記録（非証明・ヒューリスティック・(2,8,12) T=32 の発見 run を含む）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/make_warm28.js
  role: code
  note: Sum2 完全充填 cap セル (m=8 T=29・m=9 T=31) 向けの決定論 warm state 生成ツール（和 s → ペア (⌊(s−1)/2⌋, s−⌊(s−1)/2⌋) 構成・行 permute）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/warm28_m8_T29_v1.json
  role: data
  note: (2,8,8) T=29 用 Sum2-perfect warm state（13 ペア和が [1,13] を一重被覆・行 cap 3・Python 検査済み・v2/v3 は行 permute 変種）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/warm28_m8m9_T31_v1.json
  role: data
  note: (2,8,9) T=31 用 Sum2-perfect warm state（15 ペア和が [1,15] を一重被覆・行 cap 3・Python 検査済み・v2 は行 permute 変種）
scope: >-
  共円4点ゲームの 3D 箱 B(2,8,m) の容量について、(1) cross-b 単調補題
  （禁止 quad は 3D 座標のみで決まり箱パラメータ非依存であることから
  b ≤ b' なら K_circ(2,b',m) ≥ K_circ(2,b,m)）の証明、(2) 既刊 b=6/b=7
  witness の B(2,8,m) 埋め込みによる下界 (2,8,8)≥25・(2,8,9)≥27・
  (2,8,10)≥28・(2,8,11)≥29・(2,8,12)≥32（SA 発見）・(2,8,13)≥31（各 witness_check.py
  catalog-free Fraction で機械検証済み）、(3) b=8 カタログ 5 箱 (m=8..12)
  の生成と独立検証、(4) cap セル m=8..12 と中間セルに対する構造強制 SA
  による探索の記録（陰性は非証明の傍証）。
---

## 命題

1. **cross-b 単調補題（proved）**。B(2,b,m) の点は (x,y,z) ∈ {0,1}×[0,b)×[0,m)
   であり、禁止関係（4 点が 3D 空間で共線または共円）は点の座標のみで
   決まり、箱のパラメータ b,m に依存しない。b ≤ b' なら B(2,b,m) ⊂
   B(2,b',m)（点集合として）なので、B(2,b,m) の safe 集合は B(2,b',m)
   でも safe である。よって **K_circ(2,b',m) ≥ K_circ(2,b,m)** (b ≤ b')。
   これは同じ b での m 方向埋め込み（id 保存・既刊で常用）とは異なり
   **id は保存されない**（id = x+2(y+bz) が b 依存）が点集合としての
   埋め込みは変わらない。実行上は埋め込み後に witness_check.py
   （catalog-free・box 非依存の Fraction 幾何）で再検証する。
2. **埋め込み下界（proved witness 下界）**。
   - K_circ(2,8,8) ≥ 25（(2,7,8) 25点 witness [round22b 12:28Z・
     B(2,7,8) 内で極大] を埋め込み・並走セッション出版の
     base_2_8_8_from_278_25.json を本セッションが catalog-free
     Fraction で独立再検証 12,650 組 0 違反）
   - K_circ(2,8,9) ≥ 27（(2,7,9)=27 [K1852] witness-01）
   - K_circ(2,8,10) ≥ 28（(2,7,10) ≥ 28 [round14 補完] witness）
   - K_circ(2,8,11) ≥ 29（(2,7,11) ≥ 29 [K1856]）
   - **K_circ(2,8,12) ≥ 32（本セッションの SA 発見 witness 2 件・
     いずれも catalog-free Fraction 35,960 組 0 違反）**:
     witness_2_8_12_32.json（プロファイル (3,10,3)・1-行 3 本を
     含む・anneal_2bm_any2.js seed 777・iter 1,054,857・25.3s）と
     witness_2_8_12_32b.json（プロファイル (0,16,0)・全 2-行・
     anneal_2bm_gen.js seed 121212・4M run 中 iter 1,821,502・
     46.9s・1 つ目と独立な点集合）。
     これにより (2,8,12) の可能域は {30,34} → {32,34} に更新。
   - K_circ(2,8,13) ≥ 31（(2,7,13) ≥ 31 [K1856]）
   いずれも埋め込み後に catalog-free Fraction 検査で 0 違反を機械確認
   （wcheck_b8_bases.json・7 基底）。
3. **カタログ独立検証（computed）**。b=8 の 5 カタログ cat_2_8_{8..12}.json
   （n=128..192、禁止 quad 45,792 / 63,484 / 84,680 / 109,268 / 137,544）
   を box_catalog.js で生成し、独立実装 catalog_check2.js
   （catalog_check.py と同じ外心陽解パイプラインの整数演算 JS 移植・
   box_catalog.js の rank+minor 法とは独立）で全 4-subset 検査。
   5 箱とも双方向差分 0・sets_equal。m=8・m=9 は catalog_check.py
   （Python/Fraction）とも完全一致（45,792 / 63,484）で checker 自体を
   較正済み（m=10..12 も campaign4 の catalog_check.py で完全一致・
   26,294,360 / 38,630,900 / 54,870,480 subset・全 5 箱 3 実装一致）。
4. **cap セルの可能域と SA 探索（観察・非証明）**。cap は
   Sum2-packing 上界 [K1755 命題2 全分支形]
   K_circ(2,b,m) ≤ max 3n3+2n2+n1 s.t. n1+n2+n3 ≤ 2b,
   n2+3n3 ≤ 2m−3（scripts/sumpack_ub.js・本セッションで再実行し
   b=8 m=8..13 に対し 29/31/32/33/34/35 を確認。round25 pre-reg は
   線形領域形 min(m+3b−2, 6b) を使って m=8 を 30 と誤記したが、
   並走 r26 の round26 pre-registration がこの適用訂正を開示済み・
   本セッションが sumpack_ub.js で独立確認）:
   | m | cap | 下界 | 可能域 | 最適プロファイル (n3,n2,n1) |
   |---|-----|------|--------|---------------------------|
   | 8 | 29 | 25 | [25,29] | (0,13,3) 一意 |
   | 9 | 31 | 27 | [27,31] | (0,15,1) 一意 |
   | 10 | 32 | 28 | [28,32] | (0,16,0)・(1,14,1) |
   | 11 | 33 | 29 | [29,33] | (1,15,0)・(2,13,1) |
   | 12 | 34 | **32** | [32,34] | (2,14,0)・(3,12,1) |
   特筆: m=8 の cap 29 は Sum2 完全充填（13 ペアの和が [1,13] を
   丁度一重で被覆・プロファイル一意・全 16 行使用）を強制し、
   T=30 は必要条件レベルで実行不可能。m=9 も同様（15 ペアで
   [1,15] 完全被覆・一意）。完全充填ペア系（各和 s に和が s の
   異なる z ペアを 1 つずつ選ぶ選択の総数・行割当前）は機械計数で
   m=8 が 5,184 通り（和ごとの選択数 1,1,2,2,3,3,4,3,3,2,2,1,1)・
   m=9 が 82,944 通り。将来の decide レーンに対する構造的拘束。
   cap ターゲット（T=cap）の構造強制 SA（anneal_2bm_gen.js
   {2,3} パターン・multi-seed・1-2M iters）は m=11 T=33（7 seed・
   best≥6）・m=12 T=34（4 seed・best≥4）・m=10 T=32（3 seed・
   best≥9）すべて不発。中間ターゲットは m=12 T=33（best=2）・
   m=11 T=32（best=2-5）まで接近するが未達。
   **m=12 T=32 は anneal_2bm_gen.js では 1.2-2M iters × 4 seed で
   best=1 のプラトーだったが、4M iter で (0,16,0) witness を発見
   （seed 121212・iter 1,821,502・gen の空間内プロファイル）。
   一方 anneal_2bm_any2.js は 1.05M iter で (3,10,3) witness を
   発見（seed 777・1-行 3 本を含む）**。教訓: (i) gen の
   1.2-2M 陰性は iteration budget のアーティファクトで 4M で
   覆る、(ii) (3,10,3) は gen の {2,3} 空間に存在しないため
   1-行 witness は gen に原理的に到達不能（パターン空間制限の
   実証・命題5 の開示）。

## 手法と事故の記録

- anneal_2bm_any.js（0..3 パターン版の未出版ドラフト）は
  randomPattern が予算実行不可能なサイズパターン（例: T=30 で
  3×10 行・Sum2 必要数 30 > U=21）を生成し続け、tight budget で
  initRandom が 400/400 失敗する（b=7 m=12 T=30 の witness 既知
  セルでも再現）。修正版 anneal_2bm_any2.js は実行可能パターン
  (a,c,d)（3a+2c+d=T・a+c+d≤2b・3a+c≤U）を全列挙してから直接
  サンプリングする。b=7 m=12 T=30（既知 witness 存在）で
  init 成功・best=1 を確認して較正。
- anneal_2bm_gen.js の行サイズ {2,3} 制限は T ∈ [4b,6b] で
  1-行を含む予算実行可能パターン（例: b=8 T=33 の (a,c,d)=(2,13,1)・
  ΣC(s,2)=19=U、T=32 の (1,14,1)・Σ=17）を探索しない。
  陰性の解釈はこの限界を含む。any2 はこの隙間を埋める。

## エピステミック状態

- 命題1（補題）は分野標準の埋め込み論法の明示化で証明付き。
- 命題2 の下界は witness（catalog-free Fraction 全 4-subset 検査済み）
  による厳密主張。
- 命題3 は有限全列挙の機械検証（2 独立実装 + 1 較正交差）。
- 命題4 の SA 陰性はヒューリスティックな非存在傍証であり非証明。
  可能域の更新は witness 発見または decide 完走によってのみ行う。
- 標準 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（repo checkout なし・SCHEMA.md と既刊
  K-item 型に手動準拠・慣例開示）。パソコン到達不可
  （scheduled task 実行）。