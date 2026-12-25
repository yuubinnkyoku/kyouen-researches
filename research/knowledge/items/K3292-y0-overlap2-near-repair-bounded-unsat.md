---
id: K3292
title: "固定 Y0 の最良 overlap-2 射影像 Z から重なり2直線を除いた 98 直線 Zfree は欠損16点。ここから編集距離≤40 の範囲に Y0 と素な 2-cover は存在しない（K=14,16,…,40 の bounded-edit SAT 全 UNSAT、CaDiCaL195 の DRAT を drat-trim が全件 VERIFIED）。構造下界は r≥6 を強制し r=6 配置は不可能。次距離は42以上。近傍排除であり大域的非存在ではない"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- no disjoint 2-cover within edit distance 40 of the overlap-2 seed
- bounded edit distance repair around M2(Y0)
- 16 residual points for the overlap-2 Zfree seed
- certified Hamming-ball exclusion around the best projective 2-cover image
relations:
- type: depends_on
  target: K3290
  note: "K3290 の全軌道 histogram が与えた最小 overlap-2 PSp witness M2 を出発点にする。M2(Y0) は Y0 と素な2直線 {103,117} だけを共有する 2-cover。Zfree=M2(Y0)∖Y0 は98本で荷重 {1:16,2:384}"
- type: related
  target: K2947
  note: "固定 Y0 の m=4 拡張（素な第2の2-cover Z の存在）に対する局所排除。任意の遠い非射影 2-cover は排除しないので未決は残る"
- type: related
  target: K3291
  note: "Singer 不変 4-cover 12個の非分割という別の入れ物側排除と相補的。本項は最良射影像近傍の厳密な Hamming 球排除"
artifacts:
- path: research/experiments/w37-near-repair-overlap2-20261226/README.md
  role: source
  note: "overlap-2 seed の構造、欠損16点、r≥6 と r=6 排除、bounded SAT 符号化、証明検証表、限界、再現"
- path: research/experiments/w37-near-repair-overlap2-20261226/bounded_sat.py
  role: solver
  note: "自由300直線 x_l、400点 exactly-2-of-6（10,400節）、編集数300 literal の AtMost(K) totalizer、計2,788変数・57,739節。CaDiCaL195 with_proof=True で DRAT 生成"
- path: research/experiments/w37-near-repair-overlap2-20261226/geom.py
  role: source
  note: "座標から W(3,7) の点・等方直線・Y0 を独立構成する補助"
- path: research/experiments/w37-near-repair-overlap2-20261226/verify_seeds.py
  role: verifier
  note: "M2/M3 のシンプレクティック性、順像 100 直線の等方性・2-cover性、重なり、荷重を独立検証し seed_verification.json を出力"
- path: research/experiments/w37-near-repair-overlap2-20261226/results_summary.json
  role: data
  note: "M2/Y0/Zfree98/U202/欠損点D16等の機械可読集約と検証結果"
- path: research/experiments/w37-near-repair-overlap2-20261226/residual_overlap2.py
  role: solver
  note: "D=16点の構造、U/Zfree の D への寄与分類、r≥6 の下界、r=6 で追加8直線が一意に強制され非D支持48点を覆う Zfree 直線が無いことの全数検査、100直線 superset benchmark"
- path: research/experiments/w37-near-repair-overlap2-20261226/residual_overlap2.json
  role: data
  note: "欠損点 D16、二重寄与8直線、r=6 排除の機械可読結果"
- path: research/experiments/w37-near-repair-overlap2-20261226/proof_summary.jsonl
  role: manifest
  note: "K14..40 各件の CNF/DRAT SHA-256、bytes、wall_s、drat_exit=0、verified=true"
- path: research/experiments/w37-near-repair-overlap2-20261226/drat_o2_K40.log
  role: log
  note: "最大の証明済み K=40 の drat-trim 出力 s VERIFIED（13457 clauses / 570188 of 948010 lemmas core、21709145 resolution steps）"
- path: research/experiments/w37-near-repair-overlap2-20261226/log_o2_K42.txt
  role: log
  note: "証明なし CaDiCaL195 の K42 UNSAT 観測（442.147 s）。DRAT 未検証の補助観測で定理には含めない"
scope: "W(3,7)、K2903 固定 Y0 の最小 overlap-2 PSp 像 Z=M2(Y0) から Zfree=Z∖Y0（98直線）を固定したとき、自由300直線から作る任意の 2-cover Z'（Y0 と素、100直線）で Zfree との対称差 |Z' Δ Zfree|≤40 のものは存在しない。K=14..40 の各偶数上限で DRAT 証明を drat-trim 検証。Z' の非存在を無条件に証明するものではなく、編集距離42以上の Z' や別の seed/大域 2-cover は対象外。"
evidence: |
  **(1) Seed** M2=[[6,1,6,1],[1,1,0,0],[0,4,4,3],[0,4,6,3]]（det4、M2^T J M2=2J、
  PSp、射影位数8・行列位数48）。Z=M2(Y0) は100直線の2-cover。
  `Zfree=Z\Y0` は98自由直線、各点荷重は {1:16,2:384}。欠損点集合 D（|D|=16）は
  Z∩Y0 の2直線 E={103,117} の和集合で、E は互いに素。

  **(2) 欠損の組合せ構造** Y0 以外の自由直線は300本。Zfree に無い U は202本。
  - D に2点以上乗る U 直線はちょうど8本: 5,19,99,114,185,235,328,378。
    各々 E に1点ずつ乗り、D を8つのペアに分割する。
  - D に1点乗る U 直線64本、0点130本。Zfree 側で D に1点乗るのは16本、0点82本。
  従って追加 A の各直線は D に高々2点寄与。削除本数 r=|R|、追加 a=|A| とすると
  最終本数100と Zfree98 から a-r=2、すなわち a=r+2。
  各点の最終荷重2より、p∈D では zfree_p=1 だから
  ```
    A_p - R_p = 2 - zfree_p = 1  (p∈D).
  ```
  D 上で和を取ると Σ_D A_p = 16 + Σ_D R_p ≥ 16。
  一方、各追加直線は D に高々2点しか乗らないので Σ_D A_p ≤ 2a = 2(r+2)。
  よって 2(r+2) ≥ 16 から **r ≥ 6**。
  r=6 なら a=8 で上の不等式は全て等号: Σ_D R_p=0（削除する6本は D を避ける）、
  かつ追加8本は全て D にちょうど2点乗る。D に2点乗る U 直線はちょうど8本
  なので A はその8本に一意に強制される。それら8本は D の16点を覆うほか、
  D 外の48点に荷重1を追加する。D 外では zfree_p=2 だから等式は R_p=A_p を
  要求し、削除6本の支持（各8点、合計48）がちょうどこの48点と一致しなければ
  ならない。ところがその48点だけを支持する Zfree 側の直線は1本も無い
  （residual_overlap2.py の全数検査）。よって r=6 は不能で最小編集数は ≥16。
  SAT の K14（r≤6）UNSAT と整合する。
  ※ 編集数は |A|+|R|=a+r=2r+2 で常に偶数。

  **(3) 境界付き SAT** 自由300直線の変数 x_l。各点の自由6直線からちょうど2本を
  選ぶ exactly-2-of-6（400点×26節=10,400節）。編集数は
  Σ_{l∈Zfree}(1-x_l)+Σ_{l∈U}x_l を300 literal とし、AtMost(K) を totalizer で
  符号化。計2,788変数・57,739節。任意の解 Z' は |Z'|=100、Y0と素、全点荷重2、
  よって Y0∪Z' は200直線の4-cover（各点4本）。`verify_lines` はこの全条件を
  再計算する。

  **(4) 全件 UNSAT + DRAT 検証** CaDiCaL195（pysat 1.9.dev27, with_proof=True）で
  K=14,16,18,20,22,24,26,28,30,32,34,36,38,40 を解き、すべて UNSAT。
  各 DRAT を drat-trim が別プロセスで検証し、全14件 `s VERIFIED`, exit0。
  証明なし solve 秒は K14 1.15, K16 1.11, K18 1.72, K20 2.97, K22 3.23,
  K24 7.18, K26 10.78, K28 12.71, K30 15.01, K32 35.62, K34 60.63,
  K36 92.91, K38 143.53, K40 240.92。CNF生成+SAT+DRAT出力+検証の wall は
  K14 3.5 s から K40 295.8 s。DRAT bytes は 0.67MB から K40 124,000,893 bytes。
  proof_summary.jsonl に全 CNF/DRAT の SHA-256 と bytes を記録。
  UNSAT は K 単調なので K≤40 の全実数上限を覆う。距離は偶数なので資格のある
  候補の次距離は42以上。

  **(5) 限界** K42 は証明なしソルバで UNSAT（442.147 s）、K44 も UNSAT（733.384 s）
  と観測したが DRAT 未検証なので本項の証明範囲に含めない（log_o2_K42/44.txt）。
  またこれは最良 overlap-2 射影像 Zfree 近傍の Hamming 球排除であり、
  任意の非射影同値 2-cover や K3291 の非 Singer 不変 4-cover を排除しない。
  固定 Y0 の m=4 拡張の一般判定は依然未決。
---

## 要約

最小 overlap-2 射影像 `M2(Y0)` から共有2直線を除くと、98直線・欠損16点という
非常に近い候補が得られる。しかしこの seed からの修復は編集数16以上必要で、
境界付き SAT は編集距離40以下を全て UNSAT と証明した。14 件の DRAT は全て
drat-trim で VERIFIED。任意の素な 2-cover が存在すればこの seed から42本以上
異なるが、別の遠い 2-cover の非存在は示さない。したがって K2947 の固定 Y0 拡張は
依然未決である。

詳細・証明検証表・再現手順は
[実験 README](../experiments/w37-near-repair-overlap2-20261226/README.md)。
