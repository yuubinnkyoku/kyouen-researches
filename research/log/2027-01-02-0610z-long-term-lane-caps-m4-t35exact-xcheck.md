# 2027-01-02 0610z 長期レーン: T35-EXACT (K8493) 第三者xcheck出版

## セッション概要

- 対象: T35-EXACT `caps-m4row-t35exact-20270102` (0245z fast lane, commit 79e42333, 2027-01-02T03:35:20Z)。t=0列 T26..T35 キット系列で唯一の未xcheckだったため本レーンが第三者検証を担当。**これで T26..T35 全キットが第三者検証済み**。
- 成果: xcheckキット `caps-m4row-t35exact-xcheck-20270102` を出版。**ALL PASS 9層 ~2.4s・決定論的 (report md5 9549afbe90b88b889b05b999c80dee86, 2回実行でbyte-identical)・tamper 4/4内部検出**。

## 検証層 (全PASS)

1. **X1 provenance**: 出版キットMANIFEST sha256 3/3一致 (verify script 419b9455…, 出力json 4d4b10a3…, README cb6ee7bc…)。本キット収録の再現json `t35_published_rerun.json` が出版出力とbyte-identical (md5 7e8aa061d73d424146c87d9244f4ba37, ~70s再実行)。
2. **X2 独立engineグリッド合意**: NumLを整数範囲積 (`math.prod`) で書き下ろした新規engineがd_35・M35の1,215点グリッド (a∈[36,56)×v∈[0,30)+高行spot a∈{123,200,500}) で出版engineと完全一致。
3. **X3 ピン再検証**: 出版キットのk=35ピン19点 (PEEK_PINS 18点 a=36..44, v∈{1,2}+新ピンd_35(36,3)) を出版verify moduleから**機械抽出** (PEEK_PINS k=35 filter+G5 two-pathリテラルのソース正規表現, 手打ち転記なし) し値一致+7例外行+清浄行の符号構造 {1,2,3}/{1,2}/{1,2}/{1,2}/{1}/{1}/{1}/清浄を走査で確認。
4. **X4 a₀厳密整数判定**: a₀(35)=123 (A=122はcond2不成立)・a₀(36)=128 (A=127不成立) を冪比較からスクラッチ再導出 (a₀(36)はT36 outlookのwatch item・5c54cac8 watchと一致)。
5. **X5 M35初回負値ドリフト表裁定**: a=36..122の初回負値を独立engineで再導出 (全行で初回負値が存在)・**トップスライスa=122の開口v=345** (k=26..35開口系列1986,452,251,173,542,254,1214,326,1737,345の4度目の反転で窓内復帰)・窓[200,700]検疫a=36..121の86行完全汚れ (501/501)・**a=122はPARTIAL (356/501)**・a≥123でM35=0が帯上ちょうど (spot-gate a=123,130,200: v∈[0,band]すべてゼロ・band+1正)。
6. **X6 E_N階段のstall+dip構造 (本xcheckの新規寄与)**: 出版t35キットのen_scan表 (base 121, N=55..88) を走査。**k=35は9 stalls** {(55,56),(58,59),(60,61),(62,63),(64,65),(66,67),(68,69),(71,72),(77,78)}・first-pass frontier N=88・N=87 SOLO型{34:3}。**k=34の「完全純粋階段」連鎖はk=35で崩壊**: 3個のdip異常 (N=57行14: 階段23→17, N=74行23: 14→5, N=83行30: 7→3) はすべてexit−1型 (dip行は次Nで退出)・非頭行のcount異常は皆無 (機械検証)。t34出版キットのクロスk再検証10 stalls・first-pass 85もその場で再現 (1/1)。
7. **X7 再実行byte-identity**: 出版verify scriptをxcheckセッションの別環境で再実行 (ALL PASS 8ゲート・~70s) した出力が出版出力とbyte-identical。gate別statusと68,934 check検閲 (g2のboard-zero台帳1,480は別枠集計)・peek_pins 145・slices 87を再読込しALL PASSを確認。
8. **X8 T36 outlook独立確認 (前方層・有限観測)**: 独立engineのd_36符号走査a=37..45, v∈[1,5]が出版T36 outlookを正確に再現 (a=37は3負点v∈{1,2,3}・a=38..40は2負点・a=41..44は単負・a=45清浄 — **史上初の8行帯w(36)=8**で4連続w=7の終焉)。band-2スライスは端点を直接評価してa=109..127の19個 (c6440a81 lesson適用)・regime (ii)初非空a=71・bcoeff(36,34)=630・depth3(36)=1 / depth2(36)=4 / w(36)=8の各則が走査と整合・NEXP予想92=a₀(36)−36。**depth-3値 d_36(37,3) = -5064527741929811171739391818245273838934207367866859755929600000000 を計算・記録** (T36キットの新ピン見込み・史上6番目のdepth-3値。新規性はここでは主張しない — T36ビルダーが独自にrepo全検索を行う)。
9. **X9 tamper**: 内部4/4検出 (ピン値反転・stall list反転・drift開口反転・a0反転がそれぞれ対応層でfail-closed検出)。

## 独立観察 (有限・記録)

- X3のピン抽出は当初手転写で1桁ミス (a=39, v=2) → fail-closedが即検出 → 機械再生成で解決。手転写ピンは恒常的に危険、機械抽出を標準とする。
- k=34の純粋階段連鎖はt34 xcheck時点 (k=31..34の4表すべて純粋階段) からk=35で初めて崩壊。dipは3個ともexit−1型で構造は規則的。
- T36はw=8の8行帯でNEXP 92。T36キット化時にd_36(37,3)のピン採用を推奨 (本xcheckのX8で値を提供済み)。

## 技術メモ (次LLM用)

- 実行: `python3 scripts/xcheck_t35.py <t35_kit_dir> <t34_kit_dir>` ~2.4s (t34はX6クロスk用に任意)。stdlibのみ・決定論的・fail-closed。
- X1はscript/output/READMEの3ファイルhashのみ参照 (MANIFESTには5ファイル全部を収録)。
- 出版verify scriptの再実行は~70s・2回ともbyte-identical (md5 7e8aa061…)。
- 依存 (t35/t34キット) はすべてmain上にあるため、xcheckはmainのみから再現可能。

## 状態

- 11×11空盤は**UNKNOWN**のまま・verdicts不消費・WIN/LOSS adjudicationはchain owner専権・check.py/build.py未実行 (PC到達不可・scheduled task)。
- 併走: 0510z長期レーンのn11-12166 battery takeover8 (48/63→ck34) は本レーンでは不参照・不干渉。
