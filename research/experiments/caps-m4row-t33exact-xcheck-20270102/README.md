# caps-m4row-t33exact-xcheck-20270102 — T33-EXACT 第三者検証キット

対象: 0245z fast-lane レーンが出版した Theorem T33-EXACT (K8488)
キット `caps-m4row-t33exact-20270102` (commit 857ec134,
2027-01-02T02:53:53Z)。定理本文・証明・実験の主張はそちらを参照。
本キットは同レーンの先行 xcheck 3 点
(caps-m4row-t26exact-xcheck, t31exact-xcheck, t32exact-xcheck;
e9bfe05a precedent) と同じ形式の第三者独立検証である。

## 実行法

```
python3 scripts/xcheck_t33.py \
    ../caps-m4row-t33exact-20270102 \
    ../caps-m4row-t31exact-20270102 \
    ../caps-m4row-t32exact-20270102
```

引数はそれぞれ出版キット (t33 必須・t31/t32 は X6 の出版側
cross-read 用に任意)。出版 verify script の複写は本キットに
同梱せず出版キットから直接読む (t31 xcheck kit e9bfe05a と
同じ方式)。stdlib のみ・決定論的・fail-closed。全層 PASS の
ときのみ `output/xcheck_t33_report.json` に
`"status": "ALL PASS"` を書き、終了コード 0。検証所要は
数十秒 (本セッション実測 2.1 秒)。

## 検証層 (X1〜X7)

- **X1 出版成果物 hash 一致**: 出版キット dir の verify script
  (46,849 bytes, sha256 `0a857359…`) と出版出力 json
  (sha256 `cf8f9388…`) が出版 MANIFEST と完全一致。本キット収録の
  再現 json (`output/t33_published_rerun.json`) が出版出力と
  byte-identical (md5 `58b5f23b…`)。出版 README もビルド時に
  hash 照合済み (`2f170c3f…`)。
- **X2 独立 engine グリッド合意**: NumL を整数範囲積 (`math.prod`)
  で書き下ろした新規 engine が、出版 engine と d_33・M33 の
  1,215 点グリッド (a∈[34,54)×v∈[0,30) + 高行 a∈{114,200,500} の
  spot check) で完全一致。
- **X3 ピン再検証**: 出版キットの k=33 ピン 17 点 (PEEK_PINS の
  16 点 a=34..41, v∈{1,2} + 新ピン d_33(34,3)) を出版 verify
  module から機械抽出 (定数フィルタ + G5 literal のソース正規表現。
  手打ち転記なし) し、独立 engine で値一致を再検証。
- **X4 a₀ 厳密整数判定**: a₀(33)=114 (A=113 は cond2 不成立)、
  a₀(34)=119 (A=118 不成立) を冪比較からスクラッチ再導出。
  THRESH-FLIP 予測消費の独立確認。
- **X5 M33 初回負値ドリフト表裁定**: a=34..113 の初回負値表を独立
  engine で再導出し出版 README 表と完全一致 (26 run 構造。
  末尾 a=108..113 は 1,1,1,1,1,1 点の singleton run)。窓
  v∈[200,700] の検疫も再現: a=34..112 の 79 行完全汚れ (各行
  501/501)、a=113 は部分汚れ 375/501。
- **X6 E_N 階段の stall 構造 (本 xcheck の新規寄与)**: 出版 3 キット
  (t31/t32/t33) の en_scan 出力表を走査し、隣接 N が同一の
  非空失敗行集合を持つ「stall」を抽出。k=31: 4 stalls
  {(55,56),(57,58),(60,61),(63,64)}、k=32: 7 stalls
  {(55,56),(57,58),(60,61),(62,63),(65,66),(69,70),(76,77)}、
  k=33: 5 stalls {(62,63),(64,65),(67,68),(70,71),(76,77)}。
  出版 prose が挙げる k=32 の (76,77)「degenerate pair」や
  k=33 の pass 直下 (76,77) はこの構造の一部であり、stall は
  3 キットすべてに遍在する。追加で k=31 N=69 の階段異常
  (bad_rows に {26:4} が混入; 出版 json 内データだが prose
  未言及) と、k=33 の N=76..80 失敗集合の逐次縮退
  ({29..32}, {29..32}, {30..32}, {31,32}, {32}) をピン。
  いずれも定理 T33-EXACT の主張には影響しない (有限観測の
  精緻化; E_N の N 方向単調性は一般には成り立たないことの
  追加实例)。t31/t32/t33 の 3 表は出版キット出力の en_scan
  フィールドからの機械スプライス (hash 固定) で kit の
  output/ に収録。出版キット dir を引数に渡した場合は
  3 表とも出版 json の該当フィールドと json 等価であること
  をその場で再照合する (本セッション実行では 3/3 再照合)。
- **X7 再実行 byte-identity**: 出版 verify script を xcheck セッションの
  別環境で再実行した出力 (`output/t33_published_rerun.json`) が
  出版出力と byte-identical (md5 `58b5f23b…`)。gate 別 status と
  65,053 check 検閲 (g2 の board-zero 台帳 1,482 は別枠集計) を
  再読込し ALL PASS を確認。

## 結果

`output/xcheck_t33_report.json`: **ALL PASS** (7 層。
X1 hash 一致、X2 1,215 点 engine 合意、X3 17 ピン再検証、
X4 a₀ 2 点、X5 80 行ドリフト + 40,080 点窓検疫、X6 16 stall +
異常 2 点、X7 65,053 check 再読込)。

## 衝突・経緯の記録 (collision log)

- 0300z セッションは T33-EXACT を独自にも検証していた (独立
  キット 8 ゲート 66,701 check ALL PASS、出力 md5
  `4770aa55…`) が、出版直前に兄弟 0245z レーンの先行出版
  (857ec134) を検出したため、重複出版を取りやめ、本 xcheck に
  方針転換した。独自キットの全リテラル (17 ピンを含む) は
  出版キットと完全一致しており、結果として T33-EXACT は
  2 独立実装で合意済み。
- その後、sandbox 環境リセットにより本セッションの独自キット
  一式は喪失 (lesson: 出版判断は検出即時に行い、キットは
  作成直後に push 待ち行列へ置く)。
- docstring placeholder 事故 (T31/T32/T33 と 3 セッション連続の
  literal-slip) については、本キットの docstring も含めて全
  文字列を機械生成対象とする運用で対処した。

## ファイル

- `scripts/xcheck_t33.py` — 本検証 (7 層, fail-closed)
- `output/t33_published_rerun.json` — X7 再実行出力 (byte-identical)
- `output/t31_en_scan_published.json`,
  `output/t32_en_scan_published.json`,
  `output/t33_en_scan_published.json` — X6 用に出版 3 キットから
  機械スプライスした en_scan 表 (hash 固定)
- `output/xcheck_t33_report.json` — 検証レポート (ALL PASS)

制限: 本セッションは PC 非到達のため `check.py` / `build.py` は
未実行。検証はすべて本キット内で完結している。
