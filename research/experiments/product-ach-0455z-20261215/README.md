# product-ach-0455z-20261215

PRODUCT-ACH（直交直和のach完全決定）定理の検証kit。
定理・系の主張と証明は知識item（K2381）本文にある。本kitは数値的
側面の認証済み検証であり、証明そのものの機械化ではない。

## 内容

- `scripts/product_ach.py`: 検証器。stdlibのみ・float不使用
  （Fractionのみ）・決定論的（固定シード64bit LCGのみ）。
  - (⊇方向) 因子witness 6個（Z・A2・Le・Z³・FCC・PYR(1,1,1)）と
    積witness 18個（Z⊕Z=4・A2⊕Z=6・A2⊕A2=9・FCC⊕Z=12・A2⊕Le=12・
    PYR⊕Z=10・Z³⊕Z=16・A2⊕PYR=15・A2⊕FCC=18・Le⊕PYR=20・A2⊕Z³=24・
    A2⊕A2⊕Z=18・PYR⊕PYR=25・PYR⊕FCC=30・PYR⊕Z³=40・FCC⊕Z³=48・
    FCC⊕FCC=36・Z³⊕Z³=64）+ r·1型（MONOTONE埋め込み）3個を、
    認証済み係数箱 |αᵢ|² ≤ G⁻¹ᵢᵢ·2(|c|²+R²)（箱外の格子点は球と
    交差しないことの完全証明）による完全な空性+on集合検証で検査。
    mod 2L distinctness（PARITY-BOUND整合）・NONNEG-PAIRSも検査。
  - (⊆方向) 6直和対（A2⊕Z・A2⊕A2・FCC⊕Z・PYR⊕Z・Le⊕A2・Z³⊕Z）に
    対し、深穴・近穴の固定中心（各格子のVoronoi頂点・その1/21摂動
    等）+決定論的乱数中心（k/7・k∈[−3,3]）合計129〜136個について、
    積球のon集合が因子のargmin集合の直積 S1×S2 に一致することを
    認証済み箱で直接検証。観測r値は全て定理の積集合内
    （A2⊕A2で{2,3,4,6,9}・FCC⊕Zで12・Z³⊕Zで16等を観測）。
  - census整合assert 7件: K2380の出版census（PYR(1,1,1)⊕Z=
    {2,3,4,5,6,8,10}・hex2×Z={2,3,4,6}）が定理の予測と厳密一致
    （過不足なし）すること、新規完全決定値
    （A2⊕A2={2,3,4,6,9}・FCC⊕Z={2,3,4,6,8,12}・
    A2⊕PYR={2,3,4,5,6,8,9,10,12,15}）、rank-4 frontier
    {2,3,4,5,6,8,9,10,12,16}と残りopen {7,11,13,14,15}。
- `output/product-ach-log.json`: 実行ログ（JSON）。
- `output/run{1,2,3}.{log,err}`: 3回実行のstdout/stderr。

## 結果

`PRODUCTACH_OK checks=334081 failures=0`・3回byte-identical・
stderr空・~9秒/run。

## 開示

- NONNEG-PAIRS検査はr > 20のwitnessでは先頭12点のみをapex pとし
  全対(q1,q2)について検査（部分検査・NONNEGはK2380の出版定理の
  交叉検査であり本kitの主張ではない）。
- rの値は20以下では全順組について完全検査。
- kitのJSON/logに知識item番号は含めない（K2378の慣例）。
