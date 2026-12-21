# circle-65-canon-enum-0830z-20261217 — D4部分集合正準列挙の実装・検証キット

K2565が「次の一手」とした第2段階圧縮（割当軌道代表×pin安定化群Hによる自由部分集合の正準列挙）の実装。
公刊エンジン `grind65_precompute.js`（K2564 kit・git blob `e697ced8aa79fca4e6556707cf3ecf9b27f62aca`）の
1〜1421行目（`modeCensus65on65` の閉じ括弧まで）をベースに、追加セクション `canon_section.js`
（`scripts/` 収録・sha256 `44dbb5fa…`）を連結して単一実行ファイル `canon65.js` を構成する。

## ビルド

```sh
head -1421 grind65_precompute.js > canon65.js
cat canon_section.js >> canon65.js
node --check canon65.js
```

構築済み `canon65.js` の sha256 は `451556e152272cab4927d44b26fcf7960b75f7e49780d7b17018cd4eddd0f48c`
（113,420 bytes）。`grind65_precompute.js` は
`research/experiments/circle-65-m65-grind-groundwork-0635z-20261217/scripts/` から取得する
（`git hash-object` で blob `e697ced8aa79fca4e6556707cf3ecf9b27f62aca` と一致することを確認）。

## 実装の意味論

割当 A=(k, extras) に対し、pin安定化群 H = { g ∈ D4 : g(extras多重集合) = extras }
（恒等を含む）は自由位置 fd に作用し、A の閉じた E' 集合を閉じた E' 集合へ写す
（閉包条件は加重和=0で D4 同変）。`runCaseCanon` は辞書式最小の決定列のみを列挙する:
E' 集合 S が数えられるのは `decString(S) ≤lex decString(g(S))` が全 g ∈ H で成り立つとき。
H 軌道ごとに正準元はちょうど1個なので、多重度 `mult = |H|/|stab(S)|` の総和
`closedMultSum` が直接列挙の閉鎖集合総数（公刊値）を厳密に再構成する。

実装の骨格:
- `pinStabilizerIdx(extras)`: D4 8要素から H を抽出（`D4G` は (x,y)→… の8関数）。
- 位置順 `perm[t][p] = g(dom[order[p]]) のDFS位置`・`invPerm` はその逆。
- `applyDec(i)`/`undoTo(mark)`: 決定ごとに各活性 g の比較ポインタを進め、
  first-diff で解決した g を compacted active list（swap-pop）から外す。
  変更スタック（chKind 0=ポインタ進行/1=非活性化）で厳密 undo。
  S 側が負け（image が小さい）なら枝刈り（st=2）。
- 葉完了処理（重要バグ修正）: `cnt===nE` で `i<nF` の葉では残り位置は暗黙 skip(0)。
  活性 g の比較を nF まで完了させないと、first-diff が葉境以降にある非正準集合が
  通って closedMultSum を過大計上する（リセット前の旧実装で13件で発覚・修正済み）。
  今回の再実装でもこの修正を組み込んだ上で全検証が通っている。
- 多重度は閉鎖集合ごとに `|H|/|stab(S)|`（整数性を assert で機械検証）。

## 検証（すべて本キット `output/` 収録・決定性 byte-identical 2回実行確認済み）

1. **canon-selftest**（`output/canon-selftest.json`）: 7ケース×4チェック全PASS。
   n70 k4/k3/k2（closed 4/28/184・|H|=8）・66on65 idx9=258・idx11=360（|H|=4）・
   idx83=1・n4-m8（closed 1・cyclic 1・|H|=8・cyclic陽性対照を兼ねる）。
   チェックは (a) SETEQ: 正準DFSの閉鎖集合が総当たり正準フィルタ（bruteCanon）と
   集合として完全一致 (b) MULTSUM: closedMultSum が brute 多重度総和と一致
   (c) PUBLISHED: 公刊 closed/cyclic と一致 (d) PARTITION: 全閉鎖集合数が
   closedMultSum と一致（軌道-安定化群による総数再構成）。
2. **canon-mut**（`output/canon-mut.json`）: 8チェック。
   BASE 2（正しい結果が公刊値と一致することを確認）・DROPG DETECTED
   （H から g を落とすと非整数多重度 3/2・7/2 または過大計上 7>4 で検出）・
   PERMSWAP BENIGN（g↔g⁻¹ は H の逆元閉性で同一フィルタ族）・
   OFFBYONE NOT-DETECTED（位置0比較は電池ケースでは非寄与・経験的開示）・
   PERMCORRUPT NOT-DETECTED（末尾位置破壊は first-diff に影響せず・経験的開示）・
   MULTSTAB DETECTED（mult=1 強制で idx11 117≠360・n70k4 1≠4）・
   POS n4m8（正準経路でも実円を cyclic=1 で発見）。
3. **canon-validate66on65**（`output/canon-validate66on65.json`）: 公刊
   `run66on65.jsonl`（circle-65-m66-closure-0435z kit・sha256 `2337d182…`・1,009行）に対し
   **1,009/1,009 完全一致**。`sumClosedMultSum = 10,994,600` が公刊 sumClosed と厳密一致、
   cyclic 全0一致。実行時間約18秒（正準葉合計 237,835,848 = 直接列挙 977,225,994 の24.3%）。
4. **canon-bench**（`output/canon-bench.json`・測定値なので決定性対象外）:
   66on65 idx421/153/0（いずれも extras=[]・|H|=8）で closedAgree 全ケース true。
   leafRatio 7.51/7.52/7.46・正準葉速率 19.4M/12.1M/11.4M per sec・
   **net速度向上 4.56x/4.65x/4.38x**（直接実行時間/正準実行時間）。

## 開示事項

- 本実装は 2026-12-17 の実行環境リセット（プロジェクト史上4回目）で旧実装を喪失した後の
  **再実装**である。旧実装は検証途中で未出版のまま失われた（ユーザー指示の
  「再現不能なローカル状態だけに重要証拠を残さない」違反）。再実装にあたり
  (a) 旧実装で発見済みだった葉完了バグの修正を最初から組み込み (b) 検証電池を
  同等以上の強度で再構成した。ベンチの net は旧実装の実測 3.43x を上回る
  4.38〜4.65x（compacted active list・pointer 比較の同一設計での再実装）。
- `canon-plan65`（census→D4軌道分解・`orbitKey6565`・e不変性/|H|·size=8/totalE機械検証・
  e昇順rep表 `--out`）・`canon-run65`（planからのgrind・複数prefix・resume・maxNodes裏止め）・
  `canon-slice65`（DP計数駆動の適応スライス・c(p)=xr2Count(接尾辞, need−S, effBound−sF)・
  分割不変式 c0+c1=c で order/xr2 配管を機械検証・c=0 スライスはDFSなしで廃棄・
  done/split レコードで resume）も本セクションに含まれる。grind 本体（m=65-on-65 の
  軌道代表処理）は本キットでは未実施（別セッションで resume 窓ごとに進行）。
- 11×11 空盤は **UNKNOWN のまま**。本キットは maxCircle(65)≤64 証明基盤の
  計算量削減実装であり、勝敗の断定要素は含まない。

## 再現コマンド

```sh
node canon65.js canon-selftest > selftest.json
node canon65.js canon-mut > mut.json
node canon65.js canon-validate66on65 --published run66on65.jsonl > validate66on65.json
node canon65.js canon-bench > bench.json
node canon65.js canon-plan65 --census census65on65-full.jsonl --out plan65.jsonl
node canon65.js canon-run65 --plan plan65.jsonl --out run65-out.jsonl [--from N] [--to N] [--emax E] [--rep R] [--prefix "0,10"] [--maxnodes 2.5e9] [--budget-ms 240000]
node canon65.js canon-slice65 --plan plan65.jsonl --rep R --out slice-R.jsonl [--thresh 1e9] [--maxnodes 2.5e9] [--budget-ms 240000]
```

census65on65 の再生成は公刊エンジンの `census65on65` モード
（`node canon65.js census65on65 --out census65on65-full.jsonl`・約170秒）で行う。
