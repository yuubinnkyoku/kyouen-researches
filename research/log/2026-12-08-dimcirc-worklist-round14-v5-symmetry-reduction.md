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

## 追記 (2026-12-08 04:40Z): T28_279 v5 driver のキャッシュ構造分析と ETA

`symmetry_orbits.js 7 9 28 --first 200` の全 47 代表元に対し、
decide_2bm_v5.js の cache key `(pattern|cap)` を処理順に再現して
新規/再利用を集計した (cap0 = Uy − minColPairs(n1), cap1 = Uy − minColPairs(n0),
minColPairs は v5 の定義式をそのまま使用・機械集計)。

- **c1 側 (sliceConfigs(p1, cap1)) は 8 distinct キーのみ**:
  `2222222|10` と `x222221 系 7 キー|9`。すべて代表元 1..10 の処理で
  生成済み。**残り 37 代表元の新規 c1 生成は 0 件**。
- **c0 側は 26 distinct キー**: 代表元 1..10 で 4 キー生成済み・
  **残り 37 代表元で新規 22 キー** (c0 パターンは 3 の位置で大半が区別される)。
- **ボトルネックの正体**: pair_checks は代表元 9 で +4,480 (67s 内)・
  代表元 10 で +136 (309s)・代表元 8 (v4 時代) は +16 で 11 分。
  すなわち **pair 位相は軽く (数千 check/分オーダー)、重いのは
  sliceConfigs の cache-miss DFS** (代表元 8 の c1 `1222222|9` が 11 分)。
- **帰結 1 (v6 評価)**: ρz (z 鏡映) による c0 正準化は pair 位相のみを
  半減し生成位相に効かないため、本 driver では期待効果がほぼゼロ。
  v6 案は廃案として記録する (生成 DFS への対称性枝刈りは正準比較が
  全 config 完成後でないと確定しないため実装困難)。
- **帰結 2 (ETA)**: 残りコスト = 新規 c0 キー 22 本の DFS + 37 pair 位相。
  c0 は 3 を含む側で探索空間が小さい (実測 c0=828/1,160)。完了まで
  **~1-2 時間の連続走行**見込み。ただし cache は in-memory のため
  driver 再起動 (環境リセット) ごとに 8 c1 キーの再生成が必要
  (**再起動オーバーヘッド ≈ 15-25 分・内 `1222222|9` が ~11 分**)。
  CACHE_LIMIT_MB=500 (heap 実測 25-28MB) なので途中クリアの恐れは低い。
- **帰結 3 (T26_278 への外挿)**: (2,7,8) T=26 の 1,036 代表元でも
  c1 パターン種類は少数に潰れる見込みで、c1 生成コストは代表元数に
  比例しない。決定レーンの実効コストは「distinct (pattern,cap) キー数」
  で評価すべきという設計則を得た。

## 追記 2 (2026-12-08 04:45Z): orbit_cachekeys.js ツール化と 3 箱への適用

手集計を `scripts/orbit_cachekeys.js` としてツール化した
(`symmetry_orbits.js` を spawn して代表元リストを取得し、
decide_2bm_v5.js の cache key `pattern|cap` を処理順に再現・
新規/再利用を機械集計するもの。minColPairs は v5 定義の正確な複製)。
T28_279 の手集計アーティファクトと rows が完全一致することと
再実行 byte-identical を確認済み。

| box / target | 代表元 | distinct c0 キー | distinct c1 キー | 計 |
|---|---|---|---|---|
| (2,7,9) T=28 | 47 | 26 | 8 | 34 |
| (2,7,8) T=26 | 1,036 | 140 | 123 | 263 |
| (2,7,9) T=27 | 5,346 | 426 | 412 | 838 |

- **T26_278 の見積り**: 1,036 代表元に対し生成呼び出しは
  distinct 263 キーに押さえ込まれる (代表元あたり 0.25 キー)。
  生成コストの実効は代表元数にほぼ比例しない。
- **T=27 census (v4)**: kept 全集合 (10,654) は ρ 像の逆順パターンを
  含むためキーは代表元集合より増える (kept 1,267 vs reps 838)。
  それでも 10,654 呼び出しは 1,267 キーに潰れるため、census 再実行時の
  生成コストもキー数で上界がつく (メモリ内 cache が生きていれば)。
  3 箇所の kept/reps キー比: (2,7,9) T=28 は 58/34・
  (2,7,8) T=26 は 463/263・(2,7,9) T=27 は 1,267/838。
- 成果物: `output/worklist/orbits_cachekeys_2_7_9_T28.json` (差し替え・
  ツール生成版・rows 付き)・`orbits_cachekeys_2_7_8_T26.json`・
  `orbits_cachekeys_2_7_9_T27.json` (ともに `--summary` 版: rows 省略・
  distinct キー一覧付き。rows は公開スクリプトの再実行で決定的に
  再生成可能。フル rows は 167KB/878KB で 64KB 転送上限を超えるため)。

## 追記 3 (2026-12-08 05:02Z): 環境リセット事故と resume・実測タイムライン

- ~04:59Z に環境リセットが発生し v5 driver が死亡。
  **driver279-r14v5.log (arr 9..18 の prog 行) は mount 同期から消失**
  (リセット直前の書込みが同期されなかった。state は無事・
  yielded=17 で保存済み・main にも同一内容を push 済み: 68de0d8f)。
  arr 18 の進行中 work は失われた (resume-safe・やり直し)。
- 05:00:02Z に resume-safe 再起動
  (driver279-r14v5b.log・yielded=17 から・SYM_REDUCE 47 代表元確認)。
- 消失前の実測タイムライン (prog 行より・1 core):
  arr 9: 67s (c0=828)・arr 10: 309s (c0=1160)・arr 11: 95s (c0=2312)・
  arr 12: 154s (c0=3154)・arr 13: 107s (c0=2182)・arr 14: 130s (c0=1646)・
  arr 15: 73s (c0=12)・arr 16: 198s (c0=12)・arr 17: 205s (c0=12)・
  arr 18: 372s+ (c0=12・pair 位相でリセットにより中断)。
  c0=12 の "2322222 系" (3 が slice 0 の行 1・1 が slice 1 側) は
  c0list 生成が 200-400s/代表元と重い (出力 12 config までの
  枝刈り DFS が広い: 3 行 C(9,3)=84 × 2 行 C(9,2)=36 の 6 重積)。18/47 完了時点で 0 解。

## 追記 4 (2026-12-08 05:33Z): K_circ(2,7,9) ≥ 26/27 の安価ルートは完全陰性

事前予測「K=27」の検証に必要な下界サイド (T=27 witness) への
安価な到達ルートを 3 つ完全に検査した (すべて有限完全探索・
ヒューリスティックは greedy のみ):

1. **(2,6,9) 25 点 decide witness [K1786] の埋め込み + k 点追加**:
   B(2,6,9) ⊂ B(2,7,9) (id = x+2(y+b*z) を y,z 保存で写像)。
   結果: **addable_points = 0 (極大)**。k=1,2 はもちろん全 k≥1 の
   拡張が完全陰性 (extend_any.js の step-1 により自明)。
   埋め込み自体は safe (safeFull 検証済み) で K ≥ 25 の独立下界。
2. **(2,6,8) 23 点 decide witness [K1786] の埋め込み + k 点追加**:
   同様に **addable_points = 0 (極大)**・全 k≥1 陰性。
   - 構造観察: 出版 decide witness は sub-box で K+1 不能により
     極大だが、**super-box (2,7,9) 内でも極大** (126 点中 103 点の
     すべてが禁止 quad の第3点として衝突)。round10 の greedy
     極大性補題とは別メカニズムの強い飽和。
3. **greedy T2 1M restarts (seed 20261208・warm start は出版
   greedy_2_7_9_27.json の 25 点・iterated seed bias)**:
   **best = 25・target 27 未到達** (wall 1,620s・~50% core)。
   出版 T1 400k restarts (seed 777・best 25) と合わせ
   **計 1.4M restarts で 25 を超えない**。

**結論**: K_circ(2,7,9) ≥ 26 の witness は greedy 簡単には見つからず・
出版 witness からの拡張も閉じている。下界 26/27 を確定する残ルートは
**T=27 decide (v5・5,346 代表元・838 キー) の early-stop witness 探索**
のみ (長期レーン級)。T28_279 完走 (≤27) との組み合わせで
K ∈ {25,26,27} から順に絞る。greedy 陰性は K≤25 の証拠ではない
(ヒューリスティックの失敗は上界を与えない)。

成果物: `output/worklist/extend_2_7_9_from_2_6_9_report.json`・
`extend_2_7_9_from_2_6_8_report.json`・`base_2_7_9_from_2_6_9_25.json`・
`base_2_7_9_from_2_6_8_23.json`・`warm_2_7_9_25.json`・
`greedy_2_7_9_T27_t2.json` (scripts extend_any.js・greedy_2bm_T2.js は
round10 で出版済み・同一実装を使用)。

## 追記 5 (2026-12-08 05:40Z): round15 の T=27 witness 発見を受けた下界確定と補完分析

並走 round15 セッション (同一 sandbox・別会話) が追記 4 の直後に精度化
ステップ 2 を実行し、下界が確定した。本追記はその補完分析と運用記録。

1. **round15 の成果 (commit 57e89eaa・詳細は worklist README round15 節)**:
   T27_279w (v5 SYM_REDUCE・5,346 代表元・838 distinct キー) を 04:56Z に
   起動し、**arrangement 1 (type 22222222222221) で 2 witness を発見**
   (05:18Z・pair_checks 827,464)。ともに 27 点・catalog-free Fraction
   検査で C(27,4)=17,550 組 0 違反。**K_circ(2,7,9) ≥ 27**・
   区間は **{27, 28}** に縮小。追記 4 「下界 26/27 の残ルートは T=27
   decide の early-stop witness 探索のみ」の予測どおり、witness は
   greedy でも埋め込みでもなく decide レーンから発見された
   (greedy 1.4M restarts が 25 どまりだったことと整合)。
2. **本セッションの補完分析 3 点 (すべて機械検証・成果物付き)**:
   a. **両 27 点 witness は B(2,7,9) 内で極大** (extend_any.js step-1・
      addable_points=0・よって全 k≥1 拡張が完全陰性)。
      28 点 witness への拡張ルートも閉じ、K の確定は T28_279 完走が
      最短ルート。K=27 なら 27 点安全集合はすべて自動的に極大なので
      整合 (極大性は K=27 の証拠ではない・K=28 を否定しない)。
      追記 4 の構造観察 (decide witness は super-box でも極大) の
      T=27 側での追認にもなった。
   b. **arrangement 1 の 2 解は単一 rhoz 軌道**: witness-02 =
      rhoz(witness-01) ((x,y,z)→(x,y,8−z)・id = x+2(y+7z)・
      w01∩w02 = 4 点)。rhoz は (2,7,9) カタログ不変
      (catalog_isometry_check) かつ各 arrangement を点ごとに保つ
      (slice は (x,y) 添字の z 直線・slice サイズは rhoz で不変) ので、
      解は arrangement 内で rhoz 対をなす。「2 sols」は実質 1 個の
      本質的 witness。v6 分析 (rhoz は pair 位相のみに作用) と整合。
   c. **独立再検証 (第 2 セッション)**: witness_check.py
      (catalog-free Fraction・JS 非依存) を再実行し、両 witness
      17,550 組 0 違反を再現 (round15 の wcheck_2_7_9_27.json と一致)。
3. **T28_279 進捗**: 21/47 代表元完了・0 解 (arr 19-21 は c0=12 の
   重い代表元で 575-787s/本・1 core)。残り 26 代表元・完走まで複数
   セッション規模。0 解完走なら **K_circ(2,7,9) = 27 確定**
   (事前予測「K=27 = 予算 28 − 1」的中・下界は既に確定済み)。
   28 点 witness が見つかれば K=28 (予算等号・予測否定)。
4. **T26_278 driver 死亡**: round15 が 05:22Z に起動した driver は
   ~05:32Z までに死亡 (原因未特定・state は yielded=8/1,036・0 解で
   安全保存済み)。本セッションでは再起動しない (1 core 集中規則・
   T28_279 を優先)。次回実行での resume 判断に委ねる。
5. **運用記録**: round15 の 04:54Z driver と本セッションの 05:00:02Z
   driver が 05:00-05:26Z に二重稼働し、arrangement 18-20 をそれぞれ
   独立に処理した (両者とも 0 解・意味論的無害・CPU 浪費。state は
   最終書込み勝ちで現在も単調)。現存 driver は本セッション起動の
   1 本のみ (cmdline の FLUSH_FILE で識別・round15 の launch279 には
   FLUSH_FILE がない)。**毎時並走の同一 sandbox では driver 起動前に
   /proc 走査で既存 driver を確認すべき** (教訓・README 再開手順に
   汎化可能)。

成果物 (追記 4 の 6 ファイルに加え):
`output/worklist/extend_2_7_9_from_27w01_report.json`・
`extend_2_7_9_from_27w02_report.json` (極大性・完全 step-1 検査)・
`witness_orbit_2_7_9_27.json` (rhoz 軌道の機械検証レコード)。

## 追記 6 (2026-12-08 05:42Z): 追記 5 の訂正 — T26_278 driver は生存 (並走 sandbox・/proc 非可視)

追記 5 の 2 点を訂正する (観測更新・誠実記録)。

1. **「T26_278 driver 死亡」は誤り**。T26_278.state.json は
   yielded 8 (05:32:07Z) → 11 (05:36:56Z) と継続進行中。
   round15 セッションは**別 sandbox** で動いており、sandbox の /proc
   は並走 sandbox のプロセスを見られない (n11 レーンの既知 lesson
   「Sandbox /proc cannot see parallel-session drivers」と同一)。
   本セッションの /proc 走査で見えないからといって死亡判定はできない。
   **driver 生存判定は state の saved_at が進んでいるか (15s+ 更新) で
   行うべき** (ファイルは共有・proc は sandbox 局所)。
2. **「T28 の二重稼働」の検証も訂正**: T28_279 の state 書込みは
   yielded 19 (05:26:10Z) → 20 (05:35:44Z) と単調で、保存間隔も
   本セッション driver 単独の arrangement 完了周期と整合する。
   少なくとも 05:26Z 以降に T28 への第二の書き手はいない。
   round15 の 04:54Z driver は (おそらく r15 sandbox のリセットで)
   05:00Z 前後に死亡し、現存する T28 driver は本セッションの
   05:00:02Z 起動の 1 本のみ、とが最も整合する。05:00-05:26Z に
   二重稼働があったかは state から確定できない (各 driver が
   in-memory カウンタを持つため書込みが交错すれば yielded が
   振動するはずだが、観測した範囲では振動なし)。
3. **運用規則の更新 (次回以降)**: 並走セッションとファイルを共有する
   ため、(a) driver 起動前は /proc に加えて**対象 state の saved_at
   が 15 秒以上停滞していること**を確認する (停滞していない=誰かが
   稼働中=起動禁止)。(b) 死亡判定を /proc 非可視だけで下さない。
   (c) 1 セッション 1 driver・driver 1 本につき 1 state への書き込み
   (並走が別 target の driver を持つのは可・T28 と T278 の並走は
   CPU 競合するが sandbox 単位の cgroup なので本 sandbox の
   T28 driver は r15 sandbox の T278 driver と相互に減速しない
   可能性が高い・要実測)。

本訂正で追記 5 の 4. (T26_278 死亡) と 5. の一部 (二重稼働の
確定記述) を撤回する。T26_278 は round15 セッションが所有・稼働中
(05:36:56Z 時点 11/1,036・0 解)・本セッションは触らない。

## 追記 7 (2026-12-08 05:50Z): K_circ(2,7,10) ≥ 28 — T=27 witness の 1 点拡張で 28 点 witness 発見・区間 {26..29} → {28,29}

追記 5 の極大性検査 (super-box 内 addable) を (2,7,9) の外の
super-box にも適用したところ、**陽性結果**を得た。

1. **B(2,7,9) ⊂ B(2,7,10) (b 同・m 9→10・id 保存)**。r15 の 27 点
   witness-01 を (2,7,10) に埋め込み、extend_any.js で完全 k=1 検査:
   **addable_points = 1 (点 139 = (x,y,z)=(1,6,9)・新 z=9 層)**。
   よって 28 点 witness が存在:
   `output/witness_2_7_10_28.json` (27 点 + 139)。
   - 検証 2 方法: (a) extend_any.js 内 safeFull (カタログ 56,225 quad
     全走査・出版カタログと K1787 一致済み)・(b) witness_check.py
     (catalog-free Fraction・C(28,4)=20,475 組 0 違反・safe)。
     `wcheck_2_7_10_28.json`。
   - 139 は唯一の addable 点なので **28 点 witness 自身は (2,7,10) 内で
     極大** (k≥2 の DFS も C(1,2)=0 で自明的に空・完全探索)。
   - w2 (rhoz 像) からの拡張は rhoz(139)=(1,6,0)=13 で同型 (非独立)。
2. **帰結**: **K_circ(2,7,10) ≥ 28** (従来の下界 26 [round10 greedy]
   から +2・埋め込み単体でも ≥27 を経て)。予算定理上界 29 [K1755] と
   合わせて **K_circ(2,7,10) ∈ {28, 29}** (従来 {26..29} [K1788])。
   - T=29 decide (長期格下げ中・280 代表元) 完走時: 0 解なら
     **K=28 (m=b+3 予算等号予測の b=7 での反例)**・解ありなら K=29
     (予算等号・修正予想の b=7 1点目)。T=28 decide は不要になった
     (28 点 witness が既に存在するため上界 28 は不正確になる)。
   - 修正予想 (m≥b+3 は等号) への含意: b=5 は (2,5,10)=23 で等号確認
     済み [K1840]。b=7 セルは {28,29} に縮小・決着は T=29 0解/解の
     いずれかで付く。
3. **対照実験 (2,6,10)**: B(2,6,9) ⊂ B(2,6,10)。K_circ(2,6,9)=25
   decide witness [K1786] を (2,6,10) に埋め込み (id 保存・b=6 同士・
   逆埋め込み写像で復元した元 witness を witness_check.py で
   C(25,4)=12,650 組 0 違反で確認済み)、完全 k=1 検査:
   **addable_points = 0 (極大)**。K_circ(2,6,10) ∈ {25,26} は不変
   (budget 26・T=26 decide は長期格下げ中)。
   - 構造観察の更新: decide witness の極大性は super-box でも成り立つ
     場合 ((2,6,9)→(2,6,10)・(2,6,9)→(2,7,9)・(2,7,9) 27 点→(2,7,9)
     内) と成り立たない場合 ((2,7,9) 27 点→(2,7,10)・新 z 層の点が
     1 つだけ addable) がある。**極大性は box の組で決まり、
     「元の box で極大なら super-box でも極大」は偽** (反例:
     w1 は B(2,7,9) で極大だが B(2,7,10) では 1 点拡張可能)。
     round10 の greedy 極大性補題 (構成上の極大) とは別メカニズム。
4. 成果物: `output/worklist/extend_2_7_10_from_27w01_report.json`・
   `base_2_7_10_from_27w01.json`・`output/witness_2_7_10_28.json`・
   `output/wcheck_2_7_10_28.json`・`output/worklist/
   extend_2_6_10_from_2_6_9_25_report.json`・`base_2_6_10_from_2_6_9_25.json`。
