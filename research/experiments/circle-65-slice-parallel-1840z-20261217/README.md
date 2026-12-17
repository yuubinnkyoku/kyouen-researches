# circle-65-slice-parallel-1840z-20261217 — canon-slice65のslice並列grindの厳密検証（分割→並列worker→mergeが逐次実行と完全一致）

1840z長期レーンセッション第3成果。whale帯のcritical path（rep 269329・e=1.03e15・
実測換算~91日/1プロセス）は単一プロセスでは持続不可能であり、証明基盤を完了するには
core数で仕事を分割する必要がある。本キットは **canon-slice65のslice並列化が厳密に
安全であること**（逐次実行と per-record byte一致・会計完全一致）を小さいrepで完走検証し、
再現可能なproduction recipeを出版する。

## 原理

- canon-slice65の各sliceは `runCaseCanon(65,65,k,extras,DOM65B,{forcePrefix})` の
  純関数であり、slice prefixのみに依存する（done/splitの状態に非依存・決定的）。
- したがって「pending slice集合をN分割してN workerで並列実行し、done recordの集合を
  mergeする」結果は逐次実行と厳密に一致するはずである。本キットはそれを機械検証した。

## 実装（canon65par.js・公刊エンジン+2 hunk）

`canon65.js`（sha256 451556e1…・公刊値）に `--only <file>`（実行するslice prefixの
リスト）を追加しただけの2 hunk（scripts/canon65par.patch・1,203B）:

1. `--only <file>` 引数のパース（許可slice集合）。
2. worklist loopで `w.c <= thresh` かつ `--only` 指定時に許可集合に入っていない
   sliceは `continue`（実行もsplitもせずスキップ）。

`--only` に空ファイルを渡すと**すべてのslice実行をスキップするため、純split展開
（DPのみ・DFSなし）として働く**（phase A）。全文は scripts/canon65par.js
（sha256 df9bf461…・113,910B）。

## 検証（rep 273223・k2h1・e=1,221,596,464・thresh 1e8・逐次参照=公刊gate record）

逐次参照: gate-273223.jsonl（121 done・432 splits・leaves=129,174,020・closed=1,492,808・
closedMultSum=1,492,808・cyclic=0・nodes=434,850,343・sha256 8f2ca366…＝1720z公刊値）。

1. **phase A（純split展開）**: `--only empty.txt` で432 splits・doneゼロ。
   pending葉121個は逐次実行のdone slice集合と完全一致。
2. **phase B（2 worker・ラウンドロビン61/60・disjoint）**: 各workerはphase Aの
   split recordをseedに自分の `--only` リストのみ実行。
3. **merge**: slice_partition.js merge（done重複検出つき・重複0）。
   計553 record（432 splits + 121 dones）。
4. **検証結果（output/parallel-verification.json）**:
   - **per-slice done record 121/121 byte-identical**（逐次参照との全一致・不一致0）。
   - **merge後会計が逐次と完全一致**: doneC=1,221,596,464（=e・100%）・pendC=0・
     不変式OK・leaves/closed/closedMultSum/cyclic/nodes全フィールド一致。
   - ファイルのrecord順は逐次（split/done交互）とmerge（splits先導）で異なるため
     ファイルとしてはbyte-identicalでない（当然・会計とrecord集合が検証対象）。
   - なおworker 2個はwhale grind 2プロセスが既に両coreを占有する中で実行した
     （4プロセス/2core・elapsed 24.3s/19.6sは競合下の値でspeedup計測ではない）。

## production recipe（whale grindの並列化・resume可能）

```sh
# 1. phase A: 純split展開（DPのみ・秒単位。既存recordのsplit行をseedにすればresume）
node canon65par.js canon-slice65 --plan plan65.jsonl --rep R --out splits.jsonl \
  --thresh T --budget-ms B --only empty.txt
# 2. partition: pending全葉をN分割（disjoint・全葉を網羅・取りこぼしはpendC>0で検出）
node slice_partition.js partition splits.jsonl N only
# 3. workers: 各workerは自分の出力ファイルへ（1ファイル共有禁止）
for i in 0..N-1: cp splits.jsonl w$i.jsonl
  node canon65par.js canon-slice65 --plan plan65.jsonl --rep R --out w$i.jsonl \
    --thresh T --only only-w$i.txt
# 4. merge（done重複があればthrow）
node slice_partition.js merge splits.jsonl merged.jsonl w0.jsonl w1.jsonl ...
# 5. 検査: pendC==0 ⟺ 軌道完走・cyclic総和が証明値入力
node progress65.js merged.jsonl <e>
# 6. 次の窓へ: merged.jsonl を次のphase Aのseedにする
```

## critical pathへの含意

- rep 269329（k2・s1・h8・e=1,029,816,560,841,112）の単一プロセス見積り~91日は、
  **N coreでN分割すれば壁時間≈91/N日**（phase AはDPのみで数秒・mergeは集合和・
  どちらも無視できる規模）。24スレッド級の端末なら4〜8並列で11〜23日、
  複数レーン/複数セッションの分担も同じ枠組みで厳密にmergeできる。
- 並列化は「同じ仕事を速くする」だけで、探索順・枝刈り・証明の内容は一切変えない
  （per-record byte一致が保証）。verdicts不消費・証明値の意味は逐次と同一。

## 開示

- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)<=64 は open。本キットは証明基盤の
  実装検証であり勝敗の断定要素を含まない。verdicts 不消費。
- 検証は単一rep（273223）・2 workerの有限検証である。ただし一致の根拠は
  「sliceがprefixの純関数」という構造性（全称）であり、worker数・repに依存しない。
- canon65par.js は公刊エンジンの派生（patch 2 hunk・diff公開）。公刊canon65.jsの
  sha256は不変。
