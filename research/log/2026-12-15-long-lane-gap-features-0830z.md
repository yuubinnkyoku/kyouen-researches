# 2026-12-15 long lane (gap features) 0830z セッション

## レジューム地点

- HEAD b3d4d47d82（0800z セッションの K2390 SPLITHYBRID 出版
  直後・07:56:44Z）。K2390 次課題 (c)「残りギャップ
  147,563/234,155 の d² 以外の a-priori ペア特徴」が mount
  不要で最優先。(a) は mount 必須のため持ち越し、(d) は
  ONE 側 budget-B cap のメニュー既存性を確認すれば閉じられる
  見込みで part J に同梱。
- K2390 kit（split_hybrid.py・204,755B）を get_file_contents
  から file_system.write_file でサンドボックスへ直接取得
  （コンテキストを介さない・blob SHA 一致で確認）。この環境
  で 3 回出版値を完全再現（run log sha256 7ca0f76b…・JSON
  3b1b4b35…）してから開発開始。

## 本セッションの成果（K2392 GAPFEATURES・出版予定）

- kit `research/experiments/n11-gap-features-0830z-20261215/`
  （10 ファイル）。K2390 kit の parts A〜I を verbatim 再利用
  （part I ext4 メニュー 2,554,209・oracle 2,406,646/
  2,320,054 の出版 pin 再現含む）+ part J。
- **7 group key の拡張メニュー**: db 2,554,209（pin）→
  dbg 2,522,184 / dbw 2,544,252 / dbgw 2,521,029 /
  dbd 2,517,084 / full 2,515,795 / **dcls 2,509,448 = 4.86% =
  新最良 sound 構成**（符号正規化変位クラス・2,143 グループ・
  median 26 ペアの過適合域は開示）。probe/bcheck は (dx,dy)
  に対し並進不変（probe は盤外も計上）なので dcls が最細の
  a-priori pair key。
- **回収上限の定量**: a-priori pair 特徴（g/wk/nbd/d2 精確/
  dcls）で回収できるのは 44,761 = 30.3% のみ。残り
  102,802 = 69.7% は D-content heterogeneity（ランタイム
  観測の領分）。特徴の寄与は g 32,025（支配的）・wk 9,957
  （微弱）・d2 精確 37,125 で g+wk はほぼ劣加法。
- **eb oracle の BOTH 無課金慣行を明確化**: 出版 early-brute
  oracle 2,320,054 は BOTH ペア 34,847 に一切課金しない
  （route one/none のみ集計）。BOTH-inclusive 下界は
  2,389,748。tight oracle は btests=2×unresolved で元々
  inclusive。gaps は両規約で報告し、per-pair 分解の総和は
  inclusive 側で pin。
- **残留分解**（dcls・eb-inclusive 119,700）: one 47,512 /
  none 72,060 / both 128。budget 族 112,252・wk bucket 6
  （最狭帯域）42,770・g=1 75,699 に集中 = closure vs
  certification が D-content 依存のペアそのもの。
- **best-candidate census**: ONE 62,989 ペア全て budget 変種
  （B=∞ 60,801・B=0 2,188）・NONE は budget 19,638/scan16
  9,025/cap 19・staged_k は per-pair 最良にならない。
- **K2390(d) は subsumed で決着**: ONE 側 budget-B cap は
  K2387 の part F 以降 per-group メニュー候補に既に含まれ、
  追加測定不要と確定（item に明記）。
- GAPFEATURES_OK checks=8,573,357 failures=0・3 回
  byte-identical（run log sha256 c4069dd6…・JSON
  c8a55f8f…・stderr 空）・~62 s/run。

## 改番事象

- push 直前の HEAD 再取得で、高速レーンが K2391
  ACH-ASCENT（b98d00fb3d・08:27:13Z）を先出版済みと
  判明。0330z/0455z 先例（後出版側が改名）に従い
  K2391→K2392 へ改番。script は docstring のみ変更
  （ログ/JSON は番号不含で不変）し 3 回再実行で
  byte-identical 再確認・MANIFEST 再生成。

## エピステミック状態

- 全測定は同一 229 合成局面の証明会計。**11×11 空盤は
  UNKNOWN（不変）**・verdicts 不消費・check.py/build.py
  未実行（repo checkout なし・慣例開示）・mount は
  scheduled task のため到達不可。
- 開発中バグ 2 件（gap 分解第一実装が group 合計を per-pair
  コストとして誤用 → per-pair cost vector（array 型）で修正・
  分解総和 164,461 と published gap 234,155 の差 69,694 =
  2×34,847 から BOTH 無課金慣行を発見・両規約明示で解決）。
  いずれも総和 pin の不一致として検出。誤 PASS なし。

## 次回レジューム

- K2392(a): 実 df-pn 探索局面での拡張表再フィット
  （mount 必須・K2378(a)〜K2390(a) と統合）。
- K2392(b): dcls 表の実用化（2,143 グループの fold-back 圧縮
  と表サイズ vs 効果のトレードオフ測定）。
- K2392(c): 残留 102,802 のランタイム側（早期放棄規則の
  設計・実局面測定と統合）。
- K2390(b) closed 過走査構造（低優先）。
- b31 pin-horizon orphan-reclaim（mount 必須・持ち越し）。
- 並走活発（push 直前 HEAD 再取得 + K 番号スキャン）。
- 11×11 空盤は UNKNOWN 維持。
