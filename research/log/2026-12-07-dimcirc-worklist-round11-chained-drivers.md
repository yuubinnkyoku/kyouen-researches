# 2026-12-07 dimcirc worklist round11: T24_277 バックグラウンド driver・分母確定・T28_279 開始・T26_278 段取り

高速レーン実行 (round10 の worklist チャインドの直接継続)。

## 経緯 (発見順)

1. 最新 main・round10 README・worklist README を確認し、T24_277
   ((2,7,7) T=24 完全決定・K1787 が残す K ∈ {23,24}) が chunk 1
   (yielded=110) で中断されていることを確認。並走セッション
   (n11 host kit レーン・fixed-width PSTS レーン) は worklist に
   未着手のため重複なしと判断。
2. repo から decide_2bm_v4.js・box_catalog.js・quad_geometry.js・
   witness_check.py を取得 (git blob sha1 全一致で fetch-back 検証)。
   カタログをローカル再生成し既刊統計と照合
   ((2,7,7) 98/20,952・(2,7,8) 112/30,716・(2,7,9) 126/42,279)。
3. **chunk 2** (285s): yielded 110→152 (pair_checks 68,354・解 0)。
4. **バックグラウンド driver 化**: n11 lane と同じ resume-safe
   パターン (setsid nohup + SAVE_INTERVAL_MS=15000) で単発 300s
   chunk 制約を回避。state は 15s ごとに原子的保存。
5. **count_arrangements.js**: v4 の arrangements() ジェネレータ +
   x-swap 対称前置き + 予算前置きを純列挙で複製し、各 (box, T) の
   arrangement 総数を確定 (arrangement_counts.json)。
   **round10 README の「110/6699?」暫定分母を訂正**:
   T24_277 は yielded 分母 20,111 / processed (sw 通過) 分母 10,066
   (type 22222222221111: 511・22222222222110: 546・32222222211111:
   9,009)。主要候補の分母: (2,7,8) T=25 47,320・T=26 2,058・
   (2,7,9) T=27 10,654・T=28 92・(2,7,10) T=29 553・(2,6,10) T=26
   1,026・(2,5,10) T=21 11,525 (いずれも processed 分母)。
6. **T26_278 段取り+試走**: (2,7,8) T=26 (=26 判定・分母 2,058) を
   第 2 driver として試走。実測 ~80-160s/arrangement で長期戦
   (~45-90 時間) と判明したため 3 arrangements で一時停止し state 保存。
7. **T28_279 開始**: (2,7,9) T=28 (分母 92・type 22222222222222 が 1・
   32222222222221 が 91) に切り替え。完了時 0 解なら
   **K_circ(2,7,9) ≤ 27** (例外帯 m=b+2 の上界が b=7 で確定し
   b=7 例外帯上界 24/26/27 が揃う)。解ありなら K=28 (予算等号)。
   実測: 最初の all-2s arrangement が ~9 分・以後 1 arrangement
   ~7-14 分で進行 (重い)。
8. **infra error と復帰**: 04:54Z に "Failed to execute Koyeb remote
   command" 発生、/home/user/kwork 一括消滅・両 driver 死亡。
   push 済み state (T24_277 yielded=7,181・T28_279 yielded=3) から
   resume-safe 再開。workspace を knowledge mount
   (`_dimcirc-worklist-lane/`) 配下に移動し次回の消滅を防止。
   カタログ再生成・sha1 再検証後に両 driver 再開 (数分で旧ペース
   回復)。損失は 277 で ~1,000 arrangements・279 で 1 arrangement
   (最終 push 以降の未反映分)。
9. push は計 3 回 (7441f376: worklist README 更新+分母+全 state・
   a7d83cbc: state 中間 push・本コミット: state+log)。
   いずれも push 直前に remote state の yielded が進んでいないことを
   確認してから反映 (並走との二重書き込み防止)。

## 本セッション時点の進捗 (いずれも未完・解 0)

- T24_277: processed 5,987/10,066 (59.5%)・pair_checks 1,048,006・
  xline_pruned 891,498・colpairs_pruned 1,513,426・解 0
  (05:19Z snapshot)。
  実測速度は強い双峰性 (c0=0 の arrangement は瞬時・重い arrangement
  は ~10s)。残り ~4,100 arrangements で数時間規模の見込み。
- T28_279: 4/92 arrangements 完了・pair_checks 4,244・解 0。
  1 arrangement ~7-14 分・完走は ~10-20 時間規模 (複数セッション)。
- T26_278: 3/2,058 (一時停止・state 保存済み)。

## 主張と根拠

- **新規の数学的主張なし** (両 decide は未完)。T24_277 の「解 0」は
  「ここまで調べた processed arrangements の範囲で 0」が正しい読み。
- 分母 (arrangement_counts.json) は count_arrangements.js の純列挙に
  よる厳密値 (探索ではない)。v4 完走時の arrangements_total (20,111)
  および processed (10,066) との一致が独立検証になる
  (完走時に照合すること)。
- T26_278 の 3 arrangements・T28_279 の進行分は v4 の同一探索仕様
  (較正済み v3 空間) の部分実行で、主張は worklist README の判断規則
  に従い完走時に確定する。

## エピステミック状態

- K_circ(2,7,7) ∈ {23,24} は不変 (T24_277 完走時に確定)。
- K_circ(2,7,8) ∈ {24,25,26}・K_circ(2,7,9) ∈ {25..28}・
  K_circ(2,7,10) ∈ {26..29} は不変。
- 標準 11×11 空盤・19 roots・全 closure class は全時点 UNKNOWN・
  verdict 不消費 (本レーンは無関係)。
- check.py/build.py 未実行 (sandbox に repo checkout なし・慣例開示)。

## ファイル

- `scripts/count_arrangements.js`: 分母計算ツール (新規)
- `output/worklist/arrangement_counts.json`: 分母表 (新規)
- `output/worklist/README.md`: 分母セクション+キュー 3 エントリ+
  判断規則の更新
- `output/worklist/T24_277.state.json`: チャインド state (本ログ時点)
- `output/worklist/T28_279.state.json`: 同上
- `output/worklist/T26_278.state.json`: 同上 (一時停止)
- 永続 workspace: knowledge mount `_dimcirc-worklist-lane/`
  (scripts・catalogs・drivers・logs)

## 次回の実行

1. 両 driver の生存確認 (/proc・log)。死亡時は worklist README の
   再開手順で resume (state は main のものが正)。
2. T24_277 が完走していたら: report (complete:true) を
   T24_277.report.json として保存し、判断規則に従い
   K_circ(2,7,7)=23 または 24 を K1787 側に反映 (新規 K 項目)。
   arrangements_total=20,111・processed=10,066 を arrangement_counts.json
   と照合すること。
3. T28_279 の継続 (または完走時の同様の処理・K_circ(2,7,9) ≤ 27)。
4. state の定期 push (10-15 分ごと・速い領域はもっと頻繁に)。
