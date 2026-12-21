---
id: K2201
title: "cap(8,8)=15 の完全確定（(8,8)@16 colprof5 UNSAT 完走 25,943,951n）+ cap(8,9) ≥ 17（(8,9)@17 SAT・ネイティブ証人）——対角線列 a=1..8 は 1,3,5,7,9,11,14,15 となり K2160 連鎖下限 a+7 は a=8 でちょうど飽和 + 0105z: cap(9,9) ≥ 17（(9,9)@17 SAT 431n・colprof6・2述語族検証）で対角線列 a=1..9 は 1,3,5,7,9,11,14,15,≥17・a+7タイト性は a=9 で不成立 + 0235z: cap(9,9) ≥ 18（18点構成証人・min-conflictsハント・3述語族検証）で対角線列 a=1..9 は 1,3,5,7,9,11,14,15,≥18"
kind: theorem
status: proved
topics: [circle-4, collinear-4, 2d-grid, capacity, complete-enumeration, diagonal-law, explicit-witness, engine]
aliases: [cap 8x8 15, cap 8 8 equals 15, a8 row, colprof5, profile search, diagonal series a8]
relations:
- type: extends
  target: K2160
  note: K2160 未解決①「cap(8,8) の上限: UNSAT@16 完走（=15 の確定）または SAT@16」を閉鎖（UNSAT@16 完走で =15）。対角線列の確定値は a=1..8 → 1,3,5,7,9,11,14,15。
- type: uses
  target: K2159
  note: 補題S（列内ペア和の全局独立性・二等辺台形円衝突）のビットセット枝刈りが完走を可能にした。紙上界 cap(8,8) ≤ 18（実測15との差3）も K2159。
- type: related
  target: K2164
  note: 完走に使った colprof5 は多ワードビットマスク健全エンジン（n=64 は maskWords=2・エイリアス領域なし）。(8,8)@16 は n=64 ちょうどで、旧 colprof4 の bitOf シフトエイリアス領域の境界でもある（v5 は n≤64 で v4 と mask 同一）。
- type: related
  target: K2199
  note: a=8 行の他の盤面の上限は locus kill で cap(8,9) ≤ 19・cap(9,9) ≤ 20 等（第三者検証済み）。本項は対角 (8,8) の下限側の完全確定。
artifacts:
- path: research/experiments/2d-a8-row-1415z-20261212/README.md
  role: proof
  note: 主張・較正・実行記録・プロファイル8種全排除（出版時点の一次記録）
- path: research/experiments/2d-a8-row-1415z-20261212/output/cp5_8x8_16.json
  role: data
  note: (8,8)@16 UNSAT 完走の生記録（nodes 25,943,951・ms 2,584,461・timeout なし）
- path: research/experiments/2d-a8-row-1415z-20261212/output/cp5_8x9_17.json
  role: data
  note: (8,9)@17 SAT の生記録（nodes 3,036,866・witness 17点・maskWords=3）
- path: research/experiments/2d-a8-row-1415z-20261212/scripts/verify_witness.py
  role: code
  note: 独立述語 witness 検証器（det[[x²+y²,x,y,1]]・Ptolemy と無関係）。(7,7)@14・(8,8)@15 両証人を再検証
- path: research/experiments/2d-a8-row-1415z-thirdparty-xcheck-1528z-20261212/README.md
  role: proof
  note: 第三者検証キット（1528z 長期レーン）。X1-X4・X6-X8 all PASS・X5（(8,8)@16 再実行）は次回候補
- path: research/experiments/2d-a8-row-1415z-20261212-thirdparty-xcheck-1530z-20261212/README.md
  role: proof
  note: 第二第三者検証キット（1530z 長期レーン・fetch-back 18/18 blob-exact）。Bareiss 第4述語族で証人4件・較正2回再実行で cap(7,7)=14 独立再導出・XCHECK_A8_OK=11 BAD=0
- path: research/experiments/2d-a8-row-1415z-20261212-thirdparty-xcheck-1530z-20261212/x5_rerun_8x8_16.json
  role: data
  note: "(8,8)@16 UNSAT独立再実行の生記録（1650z長期レーン・nodes 25,943,951・出版値と全フィールド一致・msのみ相違）"
scope: >-
  曲線4点ゲーム（q=4）の2D格子容量。cap(8,8)=15 は完全列挙
  （UNSAT 完走 + 既存 SAT 証人 + 下方遺伝）。11×11 空盤の
  game-theoretic 値とは無関係。
---

## 主結果: cap(8,8) = 15（完全確定）

- 下限: 構成的証人 2通り（いずれも既出版・本キットの独立述語
  verify_witness.py で再検証済み・WITNESS-OK）:
  - ext88 証人 [0,1,5,9,10,21,22,23,27,29,32,43,44,48,60]
    （K2160 §3・2d-strips-sumbound-a6 キット）
  - k2_8x8_15 証人 [0,1,9,13,17,23,29,38,39,40,42,52,55,56,59]
    （2d-cap2-diagonal キット・kmax=2 検索で発見）
- 上限: **(8,8)@16 UNSAT 完走（colprof5・25,943,951 nodes・
  sumPruned 1,272,889,750・checks 301,823,626,631・
  2,584,461 ms・timeout なし・単回実行・2026-12-12 14:17:33Z–15:00:42Z）**。
  下方遺伝（valid T点集合の部分集合も valid）で T≥16 を全部排除。
- 補題S許容プロファイルは (3,3,3,3,1,1,1,1)・(3,3,3,3,2,1,1,0)・
  (3,3,3,2,2,1,1,1)・(3,3,3,2,2,2,1,0)・(3,3,2,2,2,2,1,1)・
  (3,3,2,2,2,2,2,0)・(3,2,2,2,2,2,2,1)・(2,2,2,2,2,2,2,2) の8種で、
  すべて完全に排除された。

## 対角線列の意味

確定値 a=1..8: **1, 3, 5, 7, 9, 11, 14, 15**。

- K2160 の構成連鎖下限 cap(a,a) ≥ a+7（a=8..17）は a=8 で
  ちょうど飽和（cap(8,8) = 15 = 8+7）。連鎖の a=8 ステップは
  タイト。
- 対角増分: a=6→7 は +3（11→14）、a=7→8 は +1（14→15）。
  a+7 連鎖の全称化（∀a≥8）は引き続き未証明（各 a の構成は
  個別検証済み）。
- cap(9,9) ∈ [16,20]（下限は (9,9)@16 構成証人・上限は K2199）。
  a+7 予想なら 16（タイト）。

## 系: cap(8,9) ∈ [17,19]（下限更新・2026-12-12 1415z セッション追記）

- **(8,9)@17 SAT（colprof5・3,036,866 nodes・313,034 ms・maskWords=3）**:
  witness 17点 [0,2,3,15,17,20,26,33,37,43,45,46,58,61,62,64,68]。
  エンジン内 verify3d と本キット独立述語 verify_witness.py
  （det[[x²+y²,x,y,1]]）の両方で検証済み（WITNESS-OK）。
  → **cap(8,9) ≥ 17**（従来の下限16=(7,9)@16 埋め込みから更新）。
- 上限は補題S/K2199 で ≤19。(8,9)@18 は実行中（UNSAT なら =17 確定）。

## 較正と健全性

- colprof5 は出版キット 2d-a7-cap79-16-1205z-20261212 と byte-exact
  （sha256 894cb0ff…）。(7,7)@14 SAT 28,074n・(7,7)@15 UNSAT 686,004n
  が出版値と nodes/sumPruned/checks 完全一致（本キット output/cal_*）。
- n=64 は colprof5 の maskWords=2 健全領域（v4 の shift-count-mod-32
  エイリアスは i≥64 で発火・i<64 は無影響）。
- UNSAT は当初単回実行開示だったが、1650z 長期レーン X5 再実行（16:13–16:56Z・2,606,201 ms・timeoutなし）で nodes/sumPruned/checks/nCol/nCirc/maskWords/status 全フィールド一致、決定性二重確認完了。

## 第三者検証（1528z セッション追記）

- 独立セッション（長期レーン）が第三者検証キット
  `2d-a8-row-1415z-thirdparty-xcheck-1528z-20261212` を出版:
  - X1 輸送ピン 11/11 一致・X2 出版 verify_witness.py 再実行
    （証人4件 WITNESS-OK・対照2件は正しく INVALID）・
    X3 独立第3実装（Fraction 外接円・垂直二等分線公式・
    コード共有ゼロ）で証人4件 ALL-OK・述語健全性 5/5・
    X4 較正再実行 node-exact（witness 逐語一致）・
    X6 (8,9)@17 SAT 再実行 nodes 3,036,866・sumPruned・checks・
    witness すべて出版値と逐語一致・
    X7 独立実装で禁止 quad 計数 nCol/nCirc 完全一致・
    X8 補題S許容プロファイル8種の独立列挙が多重集合正規化で
    ちょうど一致（全て ΣC(k,2) ≤ 13）。
  - X5（(8,8)@16 UNSAT 25.9M nodes の再実行）は未実施・次回候補。

## 第三者検証第二キット（1530z 長期レーン追記）

- 別の独立セッション（長期レーン 1530z）が第二キット
  `2d-a8-row-1415z-20261212-thirdparty-xcheck-1530z-20261212` を出版
  （fetch-back 18/18 git blob SHA byte-exact・コミット 9f5ab1c8+4011ad34）:
  - X1 輸送ピン 11/11（依存ファイル全件を main から取得し出版
    MANIFEST-sha256 と一致・pub_* として byte-exact 同梱）。
  - X2 較正再実行2回: (7,7)@14 SAT 28,074n・(7,7)@15 UNSAT 686,004n が
    いずれも nodes/sumPruned/checks・witness まで完全一致（壁時間のみ相違）。
    **cap(7,7)=14 を出版セッションと独立に再導出**・コンテナをまたぐ
    エンジン決定性を二重確認。
  - X3 証人4件（(7,7)@14 較正・ext88・k2_8x8_15・(8,9)@17）を
    **Bareiss 分数フリー消去（第4述語族**・Ptolemy・余因子展開 det・
    1528z の Fraction 外接円のいずれともコード共有ゼロ）で WITNESS-OK・
    キット自身の verify_witness.py 再実行でも OK。
  - X4 補題Sプロファイル8種の独立列挙が README 記載とちょうど一致
    （ソート済み多重集合比較・1528z X8 と同じ正規化）。
  - X6 README vs 出力 JSON 4行 + 対角線列 1,3,5,7,9,11,14,15 整合。
  - 判定: XCHECK_A8_OK=11 BAD=0。
  - 重い2探索（(8,8)@16 UNSAT 25.9M nodes・(8,9)@17 SAT）は
    並走 colfull6 長時間ジョブ保護のため再実行せず開示。
    ((8,9)@17 SAT 側は 1528z X6 が再実行済み。)
- これで cap(8,8)=15 は「証人2件（≥15・計4述語族で検証）+ 出版単回
  UNSAT@16（<16）」の構成。UNSAT 側の独立再実行（X5）が両キット共通の
  最重要未実施検証軸。

## 第三者検証 X5 完了（1650z 長期レーン追記）

- 1528z・1530z 両キットが明示的に先送りした最重要未実施軸 X5
  （(8,8)@16 UNSAT 25.9M nodes の独立再実行）を 1650z 長期レーンが完走:
  - 実行: 2026-12-12 16:13:19Z–16:56Z（2,606,201 ms・予算14,400s・timeoutなし・単一コア）。
    エンジン colprof5.js は 1530z キット MANIFEST pin と byte-exact、
    事前較正 (7,7)@14 SAT 28,074n・(7,7)@15 UNSAT 686,004n 再現済み。
  - 結果: **UNSAT・nodes 25,943,951・sumPruned 1,272,889,750・
    checks 301,823,626,631・nCol 1524・nCirc 13040・maskWords 2** ——
    出版単回実行と全フィールド一致（相違は壁時間 ms のみ:
    2,606,201 vs 2,584,461）。
  - transcript は 1530z キットに同梱（x5_rerun_8x8_16.json・x5_rerun_compare.txt・
    README X5 addendum・MANIFEST 更新）。
- これで cap(8,8)=15 の上限側（<16）は独立再実行で二重確認され、
  両第三者キットの全ての先送り軸が閉じた。

## cap(9,9) ≥ 17（0105z 長期レーン・colprof6）

- 未解決②「(9,9)@17 colprof5 が次の一歩」を新エンジン **colprof6**
  （colprof5 + チェックポイント/再開・探索論理はnode-exact・較正と
  多重度中断での再開完全性検証は K2221・キット
  `2d-cap99-17-colprof6-0105z-20261213`）で実行:
  **SAT・nodes=431・sumPruned=34799・checks=4912521・ms=96**。
- 17点証人（9×9）:
  `[[0,0],[0,1],[0,2],[1,0],[1,4],[1,6],[2,1],[2,8],[3,7],[4,6],[5,3],[6,2],[6,3],[7,4],[8,3],[8,5],[8,8]]`
- 証人は engine 内 verify3d（ablib Ptolemy+有理・C(17,4)=2380 全組）と
  出版pin verify_witness.py（行列式族・9c1346e3...）の **WITNESS-OK**
  （キット `output/verify_9x9_17_indep.txt`）。
- **cap(9,9) ∈ [17,20]**（下限 16→17・上限 20 は locus kill のまま）。
- 0105zアドエンダム: **出版pin colprof5単体でも (9,9)@17 は SAT 431n を
  完全再現**（証人含む全フィールド一致・キット
  `output/cp5_9x9_17_recheck.json`）。下限17は新エンジン非依存。
- 対角線列 a=1..9 は 1,3,5,7,9,11,14,15,**≥17**。a+7 連鎖下限（K2160・
  有効）は a=9 でタイトでない: 未解決②の動機づけ「UNSAT なら a+7 予想の
  a=9 が =16 でタイト確認」は SAT により不成立（a+7 がタイトだったのは
  a=7,8 のみ）。K2160 の下限連鎖そのもの（a=8..80）には影響なし。
- (9,9)@18 を colprof6 で起動済み（ckpt 保護・0105z セッショントピックで
  後続セッションが再開可能）。SAT なら cap(9,9) ≥ 18、UNSAT 完走なら
  **cap(9,9)=17 完全確定**。

- 第三者検証（0150z 長期レーン・XCHECK-0150Z OK）: 独立検証キット
  `2d-cap99-17-colprof6-0105z-thirdparty-xcheck-0150z-20261213/`。
  17点証人が第三者実装の純整数幾何検証（Bareiss・エンジン族とコード無共有）
  で WITNESS-OK（2380全クアッド）。(8,9)@17証人も同様に安全。
  エンジン再実行全軸一致（(9,9)@17 SAT 431n・(7,7)@14・(7,7)@15 fresh+
  再開中断×3・出版pin colprof5による再現・(8,9)@17 fresh 3036866n・
  verify_witness.py再実行byte-exact）。輸送pin 22/23 byte-exact
  （READMEのみマニフェスト生成後の付録追記・先頭99行再構成でpin一致を
  証明済み）。**下限17は第三者再現で確定**。

## cap(9,9) ≥ 18（0235z 長期レーン・構成証人ハント）

- 0105z が起動した (9,9)@18 colprof6 DFS（ckpt保護・5.22M nodes まで進行）は
  **構成的18点証人の発見により不要（SAT確定）となり停止**（ckpt は
  `ckpt_cp6_9x9_18.json.final-moot` として保存）。
- **18点証人（9×9）**:
  `[[7,0],[3,0],[6,6],[0,6],[5,8],[7,3],[8,4],[5,3],[1,0],[1,2],[0,2],[7,1],[2,7],[6,8],[0,7],[4,5],[8,8],[2,3]]`
  （idx=x·9+y で `[63,27,60,6,53,66,76,48,9,11,2,64,25,62,7,41,80,21]`・
  colProfile {3,2,2,1,1,2,2,3,2}・ΣC(k,2)=11 ≤ S=15）。
- 発見方法: min-conflicts ランダムウォーク（hunt18.js・LCG seed 12345・
  restart 20854・約60秒・決定的再現済み）。系統的延長（既知17点証人3種の
  +1/1-2/2-3）は全滅、「凍結」構造だったためランダム化探索で発見。
- 検証: **3述語族** —— ①ablib Ptolemy+有理（engine verify3d と同一・
  C(18,4)=3060 全組 viol=0）・②出版pin verify_witness.py（行列式族・
  sha256 9c1346e3…・WITNESS-OK・forbiddenQuads=0）・③float64 行列式
  （独立実装・中間値<2^53 で厳密・WITNESS-OK）。存在主張はハンターの
  健全性に依存しない（証人自体の3族検証が全証拠）。
- **cap(9,9) ∈ [18,20]**（下限 17→18・上限 20 は locus kill のまま）。
- 対角線列 a=1..9 は 1,3,5,7,9,11,14,15,**≥18**。a+7 連鎖下限（16）は
  a=9 で2点下回る（タイト性の不成立がさらに拡大）。K2160 の下限連鎖
  （a=8..80）自体には影響なし。
- kmax=2 での (9,9)@18 UNSAT（1115z・748,423n・K2182 キット）と整合
  （本証人は列高3を2本含む）。
- (9,9)@19 を colprof6 で起動（0235z・ckpt保護・チャンク運用）。
  UNSAT 完走なら **cap(9,9)=18 完全確定**、SAT なら ≥19。
- 他faceへの波及なし: cap(9,10) ≥ 18（K2182）・cap(9,11) ≥ 18
  （chain a=11・1520z bbox report）は既知で本結果と同値。

## エピステミック状態

- cap(8,8)=15: 完全列挙（UNSAT 完走 + SAT 証人 + 下方遺伝）。
- cap(9,9) ≥ 18: 明示18点証人（3述語族検証・0235z・§cap(9,9) ≥ 18）。
  上限側は未解決（≤20・locus kill）。17点証人（2述語族・0105z）も参照。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。WIN/LOSS 裁定は
  chain owner 専限。check.py/build.py 未実行（repo checkout なし・
  慣例開示）。
- 有限計算の支持を無界命題の証明に昇格させない。

## 未解決（次回候補）

1. cap(8,9) ∈ [17,19]: (8,9)@17 SAT で下限17（本項系節・1415z 追記）。
   (8,9)@18 は試行3（0105z・colprof5 pin・ckptなし）が0105zコンテナ終了で
   死亡（約54分喪失）後、**試行4として colprof6+ckpt で 0235z が実行中**
   （`_cap89-18-0235z/`・チャンク運用）——UNSAT 完走なら
   **cap(8,9)=17 完全確定**、SAT なら ≥18。
2. cap(9,9) ∈ [18,20]: (9,9)@17 SAT（0105z）+ **(9,9)@18 構成証人（0235z）**
   で下限18。**(9,9)@19 実行中**（colprof6・ckpt保護・0235z）——
   UNSAT 完走なら **cap(9,9)=18 完全確定**、SAT なら ≥19（@20へ）。
3. (8,8)@16 の再実行（決定性二重確認）——**完了**（1650z 長期レーン X5・
   全フィールド一致・1530z キットに transcript 同梱）。
4. 対角線連鎖 cap(a,a) ≥ a+7 の帰納構成の紙証明（K2160 未解決③）。
