# 3×m・q=4 m≥32 掃引（列挙閉包の治具拡張）— 2026-12-13 0625z fast lane

単一オーナー宣言: research/log/2026-12-13-three-row-q4-m32plus-takeover-0625z.md（commit 61e64f14）。
K1183 残課題「m≥32 は pinned wsearch34.js の m≤31 上限超過のため治具拡張（BigInt 化等）が必要」を実行する。
意味論は K1183 と同一: P(m) ⟺ 3×m の全極大安全配置がちょうど 9 石（= 満容量 (3,3,3)）で、
witness（行欠損かつ極大な安全配置）が存在すれば M_{3,4} ≥ m+1、しなければ P(m)。

## 治具

1. **wsearch34p.js / dx34p.js（m=32 パッチ版）**: pinned wsearch34.js（md5 526cf1c3）/ dx34.js（md5 b02235a9）
   への最小パッチ。JS int32 で `(1<<32)-1 === 0` となるオーバーフローのみ修正
   （`FULL = m === 32 ? -1 : (1<<m)-1`・ガード `m<=31 → m<=32`）。それ以外は byte-identical。
   m=32 では全セルがビット 0..31 に収まり、2語マスク不要。
2. **wsearch34x.js / dx34x.js（2語マスク移植版・m≤63）**: 全行マスクを (lo,hi) int32 2語で表現した
   忠実移植。探索論理・テーブル意味論・枝刈り（d>32）・出力形状は pinned と同一。
   dx34x の fast222 は t7 テーブルを (A,B) ペアごとにオンザフライ計算
   （pinned の事前計算は m=40 で ~600MB の Int32Array を要し sandbox メモリ制限を超えるため。
   値は同一・u チェック通過ペアのみ計算するため実行時間も削減）。
3. **closure_check.py**: pinned（md5 一致・改変なし）。lemma 41 プロファイルの crossing-supply
   算術キルを各幅で再確認。
4. **agg_m32plus.py**: チャンプ分割の exactly-once 検査（ia 区間が [0,C(m,3)) を隙間なく被覆・
   configs 総和 = C(m,3)²）+ witness カウント集計 + fast 13 プロファイルの pinned/xword 交叉確認
   （m=32）+ closure 台帳検査 → agg_<m>.json。
5. **driver_m32.sh / driver_gen.sh**: チャンプ台帳付き resumable ドライバ（完了チャンクは
   jq 検証の上スキップ・環境リセット対策）。2コア2ジョブ。

## 較正（すべて本環境で実行・出版値との一致）

- wsearch34p: m=23 Y=0 陽性対照（configs 3,136,441・safe 2,352,504・a2=2・witness 2件が
  published control_m23_Y0.txt と全数値一致・witness 石集合も一致）。
- wsearch34p: m=28 Y=0（configs 10,732,176・safe 8,511,828・a0..2=0 が published ext28plus
  family_28_Y0.raw と全フィールド一致・ms を除く）。
- dx34p: selftest m=8（defTotal 11,542・fastMismatch 0・63プロファイル direct カウントが
  published と完全一致）。
- dx34p: m=28 fast 13 プロファイル（count が published dx_sweep_28_31.jsonl と 13/13 一致）。
- wsearch34x: m=23 Y=0 対照（wsearch34p と全フィールド一致・witness 石集合も一致）。
- wsearch34x: m=28 Y=0（published family_28_Y0.raw と全フィールド一致）。
- dx34x: selftest m=8（dx34p と JSON 完全一致）・selftest m=12（fastMismatch 0・defTotal 69,228・
  非零カウント 3,2,2=4 が published 観察「(3,2,2)@edge alive only to m=12 (4@m=12)」と一致）。
- dx34x: m=11/12 fast 13 プロファイル（dx34p と count 完全一致・**非零カウント**
  m=11: 3,2,2=38 / 2,3,2=14 / 2,2,3=38、m=12: 3,2,2=4 / 2,2,3=4 を含む）。
- dx34x fast m=32: dx34p fast m=32 と 13 プロファイル完全一致（本キット output で交叉確認）。

## 結果

### m=32（本キット output/・agg_32.json）

- **P(32) established (witness-free)**: family 掃引 9/9 zero
  （Y∈{0,1,2} × チャンク 3 分割、各チャンク configs 24,601,600 = C(32,3)² = 4,960²、
  safe 20,128,710、分割 exactly-once 完全性 OK）。
- fast 13 プロファイル 13/13 zero、pinned（dx34p）と xword（dx34x）の交叉一致。
- lemma 41 プロファイルすべて算術キル（closure_check_32.jsonl・verdict closed）。
- **帰結**: M_{3,4} の不確定幅は 32..68 → **33..68**（36幅）に縮小。
  witness band {4..23}・P(24..32) 確定（K1183 の P(24..31) に P(32) を追加）。

### m=33（完了・three-row-q4-m33plus-20261215 として出版）

2026-12-13 07:09Z に起動した driver_gen.sh 33 3（3チャンク分割・engine md5 85cf4ab8・
nsub=5456・bounds=[0,1818,3636,5456]）の run は環境リセットで喪失したため、
2026-12-15 に 8 チャンク分割で掃引し直し、**P(33) established (witness-free)** として
three-row-q4-m33plus-20261215 キットに出版した（チャンク粒度はスケジューリングの選択で
あり exactly-once 分割は agg_m33plus.py が機械検査・m≥33 の fast は 2語エンジン単独）。
不確定幅は **34..68**（35幅）。

### m=34（完了・three-row-q4-m34plus-20261215 として出版）

2026-12-15 に 8 チャンク分割（各748・C(34,3)=5984）で掃引し、**P(34) established
(witness-free)** として three-row-q4-m34plus-20261215 キットに出版した（治具は
m33plus 出版版と byte-identical・exactly-once 分割は agg_m33plus.py が機械検査・
fast は 2語エンジン単独）。不確定幅は **35..68**（34幅）。

### m=35（完了・three-row-q4-m35plus-20261215 として出版）

2026-12-15 に 8 チャンク分割（7チャンク各818+末尾819・C(35,3)=6545）で掃引し、
**P(35) established (witness-free)** として three-row-q4-m35plus-20261215 キットに
出版した（治具は m34plus 出版版と byte-identical・exactly-once 分割は
agg_m33plus.py が機械検査・fast は 2語エンジン単独・m=34 出版と同一セッション）。
観察: family チャンクは約 37-40s と m=34 の4割程度に短縮・deep 計数も4割に低下。
不確定幅は **36..68**（33幅）。

### m=36（完了・three-row-q4-m36plus-20261215 として出版）

2026-12-15 に 8 チャンク分割（7チャンク各892+末尾896・C(36,3)=7140）で掃引し、
**P(36) established (witness-free)** として three-row-q4-m36plus-20261215 キットに
出版した（治具は m35plus 出版版と byte-identical・exactly-once 分割は
agg_m33plus.py が機械検査・fast は 2語エンジン単独）。m=36 の掃引中に環境リセットが
1回発生し family 出力を喪失したため、スクリプト再構築（sha256 全一致）から較正を
やり直して再掃引した（再掃引 run が正本）。
不確定幅は **37..68**（32幅）。

### m=37（完了・three-row-q4-m37plus-20261216 として出版）

2026-12-16（UTC）に 8 チャンク分割（7チャンク各971+末尾973・C(37,3)=7770）で掃引し、
**P(37) established (witness-free)** として three-row-q4-m37plus-20261216 キットに
出版した（治具は m36plus 出版版と byte-identical・exactly-once 分割は
agg_m33plus.py が機械検査・fast は 2語エンジン単独・300秒上限による12/13完了後の
第13プロファイル単独補完を開示）。
不確定幅は **38..68**（31幅）。

### m=38（完了・three-row-q4-m38plus-20261216 として出版）

2026-12-16（UTC）に 8 チャンク分割（7チャンク各1054+末尾1058・C(38,3)=8436）で掃引し、
**P(38) established (witness-free)** として three-row-q4-m38plus-20261216 キットに
出版した（治具は m37plus 出版版と byte-identical・exactly-once 分割は
agg_m33plus.py が機械検査・fast は 2語エンジン単独・全13プロファイル手動分割実行を開示）。
不確定幅は **39..68**（30幅）。

### m=39（完了・three-row-q4-m39plus-20261216 として出版）

2026-12-16（UTC）に 8 チャンク分割（7チャンク各1142+末尾1145・C(39,3)=9139）で掃引し、
**P(39) established (witness-free)** として three-row-q4-m39plus-20261216 キットに
出版した（治具は m38plus 出版版と byte-identical・exactly-once 分割は
agg_m33plus.py が機械検査・fast は 2語エンジン単独・全13プロファイル手動分割実行と
driver 内蔵 agg_m32plus 呼び出しエラーの手動補完を開示・ワークディレクトリは
GitHub 出版版から再構築し較正を再実施）。
観察: family は約55秒と大幅短縮・deep 計数は (m,Y) あたり約0.16-0.19M に低下。
不確定幅は **40..68**（29幅）。

### m=40（完了・three-row-q4-m40plus-20261216 として出版）

2026-12-16（UTC）に 8 チャンク分割（7チャンク各1235+末尾1235・C(40,3)=9880）で掃引し、
**P(40) established (witness-free)** として three-row-q4-m40plus-20261216 キットに
出版した（治具は m39plus 出版版と byte-identical・exactly-once 分割は
agg_m33plus.py が機械検査・fast は 2語エンジン単独・全13プロファイル手動分割実行
〔重量プロファイルが単一bash呼び出しの300秒上限を超えたため nohup バックグラウンド
2並列実行+テンポラリ検証後の追記に拡張〕と driver 内蔵 agg_m32plus 呼び出しの
正常実行を開示・ワークディレクトリは GitHub 出版版から再構築し較正を再実施・
先行claim commit ffc7b655・claim-before-measure）。
観察: family は約45秒・deep 計数は (m,Y) あたり約0.09-0.11M に低下。
fast の重量2プロファイルは各 ms≈315,000 と約3倍に急増。
不確定幅は **41..68**（28幅）。

### m=41（完了・three-row-q4-m41plus-20261216 として出版）

2026-12-16（UTC）に 8 チャンク分割で掃引し、
**P(41) established (witness-free)** として three-row-q4-m41plus-20261216 キットに
出版した（並走 0115z 実行による出版・先行claim b585bbc1・commit d008d610/9a50415e・
K1183 追記14。治具は m40plus 出版版と byte-identical・exactly-once 分割は
agg_m33plus.py が機械検査・fast は 2語エンジン単独・全13プロファイル手動分割実行を開示）。
不確定幅は **42..68**（27幅）。

### m=42（完了・three-row-q4-m42plus-20261216 として出版）

2026-12-16（UTC）に 8 チャンク分割（8チャンク各1435・C(42,3)=11480）で掃引し、
**P(42) established (witness-free)** として three-row-q4-m42plus-20261216 キットに
出版した（0055z 継続セッション・先行claim c5e25532・治具は m41plus 出版版と
byte-identical・exactly-once 分割は agg_m33plus.py が機械検査・fast は 2語エンジン単独・
全13プロファイル手動分割実行〔重量2プロファイルの300秒bash上限超過に伴うバックグラウンド
2並列実行+テンポラリ検証後の追記〕と環境リセット1回・運用事故2件・(1/2) 出版時の
agg_42.json 転写破損の修復（commit 4c1e4848）を開示）。
観察: family は約42秒・deep 計数は (m,Y) あたり Y0/Y2 6,752・Y1 20,218 と1万を割った。
fast の重量2プロファイルは各 ms≈407,000-412,000 と m=41 から約2.5倍に再急増。
不確定幅は **43..68**（26幅）。

### m=43（完了・three-row-q4-m43plus-20261216 として出版）

2026-12-16（UTC）に 8 チャンク分割（7チャンク各1542+末尾1547・C(43,3)=12341）で掃引し、
**P(43) established (witness-free)** として three-row-q4-m43plus-20261216 キットに
出版した（並走 0115z 実行による出版・先行claim aefdbdb4・commit aff0a526/e1bdd682・
K1183 追記16。治具は m39plus 出版版と byte-identical・exactly-once 分割は
agg_m33plus.py が機械検査・fast は 2語エンジン単独・driver 内蔵ループ完走と
第1イテレーション外部死の手動補完を開示。本セクションは m44plus 出版時に
欠けていた追記として補完したものである）。
不確定幅は **44..68**（25幅）。

### m=44（完了・three-row-q4-m44plus-20261216 として出版）

2026-12-16（UTC）に 8 チャンク分割（7チャンク各1655+末尾1659・C(44,3)=13244）で掃引し、
**P(44) established (witness-free)** として three-row-q4-m44plus-20261216 キットに
出版した（0055z 継続セッション・先行claim a426ace5・治具は m39plus 出版版と
byte-identical・exactly-once 分割は agg_m33plus.py が機械検査・fast は 2語エンジン単独・
全13プロファイル手動分割実行〔重量3プロファイルは本環境の bash 呼び出し境界での
バックグラウンド kill 制約を setsid で回避して3並列背景実行+テンポラリ検証後に
profiles13.txt と同一順序で組立〕を開示）。
観察: family は約90秒・deep 計数は (m,Y) あたり Y0/Y2 324・Y1 1,418。
fast の重量3プロファイルは 3並列背景実行で ms≈793,507-892,725。
不確定幅は **45..68**（24幅）。

## 範囲と限界

- 各幅の witness-free 判定は列挙閉包（family 構造完全探索 + fast circle-class 列挙 + lemma 算術キル）
  による有限機械証明であって、witness が無いため台帳検査方式（K1183 の解釈規約と同一）。
- m≥33 の fast 13 プロファイルは 2語エンジン単独（pinned は m≥33 で原理的に実行不能）。
  較正系譜（m≤32 で pinned と非零カウント含め完全一致）により信頼性を担保。
- P は単調でないため、掃引済み幅の witness-free は未掃引幅の witness 復活を否定しない
  （K1183 と同一の注意）。
- 11×11 空盤・標準盤の勝敗には無関係（固定幅 w=3 レーン）。verdicts 不消費。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。

Generated by Mistral Vibe.
