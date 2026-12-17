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

## アドエンダム: whaleスケールへのphase A適用とcluster 5 DP分割木同一性（機械確定）

production recipeのphase A（純split展開・DPのみ）を、1840z第六レーンがgrind中の
両whaleのlive recordに適用した（seed=進行中record・thresh 1e10・`--only` 空ファイル）。

- **269412**: seed 66 done slices（doneCfrac 18.92%時点）→ full split木1,203 split・
  pending葉（c>0）962・4分割 241/241/240/240・不変式OK。
- **269414**: seed 56 done slices（17.00%時点）→ 1,203 split・pending葉972・
  4分割 243×4・不変式OK。
- 展開はgrindとCPUを共有しながら数秒で完了。pending葉は `slice_partition.js
  partition` で即座にN分割できる（partitionリストはrecordから再生可能なので出版外）。
- **cluster 5 DP分割木同一性（269412 vs 269414）**: 同一e（1,961,960,668,680）の
  両軌道のphase A recordをslice単位で比較した結果、**1,203/1,203 split sliceが
  両方に存在し、c0/c1がすべてbyte-identical（不一致0・片側のみ0）**。
  kit Bのcluster 3（269466 vs 269468・461/461）に続く2例目の同一性機械確定で、
  「同一e軌道はDP分割木を共有する」観察の裏付けが強化された。269416・269410継続分は
  同一cluster 5だが本アドエンダムでは未検証（phase A recordがないため）。
- 含意: cluster 5の分割木は軌道間で共有されるため、同一eの未着手軌道（269416等）は
  分割木を再計算せず流用できる可能性がある（検証してから）。
- 出力: `output/phaseA-whale-summary.json`（sha256
  `171b43d3cdb3fcb287f5b2012cdc3fa90118f7ec6d1c3e9460622009e42b6d0a`）。
  元のphase A record（pa-269412/269414.jsonl・各~535KB）は出版recordから
  上記recipeで再生可能なため出版外。

開示（アドエンダム時点）: 11×11空盤は**UNKNOWNのまま**・verdicts不消費。

### 追記: 269410（1645zレーン・レーン横断）でも同一性確認

1645zレーンがgrind中のcluster 5軌道269410の公刊record（175,994B・51 done・475 split・
e=1,961,960,668,680・不変式OK・cyclic 0）に同じphase Aを適用（seed=公刊record・
thresh 1e10・`--only` 空ファイル）した結果、**269412の分割木と1203/1203 sliceで
c0/c1が全てbyte-identical（不一致0・片側のみ0・追加sliceも0）**。

- 3軌道（269410・269412・269414）の分割木がpairwise完全一致。同一性の証拠が
  (a) 別クラスタ（cluster 3・461/461）(b) 同一クラスタ2軌道 (c) **別レーンの
  公刊recordからの独立再現** の3種類になった。
- 269410のphase A適用後: pendSlices=1204・pendC=1,659,739,839,625・doneCfrac 15.40%・
  不変式OK・cyclic 0。leaves/closed（254,080,725）は269412/269414と異なり
  **軌道固有**（kit B cluster 3と整合・分割木のみ共有）。
- `output/phaseA-whale-summary.json` はこの追記を反映済み（sha256
  `7a458edd2d71f5ab95e5df0f555c79c74a1bf3c75c478cf2832130792860ef3c`・1,703B）。
  知識化は K2596（research/knowledge/items/）。

### 追記2: 269416（未主張・空recordから）でも同一性確認 — cluster 5全4軌道確定

未主張whale 269416（cluster 5・同一e・recordなし）に対し、**空recordからの
fresh-start phase A**（`--out` 新規ファイル・thresh 1e10・`--only` 空ファイル・
DPのみ・数秒）を適用した結果、**269412の分割木と1203/1203 sliceでc0/c1が全て
byte-identical（不一致0・片側のみ0）**。これでcluster 5の全4軌道
（269410・269412・269414・269416）のDP分割木同一性が確定。

- 269416 fresh-start phase A後: 0 done・pendSlices=1204・pendC=e・不変式OK。
  **269416は即grind可能な状態**（partition基盤は数秒で再生可能）。
- fresh-start phase Aは事前grind不要なので、未着手のsame-e軌道は
  「分割木の計算・検証」を一切共有元のgrindと独立に用意できる。
- `output/phaseA-whale-summary.json` 更新（sha256
  `0d1ca85992f2088e386288a6d2e7093d027f1fe994ad13c8911adf7924b98ea2`・1,908B）。
  K2596の「269416未検証」は本追記で解消。
