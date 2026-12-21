# 3×m・q=4 m=47 掃引（列挙閉包・2語エンジン単独）— 2026-12-16 fast lane（1300z・第3次 orphan reclaim）

単一オーナー宣言: research/log/2026-12-13-three-row-q4-m32plus-takeover-0625z.md（commit 61e64f14・
0625z fast lane・m≥32 掃引レーンの継続実行）。本キットは m46plus〜m51plus キットの残課題
「不確定幅 47..49・52..68」のうち **m=47 を第3次 orphan reclaim として完了する**。意味論は K1183 と同一:
P(m) ⟺ 3×m の全極大安全配置がちょうど 9 石（= 満容量 (3,3,3)）。
claim chain: 原claim 17483c42（0115z・02:59:50Z）→ 第1次 reclaim ac94178d（0621z・06:24:55Z）→
第2次 reclaim b3fac54（0915z・09:25:40Z・C(47,3) 記載は 7367bd9 で 16,279→16,215 に訂正済み）→
本 claim（1300z・commit 717659bc・13:05Z・第2次 reclaimから沈黙 3時間39分超・3世代の各時刻と
沈黙時間をclaim文書で開示・b13 precedent + m=46/48/49/52/53/54 reclaim precedent・claim-before-measure・
測定開始 13:05:56Z より先行）。0915z セッションの死亡は m=54 が 1200z により第2次 reclaim
（5d68548・12:07:43Z）されたことで独立に裏付けられていた。

## 主張

**P(47) established (witness-free)**: 3×47・q=4 に行欠損かつ極大な安全配置は存在しない。
witness band {4..23}・P(24..46)+P(48)+P(49)+P(50)+P(51) 出版済み + 本キットの P(47) により
**P(24..51) が連続で確定**。M_{3,4} の不確定幅は 47..49・52..68 の 20 幅から **52..68 の 17 幅**に縮小
（52 は本セッションが claim 済み・掃引中・53..57 は並走 claim 済み・出版待ち）。

- family 9/9 zero: Y∈{0,1,2} × 8チャンク（ia 分割 7×2026+末尾2033・C(47,3)=16,215）。
  各 (m,Y) configs 総和 262,926,225 = C(47,3)² = 16,215²・safe 230,061,180
  （3Y 同一・行鏡映対称性と整合）・a0/a1/a2 全 0。
  **deep 計数は Y1 のみ 12（Y0=0・Y2=0）** — m=46 の Y1=80 からの減衰が継続し、
  m=48 出版値（deep 全Y=0）と組み合わせることで **Y1 deep の消滅点は m=48 と確定**
  （m49plus README の未解決観察「Y1 の消滅点は m=47/48 の並走出版で確定する」を解決）。
  減衰系列は m=43: 1,324/4,244 → m=44: 324/1,418 → m=45: 108/84 → m=46: 0/80/0 →
  **m=47: 0/12/0** → m=48: 0 → m=49: 0 → m=50: 0 → m=51: 0。
  分割 exactly-once 完全性は agg_m33plus.py が機械検査（agg_47.json partition_completeness=true）とは
  別経路の独立 Python 集計でも検証（各Y 8チャンク・configs 和 = 16,215²・ia タイリング・safe 3Y 同一・
  witness 計数総和 0）。
- fast 13/13 zero: (3,a,b) 置換 12 + (2,2,2) の circle-class 列挙が全 count 0
  （dx47_x.jsonl・13行・profiles13.txt と同一順序で1プロファイル1行・機械検査）。
  m≥33 は 2語エンジン（dx34x.js）単独（pinned 32bit 版は行マスク 31 セル上限のため原理的に実行不能）。
- lemma 41/41 killed: crossing-supply 補題 D(m) > 2·nDef·C(k,3) の算術キル
  （closure_check_47.jsonl・verdict closed・lemma_not_killed 0）。

## 治具（出版系譜と byte-identical・sha256 は MANIFEST で pin）

- wsearch34x.js / dx34x.js / sat.js / closure_check.py / profiles13.txt / agg_m33plus.py:
  m49plus 出版キットから GitHub 経由で再取得し sha256 を出版 MANIFEST と照合した
  （8点全一致・m39plus〜m51plus 出版系譜と byte-identical）。
  agg_m33plus.py は引数 47 でそのまま動作した。
- 本キットの scripts/ にはオーケストレータ **sweep47.sh**（sweep49.sh の M=47・ワークディレクトリ
  適応版・コマンド列は同一・適応差分は cd 行と M=47 の2ハンクのみと機械検証済み）を同梱する。

## 実行上の開示（2ワーカープール・setsid・resumable・13:05:56Z-13:36:33Z）

- **本環境の cgroup CPU クォータは 1 コア**（/sys/fs/cgroup/cpu.max = 100000 100000・
  /proc/cpuinfo は 2 processor 表示だが実効枠は 1 コア）。2ワーカープールは各ワーカー
  ~50% CPU で動作するため、engine 報告の wall ms は単独換算の約2倍である。
  重量3プロファイル (3,2,2)/(2,3,2)/(2,2,3) の wall ms は 946,792/822,605/954,869
  （単独換算 ≈410-477s CPU・(2,3,2) は終盤に単独化したため下限側の不確定さあり）。
  出版値との整合: m=46（341,588-349,357 ms・単独）と m=48（470,691-478,774 ms・単独）が
  本値を挟み、m49plus README が指摘した「プロファイルコストの m 依存の平坦化」と整合的
  （m=47 と m=48 はほぼ同コスト）。
  残り10プロファイルは (2,2,2) が wall ms 218,417・他は 18,814-77,023。
- family は 24チャンクを 2並列で実行し約66秒で完了（各チャンク wall ms 3,988-6,506・
  各 (m,Y) wall ms 総和 41,971/37,420/34,658）。
- fast は sweep47.sh 内蔵の 2ワーカープール（重量3プロファイルを先行配置・1プロファイル1行の
  テンポラリに書き出し・jq で mode/m/prof を検証してから profiles13.txt と同一順序で
  dx47_x.jsonl に組立・13行 + 順序 diff の機械検査）。オーケストレータは setsid で
  新規セッション/プロセスグループを切って起動（m44plus/m45plus/m50plus/m51plus/m46plus/m49plus
  レッスン）。resumable 設計（family chunk は jq 検証 skip・fast テンポラリは検証 skip）。
- driver 内蔵の agg_m32plus.py 呼び出し（キット構成外ファイル）は本編成では実行していない
  （m45plus/m50plus/m49plus キットと同一）。最終判定は agg_m33plus.py 47 のみ
  （同一出力を driver_47.log 末尾に追記）。

## 較正（同一セッション内で実施・出版値との一致）

- dx34x selftest m=8: defTotal 11,542・fastMismatch 0（出版値一致）。
- wsearch34x m=23 Y=0 陽性対照: configs 3,136,441・safe 2,352,504・deep 2,352,504・a2=2・
  witness 石集合 2件が published control（m49plus キット output/calx_m23_Y0.out・
  sha256 35a139fe…）と ms を除き完全一致（output/calx_m23_Y0.out・ms 32,030 は計時値のみ環境差）。
- エンジンは sha256 一致により m≤32 較正系譜と m=33..51 出版（同一治具）を継承。

## 実行記録（output/driver_47.log）

- family 24チャンク完了 13:05:56Z-13:07:02Z（全チャンク a0/a1/a2=0・Y1 deep 計 12）。
- fast 13プロファイル完了 13:07:02Z-13:36:33Z（"fast m=47 xword done" 行が存在）。
- **最終判定**: agg_m33plus.py 47 の verdict "WITNESS-FREE (P(47) established:
  family 9/9 zero, fast 13/13 zero via two-word engine, lemma 41/41 killed)"
  （agg_47.json・partition_completeness=true・closure_closed=true・driver_47.log 末尾に追記）。
- exactly-once（fast 13行・profiles13.txt と同一順序・全行 m=47・count=0・mode=fast）は
  独立の機械検査で確認（行数13・prof 順序 diff 一致・mode/m/count 全行検査）。
- family 生証拠の独立集計: 24 raw ファイル・各Y 8チャンク・configs 総和
  262,926,225 = 16,215²（3Y 各）・witness 計数総和 0（agg とは別経路の機械検査）。

## 観察（engine由来・予想として記録・未証明）

- **Y1 deep = 12（m=47）**: m=46 の 80 から減衰し m=48 で 0。Y1 deep の消滅点は m=48。
  Y0/Y2 deep は m=46 で既に 0。deep 計数は m≥48 で全 (m,Y) チャンクを通じて 0 が
  出版済み（m=48..51）であり、残る不確定幅 52..68 でも 0 の可能性が高い（予想・未証明）。
- fast 重量プロファイルの単独換算 CPU 時間は ≈410-477s（m=46 出版値 342-349s と
  m=48 出版値 471-479s の間・m 依存の平坦化傾向は m49plus 観察と整合）。

## 範囲と限界

- witness-free 判定は列挙閉包（family 構造完全探索 + fast circle-class 列挙 + lemma 算術キル）に
  よる有限機械証明であって、witness が無いため台帳検査方式（K1183 の解釈規約と同一）。
- m≥33 の fast は 2語エンジン単独（pinned 原理的に実行不能）。較正系譜（m≤32 で pinned と
  非零カウント含め完全一致）により信頼性を担保する旨を agg_m33plus.py と本 README で開示。
- P は単調でないため、P(47) は未掃引幅での witness 復活を否定しない（K1183 と同一の注意）。
- なお M_{3,4}=24 は K0351（proved）で先行確定済みであり、本レーンの掃引は
  K1203 の位置づけによれば先行証明に対する独立検証である。
- 元claimセッション（0115z 継続・0621z・0915z）が本測定中に m=47 を出版した場合は独立再現
  （m=40 precedent）として扱う（本キット出版時点で出版なし・原claimから累積 10時間以上経過）。
- 11×11 空盤・標準盤の勝敗には無関係（固定幅 w=3 レーン）。verdicts 不消約。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。

Generated by Mistral Vibe.
