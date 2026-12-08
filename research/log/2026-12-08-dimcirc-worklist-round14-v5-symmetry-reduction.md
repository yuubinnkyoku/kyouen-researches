# 2026-12-08 dimcirc worklist round14: v5 対称性削減 (V4 等長変換軌道) — T28_279 が 47 代表元で決定可能・(2,7,10) T=29 は長期格下げ

高速レーン実行 (round13 の直接継続・04:00Z 開始)。主成果 2 件 (対称性削減レーマ+ツール・
重いセルの実測格下げ) と T28_279 の進捗 (+1 arrangement・v5 移行)。

## 経緯 (発見順)

(本ラウンドの知識単位は K1842 に集約。)

1. 最新 main・AGENTS.md・worklist README・state を確認。前ラウンド (r13・03:04Z)
   は K_circ(2,5,10)=23 決定済み。キュー首位 T28_279 は 7/92・main の state は
   6/92 (ローカルが 1 進んでいた・r13 セッションの driver279-r13 が 03:06Z に
   再開して arrangement 8 を完了したが push 前に環境死・state はローカルにのみ
   残存していた形。今回 8 番目を自セッションで再び完了させたので実質無害)。
2. **(2,7,10) T=29 を試験**: m=b+3 等号セル (修正予想では解あり期待) として
   v4 を起動 (04:04Z)。catalog は box_catalog.js で再生成 (n=140・quads=56,225・
   K1787 出版値と一致)。**arrangement 1 (type 32222222222222・p0=[3,2,2,2,2,2,2]・
   cap0=7) の sliceConfigs 単独が 550s CPU で未完** (prog line 未到達・
   (2,6,10) T=26 の arrangement 1 が c0=3,470 で 104s に到達したのと比較にならない)。
   553 kept (280 代表元) × 時間規模 = 月単位と判定して 04:12Z に停止・
   **長期レーンに格下げ** (state なし・1 arrangement も完了せず損失なし)。
3. **T28_279 の対称性に気づいた**: 92 kept arrangement のうち型 "32222222222221"
   の 91 個は 3 の行と 1 の行の位置 (i,j) で決まり、箱の等長変換群
   G = <x 反転 sigma, y 鏡映 rho> (V4) が arrangement 空間を保つ。解数は
   軌道上で一定。v4 の kept 集合 (sigma 対の標準化) では各 G 軌道の kept 成員は
   ちょうど 2 (自己対称軌道は 1)。よって**代表元のみで 0 解決定が可能**。
4. **symmetry_orbits.js** (v4 の arrangements() と kept 判定の正確な複製) で
   軌道構造を純列挙: (2,7,9) T=28 は **92 kept → 47 代表元** (固定 2: all-2s 型
   と (3,10)/(10,3) 型・対 45)。先頭 8 yield はすべて代表元 (既処理分に冗長なし)。
   主要ターゲット全部の代表元も確定 (T26_278: 1,036・(2,7,8) T25: 23,704・
   (2,7,9) T27: 5,346・(2,7,10) T29: 280・(2,6,10) T26: 516・(2,6,6) T20: 1,686・
   (2,5,10) T23: 350)。
5. **catalog_isometry_check.js**: (2,7,9) 42,279 quads・(2,7,10) 56,225・
   (2,6,6) 8,596 が sigma/rho/sigma.rho/rhoz のすべてで不変 (0 欠損・0 余分・
   全単射・fail-closed)。
6. **decide_2bm_v5.js**: v4 に SYM_REDUCE=1 (既定 OFF) を追加。主ループ前に
   kept ベクトル→yield 番号写像を純再列挙で構築し、各 kept arrangement の
   軌道 kept 成員の最小 yield を代表元とする。代表元でない kept arrangement を
   スキップ (symmetry_skipped カウンタ・state 互換)。SYM_REDUCE 未設定なら
   v4 と挙動が同一。
7. **較正 (2,6,6) T=20** (出版 v3 レポート 8 解・全カウンタ既知):
   (a) v5 SYM なし完走 → 出版値と全カウンタ・解数・by_type 完全一致
   (6699/3357/485874/407944/453912・8 解)。
   (b) v5 SYM_REDUCE=1 完走 → kept=3357・代表元 1686 (symmetry_orbits.js と
   一致)・processed=1686・skipped=1671・**代表元側 4 解**。
   (c) **verify_sym_calibration.js 交叉検証 ALL PASS**: v4 全 8 witness =
   v5 の 4 witness + その鏡映像 4 の完全一致 (V1: v5⊆v4・V2: h(w)∈v4・
   V3: 完全被覆・V4: arrangement すべて kept)。初回の検証器は σ像 (非 kept
   arrangement 側・ドライバが元々列挙しない) まで v4 集合に含め誤検出した
   ので、正しい構造 (v4 = v5 ∪ h(v5)、h は軌道のもう一方の kept
   arrangement へ写す鏡映) に修正して全 PASS。
8. **T28_279 driver を v5 に移行**: v4 driver が arrangement 8 を完了した直後
   (04:23:56Z・state yielded=8) に v4 を終了し、SYM_REDUCE=1 の v5 を再開
   (04:24:22Z・"SYM_REDUCE: kept=92 orbit_representatives=47" 確認)。
   以後は代表元のみを走る (残り 39 代表元)。

## 運用記録 (正直 log)

- 初回 driver 起動 (T29_2710) で `cd && setsid ... &` の & パース罠 (既知の
  教訓) を踏んで bash の cwd が /home/user のままになり、2 起動目で二重
  driver になった。/proc 走査で検出して片方を kill (state 未保存で測定損失
  なし)。起動は `sh -c 'cd ... && ...'` で包むのが正 (教訓どおり)。
- この box は cgroup cpu.max 100000/100000 (1 core)・memory 1GB。較正実行
  (v4/v5 の (2,6,6) 走行 2 本+FLUSH 再走 2 本) は T28_279 driver と並走した
  ため wall が 2-2.5 倍 (128s/67s)。実 CPU 時間の較正値は出版値の比と整合。
- ps コマンドはこの環境にない。プロセス生存確認は /proc/<pid>/cmdline 走査。

## 実測データ (将来の見積り用)

- (2,7,10) T=29 arrangement 1: sliceConfigs([3,2,2,2,2,2,2], cap=7) 単独で
  550s CPU 未完 (c0 未確定・prog line 未到達)。(2,6,10) T=26 arrangement 1
  (c0=3,470) が 104s で prog 到達したのと比較して 5 倍以上重く、pair check
  本体がまだ先。280 代表元でも月規模。
- T28_279 arrangement 8 (代表元・type 32222222222212): 04:12:49-04:23:56Z
  (約 11 分・CPU 競合あり・pair_checks 増分 16)。c0=20。
- v5 の pre-pass (kept 写像構築) は T28_279 (183 yields) で 11ms・
  T25_278 (94,640 yields) 規模でも純列挙なので無視できる見込み。

## 解釈境界

- 等長変換補題 (円・直線の保存・解数の軌道一定性) は全称。カタログ不変性の
  機械検証は (2,7,9)/(2,7,10)/(2,6,6) の 3 箱で実施済み。他のカタログで
  v5 を使う際は catalog_isometry_check.js を必ず実行する (protocol 化)。
- v5 SYM_REDUCE は解の「存在」決定のみに正当化される。census (全解計数) には
  使えない (スキップした成員の解数が失われるため)。
- 削減値 (47/1036/...) は純列挙による有限確定値。arrangement ごとの重さが
  一様でないため実時間の半減は保証しない (代表元の重さの分布次第)。
- (2,7,10) T=29 の格下げは 1 arrangement 未満の観測に基づく判断で、
  完走可能性の否定ではない (長期レーンでの継続を妨げない)。
- 標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
  全 closure class は全時点 UNKNOWN・verdict 不消費・check.py/build.py は
  未実行 (sandbox に repo checkout なし・SCHEMA/VOCABULARY 手動準拠・
  慣例開示)。

## 次回レジューム

1. T28_279 を v5 (SYM_REDUCE=1) で継続 (残り ~39 代表元・state resume)。
   完走時 0 解なら K_circ(2,7,9) ≤ 27 (report の symmetry_reduce フィールド
   で代表元走行を明示)。
2. T26_278 に移行する場合も v5 (1,036 代表元)。
3. census (T23_2510) を続ける場合は v4 のまま (対称性削減不可)。
