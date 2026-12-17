# 2026-12-17 1645z 長期レーン: whale攻略第四レーン取得（rep 19 + 269410）

## セッション概要

- 開始: 16:42Z頃。前回までのレーン構成を最新main（着手時点HEAD ec71f425→直前3bbb73d6）で確認:
  1430z（96597・96603・269443 park）・1500z（96599・269442）・1530z（269466・269468）・
  1445z（tier-4x 4e10-1e11）・1545z（tier5 1e11-1e12）・1600z（band4lo 1e10-4e10）・
  1230z（t3hi 5e9-1e10）。whale帯（e>1e12・46軌道・sumE 2.065e15=残作業の約98%）の
  うち未主張の最小2体 **rep 19（k4・size8・h1・e=1,360,598,180,264）** と
  **rep 269410（k2・size8・h1・e=1,961,960,668,680）** を本セッションが取得した
  （kit `circle-65-canon-slice-whale-1645z-20261217`）。
- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)<=64 は open。verdicts 不消費。

## 再構築（すべて公刊blobから・他レーンと同一手順）

- grind65_precompute.js: git blob `e697ced8aa79fca4e6556707cf3ecf9b27f62aca` 一致（72,487B）。
- canon_section.js: git blob `dbfad7a85ed45fc842130fd7b22ba4806c723a14` 一致（42,378B）。
- canon65.js sha256 `451556e152272cab4927d44b26fcf7960b75f7e49780d7b17018cd4eddd0f48c` 一致。
- census65on65-full.jsonl: 565,278行・sha256 `8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44`
  一致（5ページ分割・約170秒）。
- plan65.jsonl: 71,571軌道・sha256 `08ae539ac507d76317e77e52f31edf83def361a594157b9e529cddae24f4b6c3`・
  sumRepE 2,109,423,046,364,023一致。whale帯46軌道・sumE 2,065,395,675,857,104一致
  （1430z whales.tsvと先頭12行含め完全一致を確認）。

## 検証ゲート（PASS）

- rep 273223（k2 h1・e=1.22e9）: `canon-slice65 --thresh 1e8` 完走・121 slices・432 splits・
  complete=true。公刊record（1215z spot65t3.json）と leaves=129,174,020・closed=1,492,808・
  closedMultSum=1,492,808・cyclic=0 全フィールド完全一致。再実行byte-identical（決定性）。
- rep 19はk4 h1プロファイル（1215z spot65t3 rep 1000/914と同一）・rep 269410はk2 h1プロファイル
  （ゲートrepと同一）で、それぞれのレート予測（k4h1約2.4e8 c/s・k2h1約1.27e8 c/s）から
  完走見積りは rep 19約95分・rep 269410約4.3時間（1プロセスずつ）。

## 実行と進捗

- 2プロセス並列（各whaleに1プロセス・2コア環境）。grind_driver.sh（budget-ms 270000・
  thresh 1e10）がcomplete=trueまで自動resume。
- 第1回push（claim）時点: rep 19 doneCfrac 0.61%（1 slice・closed=6,959,055・cyclic 0・不変式OK）・
  rep 269410 0 slice（初回窓進行中・不変式OK）。
- 以降の進捗pushでrecord（whale-*.jsonl）とprogress-*.jsonを出版する。

## 運用の教訓（本セッション固有）

- 本環境のbashラッパーはコマンド終了時にプロセスグループをkillするため、単純な
  `nohup &` のバックグラウンドdriverは次の呼び出しまでに死ぬ。`setsid` でデタッチした
  driverは呼び出し間で生存することを確認（/proc scan・ファイル成長で検証）。
- `A && B & C &` の形は `A && B` 全体がバックグラウンド化され、CがAの完了を待たずに
  並走する（chmod前の実行でPermission deniedが発生）。バックグラウンド起動は
  1コマンドずつ分けて行うべき。

## 開示

- 完了軌道のみ証明値として集計。途中結果から勝敗は断定しない。
- 11×11 空盤 UNKNOWN・verdicts 不消費・check.py/build.py 未実施（repo checkoutなし・慣例開示）。

## 環境リセット（17:43Z）と復元

- 17:43Zに実行環境リセットでwork dir消失。grindは17:10Z進捗push 1時点
  （rep19 6.03%・rep269410 4.72%）まで巻き戻り。損失は約33分ぶん（各rep約10%・
  証明値の損失はゼロ: 完了recordはすべてpush済み）。
- 復元手順（すべて公刊blob・公刊recordから・SHA照合済み）: engine 2件（git blob一致）→
  canon65.js sha256 451556e1一致 → census 8df102ba一致（173秒）→ plan65 08ae539a一致 →
  whale-19.jsonl（blob 38cd13f6一致）・whale-269410.jsonl（blob b9c9fbd3一致）を
  kit outputから取得してresume証書として使用 → driver再起動（17:46Z・両engine生存確認）。
- 教訓: 進捗pushの間隔がリセット時の損失上限を決める。以後15〜20分ごとにpushする。
