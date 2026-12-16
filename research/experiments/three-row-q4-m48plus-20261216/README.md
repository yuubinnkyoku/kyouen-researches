# 3×m・q=4 m=48 掃引（列挙閉包・2語エンジン単独）— 2026-12-16 fast lane

単一オーナー宣言: research/log/2026-12-13-three-row-q4-m32plus-takeover-0625z.md（commit 61e64f14・
0625z fast lane・m≥32 掃引レーンの継続実行）。本キットは不確定幅のうち m=48 を完了する。
意味論は K1183 と同一: P(m) ⟺ 3×m の全極大安全配置がちょうど 9 石（= 満容量 (3,3,3)）。

## orphan reclaim の開示（b13 precedent・m=46 reclaim 141255d9 に続く同一セッション第2 reclaim）

- m=48 の先行claim: research/log/2026-12-16-three-row-q4-m48-claim-0358z.md
  （commit 2d3c2a1e・2026-12-16T04:01:17Z・0358z セッション・claim-before-measure）。
- reclaim claim: research/log/2026-12-16-three-row-q4-m48-reclaim-claim-0615z.md
  （commit af45d36a・**2026-12-16T06:48:12Z**・claim-before-measure・測定開始 06:48:17Z
  より先行）。
- **訂正開示**: claim 文書には「沈黙 3時間06分（07:07Z 前後）」と記載したが、これは
  実時計を約20分過大に読んだ値であり、実際の claim commit は 06:48:12Z・先行claim
  （04:01:17Z）からの沈黙は **2時間47分** であった。いずれにしても同レーンの
  claim→出版実績（すべて1時間未満・m=46 reclaim は約26分）の2.5倍超であり
  orphan 判定の根拠は不変だが、表記の誤りを本 README で訂正して開示する。
- m=47 は 0621z が orphan reclaim claim 済み（ac94178d・06:24:55Z）のため対象外。
  m=49（843d615b・04:04:22Z）も沈黙しているが本キットは m=48 のみを対象とする。
- 元claimセッション（0358z）が出版した場合は独立再現（2実行一致・m=40 precedent）
  として位置づける規約を claim 文書に明記済み。本キット出版時点で 0358z の出版なし。

## 主張

**P(48) established (witness-free)**: 3×48・q=4 に行欠損かつ極大な安全配置は存在しない。
P(24..46)+P(50)+P(51) に P(48) を加え、P(24..46)+P(48)+P(50)+P(51) 確定
（m=47 は 0621z が reclaim claim 済み・出版待ちのため 46..48 の連続性は m=47 出版で確定）。
不確定幅は 47..49・52..68（47..49 と 52..54 は並走 claim 済み・出版待ち）。

- family 9/9 zero: Y∈{0,1,2} × 8チャンク（ia 分割 8×2162・C(48,3)=17296）。
  各 (m,Y) configs 総和 299,151,616 = C(48,3)² = 17296²、safe 262,521,064
  （Y∈{0,1,2} とも同一計数・行鏡映対称性と整合）、a0/a1/a2 全 0。
  **deep 計数は Y0/Y1/Y2 すべて 0**（m=46 の Y1=80 残存は m=48 では消滅）。
  分割 exactly-once 完全性は agg_m33plus.py が機械検査（agg_48.json
  partition_completeness=true）。
- fast 13/13 zero: (3,a,b) 置換 12 + (2,2,2) の circle-class 列挙が全 count 0
  （dx48_x.jsonl・13行・profiles13.txt と同一順序で1プロファイル1行・機械検査）。
  m≥33 は 2語エンジン（dx34x.js）単独（pinned 32bit 版は行マスク 31 セル上限のため
  原理的に実行不能）。
- lemma 41/41 killed: crossing-supply 補題 D(m) > 2·nDef·C(k,3) の算術キル
  （closure_check_48.jsonl・verdict closed・lemma_not_killed 0）。

## 治具（m50plus/m46plus 出版版と byte-identical・sha256 は MANIFEST で pin）

- wsearch34x.js / dx34x.js / sat.js / closure_check.py / profiles13.txt / driver_gen.sh /
  agg_m33plus.py: m50plus 出版版（sha256 照合済み・本セッションで GitHub から再取得）
  と同一。agg_m33plus.py は引数 48 でそのまま動作した。
- driver 内蔵の agg_m32plus.py 呼び出しはキット構成外のためエラー行として
  driver_48.log に記録された（無害・参考情報。最終判定は agg_m33plus.py 48 のみで
  同一出力を driver_48.log 末尾に追記）。

## 実行上の開示（環境リセットによる再掃引・driver 単独完走・setsid）

- **本掃引は2回の実行で構成**: 第1実行（06:48:17Z 起動）は family 24チャンク完了・
  fast 12/13 プロファイル完了（(2,2,2) のみ残り）の 07:18Z に Koyeb リモートコマンド
  失敗による環境リセットでワークディレクトリ・実行中プロセスとも消失した
  （m36plus/m45plus/0540z セッションと同一の障害）。
- **第2実行（正本）**: 治具を sha256 検証済みローカルコピーから再構築し、較正を
  やり直し（selftest m=8 defTotal 11,542・fastMismatch 0・m=23 陽性対照 witness 石集合
  published 完全一致〔ms=31,381 は計時値のみの環境差〕）、driver を再起動した
  （07:20:44Z・resumable だが第1実行の出力は全喪失のため全チャンク再実行）。
  family 07:20:44Z-07:21:54Z 完了（約70秒）・fast は driver 内蔵ループ単独完走。
  両実行の family 計数は一致（決定論的・第1実行の Y=2 末尾チャンク
  configs 37,393,952 = 2162×17296・safe 33,971,709 は第2実行と同一）。
- 本環境では bash 呼び出しの終了時にバックグラウンドプロセスがプロセスグループごと
  kill されるため、driver は setsid で新規セッション/プロセスグループを切って起動した
  （標準形）。較正をバックグラウンドチェーン内で実行すると同じ制約でkillされる
  ため、較正は必ず foreground の bash 呼び出しで実行すること（本セッションで再確認）。
- **最終判定**: agg_m33plus.py 48 の verdict（agg_48.json・partition_completeness=true・
  closure_closed=true・verdict WITNESS-FREE）。driver_48.log 末尾に追記。
- exactly-once（fast 13行・profiles13.txt と同一順序・全行 m=48・count=0・mode=fast・
  family 24チャンクの ia タイリングと configs 総和 3×17296²）は独立の Python
  機械検査で確認済み。

## 較正（同一セッション内で実施・出版値との一致）

- dx34x selftest m=8: defTotal 11,542・fastMismatch 0（出版値一致）。
- wsearch34x m=23 Y=0 陽性対照: configs 3,136,441・safe 2,352,504・deep 2,352,504・
  a2=2・witness 石集合 2件が published control（m50plus キット output/calx_m23_Y0.out）
  と完全一致（output/calx_m23_Y0.out・ms 31,381 は計時値のみの環境差）。
- エンジンは sha256 一致により m≤32 較正系譜と m=33..51 出版（同一治具）を継承。

## 実行記録（output/driver_48.log）

- driver_gen.sh 48 8（resumable・setsid 起動・family 24チャンク・fast 13プロファイル
  内蔵ループ完走・closure・agg_m32plus エラー行（構成外ファイル）・agg_m33plus 48
  最終 verdict 追記）。
- **実行時間の観察**: family は約70秒（各 (m,Y) ms 総和 40,483/39,173/41,655）。
  engine の deep 計数は Y0/Y1/Y2 すべて 0（m=45: 108/84 → m=46: 0/80/0 →
  m=48: 0/0/0 → m=50: 0 → m=51: 0。m=46 の Y1 残存 80 は m=48 で消滅・
  m=47 は並走掃引待ち）。fast は重量3プロファイルが 470,691-478,774ms と
  m=46（約349,000）から約1.35倍（幅あたり約1.18倍の指数則と整合）し
  **300 秒上限を超過**（driver 内蔵ループ＋setsid で完走。残り10プロファイルは
  (2,2,2) が 104,391・他は ms≤38,612）。
- **m=48 は単一実行（第2実行）での確定**（第1実行は fast 12/13 で中断・
  family 計数は一致も最終判定には不使用。本幅に並走交叉検証なし）。

## 範囲と限界

- witness-free 判定は列挙閉包（family 構造完全探索 + fast circle-class 列挙 + lemma 算術キル）
  による有限機械証明であって、witness が無いため台帳検査方式（K1183 の解釈規約と同一）。
- m≥33 の fast は 2語エンジン単独（pinned 原理的に実行不能）。較正系譜（m≤32 で pinned と
  非零カウント含め完全一致）により信頼性を担保する旨を agg_m33plus.py と本 README で開示。
- P は単調でないため、P(48) は未掃引幅 47..49・52..68 での witness 復活を否定しない
  （K1183 と同一の注意）。47..49 と 52..54 は並走が claim 済みであり本キットは一切主張しない。
- なお M_{3,4}=24 は K0351（proved）で先行確定済みであり、本レーンの掃引は
  K1203 の位置づけによれば先行証明に対する独立検証である。
- 11×11 空盤・標準盤の勝敗には無関係（固定幅 w=3 レーン）。verdicts 不消約。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。

Generated by Mistral Vibe.
