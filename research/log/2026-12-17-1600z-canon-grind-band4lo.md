# 2026-12-17 1600z 長期レーン — 未主張帯 1e10<e<=4e10 攻略取得（canon grind band4lo）

## 概要

- 前回までの状況確認: 最新main（着手時点 HEAD 9fde6fde・16:08Z）の帯別台帳で
  m=65-on-65 canon grind は e<=5e9 完了、5e9-1e10（1230z）・4e10-1e11（1445z・12/79）・
  whale帯（1430z/1500z/1530z）が進行中、**1e10-4e10（208軌道）と1e11-1e12（95軌道）が未主張**。
- 本セッションは **1e10<e<=4e10 帯（208軌道・sumRepE 4,056,176,715,569）を取得**して攻略を開始した。
  1445z READMEが「将来の通常窓レーンに残す」と明記した帯で、全並走レーンと衝突しない。
- 主目的は11×11空盤の弱解決。本grindは maxCircle(65)<=64 の証明基盤（K2565軌道表の
  残作業約2%の中間帯）を潰す作業。**11×11空盤はUNKNOWNのまま**。

## 再構築・検証（すべて公刊blobから）

- エンジン canon65.js: sha256 451556e1…（公刊値一致）。
- census65on65: 565,278行・sha256 8df102ba…（一致・172秒）。
- plan65: 71,571軌道・sumRepE 2,109,423,046,364,023（一致）。
- 帯抽出: 208軌道・sumRepE 4,056,176,715,569。プロファイル h1k2=104・h1k3=44・h1k4=22・
  h2k2=13・h2k3=14・h2k4=9・h4k4=1・h8k4=1。e昇順奇偶2分割で各104軌道の2レーン構成。
- ゲート rep 273223（k=2・h=1・e=1.22e9）: canon-slice65 --thresh 1e8 完走121 slices、
  公刊record（1215z spot65t3.json）と leaves/closed/closedMultSum/cyclic/slices 全一致。
  nodes差744（0.00017%）は slice/run モード会計差として開示（証明値への影響なし）。

## 実行形態の技術lesson（重要・再現性に関わる）

- 本sandboxのbash呼び出しは終了時にプロセスグループをkillする。`nohup … & disown` では
  バックグラウンドgrindが次の呼び出しまで生存しない（実測: 2回の起動失敗。
  1回目の重複起動でrep 270893に2プロセスが並走しslice recordが二重化する恐れがあったため、
  状態を全消去してクリーン再起動した。重複recordの出版なし・証明状態への影響なし）。
- **`setsid nohup … < /dev/null > /dev/null 2>&1 &` でセッション分離すると
  bash呼び出しをまたいでgrindが生存する**（bgtestで検証済み）。以後の長時間grindはこの形で起動。
- 2レーン（2コア）・thresh 1e9・budget-ms 300000・完了軌道ごとにrecords-lane{A,B}.jsonlへ
  grind record追記。進捗は定期的にpushする。

## 状態

- kit: `research/experiments/circle-65-canon-slice-band4lo-1600z-20261217/`
- 進捗はkit READMEの「進捗」セクションと output/ に記録する。
- 11×11空盤UNKNOWN不変・verdicts不消費・check.py/build.py未実施（repo checkoutなし・慣例開示）・
  PC到達不可（scheduled task）。
