# log: dimcirc round27 — b=7 budget-profile classification + any2/warm re-hunt + b=7 m=14..17 初期化 + K_circ(2,7,16)=35 決定 (2026-12-08 12:50-14:1xZ セッション)

date: 2026-12-08
lane: 高速レーン (dimcirc b=7 列・r27)
status: **主発見: K_circ(2,7,16) = 35・K_circ(2,16,7) = 35 (転置)・
(2,7,17) ≥ 35・(2,8/9/10,16) ≥ 35 (埋め込み)**。プロファイル分類は
機械検証済み有限全列挙 (全称)。m=10..13 + (2,6,10) の再探索は完了・
全陰性 (lane8/9 再実行を含む)。m=14/15/17 sweep はバックグラウンド
継続 (resume-safe)・判定は次回。

## 0. セッション概形

- 事前確認: 最新 main (worklist README sha 27082f46 → r27 pre-registration で自セッションが更新)・
  並走セッションの所有: r25 (b=8 m=8..12)・r26 (b=9 m=8..12)・r23 ((2,6,18..20))・
  r17-2513 ((2,5,13) T26 decide)・r22 ((2,7,8) T26_278)。本セッションは
  r24b の完了済み結果 (b=7 m=10..13 gen SA 陰性) の上の追試として
  round27 を事前登録 (commit 0f98ff1e・12:5xZ・launch 前) した上で着手。
- round27 対象: (2,6,10) T=26・b=7 m=10..13 の予算ターゲット再探索
  (tool-gap 仮説の検証)。
- round27 addendum (commit 80316771・13:0xZ・launch 前): b=7 m=14..17 の
  新規セル witness hunt (カタログ生成済み・事前予測登録済み)。

## 1. 動機: round25 tool-gap 発見と r24b 陰性の関係

r24b の b=7 予算ターゲット陰性 ((2,7,10) T=29・(2,7,11) T=30・(2,7,12) T=31・
(2,7,13) T=32) と (2,6,10) T=26 陰性はすべて anneal_2bm_gen.js
({2,3}-行制限版) による。round25 は (2,8,12) T=32 で gen 3 seed 不発
(1.2M iters × 3) の直後に any2 (1-行を含む 0..3 パターン空間) seed 777
が 25.3s で witness を発見し、gen の {2,3}-行制限が実際の witness を
落とすことを実証した。したがって b=7 予算セルの陰性も tool-gap の
アーティファクトの可能性が残り、any2 での再探索が必要だった。

## 2. 主成果 (1): 予算 cap セルの行プロファイル分類 (機械検証・全称)

profile_scan27.py: K1755/K1848 の安全集合への必要条件
(行サイズ ≤ 3 [K1759]・行数 2b・Sum2 全組 disjoint かつ [1, 2m−3] 内・
総点数 T) を満たす行プロファイル (n3,n2,n1,n0) の全列挙。
witness が存在するなら必要条件を満たすので、この列挙は cap witness の
取り得るプロファイル空間を完全に決定する (witness の存在には言及しない)。

結果 (profile_scan27.json・profile_scan_b8b9.json):

- **b=7 cap セル m=10..17 は各セルちょうど 2 プロファイル**:
  gen-reachable 型 (n1=n0=0・Sum2 使用量 U−1) と
  full-cover 型 (Sum2 使用量 U・プロファイル (m−8, 21−m, 1, 0))。
- **(2,6,10) T=26 もちょうど 2 プロファイル**: (2,10,0,0) gen +
  (3,8,1,0) full-cover。
- **b=8**: m=10..12 は各 2 プロファイル (gen + full-cover)。m=9 T=31 は
  full-cover 型 (0,15,1,0) のみ (gen が T=31 に実行可能プロファイルを
  持たない → cold 探索の initRandom が full-cover をほぼ構成できないため
  warm start 必須)。m=8 T=30 (線形式の値) は **0 プロファイル** →
  **K_circ(2,8,8) ≤ 29** (r26 の全分支公式 cap 訂正 (2,8,8) ≤ 29 と
  独立に一致・機械確認)。
- **b=9**: m=11,12 は各 2 プロファイル。m=10 T=35 は full-cover 型
  (0,17,1,0) のみ (warm start 必須)。m=8 T=33・m=9 T=34 (線形式) は
  **0 プロファイル** → **K_circ(2,9,8) ≤ 32・K_circ(2,9,9) ≤ 33**
  (全分支公式 cap 31/33 と整合)。
- 中間ターゲット (cap−1) は各 5 プロファイル (gen 1 + cold 到達可能 2 +
  full-cover 2) — profile_scan27_inter.json。

帰結: r25/r26 の b=8/b=9 cap セル探索は、full-cover のみのセル
((2,8,9)・(2,9,10)) では warm start が必須。make_warm28.js は
(0,U,R−U) 型を扱うため両セルに適用可能。

## 3. 主成果 (2): full-cover プロファイルの決定論 warm 構成 (make_warm27.js)

make_warm28.js (r25・all-pair (0,U,R−U) 型専用) を混合 triple/pair 型に
一般化。実行可能 z-triple の全列挙 → Sum2 完全被覆の exact-cover DFS →
行順 permute。b=7 cap セル m=10..17・(2,6,10)・中間 m=14..17 の
全 44 warm 状態を構成・全て自己検証 (full cover・disjoint・サイズ) PASS。
**full-cover プロファイルの空でないこと (witness の必要条件レベルの
実行可能性) を構成により確認**。

## 4. b=7 m=10..13・(2,6,10) 予算ターゲット再探索 (heuristic・非証明)

各セル 2 プロファイルを以下で探索:

- gen プロファイル: any2 cold (seed 12345/777/31337/121212/424242/999983
  × 2M iters・(2,7,10) は 6 seed) — r24b の gen 3〜8 seed と同じ
  プロファイル空間だが any2 はパターン遷移 (move E/F) も持つ。
- full-cover プロファイル: any2 warm (4 warm 状態 × 2 SA seed × 2M iters
  = 8 runs/セル)。

結果 (sa_negative_round27.json・lane8 再実行を含む確定値):

- **(2,7,10) T=29: 全陰性** (cold 6 + warm 8 = 14 runs・cold best=4・warm best=4)。
- **(2,7,11) T=30: 全陰性** (cold 6 + warm 8・cold best=2・warm best=3)。
- **(2,7,12) T=31: 全陰性** (cold 6 + warm 8・cold best=2・warm best=1)。
- **(2,7,13) T=32: 全陰性** (cold 6 + warm 8・cold best=1・warm best=1)。
- **(2,6,10) T=26: 全陰性** (cold 6 + warm 8・cold best=1・warm best=1)。
- **整合性訂正 (lane8)**: 旧記載「(2,6,10) cold は 12:53 完走・
  best=1」は誤り。実際は 12:53 の 6 run はカタログ名タイポ
  (cat_6_10.json) で ENOENT 即死しており、その後の正しい launch の
  run は 13:00Z env reset でログを喪失 (found=false best=1 は
  リセット前の観測のみ)。集計の完全性のため同 seed 6 run と
  (2,7,10) のログ喪失 2 seed を lane8 で再実行した
  (13:55-14:04Z・全陰性・(2,6,10) best=1 で観測と一致・log 保存済み)。
  集計は lane8 の再実行値を使用する。

判定: プロファイル空間がちょうど 2 と確定しているため、両プロファイルの
広範陰性は「b=7 m=10..13 (と (2,6,10) m=b+4) は予算−1帯である」仮説の
これまでで最も強い傍証 (非証明・decide は長期レーン)。r24b の gen 陰性は
tool-gap では説明できない (any2 + warm でも陰性)。

## 5. b=7 m=14..17 初期化 (addendum・新規セル)

- カタログ cat_2_7_{14..17}.json を box_catalog.js で生成
  (N=196/210/224/238・quads 137,803/165,796/197,528/232,907)。
- catalog_check2.js (r26 の独立 JS 実装) で全 4-subset 双方向照合:
  **4/4 sets_equal** (59.6M/75.0M/91.1M/108.6M subsets・
  cat_check_2_7_1{4..7}.json.out)。
- セル (下界は (2,7,13) 31点 witness の id 保存埋め込み):
  m=14 {31..33}・m=15 {31..34}・m=16 {31..35}・m=17 {31..36}。
- witness hunt (事前登録 80316771・**m=16 で発見**): 予算ターゲット
  T=33/34/35/36 (cold gen + warm full-cover)・中間 T=32/33/34/35。
  事前予測: 一次 = 4 セルのうち少なくとも 2 つで予算等号 witness 発見。
  対抗 = deficit 帯が m≥14 まで継続。
  **結果: (2,7,16) T=35 で cold seed 424242 が iter 766,857 に
  35点 witness を発見** (sweep27.log・FLUSH w27_7_16_T35_s424242.json)。
  三重検査 PASS (catalog-free Fraction 52,360 quads・カタログ交差
  197,528 quads 0・構造: full-cover プロファイル (8,5,1,0)・Sum2 = U = 29
  ちょうど = プロファイル分類の予測どおり・wcheck_2716_35.json) →
  **K_circ(2,7,16) = 35** (cap 35 と一致)。即時帰結 (全 witness_check.py
  検査済み・wcheck_2716_family.json): **K_circ(2,16,7) = 35** (転置
  K1858・行ベース cap 53 より真に強い)・**(2,7,17) ≥ 35** (セル
  {35,36})・**(2,8,16) ≥ 35・(2,9,16) ≥ 35・(2,10,16) ≥ 35**
  (cross-b 埋め込み)・(2,17,7) ∈ {35,36}。
  m=14 (T=33)・m=15 (T=34) の cold 6 seed は全陰性 (best=1/1・
  13:52Z reset でログ喪失分は集計復元・lane9 で再実走行中)。
  m=17 (T=36) cold は進行中 (2 seed best=2)・warm と中間は
  バックグラウンド継続。一次予測は m=16 で 1 つ成立 (≥2 は未確定・
  m=17 と warm の完了で次回判定)。

## 6. エピステミック状態

- プロファイル分類 (セクション 2) は必要条件の有限全列挙による機械検証済み
  の全称主張 (witness 存在には言及しない)。0 プロファイル細胞の
  cap −1 上界は K1755/K1848 からの厳密な帰結。
- warm 構成の成功は「full-cover プロファイルの実行可能性」の構成証明。
- SA 陰性 (セクション 4・5) はヒューリスティックであり非存在の証明ではない。
  witness は発見次第 witness_check.py (catalog-free Fraction)・カタログ交差・
  構造検査の三重検査を経てのみ採用。
- 新しい下界・決定は witness + K1755 cap の一致による厳密主張のみ。
- 標準 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費・
  check.py/build.py 未実行 (sandbox に repo checkout なし・慣例開示)・
  パソコン到達不可 (scheduled task 実行)。

## 7. インフラ・lesson

- campaign27b/w/sweep27w2 は .done マーカーで resume-safe。env reset
  (~13:00Z・自分の 120s 無 timeout sleep コマンドが原因) で driver 死亡
  → マーカー付き再 launch で損失ゼロ再開。**sleep を含む poll コマンドは
  必ず timeout_seconds を明示** (デフォルト 120s を超えると環境ごと
  リセットされ背景ジョブが死ぬ)。
- 事前の誤 launch (カタログファイル名 cat_2_${b}_${m}.json を cat_${b}_${m}.json
  と打ち損じ 30 run が ENOENT 即死) — ログの COMPLETE 行だけ見ると
  完走に見えるため、最初の run の実行時間で必ず健全性を確認。
- compile27.py のログ正規表現は campaign27w のタグ形式に合わせ 2 回修正
  (最初の版は warm run を 0 件と数えていた)。
- 第二 env reset (~13:52Z・`find /` を含む poll コマンドの 30s timeout が
  原因・**filesystem 全体走査は禁止**) で driver 4 本死亡 → .done マーカーで
  run の再開は損失ゼロだったが、**稼働中 driver のログファイルの旧行が
  喪失した** (campaign27w.log・sweep27.log。完了済み driver の
  campaign27b.log は無事)。影響と復元: (a) warm m=10..13+(2,6,10) 40 run・
  cold m=14/15/16 15 run の found 行喪失 → best 値は 13:52Z リセット前の
  compile27 集計出力 (セッション記録に保存) から復元
  (merge_recovered27.py・recovered=true フラグ)。(b) 値が完全喪失した 3 run
  ((2,7,16) s121212・(2,7,14) warm w11×2) は lane9 で再実走行。
  **lesson: 実行中 driver の生ログは集計 JSON を随時別ファイルに
  snapshot しておく (compile27 の出力をマージの都度保存)・完了した
  campaign のログは即時 main に出版する前に手元コピーを残す**。
- 12:53 の (2,6,10) cold 6 run は ENOENT 即死 (cat_6_10.json タイポ) で
  **一度も実走行していない**ことが発覚 (旧集計の誤記載を訂正)。
  ログ喪失 run は観測値ではなく再実行値で集計する運用に修正 (lane8:
  8 run 再実走行・全陰性で観測と一致)。
- この sandbox に ps コマンドはない。driver の二重 launch 検知は
  /proc/[0-9]*/cmdline の走査で行う (1 コマンドで完了する軽い処理のみ)。

## 8. ファイル (出版対象)

- scripts (lane): make_warm27.js・profile_scan27.py・compile27.py・
  wcheck27.py・merge_recovered27.py・anneal_2bm_any2.js (fix 2b 版の反映)
- output/worklist: warm27_*.json (44)・sa_negative_round27.json・
  profile_scan27.json・profile_scan_b8b9.json・profile_scan27_inter.json・
  cat_check_2_7_1{4..7}.json.out・witness_2_7_1{4..7}_31_embed.json・
  wcheck_embed_2713_31.json・**witness_2_7_16_35cap.json・
  witness_2_7_17_35_embed.json・witness_2_{8,9,10}_16_35_embed.json・
  witness_2_16_7_35_transposed.json・wcheck_2716_35.json・
  wcheck_2716_cat.json・wcheck_2716_family.json**
- worklist README round27 結果節・本 log・K item (K1868・push 时に再確認)

## 次回レジューム

1. sweep27 (m=17 T=36 残り seed・中間 T=cap−1)・campaign27w (m=15..17
   warm)・campaign27w2 (中間 warm)・lane9 (再実走行 43 run) の完了確認
   (.done マーカーで進捗・log の "found":true を精査・env reset 后は
   各 .sh を再 launch するだけ)。**m=17 で T=36 witness 発見なら
   K_circ(2,7,17) = 36・一次予測 (≥2/4 セル等号) 成立**。
2. witness 発見 → 三重検査 (witness_check.py catalog-free Fraction・
   カタログ交差 0・構造検査) → セル更新を README/K item に反映
   (m=16 の 35点は検査済み・K1868 に反映済み)。
3. 全 run 完了 → `python3 compile27.py | python3 merge_recovered27.py >
   sa_negative_round27.json` で再生成 (lane9 完了分が recovered エントリ
   を置換) して差分出版。
4. b=7 列の decide 候補 (T29 (2,7,10) 等) は長期レーン向けの規模見積りに
   プロファイル分類を使える (2 プロファイル制約が branch-and-bound の
   刈りに入る可能性)。
