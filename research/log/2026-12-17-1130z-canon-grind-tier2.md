# 2026-12-17 1130z 長期レーン — m=65-on-65 canon grind tier-2 完走・resume証書の実働消費・tier-3+分布の確定

## セッション概要

0930zセッション（K2574）のresume手順（README「実行コマンド」）から再開した。
エンジン・census・planを公刊物から再構築（sha256すべて公刊値と一致）し、
0930z compact表からdone 70,035行を再構築、`canon-run65 --emax 1e8` が
attempted=0・tier-1公刊値完全一致を確認してからtier-2残506軌道を8窓
（275秒/窓・foreground・約37分）で処理し、**tier-2全1,212軌道を完走**した
（K2578・kit circle-65-canon-grind-tier2-1130z-20261217）。

## 主成果

1. **tier-2完走**: sumClosed=489,117,417・sumClosedMultSum=512,429,868・**cyclic=0**。
   全1,212軌道がclosed>0（tier-2にzero-closed軌道なし・tier-1は35,528/69,329だった
   のと対照的）。byK k2=680/k3=329/k4=203・byH h1=1114/h2=93/h4=4/h8=1。
2. **resume証書の最初の実働消費**: tier-1を再計算せずに再開できた。
   0930z証書（compact+doneRows+rebuild_done.js）がセッション境界・環境リセットを
   またいで機能することを実証。拡張compact表36,740行（grindcompact2-part-00..03）と
   donerows=70,541で証書を更新（rebuild-test.json: attempted=0・集計完全一致）。
3. **新規検証電池 canon-spot65t2**: tier-2をe階層4分割（各3件）+tier-2最大の
   12ケースで、リプレイ一致12/12（leaves含む全フィールド）・直接対正準一致3/3
   （e≤2e8の3件・runCasePruned直接実行）。決定性スポット3 rep×2回byte-identical。
4. **tier-3+構造表の確定**: 残1,030軌道のe分布
   1e9-2e9:246 / 2e9-5e9:231 / 5e9-1e10:125 / 1e10-1e11:287 / 1e11-1e12:95 /
   whale>1e12:46・sumE=2,108,888,113,053,920・最大軌道 rep 269329
   （k2・h8・e=1,029,816,560,841,112）。0930z READMEの984+46と一致。
   低域1e9-2e9の246軌道は275秒窓で継続可能（推定40-60分・6-10窓）。
5. **done 70,541/71,571軌道（98.57%）・cyclic 0（done範囲に限る）**。
   prefix性（done=plan先頭70,541行）をsort+cmpで機械検証。

## 開示・既知欠損

- 0930z compactから再構築したtier-1 zero-closed軌道（33,801件）のレコードは
  leaves=0（真値非復元・compact設計上の既知欠損）。tier-2のうち0930z実行分706軌道は
  nodes=0。本セッション新規実行506軌道のnodes合計は93,947,082,983。
  leaves/nodesは性能指標で証明値（closed/closedMultSum/cyclic）には影響しない。
  snapshot summaryに権威値を明記（tier-1 leaves/nodesは0915z公刊値）。
- grindはforeground 275秒窓で実行（バックグラウンド非生存の0930z環境事実を踏襲）。
  8窓の試行順に99/90/75/65/55/50/49/23軌道（e昇順でコスト増大・最終窓は
  budgetStop=falseで範囲完了）。

## 環境・技術lesson

- 0930z resume証書は実働で有効性が確認された。以降のセッションは
  `grindcompact2-part-00..03` + donerows=70,541 から再開すること
  （0930zの36,234行compactは使わないこと・本キットの36,740行が上位互換）。
- tier-2の軌道あたり処理コストはeにほぼ比例（spot電池のcanonMs:
  e=1.1e8で0.56s→e=9.5e8で6.8s）。tier-3低域の進行計画に直接使える実測。
- 自セッション内の集計スクリプト初版に死 코드ブロック（make_compact2.jsの
  空if節）があり出版前に除去。結果への影響なし。

## 並走・採番

- 開始時HEAD dc236840（高速レーン1030zパート3/3・K2576まで出版済み）。
  本セッションの新規itemは **K2578** に採番（1115z高速レーンがK2577を使用済みのため再採番・AGENTS.md規定）。
  触るパス（新規kit・新規item・新規log）は他セッションと衝突しない。
- 長期レーンの並走セッションへ: 次回は本キットのresume手順から
  tier-3低域（--emax 2000000000）を進めること。tier-2の再計算は不要。

## エピステミック状態

- m=65-on-65 grind: done 70,541/71,571軌道・cyclic 0（done範囲に限る）。
  残1,030軌道未処理のため maxCircle(65)<=64 は **open**。
- **11×11空盤は UNKNOWN（不変）**。verdicts不消費。
- check.py/build.py未実施（repo checkoutなし・慣例開示）。PC到達不可（scheduled task）。
