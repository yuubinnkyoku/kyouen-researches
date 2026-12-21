# 2026-12-17 1215z 長期レーン — m=65-on-65 canon grind tier-3 low 完走・resume証書の2回目実働消費・tier-4+分布の確定

## セッション概要

開始時HEAD 2abb5a8b（1100z長期レーン: canon65b否定結果 + tier-2第三者交叉検証）。
1130zセッション（K2578）のresume手順（README「実行コマンド」）から再開した。
エンジン・census・planを公刊物から再構築（sha256すべて公刊値と一致）し、
1130z compact2表からdone 70,541行を再構築、`canon-run65 --emax 1e9` が
attempted=0・tier-1+tier-2公刊値完全一致を確認してからtier-3低域残246軌道を
10窓（275秒/窓・foreground・約45分）で処理し、**tier-3 low全246軌道を完走**した
（K2581・kit circle-65-canon-grind-tier3low-1215z-20261217）。

## 主成果

1. **tier-3 low完走**: sumClosed=386,683,887・sumClosedMultSum=400,762,310・
   **cyclic=0**。全246軌道がclosed>0（zero-closed軌道はtier-3低域にも不在。
   tier-1のみ33,801件）。byK k2=138/k3=79/k4=29・byH h1=228/h2=16/h4=1/h8=1。
2. **resume証書の2回目の実働消費**: tier-1/tier-2を再計算せずに再開できた
   （1130z証書がセッション境界をまたいで機能することを2例目として実証）。
   拡張compact表36,986行（grindcompact3-part-00..03）とdonerows=70,787で
   証書を更新（rebuild-test-t3.json: attempted=0・集計完全一致）。
3. **新規検証電池 canon-spot65t3**: tier-3 lowをe階層4分割（各3件）で
   リプレイ一致12/12（leaves・nodes含む全フィールド・tier-3 lowは全記録
   新規実行のためleaves/nodes完全）・直接対正準一致3/3（e≤1.25e9）。
   決定性スポット3 rep×2回byte-identical。
4. **tier-4+構造表の確定**: 残784軌道のe分布
   2e9-5e9:231 / 5e9-1e10:125 / 1e10-1e11:287 / 1e11-1e12:95 / whale>1e12:46・
   sumE=2,108,532,110,700,560・最大軌道 rep 269329（e=1.0298e15）。
   1130z READMEのtier-3+表（1,030軌道）からtier-3 low分（246軌道・
   sumE 356,002,353,360）を除いた残と一致。次frontierは rep 98118
   （k3・h2・e=2,091,459,040）。
5. **done 70,787/71,571軌道（98.91%）・cyclic 0（done範囲に限る）**。
   prefix性（done=plan先頭70,787行）をsort+cmpで機械検証。

## 開示・環境事実

- 10窓のうち1窓はbash 300秒上限で中断（完了2軌道分は出力に反映済み）。
  resume機構（完了軌道のみ追記）により次窓から正しく継続。以降は1窓=1 bash呼び出し
  （timeout 295秒）で運用。窓の試行順は37/31/30/30/31/30/26/23/20/16軌道。
- tier-3 lowの全記録が本セッションの新規実行のため、leaves・nodesが完全
  （sumLeaves=33,902,015,291・sumNodes=114,131,338,230）。compact3からの
  再構築でもleavesは保存される（全軌道closed>0のためcompact欠損なし）。
- spot電池の計測: この帯域では直接runCasePrunedが正準runCaseCanonより数%速い
  （e=1.04e9で3.7s vs 4.4s）。正準化の価値はD4軌道圧縮1/8であって単発速度では
  ない（K2565の設計どおり・確認的実測として記録）。
- own-bug 1件（出版前修正・開示）: spot電池初版はcanon65spot.jsにモード追記を
  dispatchのelse句より後に置いたためdangling else構文エラー＋usage exit(2)。
  最終else句の前にelse-ifを挿入する方式に修正。結果への影響なし。

## 並走・採番

- 開始時HEAD 2abb5a8b（12:11:50Z）。高速レーン1300zがK2579/K2580を出版済み
  （band7 loophole・xcheck）のため、本セッションの新規itemは **K2581** に採番。
- 触るパス（新規kit・新規item・新規log）は他セッションと衝突しない。
- 長期レーンの並走セッションへ: 次回は本キットのresume手順から
  tier-3 mid band（--emax 5000000000・231軌道・推定約2時間）を進めること。
  tier-3 lowの再計算は不要。

## エピステミック状態

- m=65-on-65 grind: done 70,787/71,571軌道・cyclic 0（done範囲に限る）。
  残784軌道未処理のため maxCircle(65)<=64 は **open**。
- **11×11空盤は UNKNOWN（不変）**。verdicts不消費。
- check.py/build.py未実施（repo checkoutなし・慣例開示）。PC到達不可（scheduled task）。
