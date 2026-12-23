---
id: K3078
title: "C'(z-kill)の独立厳密検証: 奇数 q ノルム模型の点側 z-体系について、全非空混合ペア集合 S(2^h−1 個、h=(q+1)/2)に対し剰余なしの全探索 DFS(doomed 枝刈り付き)で符号割り当てが存在しないことを q∈{3,5,7,11,13,17,19,23} で確認(killed_all=True、q=23 で 4095 集合・4.6秒)。2115z セッションが同じアルゴリズム・同じコードで q=29(32767 集合・451秒)と q=31(65535 集合・1130秒)でも C' DFS を完走し killed_all=True を確認、検証範囲が q≤31 に拡大。単一行 kill が全 S のうち 2^h−2 個で成立し、multi-kill が必要なのは S=全ペアの 1 集合のみ、という構造パターンが q=29/31 でも同一。K3067 の census 交差検証(q≤23)とは独立なアルゴリズムによる C' の有限検証。併せて S1(双璧 Δ≡0)・S2(profile=Δ 対応)・S3(分割均一)・S4(結果式 Res=X²−YZ、case B=<u> クラス含む)・S6(全ペア単独 kill 行)・S8(c_P(j)=i_P ⟺ ε_P·χ_q(t_j−t_P)=+1)を q≤31 で検証"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- z-kill DFS: for each nonempty mixed set S of quadric pairs, the z-system rows are sum_{P in S\\tau_j} 2*delta_{P,j}*z_{c_P(j)} + [tau_j in S]*(z_i*Delta_j(i)+z_i'*Delta_j(i')) = 0 over sign variables z in {+-1} on the 2|S| classes of S; exact DFS over sign assignments with doomed-subtree pruning; all q in {3,5,7,11,13,17,19,23,29,31}: no solution for any S (killed_all=True)
- single-row kill: for all S except the full pair set, some asymmetric row j alone forbids all assignments; the full set needs all h rows jointly (multi-kill), consistent across q including 29 (32766/32767) and 31 (65534/65535)
- S8 character formula (verified): the secant class of pair P at rep line j is c_P(j) = i_P iff eps_P*chi_q(t_j − t_P) = +1
scope: q ∈ {3,5,7,11,13,17,19,23,29,31} は全非空混合 S の完全列挙(有限計算・q=29 で 451.4秒・q=31 で 1129.9秒)。全称定理ではない。C' の全称証明には δ_{P,j}(軌道半ビット)の閉形式か S=全ペアの multi-kill 機構の一般化が必要(未解決)。
evidence: research/experiments/oddq-zkill-2015z-20261223/scripts/zkill_analysis.py(単一スクリプト・依存はキット同梱)。outputs/zkill.json に q≤23 の全結果、outputs/zkill_q29.json・zkill_q31.json に q=29/31 の完全結果(S1-S8 + C' DFS、2115z 上書き)、outputs/zkill_q2931_run.log に実行ログ。再現: cd scripts && python3 zkill_analysis.py 3 5 7 11 13 17 19 23(約10秒)、python3 zkill_q29run.py 29 31(q=29 約8分、q=31 約20分)。
relations:
- type: verifies
  target: K3067
  note: 崩壊定理の z-体系に対する C'(z-kill)の独立アルゴリズム検証(census 交差検査とは別経路)
- type: related
  target: K3077
  note: K3077 により全非対称行 sigma=+1 が証明済みであり、本 DFS の剛性前提は定理化された
- type: related
  target: K3099
  note: q=29/31 の sigma_t 表(σ=−1 ⟺ 双璧)が双璧 t 値の2次特徴付け K3099 と整合
artifacts:
- path: research/experiments/oddq-zkill-2015z-20261223/scripts/zkill_analysis.py
  role: verifier
  note: S1-S8 + C' DFS の完全実装(q≤23)
- path: research/experiments/oddq-zkill-2015z-20261223/scripts/zkill_q29run.py
  role: verifier
  note: 2115z。zkill_analysis.py と同一ロジックに進捗 print・per-q JSON 出力を追加した q=29/31 用ランナー(do_Cprime=True 固定)
- path: research/experiments/oddq-zkill-2015z-20261223/outputs/zkill.json
  role: raw-results
  note: q∈{3,5,7,11,13,17,19,23} の全結果(killed_all=True)
- path: research/experiments/oddq-zkill-2015z-20261223/outputs/zkill_q29.json
  role: raw-results
  note: 2115z。q=29 の完全結果(S1-S8 + C' DFS killed_all=True、32767 集合・single 32766/multi 1・451.4秒)
- path: research/experiments/oddq-zkill-2015z-20261223/outputs/zkill_q31.json
  role: raw-results
  note: 2115z。q=31 の完全結果(S1-S8 + C' DFS)
---

# C'(z-kill)独立検証(q≤23 → q≤31)

K3067 の点側崩壊で残る唯一の障害 C'(全混合 t は z-体系に殺される)について、
census とは独立な厳密 DFS で q ≤ 23 の完全検証を行った(2015z)。

- 全非空混合 S(2^h−1 個)× 符号割り当ての全探索(doomed 枝刈り)で
  解なしを確認: q=3,5,7,11,13,17,19,23 すべて killed_all=True。
- 単一行 kill が 2^h−2 集合で成立。S=全ペアのみ multi-kill(全行合同)。
- 補助検証: S1-S8(S4 の結果式は case B(<u> クラス)も含む)。

## 2115z 拡大(q=29/31)

同じコード(zkill_analysis.py のランナー版 zkill_q29run.py、ロジック同一・
進捗 print のみ追加)で C' DFS を q=29/31 に拡大した。

- q=29: 全 32767 非空混合 S を 451.4 秒で完走、killed_all=True。
  single-row kill 32766 集合、multi-kill は S=全 15 ペアの 1 集合のみ
  (q≤23 と同一の構造パターン)。S1-S8 も全 PASS。
- q=31: 全 65535 非空混合 S を 1129.9 秒で完走、killed_all=True。
  single-row kill 65534 集合、multi-kill は S=全 16 ペアの 1 集合のみ
  (構造パターン同一)。S1-S8 も全 PASS。
- これにより C' の有限検証範囲は q ≤ 31 に拡大(2015z 時点の
  「q=29,31 は S1-S8 のみ」から C' 本体も完了)。

C' の全称証明には δ_{P,j}(軌道半ビット)の閉形式か S=全ペアの
multi-kill 機構の一般化が必要(未解決)。q=29/31 の δ テーブルは
outputs/zkill_q29.json・zkill_q31.json に残っており、閉形式探索の
素材になる。
