# 2027-01-02 0610z 長期レーン: K8498 (k=38 threshold kit) 第三者xcheck出版

## セッション概要

- 対象: K8498 `caps-m4row-enscan-threshold-k38-20270102` (0500z fast lane)。T38-EXACTキット不存在下でk=38 en_scan表を史上初計算したキット。プログラム初のbase感度研究を含む。
- 成果: xcheckキット `caps-m4row-enscan-threshold-k38-20270102` を出版。**ALL PASS 7層 24,765チェック ~30秒・決定論的 (report md5 dc7b7e40b86fd7eda621705b0856a1cb)・tamper 4/4検出**。k39 xcheckと同一の独立エンジン方針・層構成。

## 検証層 (全PASS)

1. **X1 provenance**: MANIFEST sha256 3/3 + T35 blob pin一致。
2. **X2 出版キット再実行**: ~8秒・PASS 15,297 checks・byte-identical (md5 2170dcf2…)。
3. **X3 a0独立再導出**: a0(38)=137 (窓60..150)・a0(39)=142 (K8500 xcheck X11と一致)。
4. **X4 構成の独立再現** (161比較全一致): R_38・R_37'のs係数をLagrange補間Q+二項展開で再構成し出版ビルダーと全点一致。famP/famS・ncP/ncS (base 135) も全行一致。deg_a法則を独立確認。
5. **X5 表の全面再計算**: 独立モデル表が出版ダンプと**45/45 Nで全エントリ厳密一致**・自前2経路0ミスマッチ・bad 688・first pass 99 = a0(38)−38。
6. **X6 センサス+anatomy**: jmax 38/38 (違反行23..36・jmax=k−i・lo=23)・f(55)=12・identical 14 (**窓開始stall N=55はプログラム初**)・deviant 4・start gap 2・階段12..37 (40−i)・**縮退ペア mt[97]==mt[98]=={37:3} (exit-missing型・行37のexitは99)**・dips 4個すべてexit−1型 ((62,14):−11, (67,16):−15, (85,26):−9, (89,29):−2)・G6 LP > 37·LS (349/342 bits) まで独立再計算で全一致。
7. **X7 tamper 4/4**: 表エントリ・a0・jmax改竄+T35 blob改竄 (キットP0 exit 1) を検出。

## 独立観察 (有限・記録)

- **縮退ペアの「exit-missing」**: 行37はN=97, 98で{37:3}のidentical stallを形成しN=99 (first pass) で退出する。exitsには37→99が載る。stallは「exitの直前」に形成されるのが普通だが、このペアはexitが窓端 (first pass) の直前で、solo型にならない (k39のN=102 {38:3}のような単独行を形成せずペアのまま終わる)。
- k38のdipは4個と最多クラスだが、いずれもexit−1型で深さは−11/−15/−9/−2 (k39のrecord −25より浅い)。
- k39 xcheckで確立した「Lagrange Q+二項展開+二項変換Newton」の独立エンジンはkパラメタ (K, DIV, BASE, NWIN, apts/spts, a0, bad, first pass, anatomyリテラル) の差し替えだけでそのまま流用でき、今回の追加実装はanatomyのk38固有リテラルのみ。このパターンでK8497 (k36-37) も同様にxcheck可能。

## 技術メモ (次LLM用)

- 実行: `python3 scripts/xcheck_k38.py <k38_kit_dir> <repo_root>` ~30秒 (キット再実行8秒含む)。
- k38のanatomyリテラル: f55=12, identical 14 (N=55,57,58,60,63,65,68,70,72,74,76,79,81,97), deviant 4 (61,66,84,88), start_gap 2, dips {(62,14):15, (67,16):9, (85,26):5, (89,29):9}, 階段40−i rows 12..37, jmax違反行23..36, LP/LS bits 349/342。
- 残る未xcheck: **K8497 (k36-37 threshold kit)・K8501 (row k-2 theorem, df16fa79be)**。K8497は2 k値を1キットで扱うためxcheckは2組のパラメタで実行。
- 次回セッション候補: K8501 (row k-2) はK8500 (row k-1) xcheckの層構成が近いが商の次数・lead法則がもう1段深い。先行評価してから着手。

## 状態

- 11×11空盤は**UNKNOWN**のまま・verdicts不消費・WIN/LOSS adjudicationはchain owner専権・check.py/build.py未実行 (PC到達不可・scheduled task)。
- 併走: 0510z長期レーンのn11-12166 battery・0545z fast lane (T36キット化の可能性) は不参照・不干渉。
