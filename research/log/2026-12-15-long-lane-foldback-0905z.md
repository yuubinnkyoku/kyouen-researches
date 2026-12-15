# 2026-12-15 long lane (foldback) 0905z セッション

## レジューム地点

- HEAD 3c1c366f（fast lane の K2393 LAT4-ACH-CENSUS 出版直後・
  09:03:37Z）。K2392 次課題 (b)「dcls 表の fold-back 圧縮」が
  mount 不要で最優先。(a)/(c) は mount 必須のため持ち越し。
- K2392 kit（gap_features.py・234,866B）を get_file_contents
  から file_system.write_file でサンドボックスへ直接取得
  （コンテキスト非経由・git blob SHA 285afbed… 一致で確認）。
  upgrade_execution_environment で python3 3.12.14 を利用。

## 本セッションの成果（K2394 FOLDBACK・出版予定）

- kit `research/experiments/n11-foldback-0905z-20261215/`
  （10 ファイル）。K2392 kit の parts A〜J を verbatim 再利用
  （part J 7 メニュー・両 oracle の全 pin 再現含む）+ part K。
  part K は part J と同一の census loop を再実行して集計を
  part J に pin（per-pair soundness 検査の重複は省略・開示）。
- **K1 re-fit lattice**: 14 キー（dm2/db/dg/dw/dgw/dbg/dbw/
  dbgw/dbd/ddg/ddw/ddgw/full/dcls・route 1,691,672〜
  1,488,286）。ddw == ddgw == full == 1,494,633 で
  (dm2, d2, wk) 署名が g/nbd の寄与をゼロにする
  （85.8% 回収・dcls は +6,347 のみ）。g 単独キーは不合格
  （dg > db）。21 refinement 辺単調性機械検証。
- **K2 fold-back**: dcls 決定の plurality 圧縮は細キーでのみ
  妥当（dbd +34,668・full +25,520）。**(dm2)/(dm2,g) への
  fold-back は破滅的**（+1.15M/+1.36M）。純 fold-back 最良は
  (dm2,d2,wk) 系 1,520,153（637 エントリ・re-fit db を下回る・
  28.8% 維持）。
- **K3 例外リスト**: 正 saving オーバーライドのみで圧縮表が
  dcls 表を厳密に下回る: db fold-back + 553 件 = 630 エントリ
  で **1,487,006（dcls 比 −1,280）**。K50 = 44 件・K90 = 195 件
  に集中。正 saving 選択自体は hindsight（開示）。
- **K4 position-split CV（最重要）**: **in-sample 最良の
  dcls は out-of-sample で最悪**（mod2 1,630,212・mod5
  1,608,526）。dbg が両 split で最良（1,549,476/1,542,444）。
  一般化損失 dcls 149,383 = db 32,106 の 4.7 倍。in-sample
  順位が反転。K2392 の「過適合域」開示の定量裏付け。
- 検証: FOLDBACK_OK checks=15,244,125 failures=0・3 回
  byte-identical（run log sha256 8a6d11cc…・JSON c8a86179…・
  stderr 空）・~95 s/run・stdlib のみ・float 不使用。
- エピステミック状態: **11×11 空盤は UNKNOWN（不変）**・
  verdicts 不消費・check.py/build.py 未実行（repo checkout
  なし・慣例開示）・mount は scheduled task のため到達不可。
  CV は同一合成 census 内の位置分割での転移測定（実局面は
  mount 必須）。

## 次回レジューム

- K2394(a): 実 df-pn 探索局面での dbg/db 表の再フィットと
  CV 反転の実効確認（mount 必須・K2378(a)〜K2392(a) と統合）。
- K2394(b): 残留 102,802 のランタイム側（K2392(c) と同一・
  mount 必須）。
- K2394(c): 例外リストの非-hindsight 選択規則（正 saving を
  g/wk/d2bucket/dm2 で回帰・mount 不要なら次セッション候補）。
- K2394(d): K2390(b) closed 過走査の構造（低優先・持ち越し）。
- b31 pin-horizon orphan-reclaim（mount 必須・持ち越し）。
- 並走活発（push 直前 HEAD 再取得 + K 番号は最近コミット
  message でスキャン・改番は後出版側が改名）。
  KNOWLEDGE.md は read-modify-write 注意。
- 11×11 空盤は UNKNOWN 維持。
