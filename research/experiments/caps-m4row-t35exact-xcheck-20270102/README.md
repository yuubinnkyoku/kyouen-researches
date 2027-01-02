# caps-m4row-t35exact-xcheck-20270102 — T35-EXACT 第三者検証キット

対象: 0245z fast-lane レーンが出版した Theorem T35-EXACT (K8493)
キット `caps-m4row-t35exact-20270102` (commit 79e42333,
2027-01-02T03:35:20Z)。定理本文・証明・実験の主張はそちらを参照。
本キットは先行 xcheck (caps-m4row-t26exact-xcheck, t31exact-xcheck,
t32exact-xcheck, t33exact-xcheck, t34exact-xcheck; e9bfe05a /
2542888f / a897218c / 1fc43ddf precedent) と同じ形式の第三者独立
検証である。**これで t=0 列 T26..T35 全キットが第三者検証済み**。

## 実行法

```
python3 scripts/xcheck_t35.py \
    ../caps-m4row-t35exact-20270102 \
    ../caps-m4row-t34exact-20270102
```

引数はそれぞれ出版キット (t35 必須・t34 は X6 のクロスk再検証用に
任意)。出版 verify script の複写は本キットに同梱せず出版キットから
直接読む (t31/t33/t34 xcheck kit と同じ方式)。stdlib のみ・決定論的・
fail-closed。全層 PASS のときのみ `output/xcheck_t35_report.json` に
`"status": "ALL PASS"` を書き、終了コード 0。検証所要は数秒
(本セッション実測 2.4 秒、クロスk込み)。収録レポートは 2 引数
フル実行で生成したもの (k34_cross_read=1)。

## 検証層 (X1〜X9)

- **X1 出版成果物 hash 一致**: 出版キットの verify script
  (sha256 `419b9455…`)・出力 json (sha256 `4d4b10a3…`)・README
  (sha256 `cb6ee7bc…`) が出版 MANIFEST と完全一致。本キット収録の
  再現 json (`output/t35_published_rerun.json`) が出版出力と
  byte-identical (md5 `7e8aa061…`)。
- **X2 独立 engine グリッド合意**: NumL を整数範囲積 (`math.prod`)
  で書き下ろした新規 engine が、出版 engine と d_35・M35 の
  1,215 点グリッド (a∈[36,56)×v∈[0,30) + 高行 a∈{123,200,500} の
  spot check) で完全一致。
- **X3 ピン再検証**: 出版キットの k=35 ピン 19 点 (PEEK_PINS の
  18 点 a=36..44, v∈{1,2} + 新ピン d_35(36,3)) を出版 verify
  module から機械抽出 (PEEK_PINS k=35 filter + G5 two-path
  リテラルのソース正規表現。手打ち転記なし) し、独立 engine で
  値一致を再検証 + 7例外行+清浄行の符号構造 {1,2,3}/{1,2}/{1,2}/
  {1,2}/{1}/{1}/{1}/清浄 を走査で確認。
- **X4 a₀ 厳密整数判定**: a₀(35)=123 (A=122 は cond2 不成立)、
  a₀(36)=128 (A=127 不成立) を冪比較からスクラッチ再導出
  (a₀(36) は T36 outlook の watch item・5c54cac8 watch と一致)。
- **X5 M35 初回負値ドリフト表裁定**: a=36..122 の初回負値を独立
  engine で再導出 (全行で初回負値が存在)・**トップスライス a=122
  の開口 v=345** (k=26..35 開口系列 1986,452,251,173,542,254,
  1214,326,1737,345 の4度目の反転で窓内復帰)・窓 [200,700] 検疫
  a=36..121 の 86 行完全汚れ (501/501)・**a=122 は PARTIAL
  (356/501)**・a≥123 で M35=0 が帯上ちょうど (spot-gate a=123,130,
  200: v∈[0,band] すべてゼロ・band+1 正)。
- **X6 E_N 階段の stall+dip 構造 (本 xcheck の新規寄与)**: 出版
  t35 キットの en_scan 表 (base 121, N=55..88) を走査。**k=35 は
  9 stalls** {(55,56),(58,59),(60,61),(62,63),(64,65),(66,67),
  (68,69),(71,72),(77,78)}・first-pass frontier N=88・N=87 SOLO型
  {34:3}。**k=34 の「完全純粋階段」連鎖は k=35 で崩壊**: 3個の
  dip 異常 (N=57 行14: 階段23→17・N=74 行23: 14→5・N=83 行30:
  7→3) はすべて exit−1 型 (dip行は次Nで退出)・非頭行の count
  異常は皆無 (機械検証)。t34 出版キットのクロスk再検証 10
  stalls・first-pass 85 もその場で再現 (1/1)。
- **X7 再実行 byte-identity**: 出版 verify script を xcheck
  セッションの別環境で再実行 (ALL PASS 8 ゲート・~70 秒) した出力
  が出版出力と byte-identical (md5 `7e8aa061…`, sha256
  `4d4b10a3…`)。gate 別 status と 68,934 check 検閲 (g2 の
  board-zero 台帳 1,480 は別枠集計)・peek_pins 145・slices 87
  を再読込し ALL PASS を確認。
- **X8 T36 outlook 独立確認 (本 xcheck の前方層・有限観測)**:
  独立 engine の d_36 符号走査 a=37..45, v∈[1,5] が出版 T36
  outlook を正確に再現 (a=37 は 3 負点 v∈{1,2,3}・a=38..40 は 2
  負点・a=41..44 は単負・a=45 清浄 — **史上初の8行帯 w(36)=8** で
  4連続 w=7 の終焉)。band-2 スライスは端点を直接評価して
  a=109..127 の 19 個 (c6440a81 lesson 適用)・regime (ii) 初非空
  a=71・bcoeff(36,34)=630・depth3(36)=1 / depth2(36)=4 /
  w(36)=8 の各則が走査と整合・NEXP 予想 92 = a₀(36)−36。
  **depth-3 値 d_36(37,3) =
  -5064527741929811171739391818245273838934207367866859755929600000000
  を計算・記録** (T36 キットの新ピン見込み・史上6番目の depth-3
  値。新規性はここでは主張しない — T36 ビルダーが独自に repo 全
  検索を行う)。
- **X9 tamper (内部 4/4 検出)**: ピン値反転・stall list 反転・
  drift 開口反転・a0 反転がそれぞれ対応層で検出されることを
  fail-closed 自己試験で確認。

## 結果

`output/xcheck_t35_report.json`: **ALL PASS** (9 層。
X1 hash 一致、X2 1,215 点 engine 合意、X3 19 ピン+符号構造、
X4 a₀ 2 点、X5 87 行 drift+窓検疫+帯上ゼロ、X6 9 stalls+3 dips+
クロスk、X7 再実行 byte-identity+68,934 check 検閲、X8 T36
outlook、X9 tamper 4/4)。決定論的 (再実行 md5 同一)。

## 制限

- 定理の全称主張はハンド証明のまま。本 xcheck は記録グリッド
  (d_35/M35 グリッド、en_scan 窓、band spot-gate) での機械検証と
  出版データとの照合であり、全整数域の機械網羅ではない。
- X6 の dip 構造は有限観測 (k=31..35 の 5 表の比較)。
- check.py/build.py 未実行 (PC 到達不可・scheduled task)。
- 11×11 空盤は UNKNOWN・verdicts 不消費・WIN/LOSS 判定は chain
  owner 専権。
