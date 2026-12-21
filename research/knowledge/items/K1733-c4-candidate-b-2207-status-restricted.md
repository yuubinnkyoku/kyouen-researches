---
id: K1733
title: C4 の 100k 運用基準は p=2207 candidate-B で反証され、1M では k=7,8,9,41,42,43,44 が SAT・k=10..13 が UNSAT、多項式サイズの C4(a) は未決着である
kind: proposition
status: refuted
topics: [geometry, maximum-safe, search-methods]
aliases: []
relations:
- type: depends_on
  target: K1731
  note: テンプレート境界 (2k+1)²<3p による上端 k*=41 の説明
- type: depends_on
  target: K0718
  note: 形状クラス CNF の完全対仮定 B_d による分割(candidate-B の前提)
- type: depends_on
  target: K0717
  note: p=2647 candidate-B の 100k/d 掃引(比較対象)
- type: depends_on
  target: K1730
  note: 補題S・τ_B による局所 core の説明(偽陰性 k=7..12 を含む)
- type: depends_on
  target: K1959
  note: k=10..12 の UNSAT は W*>1050 の非局所 core、k=13 は W*=11
- type: depends_on
  target: K1960
  note: SAT 7 点の witness は空対 3 個の極大独立集合
- type: depends_on
  target: K0974
  note: p=2207 equality CNF 全 d の DRAT 監査
artifacts:
- path: research/experiments/w64-c4-encoding-independence-omp-20261213/output/w64_c4_summary.json
  role: data
  note: p=2207 candidate-B (1,1,3) size 1102、k=7..44 の 100k 掃引集約
- path: research/experiments/w64-c4-encoding-independence-omp-20261213/w64_c4_p2207.py
  role: solver
  note: 候補クラス CNF と edges の生成器
- path: research/log/2026-12-13-c4-encoding-independence-omp.md
  role: log
  note: W64 の主掃引・DRAT 検証・限界
- path: research/log/2026-12-14-c4-unknown-1m-omp.md
  role: log
  note: W65 の 1M 予算・別ソルバ追試
- path: research/log/2026-12-16-c4-k43-44-recovery-omp.md
  role: log
  note: W73 の k=43,44 UNKNOWN 確定と制限版 C4 最終形
- path: research/log/2026-12-16-c4-k44-sat-repro-omp.md
  role: log
  note: W74 の k=44 SAT 再現・witness 永続化と UNKNOWN 解消
- path: research/experiments/w74-c4-k44-sat-repro-omp-20261216/output/final-k7-d1096-cadical195-b1000000/receipt.json
  role: certificate
  note: k=7 の SAT 領収書(witness 検証済み)
- path: research/experiments/w74-c4-k44-sat-repro-omp-20261216/output/w74-fresh-unit-k8-d1095-cadical195-b2000000/receipt.json
  role: certificate
  note: k=8 の SAT 領収書(witness 検証済み)
- path: research/experiments/w74-c4-k44-sat-repro-omp-20261216/output/w74-fresh-unit-k41-d1062-cadical195-b2000000/receipt.json
  role: certificate
  note: k=41 の SAT 領収書(witness 検証済み)
- path: research/experiments/w74-c4-k44-sat-repro-omp-20261216/output/honest-unit-k43-d1060-cadical195-b1000000/receipt.json
  role: certificate
  note: k=43 の SAT 領収書(witness 検証済み)
- path: research/experiments/w74-c4-k44-sat-repro-omp-20261216/output/w74-fresh-unit-k44-d1059-cadical195-b1000000/receipt.json
  role: certificate
  note: k=44 の SAT 領収書(witness 検証済み)
- path: research/experiments/w74-c4-k44-sat-repro-omp-20261216/output/honest-unit-k44-d1059-cadical195-b1000000/witness_points.txt
  role: certificate
  note: k=44 witness 点集合(1102 点)
- path: research/experiments/w76-c4-witness-island-omp-20261217/output/witness_analysis.json
  role: data
  note: p=2207 SAT 7 点の witness 構造(空対 3・補集合ブロック 1105/1105)
- path: research/experiments/w76-c4-witness-island-omp-20261217/output/w82_tau_ext_p2207.json
  role: data
  note: k=10..12 の非局所 core(W=1050/1080 SAT、W=1103 UNSAT)
- path: research/experiments/w76-c4-witness-island-omp-20261217/output/p2647-k7-d1316-b100000-drat/receipt.json
  role: certificate
  note: 他素数 p=2647 k=7 の 100k UNSAT DRAT VERIFIED の代表領収書
- path: research/log/2026-12-17-c4-sat-witness-structure-omp.md
  role: log
  note: W76 の witness 構造・他素数 100k grid 33 点・制限版 C4 最終形
- path: research/log/2026-12-17-c4-unknown-completion-omp.md
  role: log
  note: W82 の他素数 1M/2M 未回収(UNKNOWN)と τ_B 非局所 core の定量化
scope: p=2207, h=1103, (x,c,e)=(1,1,3), size=1102, d=h-k、k=7..44 の candidate-B 符号化。100k conflict 掃引は 38 点全数、1M 追試は W65/W73/W74 の対象点。他素数は p=2531/2647/3251 の 100k grid 33 点と、p=2531 k=7,8,9(2M)・p=2531 k=44・p=3251 k=7,8,9(1M)の追試(receipt 未回収)。equality CNF は p=2207 の k=7..44(W47 監査)。C4(a) の多項式サイズ主張は未証明・未反証。
evidence: "W64: 100k で UNSAT 28・UNKNOWN 10(k=7..12,41..44)・SAT 0、UNSAT 28 件は drat-trim で VERIFIED。W65: 1M Cadical195/Kissat で k=10..13 UNSAT、k=9,42 SAT(witness 独立検証)、k=7,8,41 UNKNOWN。W73: k=43,44 は Kissat 1M で UNKNOWN(1,000,002 / 1,000,000 conflicts)。W74: Cadical195 unit-clause 1M で k=7,8,41,43,44 が SAT(witness 1102 点、禁止四つ組 0、厳密行列式 forbidden=0、クラス (1,1,3))、k=44 は 165,015 conflicts で再現。equality CNF は k=7..44 全点 UNSAT(5M、DRAT VERIFIED)。W76: 他素数 100k grid 33/33 完了、SAT 0、UNSAT 26 点 DRAT VERIFIED、UNKNOWN 7 点(p=2531 k=7,8,9,44 と p=3251 k=7,8,9)。SAT 7 点の witness は空対 3 個の極大独立集合(K1960)。W82: p=2531 k=7,8,9 の 2M と p=2531 k=44・p=3251 k=7..9 の 1M は receipt なし(ENOSYS/SIGTERM/打ち切り)で UNKNOWN のまま。k=10..12 の UNSAT は W*>1050 の非局所 core(K1959)。"
---
## C4 の位置づけ(W47 §8)

C4 は「窓コアの符号化非依存性」を主張する。W64 は p=2207 の candidate-B
(1,1,3) size 1102 クラスで k=7..44 の 38 点を 100k conflict 予算で掃引し、
(a) の文字どおりの「多項式サイズの DRAT 証明を持つ」ではなく、
(c) の運用基準(100k 以下の短い証明)を反証対象として検証した。
**反証されたのは 100k 運用基準であり、C4(a) の多項式サイズ主張は反証されていない。**

## 100k 掃引(W64)

- k=7..44 の 38 点: UNSAT 28、UNKNOWN 10(k=7..12, 41..44)、SAT 0。
- UNSAT 28 件の保存 DRAT 証明はすべて drat-trim で VERIFIED。
- 上端 k*=41 はテンプレート境界 (2k+1)²<3p と一致し、高速域 13..40 の
  上端は k*−1=40。下端 13 は境界でなく、equality CNF の高速域 k=7..12 と
  candidate-B の UNKNOWN が食い違うため、100k 基準での符号化非依存性は
  成り立たない。

## 1M 追試と更新(W65/W73/W74)

- W65(1M、Cadical195/Kissat):
  - k=10..13 は UNSAT(DRAT VERIFIED)。k=10 は 1M で 578,163 conflicts、
    1,204,256 行・201,579,454 bytes の DRAT が VERIFIED。
  - k=9,42 は SAT(witness 1102 点、独立検証済み。Kissat 4.0.0 でも再現)。
  - k=7,8,41 は UNKNOWN。
- W73:k=43,44 は Kissat 1M で UNKNOWN(1,000,002 / 1,000,000 conflicts)。
  Cadical195 の 1M は未確定。W65 の detached lane の receipt は回収不能。
- W74:Cadical195 unit-clause 1M で k=7,8,41,43,44 が SAT
  (877,792 / 741,869 / 130,752 / 675,107 / 165,015 conflicts)。
  k=44 は 165,015 conflicts で再現。全 witness は 1102 点、contains_0=true、
  完全対 1(k の d)、空対 3、禁止四つ組 0、厳密行列式 forbidden=0、クラス (1,1,3)。
  5 点すべて独立検証済みで repo 内に永続化。
- 結果の整理(100k と 1M は予算が異なる):
  - 100k: k=13..40 UNSAT、それ以外(k=7..12,41..44)UNKNOWN。
  - 1M 到達点: k=7,8,9,41,42,43,44 SAT、k=10..13 UNSAT。
  - k=14..40 は 100k UNSAT(DRAT VERIFIED)で 1M 未実行。
  - W73 時点の UNKNOWN 5 点(k=7,8,41,43,44)は W74 で SAT として解消。
- SAT witness はすべて 0・完全対 1・空対 3 の candidate-B 固有形で、
  空対を埋める 8 通りはすべて禁止四つ組を踏むため equality 形へは
  局所的に移れない。equality CNF は k=7..44 の全点で UNSAT(5M、DRAT VERIFIED)
  のままであり、形状クラスが異なるため矛盾ではない。

## 他素数 100k grid と 1M/2M(W76/W82)

- p=2531/2647/3251 の「k=7..13, 41..44」33 点を 100k で掃引:
  UNSAT 26(全件 DRAT VERIFIED)、UNKNOWN 7、SAT 0。
  - p=2531: k=10..13,41..43 UNSAT、k=7,8,9,44 UNKNOWN。
  - p=2647: 11/11 UNSAT。
  - p=3251: k=10..13,41..44 UNSAT、k=7,8,9 UNKNOWN。
- p=2207 の SAT 辺境(k=7..9, 41..44)は他素数の 100k では再現しない。
- p=2531 k=7,8,9 の 2M、p=2531 k=44、p=3251 k=7,8,9 の 1M は、
  receipt 書き込みの OS エラー(ENOSYS)、SIGTERM、CPU 競合による打ち切りで
  **receipt なし = UNKNOWN**。結果なしを UNSAT/SAT のどちらにも解釈しない。
- k=10..12 の p=2207 UNSAT は W*>1,050 の非局所 core(K1959)を持つ。
  k=13 は 4 素数共通の W*=11 の近傍 core で、τ_B と補題S の説明範囲内。

## 限界

- 100k 運用基準の反証は p=2207 の candidate-B (1,1,3) size 1102 に対する
  有限計算である。UNKNOWN は予算切れであり「短い証明が存在しない」ことの
  証明ではない。
- C4(a) の多項式サイズ主張は未証明・未反証。k=10 が 1M で VERIFIED 証明を
  持つことは短い証明の不在を否定するが、一般の多項式上界も示さない。
- 1M の SAT/UNSAT は protocol/solver 依存(assumption+proof と unit-clause、
  pysat 版)があり、同じ入力を同じ条件で再現したものではない。
  W74 の SAT は独立 witness 検証で支持されているが、W65/W73 の UNKNOWN を
  同一条件での反証とは言わない。
- 境界 (2k+1)²<3p は equality テンプレートの境界であり、candidate-B の
  下端 13 や SAT witness の空対構造を導くものではない。
- 他素数の「SAT 不在」は 100k grid の 33 点に限る。1M/2M は未回収で、
  他素数で SAT が存在しないことの証拠ではない。
- witness 構造の一般性は p=2207 の 7 点のみ(K1960)。他素数で SAT が
  得られていないため、素数横断の構造比較はできない。
