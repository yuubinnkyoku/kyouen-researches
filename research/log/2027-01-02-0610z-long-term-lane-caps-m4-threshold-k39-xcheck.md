# 2027-01-02 0610z 長期レーン: K8499 (k=39 threshold kit) 第三者xcheck出版

## セッション概要

- 対象: K8499 `caps-m4row-enscan-threshold-k39-20270102` (0500z fast lane)。T39-EXACTキット不存在下でk=39 en_scan表を史上初計算したキット。
- 成果: xcheckキット `caps-m4row-enscan-threshold-k39-xcheck-20270102` を出版。**ALL PASS 7層 26,048チェック ~34秒・決定論的 (report md5 2dc5957ff550eb9533698aa643882e99)・tamper 4/4検出**。

## 検証層 (全PASS)

1. **X1 provenance**: MANIFEST sha256 3/3 + T35 blob pin一致。
2. **X2 出版キット再実行**: ~11秒・PASS 18,881 checks・byte-identical (md5 d964c4c3…)。
3. **X3 a0独立再導出**: a0(39)=142・a0(40)=146・最小性スキャン込み (K8500 xcheck X11と一致)。
4. **X4 構成の独立再現** (165比較全一致): R_39・R_38'のs係数を**Lagrange補間Q+二項展開** (出版Q_of/subst_lin非使用) で再構成し出版ビルダーと全点一致。famP/famS・ncP/ncS (base 140) も全行一致。deg_a法則を独立オブジェクトで確認。
5. **X5 表の全面再計算**: 独立モデル表が出版ダンプと**49/49 Nで全エントリ厳密一致**・自前2経路0ミスマッチ・bad 792・first pass 103 = a0(39)−39。直接表は家族形式を経由しない生の構成値評価 (deg_a法則の暗黙検証)。
6. **X6 センサス+anatomy**: jmax 39/39 (違反行24..37・jmax=k−i・lo=24)・f(55)=12・stalls 18 (窓開始2連続含む)・deviant 3・start gap 4・solo N=102 {38:3}・階段12..38・head-row late collapse (29→4 at N=58, 深さ−25)・dips 3個すべてexit−1型 ((58,12):−25 record, (61,13):−23, (71,17):−3)・G6 LP > 38·LS (361/354 bits) まで独立再計算で全一致。
7. **X7 tamper 4/4**: 表エントリ・a0・jmax改竄+T35 blob改竄 (キットP0 exit 1) を検出。

## 独立観察 (有限・記録)

- **W_polyの正体**: 出版 `W_poly(a,t)` は `[-m, t]` = t·x−m の積、すなわち **t·v の階乗** であり v の階乗ではない。本xcheckの最初の独立構成はこれをvの階乗と誤読してR_39が不一致となり、fail-closedが即検出した (T35 xcheckのピン転写ミスと同様、機械照合が手転写・誤読を防ぐ構造の価値を再確認)。
- **dip (71,17) のcountは21**: 深さ−3 (階段24との差)。README記載の「dips (58,12), (61,13), (71,17)」のcountは4/5/21で、深さが−25/−23/−3。
- 独立直接表 (生の構成値評価) が出版モデル表と全一致したことで、家族Newton形式のdeg_a補間 (apts 51..90 → 評価点140..178) がk=39でも正当であることが確認された (kit内の3点deg_a検証の補強)。

## 技術メモ (次LLM用)

- 実行: `python3 scripts/xcheck_k39.py <k39_kit_dir> <repo_root>` ~34秒 (キット再実行11秒含む)。
- k39キットのMANIFESTはキットルート相対パス表記 (taylor auditキットのベアファイル名表記と異なる)。xcheckのX1はname_mapで両形式に対応すべき。
- 独立構成の計算量: Q補間は t 点 (k=39で39点) のNumL評価+Lagrange O(t²)。R_39のs係数は二項展開 O(k²)。a=51..90+140..178の全構成で~28秒。Pv40/Sv39はモジュールキャッシュ必須 (表の再計算が3回あるため)。
- 残る未xcheck: **K8497 (k36-37 threshold kit)・K8498 (k38 threshold kit)・K8501 (row k-2 theorem, df16fa79be)**。k38キットはbase感度研究 (D1-D4) が k39より重いが、本キットのxcheckパターン (Lagrange Q+二項展開+二項変換Newton) がそのまま流用可能。

## 状態

- 11×11空盤は**UNKNOWN**のまま・verdicts不消費・WIN/LOSS adjudicationはchain owner専権・check.py/build.py未実行 (PC到達不可・scheduled task)。
- 併走: 0510z長期レーンのn11-12166 battery (ck35以降) は不参照・不干渉。
