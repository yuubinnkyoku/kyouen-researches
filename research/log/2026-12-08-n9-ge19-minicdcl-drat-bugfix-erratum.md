# erratum: minicdcl.js --drat が無音で空になるバグの修正（2026-12-08・判定観測前）

## バグ

minicdcl.js の `--drat=FILE` は fs.createWriteStream を使っていたが、solve ループが
イベントループを完全にブロックするため、ストリームの open/write が完了する前にプロセスが
終了し、**DRAT ファイルが一切作成されない**（n5_ge10 で再現: UNSAT conflicts=4691 は正常だが
ファイル不在）。20:33:42Z に起動した main run（n9_ge19・--drat 付き）もこのバグの影響下で
DRAT 証跡を1行も書いていなかった。

## 修正

同期ライター（fs.openSync + 4MB バッファ + fs.writeSync・終了時に flush + close）に置換。
探索コードは不変。

## 修正後の検証（すべて 2026-12-08 実施）

- node --check PASS。
- n5_ge10 UNSAT: conflicts=4691 が修正前と完全一致（決定論的なので探索パス不変を確認）。
  DRAT 4,691 行（学習節 4,690 + 終端 0）・先頭行 `(219 80 0)` 形式正常。
- fuzz_minicdcl.js 再実行: 900 インスタンス・SAT=779 UNSAT=121・fails=0。

## 影響と開示

- 20:33:42Z-20:3xZ の main run は verdict 観測前に停止（出力なし）。DRAT を取得するため
  修正版で同一コマンドを再起動する（決定論的・測定損失なし）。
- 実験dir scripts/minicdcl.js を修正版で置き換えた（本 commit）。
  旧版の --drat は上記のとおり機能しない。verdict への影響なし（DRAT は証跡用）。

2026-12-08 高速レーン（n9-ge19）
