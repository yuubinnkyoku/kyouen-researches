---
id: K2221
title: "colprof6: colprof5＋チェックポイント/再開エンジン（探索論理node-exact・再開完全性を多重度中断で全フィールド検証）とその最初の応用 (9,9)@17 SAT 431n——cap(9,9) ≥ 17 の発見実行"
kind: theorem
status: proved
topics: [circle-4, collinear-4, 2d-grid, capacity, engine, checkpoint-resume, reset-resilience, explicit-witness]
aliases: [colprof6, checkpoint resume colprof, resume exact, cap 9 9 17 sat, reset wave resilience]
relations:
- type: extends
  target: K2164
  note: colprof5（多ワードビットマスク健全エンジン）の後継。探索論理（traversal順・枝刈り・計数・証人報告）はcolprof5と同一で、追加は運用面のみ（dfsパス記録・dfs入口での原子的ckpt書き込み(tmp+rename)・startChoiceチェーンによる再開・進捗印字）。依存 ablib.js/twod_capacity3.js は出版pinとbyte-exact。
- type: uses
  target: K2201
  note: 較正3点 (7,7)@14 SAT 28074n・(7,7)@15 UNSAT 686004n・(8,9)@17 SAT 3036866n がcolprof6 fresh実行で出版colprof5値と全フィールド一致。最初の応用として (9,9)@17 が SAT 431n で cap(9,9) ≥ 17 を発見（証人はK2201に帰属）。
- type: related
  target: K2160
  note: 再開可能性は対角連鎖の証拠には影響しないが、リセット波（約1〜1.5h間隔で長時間プロセスを殺す・2026-12-13 0105zセッションで (8,9)@18 を2回・並走n=34を1回殺害観測）への構造的対策。satcheck系（fast-satcheck-2等）が既に持つckpt能力をcapacity系（colprof系）にもたらす。
---

# colprof6: checkpoint/resumeエンジンとnode-exact再開検証

## 設計

- 探索はcolprof5と同一（node-exact）: dfs(x, placed, m, used) は列ごとの
  部分集合（kmax=3）と補題S和ビットセット枝刈りを使う完全探索。
- ckptは**dfs入口（nodes++直前）**に壁時間ゲートで書く。記録は
  {x, placed, path=[{x,s,c}×深さ], nodes, sumPruned, checks, wallMs}。
  書き込みは tmp+rename の原子的二段階（kill途中でも旧・新のいずれか有効）。
- 再開はpathをstartChoice連鎖として再生: 各祖先フレームは記録選択を
  **計数せず**適用し、子から戻った後に自レベルのループを記録選択の直後から
  **計数あり**で継続する。最深フレームのekshaust後に親ループへ巻き戻る
  元実行のトラバーサルを正確に再構成する。祖先再入はnodes++もckpt書き込み
  も行わない（ckpt時点で未計数の最深入口のnodes++のみ有効）。

## 検証（すべてPASS・transcriptはキット同梱）

1. fresh較正: (7,7)@14 SAT 28074n・(7,7)@15 UNSAT 686004n（sumPruned/checks
   も一致）——出版colprof5値と全フィールド一致。
2. 再開完全性 (7,7)@15 UNSAT: TIMEOUT中断×3＋再開で完走し、nodes/sumPruned/
   checks が非中断実行と**全フィールド完全一致**（686004/21663467/3115332176）。
3. 再開完全性 (8,9)@17 SAT: TIMEOUT×2＋SIGKILL×1（計3プロセス断絶）を挟んで
   完走し、nodes/sumPruned/checks 3036866/231770054/35096081793 と
   **証人配列が出版colprof5較正と完全一致**。
4. 開発中に検証スイートが捉えた2バグ（開示）: 初版は最深フレームのみ再入し
   そのexhaustで探索打ち切り＝偽UNSAT（不健全）。第2版は祖先再入を二重計数
   （686011 vs 686004）。両方修正済みで、スイートが全深度で再開経路を
   経由しているため信頼根拠はこのスイート自体。

## 最初の応用: (9,9)@17 SAT

- 431 nodes・96 ms・witnessVerified=true（engine内verify3d・C(17,4)全組）。
- 出版pin verify_witness.py（行列式族）で WITNESS-OK。
- **出版pin colprof5単体での再現（0105zアドエンダム）**: colprof5
  （1415zキットpin・sha256 894cb0ff...）で (9,9)@17 を再実行し
  SAT nodes=431・sumPruned=34799・checks=4912521・証人配列がcolprof6実行と
  完全一致（キット `output/cp5_9x9_17_recheck.json`）。cap(9,9) ≥ 17 は
  新エンジンに依存しない: 2エンジン（colprof5 pin・colprof6）×
  2述語族（Ptolemy/有理・行列式）がすべて一致。
- 帰属する数学的主張（cap(9,9) ≥ 17・対角線列 a=1..9 の更新・a+7タイト性
  のa=9での不成立）は K2201 の該当セクションに記載。

## 第三者検証（0150z 長期レーン・XCHECK-0150Z OK）

- 独立検証キット
  `research/experiments/2d-cap99-17-colprof6-0105z-thirdparty-xcheck-0150z-20261213/`。
- 輸送pin: 22/23 byte-exact（READMEのみ差異: マニフェスト生成後に付録が
  追記・付録を除く先頭99行の再構成がmanifest pinとbyte-exactで説明済み）。
- エンジン再実行（全てms以外全フィールド一致）: (9,9)@17 SAT 431n・
  (7,7)@14 SAT 28074n・(7,7)@15 UNSAT 686004n fresh・**再開完全性 (7,7)@15:
  TIMEOUT(4s)中断×3＋再開で完走し全フィールドが非中断実行・出版値と
  完全一致**（出版スイートの独立再現）・(8,9)@17 fresh SAT 3036866n
  （証人配列も出版較正と一致）・出版pin colprof5（sha256 894cb0ff照合）
  による(9,9)@17再現・出版pin verify_witness.py再実行byte-exact。
- 独立幾何検証（新規実装・純Python整数Bareiss+外積共線・エンジン族・
  出版verify_witness.pyとコード無共有）: (9,9)@17・(8,9)@17 両証人が
  C(17,4)=2380全クアッド安全（WITNESS-OK）。
- node-exact性・再開完全性・新エンジン非依存性の主張は第三者再現で確認。

## キット

`research/experiments/2d-cap99-17-colprof6-0105z-20261213/`
（colprof6.js・pin 3件・較正2・再開transcript 2式・(9,9)@17結果+log・
独立検証出力・MANIFEST-sha256・fetch-back検証は出版コミット参照）。

## エピステミック状態

- colprof6の再開機構は有限計算の運用保全であり、いかなる無界命題の証明にも
  昇格しない。11×11空盤はUNKNOWNのまま。verdicts不消費。
- check.py/build.py未実行（repo checkoutなし・慣例開示）。
