---
id: K1960
title: candidate-B (1,1,3) の SAT witness は空対 3 個を持つ極大独立集合で、補集合 1105 点と空対を埋める 14 通りはすべてブロックされ、equality 形へ局所昇格できない
kind: proposition
status: computed
topics: [geometry, maximum-safe, search-methods]
aliases: []
relations:
- type: depends_on
  target: K1733
  note: p=2207 candidate-B の SAT 7 点(k=7,8,9,41..44)と equality の UNSAT
- type: depends_on
  target: K1730
  note: 補題S・τ_B と W≤20 の射影検査
- type: depends_on
  target: K1959
  note: k=10..12 UNSAT の非局所 core と witness の空対構造
- type: supports
  target: K1733
  note: SAT/UNSAT の形状クラス分離を witness 構造から説明
artifacts:
- path: research/experiments/w76-c4-witness-island-omp-20261217/output/witness_analysis.json
  role: data
  note: 7 witness の空対・点配置・ラベル一致率の比較
- path: research/experiments/w76-c4-witness-island-omp-20261217/output/witness_analysis.txt
  role: data
  note: 空対一覧と pairwise 交差・共通点の集計
- path: research/experiments/w76-c4-witness-island-omp-20261217/output/structure2.json
  role: data
  note: 補集合ブロック数と近禁止四つ組の解析
- path: research/experiments/w76-c4-witness-island-omp-20261217/output/extra_analysis.json
  role: data
  note: 空対を埋める 6/8 通りの安全判定
- path: research/experiments/w76-c4-witness-island-omp-20261217/output/more_analysis.json
  role: data
  note: 追加のブロック・ラベル統計
- path: research/experiments/w76-c4-witness-island-omp-20261217/output/witness_det_checks_all.txt
  role: certificate
  note: 7 witness の独立行列式検証(禁止四つ組 0、size 1102、contains_0)
- path: research/experiments/w76-c4-witness-island-omp-20261217/output/w82_model_k10_W960.json
  role: data
  note: k=10 の W=960 局所モデル(空対 {1098,1101,1103})
- path: research/log/2026-12-17-c4-sat-witness-structure-omp.md
  role: log
  note: W76 の witness 構造・他素数 100k grid・制限版 C4
- path: research/log/2026-12-17-c4-unknown-completion-omp.md
  role: log
  note: W82 の非局所 core と τ_B の訂正
scope: p=2207, h=1103, candidate-B (1,1,3) size=1102, d=h−k の SAT 7 点(k=7,8,9,41,42,43,44)。witness は各 1102 点。構造解析は保存済み witness に対する完全な列挙で、SAT 判定は Cadical195/Kissat の 1M 予算。他素数の 100k grid は p=2531/2647/3251 の 33 点。
evidence: "W76: 7 witness はすべて contains_0=true、完全対 1(B_d)、空対 3、禁止四つ組 0、厳密行列式 forbidden=0。空対位置に共通テンプレートはなく、7 witness の共通点は 9 点(0 を含む)のみ、和集合 2199 点。補集合 1105/1105 点がブロックされ、空対 1 個を埋める 6 通りは 0/6、3 空対を各 1 側で埋める 8 通りは 0/8 が安全。他素数 100k grid 33/33 は SAT 0、UNSAT 26 点 DRAT VERIFIED、UNKNOWN 7 点。W82: k=10 の W=960 局所モデルの空対は {1098,1101,1103} で、全窓では低対番号側の四つ組により破綻する。"
---
## 命題

p=2207 candidate-B `(x,c,e)=(1,1,3)`、size 1102 の SAT 7 点は、いずれも

1. `0` を含み、完全対 `B_d` をちょうど 1 個、空対をちょうど 3 個持ち、
   残りの対は高々一側(`L`/`H` のいずれか)、
2. 禁止四つ組が 0 個(独立検証: 27,733,107–27,743,884 個の和 0 四つ組を
   全検査して forbidden=0)、
3. **極大**である。すなわち放物線全体 2207 点に対する補集合 1105 点は
   すべて witness の 3 点と禁止四つ組を作る(1105/1105)。
   空対 1 個を 2 通りで埋める計 6 通りは 0/6、
   3 空対を各 1 側で埋める 8 通りは 0/8 が安全(7 witness 全体)。

したがって witness は「空対 3 個を必要とする maximal independent set」であり、
equality 形(空対 0)へ局所的に 1 点ずつ昇格することはできない。
空対の位置・`L`/`H` の選択・対配置は 7 点間で大きく異なり、
共有された固定テンプレートはない(共通点は 9 点のみ、和集合 2199 点)。

## 根拠(実測)

- **形状**: 7 点すべて 1102 点、contains_0、B=1(固定完全対 d)、N=3、
  他は L/H。空対は k ごとに異なる(例 k=7: {946,1098,1101}、
  k=8: {1041,1102,1103}、k=44: {211,634,1056})。
- **共通構造**: k=7,8,9 は h 近傍に 2 個の空対を持ち、
  k=42..44 は e≈1056(h−e≈47)を共有する。しかし全 7 点で共通の空対はない。
- **極大性の機構**: 補集合の各点は witness の 3 点と和 0 の四つ組を作る。
  W82 の k=10 局所モデル(空対 {1098,1101,1103})も同じ「h 近傍 3 空対」
  構造を持ち、窓を広げると低対番号側の四つ組で破綻する。
- **他素数**: p=2531/2647/3251 の 100k grid 33/33 は SAT 0。
  p=2207 の SAT 辺境(k=7..9, 41..44)は 100k では他素数で再現しない。

## 限界

- 構造解析は p=2207 の 7 witness のみ。他素数で SAT が得られていないため、
  素数横断の構造比較はできない。
- 「補集合 1105 点がブロックされる」は witness を固定した完全列挙。
  他の極大独立集合の存在や、SAT 解の一意性は主張しない。
- SAT 判定は 1M conflicts 予算とソルバ依存。budget を変えれば
  k=7..12 の境界の status は変わりうる。
- witness の独立行列式検証は k=7,8,9 の再実行と全 7 点の保存結果
  (`witness_det_checks_all.txt`)に依拠する。辺リストの完全性は
  K0720 の前提に依存する。
- 空対を埋める 14 通りの網羅は「witness から 1 側へ 1 点加える」局所操作。
  複数点を同時に変える遷移や、別クラス(equality)への大域遷移は含まない。
