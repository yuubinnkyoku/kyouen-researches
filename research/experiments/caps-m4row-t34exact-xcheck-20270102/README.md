# caps-m4row-t34exact-xcheck-20270102 — T34-EXACT 第三者検証キット

対象: 0245z fast-lane レーンが出版した Theorem T34-EXACT (K8489)
キット `caps-m4row-t34exact-20270102` (commit cee0a009,
2027-01-02T03:07:11Z)。定理本文・証明・実験の主張はそちらを参照。
本キットは先行 xcheck (caps-m4row-t26exact-xcheck, t31exact-xcheck,
t32exact-xcheck, t33exact-xcheck; e9bfe05a / 2542888f / a897218c
precedent) と同じ形式の第三者独立検証である。

## 実行法

```
python3 scripts/xcheck_t34.py \
    ../caps-m4row-t34exact-20270102 \
    ../caps-m4row-t31exact-20270102 \
    ../caps-m4row-t32exact-20270102 \
    ../caps-m4row-t33exact-20270102
```

引数はそれぞれ出版キット (t34 必須・t31/t32/t33 は X6 のクロスk
再検証用に任意)。出版 verify script の複写は本キットに同梱せず
出版キットから直接読む (t31/t33 xcheck kit と同じ方式)。stdlib
のみ・決定論的・fail-closed。全層 PASS のときのみ
`output/xcheck_t34_report.json` に `"status": "ALL PASS"` を書き、
終了コード 0。検証所要は数秒 (本セッション実測 2.4 秒、
クロスk込み)。収録レポートは 4 引数フル実行で生成した
もの (cross_reads=3)。

## 検証層 (X1〜X8)

- **X1 出版成果物 hash 一致**: 出版キット dir の verify script
  (48,927 bytes, sha256 `f72002a8…`) と出版出力 json (sha256
  `c082f13d…`) が出版 MANIFEST と完全一致。本キット収録の再現
  json (`output/t34_published_rerun.json`) が出版出力と
  byte-identical (md5 `e018ef03…`)。出版 README もビルド時に
  hash 照合済み (`ee0e79c0…`)。
- **X2 独立 engine グリッド合意**: NumL を整数範囲積 (`math.prod`)
  で書き下ろした新規 engine が、出版 engine と d_34・M34 の
  1,215 点グリッド (a∈[35,55)×v∈[0,30) + 高行 a∈{119,200,500} の
  spot check) で完全一致。
- **X3 ピン再検証**: 出版キットの k=34 ピン 17 点 (PEEK_PINS の
  16 点 a=35..42, v∈{1,2} + 新ピン d_34(35,3)) を出版 verify
  module から機械抽出 (定数フィルタ + G5 literal のソース正規表現。
  手打ち転記なし) し、独立 engine で値一致を再検証。
- **X4 a₀ 厳密整数判定**: a₀(34)=119 (A=118 は cond2 不成立)、
  a₀(35)=123 (A=122 不成立) を冪比較からスクラッチ再導出。
  THRESH-FLIP 予測消費の独立確認 (a₀(35) は T35 outlook の
  watch item)。
- **X5 M34 初回負値ドリフト表裁定**: a=35..118 の初回負値表を独立
  engine で再導出し出版 README 表と完全一致 (27 run 構造・末尾
  a=102..118 は 17 個の singleton run・トップスライス a=118 の
  開口 v=1737)。窓 v∈[200,700] の検疫も再現: a=35..117 の
  83 行完全汚れ (各行 501/501)、a=118 は完全清浄 (0/501) —
  clean-top-slice 特徴の k=34 での復帰を独立確認。
- **X6 E_N 階段の stall 構造 (本 xcheck の新規寄与)**: 出版
  t34 キットの en_scan 表 (base 117, N=55..85) を走査。
  **k=34 は 10 stalls** {(56,57),(58,59),(60,61),(62,63),(64,65),
  (66,67),(69,70),(72,73),(76,77),(83,84)} — 4 表 (k=31: 4,
  k=32: 7, k=33: 5, k=34: 10) で最多。**かつ k=34 は初の
  「完全純粋階段」表**: 全失敗集合が厳密な連続接尾辞
  {i: 36-i} (count(i)=36-i) で、k=31 の N=69 {26:4} 型の異常が
  皆無。出版 prose の (83,84)「degenerate same-row pair」は
  この第 10 stall に該当。first-pass frontier は N=85。
  t31/t32/t33 出版キット dir を渡した場合は 3 表の stall 数
  4/7/5 と first-pass 74/78/81 もその場で再検証 (本セッション
  実行では 3/3 再検証)。
- **X7 再実行 byte-identity**: 出版 verify script を xcheck
  セッションの別環境で再実行 (ALL PASS 8 ゲート・64.5 秒) した
  出力 (`output/t34_published_rerun.json`) が出版出力と
  byte-identical (md5 `e018ef03…`, sha256 `c082f13d…`)。
  gate 別 status と 67,016 check 検閲 (g2 の board-zero 台帳
  1,482 は別枠集計) を再読込し ALL PASS を確認。
- **X8 T35 outlook 独立確認 (本 xcheck の前方層・有限観測)**:
  独立 engine の d_35 符号走査 a=36..43, v∈[1,5] が出版 T35
  outlook を正確に再現 (a=36 は 3 負点 v∈{1,2,3}・a=37..39 は
  2 負点・a=40..42 は単負・a=43 清浄 — 5 連続 7 行帯 w(35)=7
  と 5 連続 depth-3 先頭行の見込み)。band-2 スライスは端点を
  直接評価して a=106..122 の 17 個 (c6440a81 lesson 適用)・
  regime (ii) 初非空 a=69・bcoeff(35,33)=595・depth3(35)=1 /
  depth2(35)=4 / w(35)=7 の各則が走査と整合・NEXP 予想
  88 = a₀(35)−35。**depth-3 値 d_35(36,3) =
  -26512260514416275867568952351013613167146834278473111961600000000
  を計算・記録** (T35 キットの新ピン見込み。新規性はここでは
  主張しない — T35 ビルダーが独自に repo 全検索を行う)。

## 結果

`output/xcheck_t34_report.json`: **ALL PASS** (8 層。
X1 hash 一致、X2 1,215 点 engine 合意、X3 17 ピン再検証、
X4 a₀ 2 点、X5 84 行ドリフト + 42,084 点窓検疫、X6 10 stall +
純粋階段 + クロスk 3 再検証、X7 67,016 check 再読込、
X8 T35 outlook 27 check)。再実行 byte-identical
(フル実行 md5 `6babc6ed…`)。タンパー電池 9/9 検知
(pin・drift・stall・rerun md5・x8 expect・pub sha・a0 リテラル・
extract 内容・rerun 内容)。

## ファイル

- `scripts/xcheck_t34.py` — 本検証 (8 層, fail-closed)
- `output/t34_published_rerun.json` — X7 再実行出力 (byte-identical)
- `output/t34_en_scan_published.json` — X6 用に出版キット出力から
  機械スプライスした en_scan 表 (hash 固定)
- `output/xcheck_t34_report.json` — 検証レポート (ALL PASS)

制限: 本セッションは PC 非到達のため `check.py` / `build.py` は
未実行。検証はすべて本キット内で完結している。
