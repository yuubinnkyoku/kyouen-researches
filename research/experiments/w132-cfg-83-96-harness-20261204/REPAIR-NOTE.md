# w132.js truncation 修復記録（w136・2026-12-04）

## 状態

main の `w132.js`（63,885 bytes・git blob `4412dd7a1f4d502ced563df537a5d5d07463a164`・
単一 commit `52614a47` 由来）は `runD()` の途中（A-type killer source 集計の
`srcK.set(srcTag, ...)` 行・構文エラー "Unexpected end of input"・ブレース深さ 8）
で切断している。w132 README の公表結果（f=83..96 ハーネス級・両宇宙 0 違反）を
生成した元のバイト列は失われている。

## 修復レシピ（w132-repaired.js の構成）

- 基底エンジンの w130.js（git blob `0e7993ab7d80fda3ec3e2f0f156756ab7e87b2c1`・
  61,231 bytes・「エンジンロジック不改変・usage 文字列とヘッダ行のみ追加更新」
  は w132 README が明記）との**最長共通接尾辞は 21,176 bytes**（CFG 末尾の
  `] },\n};\n\n// flag_f ...` から切断点まで）。
- 切断点 = w130.js の byte 56,568（`if (srcTag) srcK.set(...)` 行の直後の
  `                }\n` まで）。切断 w132.js はここまでで終わる。
- **w132-repaired.js = 切断 w132.js（63,885 bytes）+ w130.js[56,568:]
  （4,663 bytes）**。唯一の置換: usage 行の `node w130.js ... d70..d82` を
  `node w132.js ... d70..d96` に（usage 行は出力に現れない・機能無関係）。
- 修復版は byte-exact な復元ではない（失われた末尾の正確なバイト列は
  不明）。そのため main の w132.js は provenance 保持のためそのまま残し、
  修復版をこの別ファイルとして公表する。

## 機能検証（すべて今回実行・出力は w136 実験 dir に記録）

| 実行 | 結果 | 公表値との比較 |
|---|---|---|
| `node w132-repaired.js d82 4 57` | 正常終了 | **w130.js d82 4 57 と出力 byte-identical**（CFG[82] を共有・エンジン全挙動一致） |
| `node w132-repaired.js d88 4 107` | dead_88 = 17,397・18,929 行 0 違反 | w134 公表 diff-level dead_88(k≤107) = 17,397 に完全一致 |
| `node w132-repaired.js d84 4 107` | dead_84 = 18,027・0 違反 | w134 公表 18,027 に完全一致 |
| `node w132-repaired.js d90 4 107` | dead_90 = 17,495・0 違反 | w134 公表 17,495 に完全一致 |
| `node w132-repaired.js d88/d84/d90 4 61` | 6,773 / 7,053 / 6,854 | w132 README 公表値（k≤61）に完全一致 |
| `node w132-repaired.js d87/d93 4 61` | 1,291 / 1,267・d87 の collision 59:24 | w132 README 公表値・(87,93) k=59 分裂の C59:24 帰属まで一致 |

d88/d84/d90 の k≤107 ランは witness battery・構成・単調性・blocking rules
すべて 0 失敗（ハーネス級）。k≤61 の k≤57 部分も 6,317/6,573/6,399 と
w132 公表値（k≤57）に一致。dead4 回帰 (k≤50) = 4,714 も全ランで一致。

## 備考

- `w136check.js`（w136 実験 dir）は切断 w132.js の intact 接頭辞を
  `function runD(` でカットして CFG/blockDepthOf/slackDepthOf/tw2Lists を
  読み込む（runD は不要なため切断のままでも検証には支障なかった）。
- 修復版の k≤107 再実行は「ハーネス級 dead 計数 == diff-level dead 計数」
  （w134/w136）を f=84/88/90 で直接確認したことも意味する
  （w127/w129/w131 の方法論の独立検証）。
