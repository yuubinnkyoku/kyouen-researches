# 3×m・q=4 m=49 掃引（列挙閉包・2語エンジン単独）— 2026-12-16 fast lane（0738z・orphan reclaim）

単一オーナー宣言: research/log/2026-12-13-three-row-q4-m32plus-takeover-0625z.md（commit 61e64f14・
0625z fast lane・m≥32 掃引レーンの継続実行）。本キットは m46plus〜m51plus キットの残課題
「不確定幅 47..49・52..68」のうち **m=49 を orphan reclaim として完了する**。意味論は K1183 と同一:
P(m) ⟺ 3×m の全極大安全配置がちょうど 9 石（= 満容量 (3,3,3)）。
先行claim: research/log/2026-12-16-three-row-q4-m49-claim-0358z.md（commit 843d615b・04:04:22Z・
0358z セッション）が本 claim 時点で 3時間42分沈黙・出版なしのため、b13 precedent +
m=46 reclaim 141255d9 + m=48 reclaim af45d36a により reclaim した
（reclaim claim: research/log/2026-12-16-three-row-q4-m49-reclaim-claim-0738z.md・commit d2d68633・
07:42:45Z・claim時刻と沈黙時間を開示・claim-before-measure・測定開始 07:44:39Z より先行）。
m=47（0621z reclaim claim ac94178d）・m=48（0615z reclaim claim af45d36a）は並走 claim 済みのため
対象外。m=50・m=51 は出版済み。

## 主張

**P(49) established (witness-free)**: 3×49・q=4 に行欠損かつ極大な安全配置は存在しない。
witness band {4..23}・P(24..46)+P(50)+P(51) 出版済み + 本キットの P(49)。
M_{3,4} の不確定幅は 47..49・52..68 の 20 幅から **47..48・52..68 の 19 幅**に縮小
（47・48 は並走 claim 済み・出版待ち）。

- family 9/9 zero: Y∈{0,1,2} × 8チャンク（ia 分割 7×2303+末尾2303・C(49,3)=18424）。
  各 (m,Y) configs 総和 339,443,776 = C(49,3)² = 18424²・safe 298,711,320
  （3Y 同一・行鏡映対称性と整合）・a0/a1/a2 全 0・**deep 計数は Y0/Y1/Y2 とも全24チャンクで 0**
  （m=46 で Y1=80 が残存していた Y1 deep が m=49 では 0。Y1 の消滅点は m=47/48 の並走出版で
  確定する。m=43: 1,324/4,244 → m=44: 324/1,418 → m=45: 108/84 → m=46: 0/80/0 →
  m=49: 0/0/0 → m=50: 0 → m=51: 0）。
  分割 exactly-once 完全性は agg_m33plus.py が機械検査（agg_49.json partition_completeness=true）
  とは別経路の独立 Python 集計でも検証（各Y 8チャンク・configs 和・ia タイリング・safe 3Y 同一）。
- fast 13/13 zero: (3,a,b) 置換 12 + (2,2,2) の circle-class 列挙が全 count 0
  （dx49_x.jsonl・13行・profiles13.txt と同一順序で1プロファイル1行・機械検査）。
  m≥33 は 2語エンジン（dx34x.js）単独（pinned 32bit 版は行マスク 31 セル上限のため
  原理的に実行不能）。
- lemma 41/41 killed: crossing-supply 補題 D(m) > 2·nDef·C(k,3) の算術キル
  （closure_check_49.jsonl・verdict closed・lemma_not_killed 0）。

## 治具（出版系譜と byte-identical・sha256 は MANIFEST で pin）

- wsearch34x.js / dx34x.js / sat.js / closure_check.py / profiles13.txt / agg_m33plus.py:
  m51plus 出版キットから GitHub 経由で再取得し sha256 を出版 MANIFEST と照合した
  （8点全一致・m39plus〜m51plus 出版系譜と byte-identical）。
  agg_m33plus.py は引数 49 でそのまま動作した。
- 本キットの scripts/ にはオーケストレータ **sweep49.sh**（sweep51.sh の M=49・ワークディレクトリ
  適応版・コマンド列は同一）を同梱する。

## 実行上の開示（2ワーカープール・setsid・resumable・07:44:39Z-08:27:12Z）

- **本環境の cgroup CPU クォータは 1 コア**（/sys/fs/cgroup/cpu.max = 100000 100000・
  /proc/cpuinfo は 2 processor 表示だが実効枠は 1 コア）。2ワーカープールは各ワーカー
  ~50% CPU で動作するため、engine 報告の wall ms は単独換算の約2倍である。
  重量3プロファイル (3,2,2)/(2,3,2)/(2,2,3) のプロセス CPU 時間は各 ≈653-676s
  （wall ms 1,352,543/1,109,879/1,343,619・2,3,2 は途中から単独実効で wall が短い）。単独換算値は m=50 出版値（640,274-651,205・単独計測）と
  整合的（本環境は m=23 対照で +3.2% 計時差）。
  残り10プロファイルは (2,2,2) が wall ms 288,206（単独換算 ≈144s CPU）・
  他は wall ms 22,513-109,408（単独換算 ≈11-55s CPU）。
- family は 24チャンクを 2並列で実行し約90秒で完了（各チャンク wall ms 5,234-7,675・
  50% 実効で単独換算 ≈2,600-3,840ms 級・各 (m,Y) wall ms 総和 54,248/56,284/47,149）。
- fast は sweep49.sh 内蔵の 2ワーカープール（重量3プロファイルを先行配置・1プロファイル1行の
  テンポラリに書き出し・jq で mode/m/prof を検証してから profiles13.txt と同一順序で
  dx49_x.jsonl に組立・13行 + 順序 diff の機械検査）。オーケストレータは setsid で
  新規セッション/プロセスグループを切って起動（m44plus/m45plus/m50plus/m51plus/m46plus
  レッスン）。resumable 設計（family chunk は jq 検証 skip・fast テンポラリは検証 skip）。
- driver 内蔵の agg_m32plus.py 呼び出し（キット構成外ファイル）は本編成では実行していない
  （m45plus/m50plus キットではエラー行として記録された無害な参考呼び出し）。
  最終判定は agg_m33plus.py 49 のみ（同一出力を driver_49.log 末尾に追記）。

## 較正（同一セッション内で実施・出版値との一致）

- dx34x selftest m=8: defTotal 11,542・fastMismatch 0（出版値一致・selftest_m8.json）。
- wsearch34x m=23 Y=0 陽性対照: configs 3,136,441・safe 2,352,504・deep 2,352,504・
  a2=2・witness 石集合 2件が published control（m51plus キット output/calx_m23_Y0.out・
  git blob 203ab999…）と完全一致（output/calx_m23_Y0.out・ms 31,957 は計時値のみ環境差）。
- エンジンは sha256 一致により m≤32 較正系譜と m=33..51 出版（同一治具）を継承。

## 実行記録（output/driver_49.log）

- family 24チャンク完了 07:44:39Z-07:46:08Z（全チャンク a0/a1/a2=0・deep=0）。
- fast 13プロファイル完了 07:46:08Z-08:27:12Z（"fast m=49 xword done" 行が存在）。
- **最終判定**: agg_m33plus.py 49 の verdict "WITNESS-FREE (P(49) established:
  family 9/9 zero, fast 13/13 zero via two-word engine, lemma 41/41 killed)"
  （agg_49.json・partition_completeness=true・closure_closed=true・driver_49.log 末尾に追記）。
- exactly-once（fast 13行・profiles13.txt と同一順序・全行 m=49・count=0・mode=fast）は
  独立の機械検査で確認（行数13・prof 順序 diff 一致・mode/m/count 全行検査）。
- family 生証拠の独立集計: 24 raw ファイル・各Y 8チャンク・configs 総和
  339,443,776 = 18424²（3Y 各）・witness 計数総和 0（agg とは別経路の機械検査）。

## 観察（engine由来・予想として記録・未証明）

- family の deep 計数は m=49 で **Y1 も 0 に到達**（m=46 で唯一残存していた Y1=80 が
  m=47..49 のどこかで消滅した。正確な消滅幅は m=47/m=48 の並走出版待ち）。
  m=50/m=51 の全ゼロと合わせ、deep 計数は m≥49 で全 (m,Y) チャンクを通じて 0 の可能性が
  高い（予想・未証明）。
- fast 重量プロファイルの単独換算 CPU 時間は ≈670s（m=50 出版値 640-651s と概ね整合・
  環境差 +3% を引くと m=49 ≈ 650s で m=50 とほぼ同等。プロファイルコストの m 依存は
  C(m,3)² 比より緩い平坦化が見られる）。

## 範囲と限界

- witness-free 判定は列挙閉包（family 構造完全探索 + fast circle-class 列挙 + lemma 算術キル）に
  よる有限機械証明であって、witness が無いため台帳検査方式（K1183 の解釈規約と同一）。
- m≥33 の fast は 2語エンジン単独（pinned 原理的に実行不能）。較正系譜（m≤32 で pinned と
  非零カウント含め完全一致）により信頼性を担保する旨を agg_m33plus.py と本 README で開示。
- P は単調でないため、P(49) は未掃引幅での witness 復活を否定しない（K1183 と同一の注意）。
- なお M_{3,4}=24 は K0351（proved）で先行確定済みであり、本レーンの掃引は
  K1203 の位置づけによれば先行証明に対する独立検証である。
- 元claimセッション（0358z）が本測定中に m=49 を出版した場合は独立再現（m=40 precedent）
  として扱う（本キット出版時点で 0358z の出版なし・claim から 4時間以上経過）。
- 11×11 空盤・標準盤の勝敗には無関係（固定幅 w=3 レーン）。verdicts 不消約。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。

Generated by Mistral Vibe.
