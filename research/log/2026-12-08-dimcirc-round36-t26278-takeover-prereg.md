# round36 pre-registration (2026-12-08 20:3xZ・BEFORE relaunch): T26_278 takeover 3rd reclaim (r34 handover) — 残り 11 representatives

- 日付: 2026-12-08
- レーン: dimcirc 高速レーン (round36)
- 位置づけ: (2,7,8) T=26 decide 完走のための takeover 事前登録。
  r28 → r34 から引き継ぐ 3回目の reclaim。判断規則・予測は r28/r34
  事前登録を完全継承 (変更なし)。
- エピステミック状態: 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
  check.py/build.py 未実行 (sandbox に repo checkout なし・慣例開示)。

## §1 死亡診断

- mount state `T26_278.state.json`: saved_at **2026-12-08T18:41:35Z**・
  yielded=3025/4109 raw・processed=**1025/1036** reps・solution_count=0・
  symmetry_skipped=562。18:41Z 以降 1.5 時間以上 state write なし
  (SAVE_INTERVAL_MS=15000 なので生存 driver なら 15 秒ごとに更新)。
- r34 session (前所有者) の最終出版は r35b (6f1b5a25・20:21:45Z) で
  セッション終了。driver は 18:41Z の停止以後再起動されていない。
- main 上の T26_278 関連最終 commit は 17:47:31Z state snapshot 2
  (2098fc0d・yielded=1063) で、それ以降の claim なし (search_commits で
  「278」を再検索・20:2xZ 時点で該当なし)。
- local mount state (3025) は main state (1063) を大幅に上回る →
  local を採用し今回 main に反映 (resume-safe・yielded prefix protocol)。

## §2 事前検査 (すべて実施済み)

1. **script pin**: `scripts/decide_2bm_v5.js` の git blob sha1 =
   `99631614bd1a0d160b14664db5472556a2d4fa0e` で repo HEAD (6f1b5a25)
   の published copy と byte-exact 一致 (純 JS SHA-1 実装で header 込み
   再計算・get_file_contents の報告 SHA と照合)。
2. **state 整合**: 計数は公開 snapshot 系列と単調
   (processed 681 @17:07Z → 827 @17:46Z → 1025 @18:41Z・
   pair_checks 164,176 → 178,048・xline_pruned 141,642 → 153,670・
   colpairs_pruned 203,438 → 221,560・symmetry_skipped 40 → 562)。
   type_count 3 型すべて 0・solutions 配列空。
3. **catalog**: `cat_2_7_8.json` parse OK (box [2,7,8]・n_points 112・
   quads 30,716)。独立再生成 (box_catalog.js 2 7 8) を並列実行中で、
   完走時の closeout 出版で byte-exact 結果を照合して開示する。
4. **driver**: r34 と同一コマンド
   (`SYM_REDUCE=1 RESUME_FILE=... SAVE_INTERVAL_MS=15000 FLUSH_FILE=...`
   + `NODE_OPTIONS=--max-old-space-size=2048`)。resume は state の
   yielded=3025 を skip count として使用 (v5 resume protocol・
   calibration 済み)。

## §3 判断規則 (r28/r34 事前登録の完全継承・変更なし)

- **完走 0 解** → **K_circ(2,7,8) = 25** (下界 25 [round22b witness・
  三重検査済み] と上界 26 [K1787 命題2] で確定)。転置 [K1858] で
  **(2,8,7) = 25 も同時決定**。
- **解あり** → K_circ(2,7,8) = 26・(2,8,7) = 26 (最初の witness を
  wcheck27.py catalog-free Fraction で検証後出版・driver 停止)。

## §4 事前予測 (登録・r28/r34 予測を継承)

- **完走 0 解 (K_circ(2,7,8) = 25)**。根拠: 1025/1036 (98.8%) で 0 解・
  greedy 累計 1.9M restarts・SA ~76M iters の T=26 陰性 [round22b]・
  25点 witness の B(2,7,8) 内極大性 [round22b extend_any k=1..2]。

## §5 非目標

- n11 レーン (長期レーン所有)・n6q8 band5 (並走)・b=7 m=14..17
  (r30 handover)・(2,5,13) (r17-2513)・N(m) DP (並走)・
  (2,8,13) warm chain (r35b session 所有の SA 2 run の回収は
  そのセッションの resume 項目)。
