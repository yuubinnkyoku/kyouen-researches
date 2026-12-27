# 2026-12-26 y23 C7 seeded far probes PASS — type-machine 11-feature transcription fix, y22 K1257 C7 full reproduction, y23 clip-48 confluence confirmed

**種別**: long-lane (2245z) 実験記録。`K1258` は **observed のまま**（C7 は昇格しない）。
**11×11 空盤は UNKNOWN のまま**。二石 root {49,60}/{59,60}、S2 {59,60}、classes 1/2/4 は本 family と無関係で未解決。

## 1. 成果

1. **タイプ機の転写バグを特定・修正**（本セッションの最重要事実）。前セッションの「y22 C7 再現で confBad=97,737」「y23 clip48 で confBad=99,203（全 sentinel 91,949）」は、公開 `type_of22` の転写漏れによる**偽 conflict** だった。正しいタイプは 6 座標 clip 特徴のみでなく **11 特徴タプル**
   `(x==y, z==0, z%2, x%2, R%2, clipw(x-z), clipw(R-x), clipw(R-z), clipw(R-x-z), clipw(R-2x), clipw(R-2z))`
   （`verify_y22_universal.py` L781-786、K1257 実験 dir）。修正後は y22/y23 とも confBad=0。
2. **y22 C7 完全再現**（seed 20261222、200k probes、y=22 幾何、clip 46/47、11 特徴タイプ、完全効果 = cand22 + sorted opts22〔cand21 B-child〕、空レジストリ）: **points 200,000, idBad 0, confBad 0, 新規タイプ 8,685**。公開機 K1257 の `audit.json` C7（200,000 bad 0）と完全一致。これにより **probe 列と CPython randrange 語消費が確定**した（init_by_array、tempering、`getrandbits(k)=genrand>>>(32-k)`、`_randbelow(n)` の `k=n.bit_length()` 棄却ループ、1 引数 `randrange(4)` の等価性）。
3. **y23 版 C7 実行**（seed 20261232 = 系列 20261192/20261202/20261212/20261222 の続き、y=23 幾何 x>=23・tail window x+z+24、clip 2y+2=48 sentinel 49、11 特徴タイプ、完全効果 = cand23 + sorted opts23〔cand22 B-child〕）: **points 200,000, idBad 0, confBad 0, 新規タイプ 8,968**。
   - idBad=0 は K1258 閉形式の **200,000 点追加 identity 検証**（本レーンの preflight/C1d/C12r(z=0..92)/C2b/C1b に積み増し）。
   - confBad=0 は **clip 48/49 タイプ機がこの probe 集合で confluent** であることの実測。前セッションの「y23 の clip 窓は confluence を破る」という観察は**転写アーティファクトとして撤回**する。

## 2. 転写バグの構造（再発防止）

merge 領域 `x <= z-y-1` の値は `single_token_val(x+y, R)` で、**x と R の偶奇に依存**する。6 座標 clip 特徴は、すべてが sentinel（±47）に落ちたときにこれらの偶奇を区別しない。公開タイプの先頭 5 特徴（x==y フラグ、z==0 フラグ、z%2、x%2、R%2）がこの偶奇を明示的にタイプに載せているため、値はタイプから一意に決まる。

** witness ペア**: `(z,x,R)=(200,100,150)` 値 0 と `(200,101,151)` 値 1 は 6 座標タイプ `(-47,47,-47,-47,-47,-47)` を共有するが、11 特徴では x%2/R%2 が異なるため別タイプ。6 座標 draft では y22 C7 で 97,586 件の偽 conflict を生んだ（実測）。y23 draft（bug 入り probe 列）では 99,203 件（うち全 sentinel 91,949）。

**教訓**: タイプ機・閉形式の転写は「幾何的に自然な特徴」で再構成せず、**公開コードのタプル構造を逐語**で写す。転写元の該当行（L781-786）を最初に全文読むべきだった。

## 3. MT19937 / randrange 互換性の確定経緯

- known-answer: `MT(0).random53() === 0.8444218515250481`、`MT(1).random53() === 0.13436424411240122`（CPython `random.Random(0)/(1).random()`）。PASS。
- 語消費は `Lib/random.py` の `_randbelow_with_getrandbits`（`k = n.bit_length()`、棄却ループ）と `_randommodule.c` の `getrandbits` fast path（`genrand() >> (32-k)`、k<=32）に一致。1 引数 `randrange(4)` は `randrange(0,4)` と同一語消費。
- **決定的な検証は y22 完全再現**: 同一 seed・同一幾何で idBad=0・confBad=0（完全効果）となり、K1257 の実測（200,000 bad 0）と一致した。probe 列が CPython と異なれば 200k 点の confluence 照合で不一致が露出するはずで、一致は probe 列の正確性の強い証拠。
- なお前セッションで発見・修正済みだった 3 バグ（tempering の `Math.imul` 誤用、`bitLength` の `Math.floor(n/2)` による kb 破壊、`randrange(4)` 1 引数呼び出しの NaN シフト）はすべて本再現に反映済み。

## 4. y23 C7 の実行詳細

- probe 幾何（y22 機の y=23 平行移動）: `z=randrange(0,3001)`, `x=randrange(23,3001)`, `mode=randrange(0,4)`; mode0: `R=randrange(1,x+z+24)`; mode1: `R=x+z+24+randrange(-3,4)`; mode2: `x=max(23,z+randrange(-30,25)); R=randrange(1,9001)`; mode3: `R=randrange(1,9001)`。skip なしで 200,000 点。
- opts23: `x==23` なら `A=cand22(z,23,R-1)`、他 `A=cand23(z,x-1,R-1)`; `out=[A, cand22(z,x,R-1)]`; `z>=1` なら `1^cand23(z-1,x,R-1)` を追加。
- 最初の 5 probes: `[[2055,2781,3,6613],[2496,2755,3,7218],[1974,351,3,8022],[2260,2255,2,4470],[485,1259,0,220]]`。

## 5. ファイル

- `verify_y23_c7.js`（本実験 dir）: MT19937 known-answer gate + y22 value-half 再現 + y23 C7 完全効果。単一実行・決定論的・fail-closed。
- `output/audit-c7.json`: 上記ゲートと実測値。
- y22 完全効果再現（cand21 B-child 込み）はセッションサンドボックスで実行（`verify_y22_universal.py` の TRANSCRIPTION-CAND21 ブロック逐語転写を使用）。idBad=0, confBad=0, 200,000 点。公開ファイル側は自己完結のため y22 は value-half、y23 は完全効果を再実行する。

## 6. 残作業（次回以降）

- C4/C4t 相当（y=23 box ±60、11 特徴タイプ clip 48/49 の confluence 全スイープ + clip 47 tightness probe: 最初の violation が band bottom `R-z=2y+2=48` を歩く系列 `(60,110,110)` になるかの予言検証）。
- C8/C9 相当（y=23 版 boundary manifolds・v-space shells、閉形式のみで実行可能）。
- C11r 本体（census_rows.py 台帳照合）、C12 z=93..120（ネイティブ専任）、fail-closed 改ざん電池、3 回 byte-identical、K1258 昇格判定はフル 14-check 機の完了後。

## 7. 誠実記録

- 前セッションの「y23 type machine confluent でない」は本ログで**撤回**（原因: 11 特徴中 5 特徴の転写漏れ）。数値 99,203/91,949 は bug 入り probe 列 × 不完全タイプ定義での偽結果であり、いずれも再利用しないこと。
- y22 偽 conflict 97,737（前セッション）も同根。正常化 probe 列 × 6 座標 draft では 97,586（本セッション実測、切り分け用）。
- K1258 は observed のまま。11×11 空盤は UNKNOWN のまま。
