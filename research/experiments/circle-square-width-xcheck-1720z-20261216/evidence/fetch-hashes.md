# X0 取得記録 — circle-square-width-1745z-20261216（K2538）

- 取得方法: GitHub API（get_file_contents・ref=main）経由。repo checkout なし
  （scheduled task・PC 到達不可）。テキストは API の resource.text から復元し、
  末尾 LF 喪失に注意して git blob SHA を照合。
- 出版 commit: 805b3761（2026-12-16 18:07:46Z・高速レーン）。
  本 xcheck 実施時点の main HEAD: 08538764（K2535 erratum の chain-owner 修正 +
  K2538 item 追加コミット 211fc0a8 を含む・対象 kit の 4 ファイルは不変）。

## git blob SHA 照合（4/4 一致）

| ファイル | 出版 tree blob SHA（先頭 8） | ローカル sha1("blob <len>\0"+bytes) | サイズ |
|---|---|---|---|
| README.md | e3c3ae19 | e3c3ae19 ✓ | 11646 B |
| output/log.json | ef36691e | ef36691e ✓ | 3529 B |
| scripts/circle_square_width_cap.js | 308f4c05 | 308f4c05 ✓ | 24525 B |
| MANIFEST-sha256 | 6fc2a661 | 6fc2a661 ✓ | 486 B |

## MANIFEST sha256 再 hash（3/3 一致）

- scripts/circle_square_width_cap.js: 25c0f6b45082af14b509c8cb32af579d39bb28c4056eeb736c918c19de9dc34a ✓
- output/log.json: ca29ecdd2815b1c818c219e8a395c4ddfae67c8772055772643c17cce8885f9f ✓
- README.md: 37e3de83a4891b5b58f9fd9a4d16f5389061496c4dac159b1cbd113ebbcd6a77 ✓

## 備考

- X1 の実行環境: upgrade 済み sandbox・Node v22.23.5。出版コードをそのまま実行
  （shim・パッチなし・環境適応の開示事項なし）。
- ローカル作業コピー: /home/user/xcheck1720z/k2538/（run/ に X1 出力・mut/ に変異）。
- K2538 item（research/knowledge/items/K2538-square-width-chord-budget.md・
  blob c6dcdcec）は commit 211fc0a8 で出版済み。本 xcheck の item 追記は
  push 直前の最新取得・blob SHA 再照合の上で実施。
