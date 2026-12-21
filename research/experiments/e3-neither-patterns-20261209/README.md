# e3-neither-patterns-20261209

E3: neither問題のパターン分解（局所合同式障害の全数調査）と 10×窓完全点センサスの機械検証キット。
s11高速レーン 2026-12-09 第19セッション。K1978 / K1979 の正本は `research/knowledge/items/`。
前キット `e2-split-flip-20261209`（K1975〜K1977）の直接の続き。

## 記号（K1975と共通）

原始分岐 M:N = p²:q²（gcd(p,q)=1）、C = |p−q| [pos] / p+q [neg]、
ラベル形分岐方程式 aL·w² − bL·r² = cL:
pos: aL = 9pq+2C², bL = pq, cL = −2C² / neg: aL = 9pq−2C², bL = pq, cL = +2C²。
s± := r±3w（main判定 C|s⁺、flip判定 C|s⁻、K1974統一判定）。
被覆単位: C の素因数分解を ℓ^k の族に分け、奇素数冪 ℓ^k と 2^t (t≥2) を1単位、
v₂(C)=1 のとき 2 は奇部分と併合（K1975 T4）。

## 定理・補題（紙証明つき、本キットが機械検証。K1978）

- **補題R**: すべての分岐点（分岐方程式の全整数点）で r² ≡ 9w² (mod C)。
  導出: aL ≡ 2C²・bL·r² ≡ −σ2C² (mod C) を分岐方程式に代入（gcd(C,pq)=1 を使用）。
  census 668行（336キー）全点で検証済み。
- **パターン分解の漏れ無性**: 分岐点の s⁺ mod C の取り得る値（パターン β）は
  C の被覆単位ごとの ±3 の符号選択（2^k 通り、k=被覆単位数）と v₂(C)=1 の場合の
  奇部分への +1 リフトで過不足なく列挙される。8|pq となる分岐は110中0個
  （v₂(pq) ≤ 2、max=2）で、T4の 8|pq 場合は空。
- **T4'（実効単位精緻化）**: T4の不可能条件を被覆単位の個数で精確化:
  **被覆単位数 ≤ 1 の分岐は neither を持たない**（全点が main か flip の少なくとも
  一側で有効）。110分岐中 **15分岐が不可能**（旧T4の8分岐 + 新規7分岐）:
  pos(2,1) C=1、neg(1,1) C=2、neg(5,4) C=9=3²、neg(25,13) C=38=2·19、
  neg(29,17) C=46=2·23、neg(277,145) C=422=2·211、neg(53,41) C=94=2·47、
  neg(65,41) C=106=2·53、neg(1368457,710905) C=2079362=2·1039681、
  neg(52,29) C=81=3⁴、pos(25,2) C=23、pos(16690,593) C=16097、
  neg(436,293) C=729=3⁶、neg(3977,2105) C=6082=2·3041、pos(257,34) C=223。
  新規7分岐はすべて C = 2·奇素数冪型（v₂(C)=1 で2が奇部分に併合され単位数1）。
  残り **95分岐が候補**（原理可能）。
- **補題S3**: 任意のパターン β について N_β = 4(aL−bLβ²)cL は
  N_β ≡ (2β·bL·r₀)² (mod aL)。よって mod aL の局所障害は
  x = 2β·bL·r₀ で常に可解（構造的）。600/600 混合リフトで機械検証。
- **補題S1**: mod bL の奇部分 odd(pq) は x = 4C²·i（i² ≡ −1 mod odd(pq)、
  i = w₀ mod odd(pq)）で常に可解。600/600 検証。
- **補題S2**: mod C² は v_ℓ(N_β) ≥ 3k ≥ 2k（ℓ^k‖C）で常に可解。600/600 検証。

## 主な機械結果（run1/run2 共通、TOTAL_BAD=0）

1. **局所可解性センサス（消極的結果、K1979）**: 95候補分岐の全パターン
   （756割当、808リフト、うち混合600）の局所合同式 N_β = x² が
   **すべての素因数冪で可解**。局所合同式障害ではどの候補分岐も
   neither から排除できない。neither の有無は大域問題（Pell軌道）。
   S1/S2/S3によりこの可解性は構造的（偶然ではない）。
2. **10×窓完全点センサス**: 窓 |w| ≤ 330736960, |r| ≤ 440000000
   （E2のboxの10倍）で95候補分岐の全整数点を完全列挙
   （総16,992,208反復、5チャンク、増分フィルタ+二次合同類）。
   **総412点: main 180 / flip 180 / both 48 / neither 4 / beyond 4**。
   - **新規neither点ゼロ**。窓内neitherは pos(89,17) の既知4点 (±55,±219) のみ。
   - **beyond-box新点**: pos(8753,850) の (±30051618,±152612263) 4点
     （main 2 + flip 2）。in-box点 (±7731468,±39263005) と合わせ
     2軌道（mixed: main+flip）。
   - main=flip=180 は r→−r 対称性と整合。
3. **census較正**: forward（発見main有効点がcensusに無い: mm）・
   reverse（censusキーが発見点に無い: rm）とも全95分岐で 0。
   iter==est 全分岐で一致（floorDiv台帳）。on-branch・補題R・被覆単位割切り性
   全点で検証済み。
4. **クロスチェック**: 10×窓の in-box 408点から15不可能分岐のcensus点152点
   （main 42+flip 42+both 68）を差し引くと E2 の 1×box 全列挙
   （220/220/116/4）と完全一致。census main-valid 336キーとも一致。
5. **quartet/family構造**: pos(89,17) のboth点 (±225492,±897804) は
   neg(46804,28013) のboth点 (±1321767,±897804) と r 値を共有、
   pos(21865,3074) のboth点 (±225492,±995923) と w 値を共有。

## 実行方法

```sh
node scripts/e3_neither_patterns.js analysis     # S0-S6（入力ピン・補題R・T4'・S1-S3・S5・チャンク計画）
node scripts/e3_neither_patterns.js search 1     # チャンク1..5（10×窓完全点列挙）
```

決定論的（Date/乱数なし、MR底・rhoのcラダー・探索順固定、BigIntのみ）。
2回実行 byte-identical（analysis 92a3d66c…、search-1 f5eaff9f…、
search-2 e6f1c4bb…、search-3 e92bbba8…、search-4 afe250a6…、search-5 d10a098e…）。

## ファイル

- `scripts/e3_neither_patterns.js`: 検証器（analysis / search <n> の2ステージ）
- `scripts/branches_110.txt`: K1947 110分岐表（sha256 e9935149…、repo正本と同一）
- `scripts/e2_w_census_span16m.log`: K1947 census 668行（sha256 ef6249ba…、正本と同一）
- `output/run1/`, `output/run2/`: 検証ログ6本ずつ（対ごとにbyte-identical）
  - `analysis.log`: センサス・補題R・T4'分類・S3/S1/S2・pos(89,17)深掘り・チャンク計画
  - `search-1.log` 〜 `search-5.log`: チャンク別完全点列挙（点ごとの分類・検査つき）

## エピステミック状態

- 補題R・S1・S2・S3・T4' は紙証明つき全称命題。機械検証（TOTAL_BAD=0）は補強。
- 局所可解性センサス「全リフト可解」は全称（95候補×全パターンの有限完全列挙）。
- 10×窓センサスは有限計算（computed）。窓外のneither軌道の有無は open。
- 11×11 空盤のs11最終問題は UNKNOWN（本キットは消費しない）。
- check.py/build.py 未実行（repo checkout なし・パソコン到達不可・慣例開示）。
