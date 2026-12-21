# circle-65-whale-record-audit-1840z-20261217 — whale帯全出版recordの完全性監査・1500z kit truncateの機械確定・h=8ゲートrecord復元

1840z長期レーンセッション（whale resumeと並行実施）。1720zセッションが指摘した
「1500z kit出版recordのtruncate可能性」を含め、whale帯（e>1e12・46軌道）キャンペーンの
全出版recordを機械監査した。監査コードは `scripts/whale-record-audit.js`
（progress65.jsと同一の分割木walk会計・doneはcomplete:trueのみ計上・
split不変式c(p)=c0+c1の全split機械検査つき）。

## 主結果①: 1500z kitの全4ファイルが64KB truncate prefix（機械確定）

1500z kit（circle-65-canon-slice-whale-1500z-20261217）の出版ファイル4件すべてが
~64KB（63,855-63,935B）で、**いずれもdone sliceを1つも含まないsplit木prefix**である:

| file | bytes | split | done | strict prefix of |
|---|---|---|---|---|
| whale-96597.jsonl | 63,935 | 294 | 0 | （1430z 96597 recordは1.1MBで今回未取得・prefix関係は未確認） |
| whale-96599.jsonl | 63,935 | 294 | 0 | **1430z whale-96599.jsonl（2,018行）の294行strict prefix（全行一致）** |
| slice-val-1000.jsonl | 63,921 | 298 | 0 | **1430z slice-gate-1000.jsonl（547行・完走record）の298行strict prefix** |
| slice-val-98822.jsonl | 63,855 | 297 | 0 | **本kit output/gate-98822.jsonl（553行・完走record）の297行strict prefix** |

含意:
- **1500z kitの出版recordは証明値を1つも含まない**（done sliceゼロ・closed/cyclic集計なし）。
  1500z READMEの進捗記述（96599: 39.29%・80 slices・closed=99,406,450等）は
  repo上のどのファイルからも検証できない（ローカル喪失）。行境界truncateなので
  resume安全性は損なわれていないが、「96599完走recordの再出版を1500zレーンに推奨」
  （1720z）は**実行不可能**: 1500zレーンはpush 1回きりで停止しており、
  完走の事実自体が出版されていない。96599の実績は1430z recordの34.65%が最良。
- 1500zの主張のうち証明基盤に必要なもの（ゲート2件の検証値）は本kitと1430z kitで
  完全に復元された（下記③）。96599/96597のgrind進捗分（1430z record以降）は
  失われたが、証明値への影響はない（未完軌道の進捗は証明値でない）。

## 主結果②: 他キットの出版recordはすべて完全（監査PASS・不変式OK）

whale帯の出版recordについて、progress65と同一会計で監査した結果
（output/whale-audit.tsv・whale-audit.json）:

| kit | rep | done | split | doneCfrac | cyclic | 不変式 | split不変式違反 | 最終行 |
|---|---|---|---|---|---|---|---|---|
| 1430z | 96599 | 796 | 1,222 | 34.65% | 0 | OK | 0 | valid |
| 1430z | 96603 | 669 | 1,094 | 29.49% | 0 | OK | 0 | valid |
| 1430z | 269443 | 41 | 468 | 1.68% | 0 | OK | 0 | valid |
| 1530z | 269466 | 49 | 470 | 23.21% | 0 | OK | 0 | valid |
| 1530z | 269468 | 40 | 461 | 19.75% | 0 | OK | 0 | valid |
| 1645z | 19 | 33 | 456 | 16.74% | 0 | OK | 0 | valid |
| 1645z | 269410 | 51 | 475 | 15.40% | 0 | OK | 0 | valid |

- 1430z whale-96597.jsonl（1,096,424B）はget_file_contentsの表示上限（~1MB）超えのため
  今回の独立再監査対象外（1430z fetch-back blob SHA検証済みの出版実績のみ。
  35.98%は1430z push 2 commit主張値・監査値ではない）。
- 269442は1500zが主張したがrecordは存在しない（着手前のclaimのみ）。
- **whale帯46軌道のうち完走は0軌道**（output/whale-campaign-status.tsvに全46軌道の
  主張・最良record・進捗・cyclicの全数表）。

## 主結果③: h=8ゲート（rep 98822）完全recordの復元

1500z kitでtruncateされていたrep 98822（k=3・h=4・size2・e=1,220,395,944）のゲートを
`canon-slice65 --thresh 1e8` で完走再生成した（output/gate-98822.jsonl・553行・181,872B・
sha256 `cb688492f3c9edf7584afb3f376891a57f76499e32e25af0aa4b00af4e4a49a3`）:

- **leaves=17,389,347・closed=176,961・closedMultSum=1,415,688・cyclic=0・nodes=58,139,688・
  121 done slices** — 1500z README公刊値と全フィールド完全一致（h=8層のslice65一致の
  完全record化・1500z truncate分の復元）。
- 決定性: 再実行がbyte-identical（output/gate-98822-determinism.md）。
- 1500z出版slice-val-98822.jsonl（297行）は本recordのstrict prefix（全行一致）。
- なおrep 1000（h=1側ゲート）は1430z kit slice-gate-1000.jsonl（179,201B・547行・
  完走: 118 done・leaves=97,119,508・closed=1,156,207・closedMultSum=1,156,207・cyclic=0・
  不変式OK）が完全出版済みで、1500z slice-val-1000.jsonlはその298行strict prefix。

## whale帯キャンペーンの現在地（output/whale-campaign-status.tsv）

- 完走 0/46。主張11軌道（96597・96599・269442・269443・96603・269466・269468・19・
  269410・269412・269414）。最良進捗は96597 35.98%（未監査主張値）・96599 34.65%。
- 269412/269414は1840zセッションが1720z recordからresume継続中
  （kit circle-65-canon-slice-whale-1840z-20261217）。
- 次にresumeすべき最良候補（レーンが死んでいるもの）: **96599（1430z record 34.65%・
  thresh 1e9）と96597（1430z record・thresh 1e9）**。1500zのthresh 1e10の境界は
  1430z recordと非互換（resumeには1430z recordとthresh 1e9を使うこと）。
- 269442の主張は実質放棄扱い（record不在・1500z停止）。再取得自由。

## 監査方法と限界

- 会計はprogress65.jsと同一の分割木walk（root c=eからsplitを辿りdone葉のcを集計。
  doneはcomplete:trueのみ計上・budgetStopのpartial doneは保留扱い）。
  全splitでc(p)=c0+c1を機械検査（違反0・全record）。
- truncate判定は「~64KBサイズ + doneゼロ + 完全recordに対するstrict prefix（全行一致）」
  の3条件（96599・1000・98822の3件はprefix一致まで機械確定。96597は1430z record
  未取得のためサイズ+doneゼロの2条件）。
- e値は1430z kit whales.tsv（46軌道）およびplan65から使用。
- 限界: 96597の1430z record（1.1MB）は今回の取得手段では読めない
  （get_file_contents表示上限）。他セッションでの監査が望ましい。

## アドエンダム: cluster 3（269466 vs 269468・同一e）DP分割木交叉検証

1530z出版record 2件（同一e=1,343,022,689,364・同一プロファイルk2・size8・h1）の分割木を
比較した（output/xcheck-269466-269468.json）:

- **共通461 split sliceすべてでc0/c1完全一致（不一致0）**。269468の全461 splitが
  269466（進捗が先行）の部分集合。DP分割木のsame-eクラスタ内一致は4クラスタ目
  （1720z cluster-5×3・cluster-1混在プロファイル・1800z 3クラスタ17ペアに続く）。
- 共通40 done slice: leavesは0/40一致・closedは0/40一致（軌道固有・1720z観察と整合）・
  cyclicは40/40で0。
- **done sliceのID（prefix文字列）は共通進捗prefixで完全に一致** — 同一DP木は
  同一スライス日程を与えるため。含意: クラスタ内の1軌道のrecordは他軌道の
  「どのスライスが終わっているか」表としても使える（c値表に加えて）。

## 開示

- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)<=64 は open。本キットは証明基盤の
  監査・復元記録であり勝敗の断定要素を含まない。verdicts 不消費。
- 未完のwhaleレコードは証明値でない。完了時のみ集計を証明値として扱う。
