# round36: K_circ(2,7,8) = 25 決定 (K1902) — T26_278 完走 0 解・takeover・カタログ独立再生成・終端 resume 整合

- 日付: 2026-12-08
- レーン: dimcirc 高速レーン (round36・round35b に続く第 1 成果)
- 成果: K1902 (result・proved・decided)・T26_278.report.json (完走)・
  終端 state・最終 chunk transcript・witness 再検査・本 log
- エピステミック状態: 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
  check.py/build.py 未実行 (sandbox に repo checkout なし・慣例開示)。

## §1 takeover (事前登録 commit 0f8dea11・BEFORE relaunch)

- mount state は 18:41:35Z 停滞 (yielded=3025/4109・processed=1025/1036・
  0 解)。r34 session は r35b 出版 (20:21:45Z) で終了しており driver 死亡
  と診断。main 上に 17:47:31Z snapshot 2 (2098fc0d) 以降の claim なしを
  search_commits で確認。
- 事前検査: decide_2bm_v5.js git blob sha1 99631614bd1a0d160b14664db5472556a2d4fa0e
  で repo HEAD と byte-exact 一致・state 計数は公開 snapshot 系列と単調
  (processed 681→827→1025・pair_checks 164,176→178,048 ほか)。
- 判断規則・事前予測 (0 解 → K=25) は r28/r34 登録を継承 (変更なし)。
- local state (3025) は main state (1063) を上回るため local を採用し
  main に反映してから relaunch (push 0f8dea11・20:3xZ)。

## §2 カタログ独立再生成 (byte-exact)

- cat_2_7_8.json (112 点・30,716 quads・1,390,631 bytes) を
  box_catalog.js (quad_geometry.js 込み) で独立再生成 → **cmp 0 差分**
  (sha256 9176f78741683733362e086c6ad94060ae02d2d07991faa65b6678897caacfc6
  両者同一)。b=7 カタログは K1787 で 3 実装検証済みだが、本 closeout で
  使用した実ファイルが生成物と一致することを改めて機械確認。
- 事故 1 件 (正直記録): 再生成の初回起動を nohup のみで行ったため
  bash call 終了時にプロセスグループごと kill された (出力 0 byte で
  発覚)。setsid 再起動で数秒で完走。**背景起動は setsid 必須 (既知
  lesson の再確認)**。

## §3 最終 chunk (r36 driver・20:30:20Z relaunch)

- resume banner: yielded=3025 processed=1025 sols=0・
  SYM_REDUCE: kept=2058 orbit_representatives=1036 (分母と一致)。
- 残り 11 代表元 (1026..1036) を 186.5 秒で完走
  (c0=1968/2368・heap ≤ 61MB)。
- **最終 report: complete=true・solutions_found=0・arrangements_total
  4109・processed 1036/1036・symmetry_skipped 1022 (= 2058−1036)・
  3 型すべて 0・pair_checks 179,396・xline_pruned 154,842・
  colpairs_pruned 223,056・catalog_quads 30,716**。
  wall_ms 186,513 は最終 chunk のみ (全体の wall ではない・
  T28_279 出版と同じ扱い)。
- state は終端状態 (yielded=4109)。FLUSH_FILE (witnesses.jsonl) は
  1 度も書かれていない (0 解と整合)。

## §4 終端 resume 整合確認

- 終端 state を RESUME_FILE にして v5 を再実行 → 全 4109 yield を
  skip して同一計数 (pair_checks 179,396・3 型 0・complete=true) で
  698ms で即完走。resume protocol が終端 state でも正しく動作することを
  実測 (T24_277・T28_279 の終端 state と同じ挙動)。

## §5 決定と witness 再検査

- **K_circ(2,7,8) = 25**: 上界 25 (T=27 0 解 [K1787] + T=26 0 解
  [本 run])・下界 25 (round22b witness)。
- **K_circ(2,8,7) = 25** [K1858 転置等号]。
- wcheck27.py (変更なし) で 25点 witness・転置 witness を再検査:
  catalog-free Fraction C(25,4)=12,650 組 0 違反・catalog 交差
  contained=0 (30,716 quads)・構造 PASS (row sizes ≤3・Sum2 distinct
  12 ≤ 13)・wcheck_278_25_r36.json に保存。
- 事前予測 (r28/r34/r36・3 回連続・結果判明前): 「完走 0 解 → K=25」
  的中。

## §6 b=7 列の現況

m=7:23・**m=8:25 (本 round)**・m=9:27・m=10 {28,29}・m=11..13
{cap−1,cap}・m=14 {32,33}・m=15..18 予算等号 34/35/36/37・m=19
{37,38} [K1886/K1898]・m=20..22 {cap−1,cap} [K1892/K1893/K1894]。
予算 (m+3b−2) との差は m=7,8,9 で 3,2,1 と単調収束 (K1902 の観察表)。

## §7 worklist README の扱い

- r34c 以降の慣例 (42,630 字切り詰め事故の再発防止) により README の
  「完了で K∈{25,26} 決着」行は本 round では更新しない。本 log と
  K1902 が権威。次回 README 再構築時に反映すること。

## §8 次の候補 (本セッションの続き)

- (2,8,13) T=34 warm chain (r35b §3・SA 2 run は r35b session 死亡で
  失われている → warm34_2813_2 (違反 1) から再 launch)。
- b=7 m=23 (cap = 42 = 6b の最初のセル) は並走着手の可能性があるため
  push 前に main を再検索。

## §9 K番号衝突と再採番 (正直記録・round32 §8-9 と同型)

- 本 round の K item は当初 K1901 として出版した (commit 9977911d・
  20:39Z・commit message にも K1901 と記載・変更不可) が、**4 分前に
  並走 r35c session が K_circ(2,8,13) ≥ 33 の item を同じ K1901 で
  出版していた** (d48bcb77・20:35:23Z・K1901-2bm-2813-33witness-inertness.md)。
- 本セッションの K1901 空き確認 (search_commits) は相手 push の前の
  HEAD で実施したもので、最初の push 試行が「not a fast forward」で
  失敗した時点で再確認すべきだった (失敗の原因が相手 push だったため)。
  **lesson: push が fast-forward 失敗で拒否されたら、再 push の前に
  K番号の空きを再度確認する**。
- AGENTS.md の規約 (main に既に存在する K 番号は変更しない・衝突する
  新規項目を再採番) に従い、**本項目を K1902 に再採番**した
  (相手の K1901 (2,8,13 ≥ 33) は維持)。旧ファイル
  K1901-2bm-278-25cap-decided.md は削除し、本 log の K1901 参照は
  すべて K1902 に更新。commit 9977911d の message の「K1901」は
  履歴として残る (上記のとおり)。
- 内容への影響なし (T26_278 の測定・決定・検証はすべて再採番前に完了
  済み・K番号はラベルのみ)。
