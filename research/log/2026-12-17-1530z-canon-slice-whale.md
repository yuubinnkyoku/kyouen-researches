# 2026-12-17 1530z 長期レーン: whale第三レーン（269466+269468）取得・2コア並列grind・k=2 h=1ゲート追加網羅

## 着手時点の確認

- 開始時HEAD 3ab73d6c（高速レーン1430z band8 kit scripts）。読み取り後に並走が進み、
  第1回push時点では 5e8401d2（長期レーン1445z: tier-4x帯 4e10<e<=1e11・79軌道を主張）、
  第2回push時点では c8647530（1445zがK2582出版）を確認。
  本セッションのwhale 2体（e=1.343e12）は1430z（96597・完了後269445以降推奨）・
  1500z（96599完走担当+269442）・1445z（tier-4x）のいずれの帯とも衝突なし。
- whale帯の構造（1430z whales.tsv・46軌道・e昇順）で、269442/269443/269445/269450の直後・
  96603の前に位置する **rep 269466・269468（ともにk=2・size=8・h=1・e=1,343,022,689,364）**
  を本セッションが取得。早期主張push（commit c5bf127d・fetch-back 9/9 git blob SHA一致）。

## 再構築（すべて公刊blobから・検証済み）

- canon65.js = grind65_precompute.js（0635z kit・blob e697ced8一致）1-1421行 + canon_section.js
  （0830z kit・blob dbfad7a8）→ sha256 451556e1…（1430z/1500z公刊値完全一致）。
- census65on65再生成 565,278行・sha256 8df102ba…（K2564一致・165秒）。
- canon-plan65再生成 71,571軌道・sumRepE 2,109,423,046,364,023・sizeHist {1:14,2:52,4:1720,8:69785}
  （K2565完全一致・組み込み検査: e不変性・h*size=8・totalE=4,218,855,878,118,032 全PASS）。

## 検証ゲート（whale実行前に実施・PASS）

- **rep 273223（k=2・h=1・e=1,221,596,464）**: canon-slice65 --thresh 1e8 完走
  （121 slices・432 splits・complete=true・10.4秒）。公刊record（1215z kit spot65t3.json:
  leaves=129,174,020・closed=1,492,808・multSum=1,492,808・cyclic=0）と
  **leaves含め全フィールド完全一致**。**k=2 h=1プロファイルは1430zゲート（k=4 h=1 rep1000）・
  1500zゲート（k=4 h=1 rep1000・k=3 h=8 rep98822）のいずれでも未カバーだったため追加網羅**。
  本セッションが攻略するwhale 2体と同一プロファイル（k=2・h=1）。
- 決定性: ゲート再実行がbyte-identical（sha256 8f2ca366…×2）。

## whale grind（2コア並列・進捗pushでresume耐性）

- grind_driver.sh: canon-slice65（thresh=1e10・budget-ms 235,000）をbudgetStop=falseまで
  自動resumeループ。269466・269468の2プロセス並列（2コア・控えめな並列度）。
- 実測レート（k=2 h=1）: ~1.2e8 c/s/プロセス。スライスあたりc=4e9〜9.4e9・leaves=3.1〜6.2e8・
  40〜75秒。**完走見込み約3.5〜4.5時間/体**（2体並列で2コア飽和）。
- 進捗: 第1回push時点 269466=5.38%・269468=1.23%。第2回push時点 269466=16.91%
  （33 slices・closed=193,379,922）・269468=12.89%（25 slices・closed=164,585,578）・
  ともにcyclic=0・不変式OK。

## m=65-on-65 grind帯別台帳（plan65全71,571軌道・READMEに同じ）

e=0: 1,007 / ≤1e8: 68,322（done） / 1e8-1e9: 1,212（done） / 1e9-2e9: 246（done） /
2e9-5e9: 231（done・1200z） / 5e9-1e10: 125（1230z進行中） / 1e10-4e10: 208・4.06e12（**未主張**） /
4e10-1e11: 79・5.52e12（1445z主張） / 1e11-1e12: 95・3.20e13（**未主張**） /
>1e12: 46・2.065e15（whale帯=残作業の約98%）。総計71,571軌道・sumRepE 2,109,423,046,364,023。

## 環境リセット（16:05Z頃・本日6回目）と復旧

- 第2回進捗push（652c500f・fetch-back 6/6一致）の約7分後に環境リセットでローカル全喪失
  （両grind・census・plan・**未pushのsession log初版**を含む）。**損失はpush後の~7分分のgrind**
  （269466: 16.91→18.91%相当・269468: 12.89→14.9%相当）。
- 復旧（すべて公刊物から・約8分）: kit output/whale-*.jsonlを取得（blob SHA 308cdbd5/702e8f40が
  push時の計算値と一致）→ progress65で16.91%/12.89%・不変式OKを確認 → canon65.js再構築
  （sha256 451556e1一致）→ census65on65再生成（8df102ba一致・165秒）→ plan65再生成
  （71,571軌道一致）→ 両grindをresume起動。**resumeは正しく出版状態から継続**
  （269466: 33→34 slices・16.91→17.37%）。
- 教訓: ①進捗pushの間隔が損失上限を決める（whale級では~30分間隔が適切。今回は7分で
  リセットが来たため損失は最小）。②**session logも初期段階でpushすべき**
  （初版はローカルのみで喪失。本版で再建・以降は進捗pushに同梱する）。

## 設計判断の記録（own-miss開示）

- **compact_resume（完了部分木のsplit記録除去）は不採用**: splitMapを歩くprogress65.jsの
  会計（doneCsum到達性）と非互換であることを実装前に発見（compacted fileでdoneCfracが
  4.91%→0.69%に崩れることを実際に確認）。resume記録は生のままでpushする。
  完了時のファイルサイズは~500KB級と予測されるため、最終pushはpart分割で行う予定。
- pushファイルサイズ実績: 156,536Bのjsonlがpush_filesを通過（fetch-back blob SHA一致）。
  従来の実測上限（~80KB）を大幅に更新。

## エピステミック状態

- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)≤64 は open。本セッションの記録は
  証明基盤（m=65-on-65 grind）の進捗であり、勝敗の断定要素を含まない。verdicts 不消費。
- 未完のwhaleレコードは証明値でない。完了時のみ集計（closed・closedMultSum・cyclic）を
  証明値として扱う。check.py/build.py未実施（repo checkoutなし・慣例開示）・PC到達不可（scheduled task）。

## 次回レジューム

- whale-269466.jsonl / whale-269468.jsonl はkit outputの最新版からresume
  （canon-slice65 --rep 269466 --out whale-269466.jsonl --thresh 1e10 をbudgetStop=falseまで）。
  resume前に必ず最新mainを取り、1430z/1500z/1445zの進捗と帯の主張を確認すること。
