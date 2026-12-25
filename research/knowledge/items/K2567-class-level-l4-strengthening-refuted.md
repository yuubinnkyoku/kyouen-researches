---
id: K2567
title: "類レベルのL4強化はすべて偽（−8・−6・diag-gap・偶数M拡張）でL4（奇数M）はタイト — 反例 M=576665（slack 2）・M=883745（slack 0・L4等号）・M=42025（dgap −1）・M=84050/336200/638450（偶数Mでslack −2）。最適類ではslack ≥ 4（392/392 witness類・有限）"
kind: proposition
status: refuted
topics:
- first-appearance
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
aliases:
- refuted: the class-level strengthening ndiagMin(C) <= 2*ncut5(C)-8 (which with the K2563 chain would give first(2q0) <= first(q0)-3 for all odd q0>=3) is FALSE at class level: counterexample M=576665=5*17*37*281, q0=3, 4 classes of 16 points each, n=153, ndiagMin=300=2n-6 (slack 2); and M=883745=5*29*41*97, q0=3, 4 classes, n=230, ndiagMin=456=2n-4 (slack 0)
- refuted: the class-level -6 lemma (ndiagMin <= 2n-6) is FALSE: M=883745 realizes ndiagMin = 2n-4 exactly, so L4 (ndiagMin <= 2ncut5-4, odd M) is TIGHT and its constant 4 cannot be improved at class level
- refuted: the class-level diag-gap (ndiagMin >= ncut5+2) is FALSE: M=42025=205^2, q0=3, 4 classes of 9 points, n=105, ndiagMin=104=n-1 (dgap=-1, horizontal-code config, type-c symmetric)
- refuted: L4 does NOT extend to even M: M=84050=2*205^2, q0=3, 4 classes, n=105, ndiagMin=208=2n-2 (slack -2); also M=336200 and M=638450 with slack -2. 12 even-M classes violate ndiagMin <= 2n-4 in the wide even scan (99,136 classes). The odd-M hypothesis of K2563's L4 is essential
- finite: the OPTIMAL-class form survives all data: all 392 classes of the 49 published witnesses (odd q0=3..99) have slack >= 4 (minimum exactly 4 at q0=3, M=325; all others >= 10). Any proof of first(2q0) <= first(q0)-3 must use optimality of the class
- census: odd-M wide scan (q0=3..33 odd, M<=1e6, 125,888 classes) slack histogram {0:4, 2:4, 4:68, 6:40, 8:148, ...}; even-M scan (99,136 classes) has NO slack 0/2 and 12 classes at slack -2
- extension census (2026-12-25, K3270): the extension band (1e6<M<=4e6 x q0=3..49, 496,500 classes) contains 88 ASYMMETRIC classes with slack<=4 (min slack 0 at M=3265445, q0=11) — the old "all slack<=4 classes are symmetric" was an artifact of the M<=1e6 band; L4 still has zero violations on all 622,388 odd classes
- erratum: K2563's "minimum slack 4 on all data" (and the follow-up claims "slack<4 never occurs at odd q0>=3" and "slack=4 only at M=325") held only on the small scan (odd M<=20000, 1,124 classes, min slack 4) and the 1,916-circle corpus; the wide-scan minimum slack is 0. K2563's main theorem and L4 are unaffected
relations:
- type: refutes
  target: K2563
  note: 同項の次課題2として挙げられていた類レベル補題 ndiagMin ≤ 2n−8（全原始類）を反例で否定。主定理 first(2q0) ≤ first(q0)−1 と L4 自体は否定しない（L4 はタイトと確定）
- type: related
  target: K2568
  note: 倍化スラック恒等式 slack = 2(ncut5(C)−ncut5(S(C))−1) により、本項の反例類は「倍化で ncut5 が 1（slack 0）または 2（slack 2）しか落ちない」類として特徴づけられる
- type: related
  target: K2569
  note: 全ての本項の反例類（slack ≤ 4・偶数含む）は格子鏡映対称だったため対称性強制予想による構造説明を想定したが、K2569 は 2026-12-25 に K3270 が反証（非対称 slack 0 類 M=3265445 ほか 88 類）。対称性は低 slack の必要条件ではない
- type: related
  target: K3270
  note: 拡張センサス（M ≤ 4e6・q0 ≤ 49）で L4 違反 0・非対称低 slack 類の発見。「最適類 ⟹ slack ≥ 4」は反例類がすべて非最適のため無傷
artifacts:
- path: research/experiments/l4-tightness-refutation-0730z-20261217/README.md
  role: proof
  note: 反例パッケージ・センサス・erratum の全体構成とエピステミック状態
- path: research/experiments/l4-tightness-refutation-0730z-20261217/scripts/verify_extremal.py
  role: verifier
  note: 独立 Python 検証（反例 6 円 + M=40885 + M=325・combinations 全列挙・鏡映写像の点集合保存も検証）
- path: research/experiments/l4-tightness-refutation-0730z-20261217/scripts/probe_diaggap.js
  role: verifier
  note: 広域センサス v2（slack/diag ヒストグラム・偶数違反・slack≤4 詳細）
- path: research/experiments/l4-tightness-refutation-0730z-20261217/scripts/probe_witness_slack.js
  role: verifier
  note: 49 witness 全 392 類の slack（最適類版 −8 の有限支持）
- path: research/experiments/l4-tightness-refutation-0730z-20261217/scripts/probe_smallscan.js
  role: verifier
  note: 小走査（M ≤ 20000・1,124 類）最小 slack 4 の再現（K2563 erratum の corpus 特定）
- path: research/experiments/l4-tightness-refutation-0730z-20261217/outputs/extremal-python.json
  role: data
  note: 独立検証出力（Node と数値完全一致・恒等式・対称性検証つき）
- path: research/experiments/l4-tightness-refutation-0730z-20261217/outputs/witness-slack.json
  role: data
  note: witness 392 類の slack 分布（最小 4・q0=3 のみ）
- path: research/experiments/l4-tightness-refutation-0730z-20261217/MANIFEST-sha256
  role: manifest
  note: 全ファイル SHA-256・決定性 3 回 byte-identical
scope: 反例は有限・2 実装（Node・独立 Python）で数値一致・決定性確認済み。反証対象は「全原始類で ndiagMin ≤ 2n−8（−6・diag-gap・偶数拡張）」という全称命題。L4（奇数 M）の全称証明は K2563 のまま有効。「最適類 ⟹ slack ≥ 4」は有限観測（392 類）で未証明。11×11 空盤は UNKNOWN 不変・verdicts 不消費
evidence: counterexamples_machine_verified_two_implementations_node_and_independent_python_bruteforce_agreement_determinism_3x_byte_identical_wide_census_125888_odd_plus_99136_even_classes_witness_392_classes_min_slack_4_corpus_attribution_erratum_small_scan_1124_classes_min_slack_4_confirmed
---

# 類レベルの L4 強化の反証と L4 のタイト性

## 命題と判定

K2563 次課題2が目標とした類レベル補題群を反例で確定判定した。

| 命題（全原始類） | 判定 | 反例 |
|---|---|---|
| ndiagMin ≤ 2n−8（−8 補題） | **偽** | M=576665, q0=3（slack 2）・M=883745（slack 0） |
| ndiagMin ≤ 2n−6（−6 補題） | **偽** | M=883745（slack 0） |
| ndiagMin ≥ n+2（diag-gap） | **偽** | M=42025, q0=3（dgap −1） |
| L4 の偶数 M 拡張 | **偽** | M=84050・336200・638450（slack −2） |
| L4（奇数 M）ndiagMin ≤ 2n−4 | 真・**タイト** | M=883745 が等号を達成 |

記法: n = ncut5(C)、slack = 2n−4−ndiagMin。slack は常に偶数
（類内で u = x−y の偶奇は一様、したがって range_u・range_v は偶数）。
偶数 M の slack −2 は可能な最小の負値。

## 反例の詳細（2 実装検証済み）

- **M=883745 = 5·29·41·97**（q0=3・4 クラス・各 16 点）:
  n=230, ndiagMin=456 = 2n−4。config A（H = n−3・v-range 飽和＝
  対角コーナー対）の実現。L4 の等号案例。
- **M=576665 = 5·17·37·281**（同 4 クラス）: n=153, d=300 = 2n−6。
- **M=42025 = 205²**（4 クラス・9 点）: n=105, d=104 = n−1。
  中心が x=0 上（type c 対称）の水平コード構造。
- **M=84050 = 2·205²**（9 点）: n=105, d=208 = 2n−2。
  M=336200 = 4·84050・M=638450 も同型。
- 独立 Python（verify_extremal.py・combinations 全列挙・類構築は
  剰余直接フィルタ）で Node と数値完全一致。鏡映写像が実際に
  点集合を保つことも検証。

## センサス（広域・有限）

- 奇数: q0=3..33 奇数・M ≤ 1e6・125,888 類。slack ヒストグラム
  {0:4, 2:4, 4:68, 6:40, 8:148, …}（裾は max 602）。
  slack 0/2 は M=883745/M=576665 の各 4 類のみ。
- 偶数: 99,136 類。slack 0/2 は存在せず、slack −2 が 12 類
  （M=84050・336200・638450 の 4 類ずつ）。
- per-q0 最小 slack（奇数）: q0=3 が 0、q0=5..13 は 4〜10、
  q0=25..33 は走査範囲に類なし。
- 拡張センサス（2026-12-25・K3270・M ≤ 4e6・q0 ≤ 49）:
  非対称 slack ≤ 4 が 88 類（最小 0・M=3265445）で「slack ≤ 4 は
  すべて対称」は M 帯の狭さの反映だった。L4 違反は拡張後も 0。

## 最適類では成立（有限・反例なし）

49 witness（奇数 q0=3..99）の最終 witnessM 全 392 類の最小 slack は 4
（q0=3・M=325 の 4 類のみ、他は ≥ 10）。類レベル −8 は偽だが
**ncut5 最適類に限れば全データで slack ≥ 4**。
first レベルでも 24/24（奇数 q0=3..49 で first(q0)−first(2q0) ≥ 3、
等号は q0=3 のみ）。

したがって first(2q0) ≤ first(q0)−3 への経路は
「**最適類 ⟹ slack ≥ 4**」の全称証明に絞られた（類レベル経路は閉じた）。
K2568 の恒等式でこれは「最適類では倍化で ncut5 が 3 以上落ちる」と
読み替えられる。構造ルートとして想定された K2569 の対称性強制予想
（非対称 ⟹ slack ≥ 6）は K3270 が反証したため、対称性経由の補助線は
使えず、直接証明のみが残る（反例 11 オービットは witness と交差 0）。

## K2563 実験記述への erratum（主定理は無影響）

K2563 の「125,888 広域走査で最小 slack 4（ndiagMin ≤ 2n−8 on all
data）」は corpus 取り違え。出版 0530z の probe_l4.js が slack を
計算したのは witness 類と小走査（M ≤ 20000・1,124 類）のみで、
広域走査は L4 違反の有無のみ検査し slack 最小値は計算していなかった。
小走査の最小 slack は実際に 4（M=325）だが広域走査の最小は 0。
続報の「slack<4 は奇数 q0≥3 で 0 件」「slack=4 は走査全域で M=325 のみ」
も 1,916 円コーパス・小走査に限定すれば正しいが、広域には成り立たない
（slack<4 が 8 類・slack=4 が 68 類）。K2563 の主定理と L4 は影響なし。
K2563 item に erratum 追記済み。

## エピステミック状態

反例による反証は有限計算で完結する（全称命題の否定は反例 1 つで
厳密）。2 実装一致・決定性 3 回 byte-identical。「最適類 ⟹ slack ≥ 4」
は有限観測（392 類）で、全称証明ではない。11×11 空盤は UNKNOWN 不変・
verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）。
