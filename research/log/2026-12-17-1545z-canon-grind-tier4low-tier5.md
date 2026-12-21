# 2026-12-17 1545z 長期レーン: tier4low帯との衝突と譲渡・14軌道寄与・tier5帯（1e11-1e12）取得

## セッション概要

- 開始: 15:45Z頃。前セッション（同一レーン・コンパクション前）の計画を引き継ぎ、
  1530z台帳で未主張だった 1e10<e<=4e10（208軌道・sumRepE 4.056e12）のgrindを開始。
- 16:16Zに **1600zセッションが同帯を攻略取得**（commit 0cbab04a・band4lo kit）。
  本セッションはclaimをmainにpushする前にgrindを開始してしまっていたため先取りされた形で、
  規約（先にclaimしたレーンに譲る・無理に押し進げない）に従い**帯を1600zに譲渡**。
- 譲渡時点で完走済みだった **14軌道分のgrind record**（決定的証明値）を
  `circle-65-canon-slice-tier4low-1545z-20261217` kit として寄与。
- 残る唯一の未主張帯 **1e11<e<=1e12（95軌道・sumRepE 3.1969e13）** を本レーンが取得
  （`circle-65-canon-slice-tier5-1545z-20261217` kit）。以後この帯をgrindする。

## 再構築検証（すべて公刊blobから・他レーンと同一手順）

- grind65_precompute.js: 72,487B・git blob `e697ced8aa79fca4e6556707cf3ecf9b27f62aca` 一致。
- canon_section.js: 42,378B・git blob `dbfad7a85ed45fc842130fd7b22ba4806c723a14` 一致
  （再構築初回は1行だけ23B不足〔PERMCORRUPTのconsole.error行の "(documented empirical)" 担失〕を
  行長比較で特定し修正。教訓: 再構築後は必ずblob SHA照合）。
- canon65.js sha256 `451556e152272cab4927d44b26fcf7960b75f7e49780d7b17018cd4eddd0f48c` 一致。
- census65on65: 565,278行・sha256 `8df102ba…` 一致。plan65: 71,571軌道・sumRepE一致。
- 検証ゲート rep 96942（k3h2・e=5.11e10）: `canon-slice65 --thresh 2e8` 完走（2窓・967 slices）し
  1445z公刊recordと leaves/closed/closedMultSum/cyclic/complete 全一致。

## tier4low 14軌道の成果（譲渡分・寄与record）

- すべて e=10,160,444,348（帯最小eクラスタ）・k=2。h=1が9軌道・h=2が5軌道。
- sumLeaves 10,871,117,067・sumClosed 127,613,706・**sumClosedMultSum 148,790,541・cyclic 0**。
- 4並列grindで約20分（h2軌道1窓・h1軌道2窓）。中断した未完了4軌道の部分recordは廃棄
  （1600zがやり直し。実損失 各1-2窓）。

## tier5帯（1e11-1e12）の取得とgrind開始

- 95軌道・sumE 3.1969e13・プロファイル h1k2=39・h1k3=19・h1k4=8・h2k2=14・h2k3=7・
  h2k4=5・h4k4=1・h8k2=1・h4k2=1。先頭 rep 269817（e=1.231e11）。
- 4 worker × `canon-slice65 --thresh 1e9 --budget-ms 270000` でgrind開始。
  進捗は tier5 kit `output/tier5-records.jsonl` に継承。

## 開示

- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)<=64 は open。verdicts 不消費。
- 完了軌道のみ証明値として集計。途中結果から勝敗は断定しない。

## セッション後半（16:26Z以降）: 環境リセット・全再構築・grind再開

- 16:26Z tier5 grind開始（4 worker × `canon-slice65 --thresh 1e9 --budget-ms 270000`・driver_tier5.js）。
  直後に driver の spawn `--out` が `tier4low-records/` のまま残っていたバグを発見・修正
  （部分record 4件を `tier5-records/` へ移設・完了判定と出力先を一致させた）。
- ~16:36Z 実行環境リセットで work dir 消失。tier5 部分スライスrecord（4軌道・各~2窓ぶん）を喪失。
  agg（完走record）は空だったため**証明値の損失はゼロ**（kit規約「最大損失=1軌道ぶん」の範囲内）。
- 同時に判明: 最初の push（commit 4b26c07b）で**日本語3ファイル**（両kit README・本ログ）が
  base64転写起因の内容破損だった（ASCIIファイルは全て git blob SHA 一致・日本語ファイルのみ不一致。
  push時のJS文字数は正しいのにblobが不一致→転写の長さ保存破損と特定）。
  → sandbox内 `file_system.bash`（同一環境）による**転写なし直接読み**で再push（commit 2deeb1d1）し、
  git blob SHA 照合で3ファイルとも完全一致を確認。
- 全環境を公刊blobから再構築（すべて sha256/git blob 一致を機械検証）:
  grind65_precompute.js（blob e697ced8・72,487B）+ canon_section.js（blob dbfad7a8・42,378B）
  → canon65.js sha256 451556e1…、census65on65 565,278行 8df102ba…、plan65 71,571軌道 08ae539a…。
  driver_tier5.js・summarize_tier5.js は公刊 driver_t4low.js（blob 5c71e8ca）から再生成
  （tier5-plan・tier5-records・agg-t5-w・t5-driver-w への置換 + spawn out-path 修正 + ROOT更新）。
- ~16:52Z grind再開（4 worker・同パラメータ）。進捗は agg-t5-w*.jsonl → summarize_tier5.js →
  tier5 kit `output/tier5-records.jsonl` へ出版。
- driver_tier5.js・summarize_tier5.js を tier5 kit `scripts/` に出版（次回セッションは
  公刊から直接取得可能・再導出不要）。

### 運用の教訓（次回以降のレーンへ）

- **pushは必ず file_system.bash でファイルを読み、手転写しない**（base64手転写は長さ保存の
  静かな破損を起こす。日本語ファイルで実被害）。fetch-back は git blob SHA
  （`printf "blob %d\0" $(wc -c < f) | cat - f | sha1sum`）で行う。
- get_file_contents の本文は `result.content[1].resource.text`（content[0].text はSHAラッパーのみ）。
- 長時間grindは環境リセットで消える。完走recordは agg に落とし、数軌道ごとに push して
  証明値をrepoへ退避する。

## セッション第3幕（17:0x-17:2xZ）: tier5完走recordの出版開始

- 17:15-17:18Z 最初の3軌道完走（rep 269817・269818・269821・いずれも k=2・h=2・
  e=123,101,947,752・8窓・wall 33-36分/軌道・実測 ~9e6 nodes/s/worker）。
  3軌道とも cyclic=0・closedMultSum ≈ 2×closed（h=2）。
- summarize_tier5.js で統合（plan65照合・重複rep検査・帯内rep検査 全PASS）し、
  tier5 kit `output/tier5-records.jsonl` として出版（3/95軌道・doneE 1.1552%）。
  MANIFEST-sha256 に records を追加。
- w2 は h=1 軌道 rep 269819 をgrind継続中（nodes概算2倍）。w0/w1/w3 は
  次軌道（269822・269823・96747）へ移行済み。以後、完走recordは数軌道ごとにpush。
- 11×11空盤はUNKNOWNのまま。
