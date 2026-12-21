---
id: K1868
title: K_circ(2,7,16) = 35 決定（35点 full-cover witness・三重検査済み）・転置で K_circ(2,16,7) = 35・(2,7,17) ≥ 35・(2,8,16)/(2,9,16)/(2,10,16) ≥ 35・b=7 cap セル m=10..17 と (2,6,10) の行プロファイル 2 分類（機械検証全称）・(2,8,8) ≤ 29・(2,9,9) ≤ 33 の 0 プロファイル別証明・b=7 予算帯 m=10..13 + (2,6,10) の any2/warm 再探索全陰性（tool-gap 仮説の反証）
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, column-bounds, budget-theorem, row-profile, sum2, necessary-conditions, warm-start, witness, negative-search, transpose-symmetry, worklist-protocol]
aliases: [2716 35 decided, 2167 35 transpose, b7 budget profile 2-classification, 288 le 29, 299 le 33, full-cover warm construction, b7 sa negative round27]
relations:
- type: depends_on
  target: K1755
  note: 行対和予算定理 K_circ(2,b,m) ≤ min(3b+m−2, 6b)。(2,7,16) の cap 35 と witness 35 の一致が決定の本体
- type: depends_on
  target: K1759
  note: 安全集合の行サイズ ≤ 3 (分類の列挙空間の正当性に必要)
- type: depends_on
  target: K1848
  note: 全行 Sum2 pairwise disjoint ⊆ [1, 2m−3] 必要条件 (プロファイル feasibility 判定の中核・発見 witness は Sum2 = U ちょうど)
- type: depends_on
  target: K1858
  note: 転置対称性 τ(x,y,z)=(x,z,y)。K_circ(2,16,7) = K_circ(2,7,16) = 35・(2,17,7) = (2,7,17) ∈ {35,36}
- type: extends
  target: K1856
  note: r24b の b=7 m=10..13 + (2,6,10) gen SA 陰性に対する追試。any2 (0..3 全行パターン) + full-cover warm でも全陰性 → r24b 陰性は tool-gap アーティファクトでは説明不可。m=16 の予算等号は b=7 deficit 帯の上端を m=15 以下に確定付け
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_7_16_35cap.json
  role: data
  note: 35点 witness（SA anneal_2bm_any2.js cold seed 424242・iter 766,857・full-cover プロファイル (8,5,1,0)・Sum2 = U = 29 ちょうど）→ K_circ(2,7,16) = 35
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_16_7_35_transposed.json
  role: data
  note: τ(x,y,z)=(x,z,y) 転置 witness（catalog-free 検査 safe）→ K_circ(2,16,7) = 35（行ベース cap 53 より真に強い・転置 sharpened cap の又一例）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_7_17_35_embed.json
  role: data
  note: id 保存埋め込み（id = x+2y+2bz は b 依存のみ・catalog 交差 0）→ K_circ(2,7,17) ≥ 35・セル {31..36} → {35,36}
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_8_16_35_embed.json
  role: data
  note: cross-b 埋め込み（B(2,7,16) ⊂ B(2,8,16)）→ K_circ(2,8,16) ≥ 35。(2,9,16)/(2,10,16) の分は witness_2_{9,10}_16_35_embed.json
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2716_family.json
  role: verifier
  note: 6 witness の catalog-free Fraction 検査統合記録（各 52,360 4-subset・全 safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2716_35.json
  role: verifier
  note: 主 witness の三重検査（Fraction safe・catalog 交差 0・構造 PASS・Sum2 29/29 ≤ 29）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/profile_scan27.json
  role: data
  note: b=7 m=10..17 + (2,6,10) cap セルのプロファイル全列挙 (全セルちょうど 2: gen-reachable + full-cover)。m=16 の発見 witness は予測どおり full-cover 側
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/profile_scan_b8b9.json
  role: data
  note: b=8/9 cap セルの同列挙。(2,8,8)/(2,9,9) 0 プロファイル・(2,9,8) 0 プロファイル (K ≤ 32)・(2,8,9)/(2,9,10) は full-cover のみ
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/profile_scan27_inter.json
  role: data
  note: b=7 m=14..17 中間 T=cap−1 の列挙 (各 5 プロファイル)
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/sa_negative_round27.json
  role: data
  note: 再探索全 run の統合記録 (5 ターゲット cold 6 + warm 8 全陰性・m=16 は found=1・m=14/15/17 経過・recovered フラグ付きログ喪失復元を含む・非証明)
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_7_14_31_embed.json
  role: data
  note: (2,7,13) 31 点 witness の B(2,7,14) id 保存埋め込み (31,465 subset 全 safe)。m=15..17 の分は witness_2_7_1{5,6,7}_31_embed.json (m=16 は 35 で決定済み)
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_embed_2713_31.json
  role: verifier
  note: 埋め込み 4 箱の catalog-free Fraction 検査統合記録 (全 PASS)
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/cat_check_2_7_14.json.out
  role: verifier
  note: cat_2_7_14.json の全 4-subset 双方向照合 (59.6M subsets・sets_equal)。m=15..17 の分は cat_check_2_7_1{5,6,7}.json.out (75.0M/91.1M/108.6M)
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/profile_scan27.py
  role: code
  note: プロファイル全列挙器 (必要条件: 3n3+2n2+n1=T・3n3+n2 ≤ 2m−3・n3+n2+n1+n0=2b・行サイズ ≤ 3)
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/make_warm27.js
  role: code
  note: Sum2-perfect full-cover warm state の決定論構成器 (make_warm28.js の混合 triple/pair 対応一般化・44 状態)
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/anneal_2bm_any2.js
  role: code
  note: round26 fix 2b (空行 rowMask null) を含む版を反映。main 旧版からの差分は move C の null mask 処理のみ
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/compile27.py
  role: code
  note: round27 run ログ (campaign27b/w・sweep27・lane8・lane9) の集計器
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/merge_recovered27.py
  role: code
  note: 13:52Z env reset で失った run 行の復元マージャー (リセット前集計の multiset・recovered=true フラグ)
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/wcheck27.py
  role: code
  note: witness 三重検査 (catalog-free Fraction・カタログ交差・構造検査) の round27 版
- path: research/log/2026-12-08-dimcirc-round27-b7-budget-profile-scan-any2-warm-rehunt.md
  role: log
  note: round27 実行ログ (m=16 発見・lane8/9 整合性修正・2 度の env reset と復旧を含む)
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/README.md
  role: data
  note: round27 事前登録 (0f98ff1e・80316771) + 結果セクション
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量について、(1) K_circ(2,7,16) = 35
  の決定（35点 full-cover witness + K1755 cap・三重検査済み）と転置に
  よる K_circ(2,16,7) = 35、埋め込みによる (2,7,17) ≥ 35・
  (2,8,16)/(2,9,16)/(2,10,16) ≥ 35、(2) b=7 の全 cap セル m=10..17 と
  (2,6,10) の予算 T における feasible 行プロファイルがちょうど 2 つ
  (gen-reachable・full-cover) であることの有限全列挙証明、(3)
  (2,8,8) ≤ 29・(2,9,9) ≤ 33（行ベース線形 cap での 0 プロファイル・
  r26 full-branch cap と独立な手法による再現）、(4) full-cover
  プロファイルの warm 初期状態の決定論的構成、(5) b=7 予算帯
  m=10..13 + (2,6,10) の any2 cold + full-cover warm 再探索の全陰性
  （ヒューリスティック・非証明・tool-gap 仮説の反証）、(6) b=7
  m=14..17 のカタログ生成・独立検証・埋め込み下界による初期化。
---

## 命題

1. **K_circ(2,7,16) = 35（decided・witness + 上界）**。35点 witness
   （witness_2_7_16_35cap.json・SA anneal_2bm_any2.js cold seed 424242・
   iter 766,857）が三重検査を通過：catalog-free Fraction で全
   52,360 4-subset に禁止形（3D 共線・共円）なし・カタログ
   cat_2_7_16.json の 197,528 禁止 quad と交差 0・構造検査 PASS
   （行サイズ最大 3・行 (8,5,1,0)・Sum2 29 個すべて distinct・
   max 29 = 2m−3 = U ちょうど = **full-cover プロファイル**）。
   K1755 cap min(3·7+16−2, 42) = 35 と一致 → **K_circ(2,7,16) = 35**。
   発見 witness のプロファイルは round27 プロファイル分類（命題 4）
   の予測する 2 プロファイルのうち full-cover 側で、Sum2 予算を
   ちょうど使い切る構造。
2. **転置・埋め込みによる即時帰結（すべて catalog-free 検査済み・
   wcheck_2716_family.json）**。
   - K_circ(2,16,7) = 35 [K1858 転置 τ(x,y,z)=(x,z,y)・
     witness_2_16_7_35_transposed.json・(2,16,7) の行ベース cap 53
     より真に強い = 転置 sharpened cap の又一例]
   - K_circ(2,7,17) ≥ 35 [id 保存埋め込み・id = x+2y+2bz は b 依存のみ・
     カタログ交差 0] → セル {31..36} → **{35,36}**。
     K_circ(2,17,7) = K_circ(2,7,17) ∈ {35,36} [K1858]
   - K_circ(2,8,16) ≥ 35・K_circ(2,9,16) ≥ 35・K_circ(2,10,16) ≥ 35
     [cross-b 埋め込み B(2,7,16) ⊂ B(2,b,16)・座標保存・id 再エンコード]
3. **b=7 deficit 帯の上端（暫定・SA 傍証込み）**。m=16 で予算等号が
   成立した一方、m=10..15 の予算ターゲットは広範陰性（命題 6・
   m=14/15 は cold 6 seed 陰性・warm/中間は継続中）→ b=7 の
   deficit 帯は m=9..15 と推定（非証明・decide は長期レーン）。
   b=6 の帯 m=9,10 と比較して b=7 の帯が長い（≥6 セル）ことは
   「deficit 帯の長さは b 固有」仮説のデータポイント。
4. **行プロファイル 2 分類（proved・有限全列挙）**。安全 T-集合は
   K1759（行サイズ ≤ 3）と K1848（全行 Sum2 pairwise disjoint ⊆
   [1, 2m−3]）を満たす。行サイズのまとまり (n3,n2,n1,n0)
   （n3+n2+n1+n0 = 2b・3n3+2n2+n1 = T・3n3+n2 ≤ 2m−3 = U）を
   profile_scan27.py が全列挙した結果：
   - b=7 cap セル m=10..17（T = m+19）と (2,6,10)（T=26）:
     **feasible プロファイルはちょうど 2 つ** = gen-reachable
     （Sum2 使用 U−1）と full-cover（Sum2 使用 U・b=7 では
     プロファイル (m−8, 21−m, 1, 0)）。
   - 帰結: これらのセルの予算 witness の行プロファイルは 2 つの
     いずれかであることが証明される（witness の存在自体は
     未解決）。m=16 の発見 witness はこの予測を満たす実例。
5. **0 プロファイル cap（proved）**。(2,8,8) T=30・(2,9,8) T=33・
   (2,9,9) T=34（いずれも行ベース線形 cap 3b+m−2）は feasible
   プロファイル 0 個 → 必要条件を満たす safe T-集合は存在しない:
   **K_circ(2,8,8) ≤ 29・K_circ(2,9,8) ≤ 32・K_circ(2,9,9) ≤ 33**。
   (2,8,8) ≤ 29 と (2,9,9) ≤ 33 は r26 の full-branch cap 修正と
   独立な手法（行プロファイル全列挙）による一致。(2,8,9) T=31 と
   (2,9,10) T=35 は full-cover のみ → 予算 witness は必ず
   full-cover（r25/r26 レーンは warm start に集中可能）。
6. **b=7 予算帯再探索の全陰性（heuristic・非証明）**。r24b の陰性が
   anneal_2bm_gen.js の {2,3}-行制限（round25 が (2,8,12) で
   tool-gap と実証）のアーティファクトかを検定するため、
   anneal_2bm_any2.js（0..3 全行パターン・round26 fix 2b 版）の
   cold 6 seed × 2M iters と full-cover warm 8 run を実行:
   **(2,7,10) T=29・(2,7,11) T=30・(2,7,12) T=31・(2,7,13) T=32・
   (2,6,10) T=26 の 5 ターゲットすべてで witness 不発**
   （cold best = 4/2/2/1/1・warm best = 4/3/1/1/1）。
   事前登録（0f98ff1e）の一次予測（tool-gap 仮説: ≥2 セルで発見）は
   反証、対抗予測（本物の deficit 帯）が強化。ただし SA 陰性は
   非存在の証明でなく、decide は長期レーン。
7. **b=7 m=14..17 初期化（厳密）**。cat_2_7_{14..17}.json 生成
   （N=196/210/224/238・quads=137,803/165,796/197,528/232,907）・
   catalog_check2.js 独立全 4-subset 双方向照合 4/4 sets_equal・
   (2,7,13) 31 点 witness [K1856] の id 保存埋め込みで
   K_circ(2,7,m) ≥ 31（各 31,465 subset 検査 safe）。m=14 セル
   {31,32,33}・m=15 {31..34}。m=16 は 35 で決定（命題 1）・
   m=17 は {35,36}（命題 2）。予算/中間ターゲットの SA hunt は
   round27 addendum 事前登録（80316771）の下で継続中
   （一次予測「≥2/4 セルで予算等号」は m=16 で 1 つ成立・判定は次回）。

## 証明・検証メモ

- 命題 1 は witness（下界 35）+ K1755 上界 35 の一致による決定。
  witness の検証は (a) catalog-free Fraction（ツール非依存・全
  4-subset 幾何判定）(b) カタログ交差（独立生成カタログ 197,528 quads
  と 0 共通）(c) 構造検査（行サイズ・Sum2 distinct・≤ 2m−3）の
  三重独立検査。
- 命題 4/5 の列挙は必要条件の全列挙のため、0 プロファイルは
  「その T の safe 集合は存在しない」の証明になる（過大主張なし）。
  列挙空間は (n3,n2,n1,n0) 高々 (2b+1)^4 個・各プロファイル定数時間
  チェック・決定論的（乱数なし・数秒）。
- 命題 2 の転置は K1858 の等長写像そのもの（証明済み）。埋め込みは
  B(2,7,16) ⊂ B(2,b',16)（b' ≥ 7・座標包含）と cross-b 単調性
  （r25 証明済み）に基づく。id 再エンコード後の点集合に catalog-free
  検査を実施して確認した。
- 命題 6 の run は flush 时の full-catalog 再検証の二段構え。
  発見 witness は m=16 の 1 件のみ（三重検査済み・他は全不発）。
- 整合性開示: (2,6,10) cold の最初の 6 run はカタログ名タイポで
  ENOENT 即死、正しい launch 后の run は 13:52Z env reset でログ喪失
  → 同 seed 再実行（lane8）で集計を log-preserved に修正。13:52Z
  reset で失った warm 40 run + cold 15 run の best 値はリセット前の
  集計出力から復元（merge_recovered27.py・recovered=true フラグ・
  完了マーカーと FLUSH witness 不在で found=false は確定）。値が
  完全喪失した 3 run と warm 40 run は lane9（resume-safe）で再実走行
  中・次回差し替え。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
  check.py/build.py 未実行（sandbox に repo checkout なし・慣例開示）。
