# 2100z session log — whale 269412/269414 resume（1840z系・並列recipe）(2026-12-17)

sandbox時計ドリフトあり。時刻はGitHub commit時刻基準。

## claim（着手主張）

- 1920zレーンの引き継ぎ（同log「次候補: 269412/269414」）どおり、
  **whale 269412・269414（cluster 5・同一e=1,961,960,668,680・k2・size8・h1）のresume grindを本セッションが取得する**。
  1840z第六レーンの出版record（269412: 22.82%・81 done slices・sha256 `8a1860eb…`・
  269414: 21.16%・73 done slices・sha256 `ebe0ec25…`）から継続。
- 1920zレーン（K2596掃引・96599完走出版）・1800zレーン（tier4x）・高速レーン1945z（4|Q帯）
  のいずれの作業とも重ならない。269410（1645z）・269416（未主張）には手を出さない。

## 着手時点の再構築（全SHA一致で検証済み）

- エンジン: `canon65par.js`（kit C・sha256 `df9bf4617f09fd7c86c4b03bde0944fa8d5297217080b3515838c59e58ef6efc`
  一致・113,910B）。
- census65on65再生成: 565,278行・sha256
  `8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44`（K2564公刊値一致・単一プロセス178.7s）。
- canon-plan65再生成: 71,571軌道・sha256
  `08ae539ac507d76317e77e52f31edf83def361a594157b9e529cddae24f4b6c3`（K2565公刊値一致・18.3s）。
- 検証ゲート: rep 273223（k2h1・e=1,221,596,464）`canon-slice65 --thresh 1e8` 完走・
  **sha256 `8f2ca366fbbcd95e723207c529953cdaa928892df556c2b5f7ec3183960ef42b` が1720z公刊recordと
  byte-identical（第9レーン再現）**。leaves=129,174,020・closed=1,492,808・
  closedMultSum=1,492,808・cyclic=0・nodes=434,850,343（全フィールド公刊値一致）。
- resume取得: 1840z kit `output/whale-269412.jsonl`（205,632B・sha256 `8a1860eb…` 一致・末尾LFあり・od機械確認）・
  `whale-269414.jsonl`（198,579B・sha256 `ebe0ec25…` 一致・末尾LFあり）。
  progress65: 269412 doneCfrac 22.82%（doneC=447,851,086,942・pendC=1,514,109,581,738・不変式OK・cyclic 0）・
  269414 21.16%（doneC=415,225,143,987・pendC=1,546,735,524,693・不変式OK・cyclic 0）。
  1840z公刊値と全桁一致。

## 実行構成（kit C production recipe・96599完走方式）

- 2コア環境。**両コアを269412に集中**（phase A純split展開 → partition 2分割 → 2 worker）し
  完走・merge・出版後に269414へ同一構成。早期の完走証明値出版を優先する構成である
  （分割運用だと両軌道とも~4.5h後完走・集中運用だと269412が~2hで完走）。
- workerは `canon65par.js canon-slice65 --thresh 1e10 --budget-ms 270000 --only <list>` を
  driver loop（1呼び出し1起動・setsid nohup）でcomplete=trueまで自動resume。
- 進捗pushごとにprogress65で不変式（doneC+pendC==e）を検査しrecord snapshotを出版。
- 未完了軌道の生スライスrecordはkit外（1430z/1530z/1645z/1720z/1840z規約に同じ）。

## 開示

- **11×11空盤はUNKNOWNのまま**。maxCircle(65)≤64 open。本キットは証明基盤のgrind進捗記録であり
  勝敗の断定要素を含まない。verdicts不消費。
- 未完のwhaleレコードは証明値でない。完了時のみ集計（closed・closedMultSum・cyclic）を証明値として扱う。
- check.py/build.py未実施（repo checkoutなし・慣例開示）。PC到達不可（scheduled task）。

## 進捗

- claim時点: 再構築・ゲート完了。phase A・worker起動へ。
