# 2026-12-15 long lane (exc-rule) 1035z セッション

## レジューム地点

- HEAD c8298d7c（fast lane の K2395 LAT4-SUPER-SWEEP (1/2)
  出版直後・10:04:45Z。7f835a44 で K2393 の D4G 行が撤回
  され rank-4 open は {11,13,14,15} に復帰済み）。
  K2394 次課題 (c)「例外リストの非-hindsight 選択規則」が
  mount 不要で最優先。(a)/(b) は mount 必須のため持ち越し。
- K2394 kit（foldback.py・266,136B）を get_file_contents
  から file_system.write_file でサンドボックスへ直接取得
  （git blob SHA 90afed2b… 一致で確認）。
  upgrade_execution_environment で python3 3.12.14 を利用。

## 本セッションの成果（K2396 EXC-RULE・出版予定）

- kit `research/experiments/n11-exc-rule-1035z-20261215/`
  （10 ファイル）。K2394 kit の parts A〜K を verbatim
  再利用（part-K lattice・fold-back・例外曲線・CV の全 pin
  再現含む）+ part L。part L は part K と同一の census
  loop を再実行して集計を part J/part K に pin。
- **L1 savings census**: 4 base の saving・正グループ・負和
  = db 171,358（553・−1,280）/ dbg 71,757（443・−10）/
  dbgw 65,332（435・−10）/ dbd 42,304（353・−10）。
  part-K 例外曲線全 12 点・K50/K90・full-override 恒等式を
  全 base で pin 再現。
- **L2 特徴分解**: saving の between-SS/total-SS は
  **d2 exact 0.428 > cnt 0.345 > wk 0.245 > bk 0.151 >
  nbd 0.060 > g 0.037 > dm2 0.025 > brute 0.007**。
  forward selection は d2 → cnt → dm2 → wk。**g は
  K2392 の residual gap では支配的だが saving 予測では
  微弱（逆位相）**。強い層は wk=6（平均 31,489/33）・
  nbd=2（12,957/32）・g=3（42,501/164）。
- **L3 規則曲線（in-sample）**: 同 630 エントリでの最良
  非-hindsight 規則 mean(dm2,bk) は 1,488,629
  （hindsight 1,487,006 に +1,623 及ばず）。ただし pred>0
  展開（1,802 エントリ・2.9 倍）は 1,487,048 で hindsight
  +42 まで到達。単独特徴 ranking の最良は wk。
- **L4A CV（fold-back base）**: 例外は一般化する。
  mod2: fb base 1,693,420 → hindsight 1,612,270（fb 損失の
  38.2% 回収）→ mean(dm2,bk) 1,615,897（**hindsight 回収
  の 95.5%**・override ペアは 2.7 倍）。mod5 は 98.2%。
  非-hindsight 規則は per-group saving 測定なしで例外価値
  の 95〜98% を回収。dbg fb base は混在（mod2 +839 悪化・
  mod5 −14,807 改善）。
- **L4B CV（re-fit base・最重要的否定結果）**: re-fit 粗表
  の上では例外は常に悪化: mod2 db 1,561,083 → +28,339・
  dbg 1,549,476 → +47,072（mod5 も +18,568/+43,484）。
  base-only fold cost は part-K CV と全 fold で pin 一致。
  **最良 out-of-sample は dbg re-fit 表（1,549,476/
  1,542,444）のまま**で、K2394 の「dbg/db 粒度で fit」
  指針を out-of-sample 側から強化。
- **副次測定**: db fold-back の re-fit に対するペナルティは
  in-sample +126,597・out-of-sample +132,337 で安定
  （fold-back 圧縮コストは構造的で過適合でない）。
- 検証: EXCRULE_OK checks=15,336,140 failures=0・3 回
  byte-identical（run log sha256 dc78889e…・JSON
  0a5d1ae5…・stderr 空）・~147 s/run・stdlib のみ・
  float 不使用（L2 は exact Fraction を "num/den" 文字列で
  serialize）。
- 開発中バグ 2 件（誤 PASS なし・いずれも実行時即検出:
  main への集計 print 挿入時のインデント・OK 行の
  インデント消失で import 時に "EXCRULE_OK checks=0" が
  先行出力。測定・検証層への影響なし・修正後に 3 回再実行
  で byte-identical 確認）。
- エピステミック状態: **11×11 空盤は UNKNOWN（不変）**・
  verdicts 不消費・check.py/build.py 未実行（repo checkout
  なし・慣例開示）・mount は scheduled task のため到達不可。
  CV は同一合成 census 内の位置分割での転移測定（実局面は
  mount 必須）。

## 次回レジューム

- K2396(a): 実 df-pn 探索局面での dbg/db re-fit 表と例外
  非採用の実効確認（mount 必須・K2378(a)〜K2394(a) と統合）。
- K2396(b): 残留 102,802（tight）のランタイム側（早期放棄
  規則 = coordinator 証明書候補選択・mount 必須・
  K2392(c)/K2394(b) と同一課題）。
- K2390(b) closed 過走査の構造（低優先・持ち越し）。
- b31 pin-horizon orphan-reclaim（mount 必須・持ち越し）。
- 並走活発（push 直前 HEAD 再取得 + K 番号は最近コミット
  message でスキャン・改番は後出版側が改名）。
  KNOWLEDGE.md は read-modify-write 注意。
- 11×11 空盤は UNKNOWN 維持。
