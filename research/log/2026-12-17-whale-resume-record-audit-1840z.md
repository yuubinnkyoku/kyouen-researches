# 2026-12-17 長期レーン 1840z: whale 269412+269414 resume継続 + whale帯全出版record監査（1500z truncate機械確定・h=8ゲートrecord復元）

## セッション概要

- 18:39Z開始。最新main（HEAD 3d4387b3）・AGENTS.md・knowledge README・1720z kitを確認。
  並走: 1800z（band3+tier4x攻略中）・1645z（rep 19・269410 grind中）。1720zは終了済みで
  whale 269412/269414のresumeが手つずりだったため本セッションが取得。
- 11×11空盤はUNKNOWN不変・maxCircle(65)<=64はopen・verdicts不消費・check.py/build.py未実施
  （repo checkoutなし・慣例開示）。

## 成果①: whale 269412+269414のresume継続（kit circle-65-canon-slice-whale-1840z-20261217）

- 1720z kit READMEのresume手順どおり再構築: canon65.js sha256 451556e1…（公刊値一致）・
  census65on65 565,278行 8df102ba…（K2564一致・2分割並列）・plan65 71,571軌道 08ae539a…
  （K2565一致）。ゲート rep 273223: 公刊recordと全フィールド一致・record sha256 8f2ca366…
  が1720z公刊値とbyte-identical（第7レーン再現）。
- 1720z出版record（168,563B/161,575B・13.92%/12.07%）を取得してdriver再起動
  （18:46Z・thresh 1e10・budget-ms 270000・setsid nohup・1呼び出し1起動）。
- 第1回進捗push時点（19:05Z snapshot）: 269412 16.44%（54 done・closed=277,732,968・
  cyclic 0・不変式OK）・269414 14.70%（49 done・closed=265,752,901・cyclic 0・不変式OK）。
  両軌道とも未完。実測レートは1720z実績（1.03e8/8.9e7 c/s）と整合。

## 成果②: whale帯全出版recordの完全性監査（kit circle-65-whale-record-audit-1840z-20261217）

- 1720zが指摘した1500z kit truncate可能性を機械確定: **1500z kitの全4ファイル
  （whale-96597/96599.jsonl・slice-val-1000/98822.jsonl）が~64KB truncate prefixで
  done sliceゼロ**。96599（1430z record 2,018行の294行strict prefix・全行一致）・
  1000（1430z slice-gate-1000.jsonl 547行の298行prefix）・98822（本セッション再生成
  553行の297行prefix）の3件はprefix一致まで確認。
- **1500z READMEの進捗主張（96599 39.29%・80 slices等）はrepo上のどのファイルからも
  検証不能**。1500zレーンはpush 1回で停止しており「96599完走recordの再出版」は
  実行不可能（完走の事実自体が出版されていない）。96599の最良出版状態は1430z record
  34.65%。証明値への影響なし（未完進捗は証明値でない）。
- 他キット（1430z・1530z・1645z）の出版record 7件はすべて完全出版・不変式OK・
  split不変式違反0・cyclic 0。1430z whale-96597.jsonl（1,096,424B）は
  get_file_contents表示上限超えで今回の独立監査対象外（1430z fetch-back実績のみ。
  35.98%はpush 2 commit主張値）。
- **whale帯46軌道の完走は0**。全46軌道の主張・最良record・進捗・cyclicの全数表を出版
  （whale-campaign-status.tsv）。次のresume最良候補は96599（34.65%）と96597（35.98%主張）・
  いずれも1430z record・thresh 1e9でresumeする必要がある（1500zのthresh 1e10境界と非互換）。

## 成果③: h=8ゲート（rep 98822）完全record復元

- 1500z kitでtruncateされていたrep 98822（k3・h4・size2・e=1,220,395,944）のゲートを
  完走再生成: 121 done slices・leaves=17,389,347・closed=176,961・closedMultSum=1,415,688・
  cyclic=0・nodes=58,139,688 — 1500z README公刊値と全フィールド完全一致。
  決定性byte-identical・完全record（181,872B・sha256 cb688492…）を出版。
  h=8層のslice65一致の完全record化（1500z truncate分の復元）。

## 技術メモ

- GitHub→sandboxのファイル転送は run_typescript 内で github_app.get_file_contents →
  file_system.write_file の直結で可能（内容をcontextに通さず）。ただし
  get_file_contentsには~1MB弱の表示上限がある（1,096,424Bで"too large to display"）。
  read_resourceのrepo:// URI・web_search.open_url（32,793 charsで切断）は代替にならず。
- file_system connector（read_file/write_file/bash）とtop-level bash toolは同一
  filesystemを共有（本環境で確認済み）。
- 進捗pushはread_fileページ分割（~64KB・行境界）→連結→push_filesで完全出版
  （1720z教訓の再実施・whale record 178KB/174KBを完全出版・fetch-back blob SHA照合済み）。

## 成果④: canon-slice65のslice並列grindの厳密検証（kit circle-65-slice-parallel-1840z-20261217）

- 公刊エンジンに `--only` （slice filter）2 hunkを追加した canon65par.js で
  「phase A: 純split展開（--only 空ファイル）→ phase B: pending全葉のN分割 →
  並列worker → merge」が逐次実行と厳密一致することをrep 273223で完走検証:
  **per-slice done record 121/121 byte-identical・merge後会計が逐次と全フィールド一致**
  （leaves=129,174,020・closed=1,492,808・closedMultSum=1,492,808・cyclic=0・不変式OK）。
- sliceはprefixの純関数（runCaseCanon forcePrefix）という構造性による全称主張。
  production recipe（partition/merge/verify utility slice_partition.js同梱）を出版。
- **critical path rep 269329（~91日/1プロセス）がN coreで≈91/N日になる**。
  24スレッド級端末で4-8並列なら11-23日。複数レーン分担も同じ枠組みで厳密merge可能。

## 引き継ぎ

1. whale 269412/269414: kit READMEのresume手順どおり継続（grind継続中なら再起動不要・
   プロセス確認を先に）。269416が次の未主張whale（cluster 5・同一e）。
2. 96599・96597: 1430z record（thresh 1e9）からのresumeが最良。
   96597の1430z record（1.1MB）は取得手段の上限超え・監査未実施。
3. 269442: 1500zの主張は実質放棄（recordなし・レーン停止）。再取得自由。
4. 1500z kitのtruncate 4ファイルは証明値を含まないため放置可（resumeにも使えない）。
5. whale grindの並列化はkit circle-65-slice-parallel-1840z-20261217のrecipeで
   N core化できる（269329の~91日→≈91/N日）。単一レーンの2コア枠を超える
   本格並列は所有者PC等のリソースで。

## 成果⑤: whaleスケールphase A適用とcluster 5 DP分割木同一性の機械確定（進捗push 3と同一commit）

- kit C（circle-65-slice-parallel-1840z-20261217）のproduction recipe phase Aを、
  grind中の両whale live recordに適用: 269412は1,203 split・pending葉962（4分割
  241/241/240/240）・269414は1,203 split・pending葉972（4分割243×4）・不変式OK・
  数秒で完了。両whaleとも「今すぐN分割して並列grind可能」な状態を出版
  （output/phaseA-whale-summary.json）。
- **cluster 5 DP分割木同一性（269412 vs 269414・同一e）を機械確定**:
  1,203/1,203 split sliceのc0/c1が全てbyte-identical（不一致0・片側のみ0）。
  kit Bのcluster 3（461/461）に続く2例目。「同一e軌道はDP分割木を共有する」
  観察がさらに強化された。269416（次の未主張whale・同一cluster 5）は分割木
  流用の有力候補（要検証）。
- 進捗push 3: 269412 doneCfrac **19.42%**（68 slices・closed=330,047,355・cyclic 0・
  不変式OK）・269414 **17.97%**（61 slices・closed=318,628,099・cyclic 0・不変式OK）。
  snapshot sha256: 269412 `648c6cde…`・269414 `665236d0…`（MANIFEST参照）。
- **時計訂正**: 第2回pushのREADMEラベル19:20Zはsandbox時計（約16分進み）。
  GitHub commit時刻は19:04:05Z（562f0e39）。sandbox時計は環境再起動でリセットされ、
  以後はGitHub commit時刻とほぼ一致。以後のpushラベルはGitHub基準。

## 引き継ぎ（更新）

6. 上記1-5に加え: 次回の進捗pushはGitHub commit時刻ラベルで。whale grindの
   並列化はphase A→partition→worker→mergeのrecipeどおり（kit C README）。

## 成果⑥: 269410レーン横断検証でcluster 5同一性を3軌道に拡張・K2596知識化

- 1645zレーンがgrind中の269410公刊record（51 done・475部分split・e同一）にphase Aを
  適用し、269412と比較: **1,203/1,203 sliceでc0/c1が全てbyte-identical**
  （不一致0・missing 0・extra 0）。269410のphase A適用後はpendSlices=1204・
  doneCfrac 15.40%・不変式OK・cyclic 0。leaves/closed（254,080,725）は軌道固有を再確認。
- 同一性の証拠が3種類に: (a) 別クラスタ cluster 3 (b) 同一クラスタ2軌道
  (c) 別レーン公刊recordからの独立再現。
- **K2596**（research/knowledge/items/K2596-same-e-dp-split-tree-identity.md）として
  知識化: 同一e軌道のDP分割木共有・機械検証3例・leaves/closed軌道固有・269416流用
  候補・同一e⟹同一t-structureの形式的証明はopenと明記。
- kit C README・MANIFESTに追記、phaseA-whale-summary.json更新
  （sha256 7a458edd…・1,703B・verifiedOrbits 3軌道）。

## 成果⑦: crash（部分書き込み）に対するresume安全性の機械検証

- 環境リセット（本日7回発生・1800zレーン報告）でプロセスがrecord追記途中に死んだ
  場合のresume安全性をコード精査+実機確認で確定:
  engine・progress65ともrecord読み込みはtry/catch skipで部分行に安全。
  欠落sliceはpending側に計上され不変式は常にOK・誤ったVIOLATIONを出さない。
- 実機検証: 100KB prefix+途中切断done行のrecordで
  (a) progress65: 不変式OK・crashなし (b) engine resume: 正常再開・2 slices完了。
- 損失はbounded re-work（飛行中1 sliceまで）。毎時resume手順は事前検査なしで
  grind_driver.sh再開でよいことをkit A READMEに明記。

## 成果⑧: 269416 fresh-start検証でcluster 5全4軌道の分割木同一性を確定

- 未主張whale 269416（recordなし）に空recordからのfresh-start phase A
  （thresh 1e10・DPのみ・数秒）を適用: 269412と**1203/1203でc0/c1全一致**
  （不一致0・missing 0・extra 0）。0 done・pendSlices=1204・pendC=e・不変式OK。
- **cluster 5全4軌道（269410/269412/269414/269416）のDP分割木同一性が確定**。
  269416は即grind可能（partition基盤は数秒で再生）。同一性の証拠は
  別クラスタ・別レーン公刊record・空record出発の3種類の独立ソース。
- K2596の「269416未検証」を解消（title・aliases・本文・未解決を更新）。
  kit C README追記2・phaseA-whale-summary.json更新
  （sha256 0d1ca859…・1,908B・verifiedOrbits 4軌道）。

## 成果⑨（セッション締め）: 進捗push 4・ETA分析

- 第4回push: 269412 doneCfrac **22.82%**（81 slices・closed=396,489,355・cyclic 0・
  不変式OK）・269414 **21.16%**（73 slices・closed=381,856,880・cyclic 0・不変式OK）。
  resume起点（13.92%/12.07%）から+8.90pp/+9.09pp。
- ETA（測定ベース）: 無競合レート約1.0e8/9e7 c/sで残り各4.5〜5.5時間のgrind。
  毎時レーンのresumeで数セッション分割。kit C recipeのN並列でETA/N。
- snapshot sha256: 269412 `8a1860eb…`（205,632B）・269414 `ebe0ec25…`（198,579B）。
