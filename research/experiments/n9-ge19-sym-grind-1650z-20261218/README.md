# n9 ge19 sym grind（2026-12-18 1650z セッション・チェックポイント資産）

継続宣言: research/log/2026-12-18-n9-ge19-continuation-1650z.md
（2026-12-18T11:05Z 再テイクオーバー宣言・1200z 修正宣言の分岐表 A-G は変更なく有効）。

## 目的

`n9_ge19_sym.cnf`（D4 lex-leader 付・1,977 vars / 37,686 clauses・FNV-1a-64 `e35e43e95257c46b`・
base は pinned plain `n9_ge19.cnf` FNV `e7dfa0c0c01cbf81` とバイト同一）の SAT/UNSAT 判定を
cdcl2 v2（n9-ge19-cdcl2-third-impl-20261218 キット・fuzz 950 件・制御電池 PASS 済み）の
チェックポイント連結実行で攻める。verdict は分岐表 E-G（sym）に従って出版する。

## 実行形態

- 1 セグメント = `node --max-old-space-size=400 cdcl2.js output/n9_ge19_sym.cnf
  --load=<prev> --save=<next> --maxsec=280`（bash 1 呼び出し ≤300 秒・呼び出し間で
  プロセス非生存のためチェックポイントで接続）。
- core1 = seed 0（決定論的・逐次継続）。core2 = seed 7（--seed=7 多様化レース）。
  どちらかが verdict に達した時点で分岐表に従う。
- **DRAT は本セッションでは出力しない**（環境リセットでセグメント資産が消滅する実績
  2 回〔1200z・1650z〕と 1 セグメント ~200MB のサイズのため。判定の trust は
  分岐表 E/F の複数実装・複数符号化交差による。これは宣言の DRAT 規約の縮小であり、
  ハーベスト時に明記する）。
- チェックポイントの repo 出版: 実行環境リセットでローカル資産が消滅するため、
  先頭（conflicts 最大）のチェックポイントを定期的に本 dir に出版する。

## チェックポイントの復元手順

```sh
base64 -d checkpoints/sym-latest-trim.b64 | gunzip > sym-resume.ckpt
sha256sum sym-resume.ckpt   # state.json の trim_ckpt_sha256 と一致を確認
node --max-old-space-size=400 cdcl2.js n9_ge19_sym.cnf \
  --load=sym-resume.ckpt --save=<next> --maxsec=280
```

- `checkpoints/sym-latest-trim.b64` = base64(gzip(cdcl2-ckpt-v1 JSON・**glue≤10 節のみ**))。
  ASCII（76桁折返し）。
- **trim 方針**: 実行ツールのメモリ上限（run_typescript 16MiB）により完全な
  チェックポイント（~3.9MB・b64 ~1.8MB）は単一 push で出版できないため、
  学習節 DB のうち glue（LBD）≤10 の節のみを出版用に残す（復元試験済み:
  8,626 節復元・衝突カウンタ継続・正常探索再開）。レジュームの soundness は
  学習節が元の CNF の論理的帰結であることに由来し、部分集合の復元も同様に健全
  （宣言の記述どおり・ヒューリスティック状態〔activity/phase/統計〕は全件保存）。
- `checkpoints/state.json` = 世代・累計統計・sha256・セグメント履歴。
- cdcl2 と CNF はそれぞれのキットから取得し、FNV ピンを照合してから使うこと
  （cdcl2: n9-ge19-cdcl2-third-impl-20261218/scripts/cdcl2.js・
  CNF: gen_sym_cnf.mjs 9 19 → FNV e35e43e95257c46b）。
- レジュームの soundness は宣言の記述どおり（学習節は原論理式の帰結・
  ヒューリスティック状態の復元は探索の冗長な補強にすぎない）。

## 現在の状態

verdict 未観測。不在・上界の主張は一切しない。最新の累計統計は state.json 参照。

## エピステミック規約

- 有限盤面（9×9）の完全判定のみ。n≠9 へ外挿しない。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・PC 到達不可（scheduled task）。
