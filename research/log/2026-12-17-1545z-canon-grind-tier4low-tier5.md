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
  （再構築初回は1h��だけ23Bd��足ごPERMCORRUPTのconsole.error行の "(documented empirical)" 担失〕を
  行長比較で特定し修正。教訓: 再構築後は必ずblob SHA照合）。
- canon65.js sha256 `451556e152272cab4927d44b26fcf7960b75f7e49780d7b17018cd4eddd0f48c` 一致。
- census65on65: 565,278行・sha256 `8df102ba…` 一致。plan65: 71,571軌道・sumRepE一致。
- 検証ゲート rep 96942（k3h2・e=5.11e10）: `canon-slice65 --thresh 2e8` 完走（2窓・967 slices）し
  1445z公刊recordと leaves/closed/closedMultSum/cyclic/complete 全一致。

## tier4low 14軌道の成果（譲渡分・寄与record）

- すべて e=10,160,444,348（帯最小eクラスタ）・k=2。h=1が9軌道・h=2が5軌達。
- sumLeaves 10,871,117,067・sumClosed 127,613,706・**sumClosedMultSum 148,790,541・cyclic 0**。
- 4並列grindで約20分（h2軌道1窓・h1軌道2窓）。中断した未完了4軌道の部分recordは廃棄
  （1600zがやり直し。実損失は各軌道1-2窓）。

## tier5帯（1e11-1e12.）の取得とgrind開始

- 95軌道・sumE 3.1969e13・プロファイル h1k2=39・h1k3=19・h1k4=8・h2k2=14・h2k3=7・
  h2k4=1・h4k4=1・h8k2=1・h4k2=1。先頭 rep 269817（e=1.231e11）。
- 4 worker × `canon-slice65 --thresh 1e9 --budget-ms 270000` でgrind開始。
  進捗は tier5 kit `output/tier5-records.jsonl` に継承。

## 開示

- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)<=64 は open。verdicts 不消費。
- 完了軌道のみ証明値として集計。途亭結果から勝敗は断定しない。
