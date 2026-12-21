# round35: K_circ(2,7,18) = 37 決定 (K1897) — 37点 witness 発見・予算等号・warm start が決め手

- 日付: 2026-12-08
- レーン: dimcirc 高速レーン (round35)
- 成果: K1897 (result・proved・decided)・witness 5本 (本体 + transpose + cross-b ×3)・
  wcheck 1本・scan_addable 1本・sa_battery 1本・warm start 1本・近miss 1本・
  修復レポート 1本・新ツール 3本 (any3・repair_nearmiss・make_warm37)・本 log
- エピステミック状態: 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
  check.py/build.py 未実行 (sandbox に repo checkout なし・慣例開示)。

## §1 セル選定

b=7 列 m=18 は {36,37} で本レーン (round32 以来) が所有。m=15..17 が予算等号
(34/35/36)・m=19..22 が cap−1 予想の中で、m=18 は予算等号 (K = 37 = m+3b−2)
と cap−1 (K = 36) の境界セル。T=37 (= cap) の witness が見つかれば即決定。

## §2 経緯

1. **cold 不発の継続確認**: round32 歴史陰性 (s12345 best=1・s777 best=2・
   s31337 best=2) に加え、r35 で s121212 を 8M iteration (約 20.6 分) 実行 →
   best=1 不発。s424242/s8888 も起動したが、決定後打ち切り (flush なし・
   sa_battery JSON に開示)。
2. **warm start 構成 (make_warm37_2718.js)**: m=17 予算等号 36点 witness
   (s121212・K1876) を B(2,7,18) に id 保存埋め込み + 1点追加。K1755 必要条件
   (行サイズ ≤ 3・Sum2 distinct ≤ U=33) を満たす候補は唯一 (row 10・z=17)。
   得られた 37点状態は 1 違反 quad (SA 初期状態・safe ではない)。
3. **近miss 修復ルートの準備**: anneal_2bm_any3.js (any2 + NEARMISS_FILE
   harvest・真 witness の FLUSH_FILE 挙動と軌道は any2 と同一) と
   repair_nearmiss.js (近miss の k≤2 除去+追加完全修復探索) を作成。
4. **発見**: warm start + seed 31337・iter 3,405,348 (wall 約 9.3 分) で
   37点 witness を発見。s777 (1.5M + 0.5M rerun) は best=1 不発だったが
   同じ warm start から到達。
5. **三重検査 PASS**: catalog-free Fraction (C(37,4) = 66,045 組・0 違反)・
   catalog 交差 (cat_2_7_18.json = 252点・272,245 quads・contained=0)・
   構造 (プロファイル (9,5,0)・Sum2 32 distinct・max 33 = 2m−3)。
   出版前に wcheck27.py を再実行し同一結果を再現。
6. **極大性**: scan_addable.js k=1 完全検査 → pool=1 maximal=1・addable=0。
7. **近miss 修復 (陰性)**: warm s777 の近miss (violated=2・V=8点) に
   repair_nearmiss.js → k≤2 スコープで 368,080 candidates 完全探索・不発。
   出版前の再生成でも tried=368,080 で一致。
8. **派生 witness**: transpose (K1858) で (2,18,7) = 37・cross-b 埋め込み
   (K1857) で (2,8,18)/(2,9,18)/(2,10,18) ≥ 37。各 66,045 quads
   catalog-free 検査 safe。

## §3 結果

- **K_circ(2,7,18) = 37 (決定)**。cap = min(18+19, 42) = 37 [K1755] と
  witness 37 が一致 → 予算等号。
- b=7 列の予算等号レジーム (K = m+3b−2) は **m=15..18 で確定**。
  cap−1 レジームへの遷移点は m=19 (m=19 が 37 なら確定)。
- (2,18,7) = 37 (K1858 等式により決定)。
- (2,8,18) ∈ {37..40}・(2,9,18) ∈ {37..43}・(2,10,18) ∈ {37..46}。

## §4 インフラ事故の開示 (r35 session)

- **二重起動**: laneA のバックグラウンド起動で `cmd1 && cmd2 & cmd3 &` 形式が
  & で分割され cd が効かず、意図せず 2 プロセス起動。kill で解決。
  以降 `setsid nohup sh -c '...' &` の単一コマンド形式に統一。
- **page-fault hang**: /proc/PID/stack が folio_wait_bit_common を示す
  プロセスは実質停止。kill 推奨 (本 round で 3 プロセス)。
- **any3 のバグ 2件 (修正済み・影響なし)**: (a) コメント内挿入による括弧
  不均衡 → 構文エラーで即発覚・修正。(b) 最終 flush が best 状態でない
  現状態を NEARMISS_FILE に上書きする競合 → `violated === best` ガードを
  追加。いずれも真 witness の FLUSH_FILE 経路には無影響 (発見 witness は
  any2 と同一の経路で flush)。
- **kill パターンの自殺事故**: `for /proc/*; case *1003*) kill` が自分自身の
  cmdline にもマッチし実行ブロックごと kill される事故 2 回。以降 kill
  パターンに自分のコマンド文字列を含めない運用に。
- stderr リダイレクトのバッファリングで prog 行が遅れる件は既知
  (utime と .done marker と最終 stdout JSON で監視)。

## §5 方法論メモ (ヒューリスティック・単一セルの観察)

- **warm start from adjacent-cell witness**: cold 5 seed (最多 8M) が
  best=1..2 不発のセルで、隣接セル (m=17) の予算等号 witness + 1点の
  warm start から 3.4M iter で発見。K1755 必要条件で候補が 1 つに絞れる
  場合は特に安価。m=19..22 (cap−1 予想) の T=cap ハントにも同じ構成が
  適用可能 (m=18 witness + 1点 → T=38 for m=19 など)。
- **近miss 修復**: violated=2 の近miss は k≤2 編修では witness に届かな
  かった。修復ルートは (2,8,13) T=35 など未解決セルで継続検討。

## §6 出版手順

- push 前に最新 main 再取得 (list_commits)・K1897 空き確認 (K1897..K1900
  全部空きを確認済み)。
- r34c (7b4f01dd) の出版パターンに倣う: K item + log + worklist 一式の
  単一コミット。worklist README は r34c と同様更新なし (42,630 字切り詰め
  事故の再発防止・r33b は更新したが r34c 以降は見送り)。
- content は sandbox 内で file_system.read_file (各ファイル 42,630 字未満)
  で構成。
- fetch-back で全ファイル照合予定。

## §7 次の候補

- (2,8,13) T=35 (= cap・予算等号): warm s1 8M best=5・s2 8M best=5 陰性、
  s3 実行中。witness が見つかれば K_circ(2,8,13) = 35 決定。
- m=19 の T=38 ハント (cap−1 予想の反証/傍証) は長期レーン向き。
- b=7 列 m=23 (cap = 42 = 6b で初の 6b レジーム) は並走が着手している
  可能性あり、push 前に要確認。
