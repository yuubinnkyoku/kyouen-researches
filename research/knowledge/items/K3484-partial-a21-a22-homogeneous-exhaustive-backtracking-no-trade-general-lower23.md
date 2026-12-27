---
id: K3484
title: "Partial-spread a=21・22 tradesをgeneralized exact crosser-backtrackingで各16,807 tuples全数消去（単一fully-fixed pback_general.exeによるhomogeneous run）: a21 elapsed1008.82秒・nodes14,270,914,021・leaves270,018・D-leaves2,050,902、a22 elapsed892.773秒・nodes15,270,782,727・leaves1,345,806・D-leaves14,218,344、両方exactCalls0/capped0/found0。a20 K3482と合わせpartial-spread a≤22消去、nonpartial a≤23 K3483消去と合わせ全trade一般下界a≥23 conditional computational（a24未満で残るはpartial-spread a23のみ、nonpartial下界a≥24 conditional）（round25 K3517 capstone: general a≥24・partial a≥24・nonpartial a≥24・minimum trade volume exactly24 conditional computational、strict a≥15不変）"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- no partial-spread trade of volume21 or22 in W(3,7) by homogeneous exhaustive crosser backtracking
- partial-spread computational lower bound a>=23
- general all-trade computational lower bound a>=23 conditional only partial a23 remains below24
- a21 a22 exhaustive generalized pback_general 16807 tuples found0
relations:
- type: depends_on
  target: K3476
  note: "round22 WLOG正規化P0=line0,N1,N13,N19を利用。a20 partialはK3482、a21/22 partialは本項で消去。nonpartial a20はK3476 compact350負"
- type: related
  target: K3483
  note: "round24 a23 nonpartial1650全解決負→nonpartial下界a≥24 conditional。本項partial a21/22消去と合わせ全trade一般下界a≥23 conditional、a24未満の残存はpartial a23のみ"
- type: related
  target: K3481
  note: "同じround24のB-minus84次元未踏代数方向・Y0別探索とは独立。trade下界a≥23は新2cover非存在を意味しない"
- type: related
  target: K3531
  note: "Round29 K3531がa20–a23全67,228 tuplesのDRAT machine verification closureを記録"

artifacts:
- path: research/experiments/w37-partial-general-round24-20261227/results_summary_a21.json
  role: certificate
  note: "a21 homogeneous fully-fixed single binary集約:16807/16807、elapsed1008.82秒、nodes14,270,914,021、leaves k16:126,k18:8820,k19:45360,k20:215712 total270018、completions270018,Dleaves2,050,902,exactCalls0,capped0,found0、binary/source/raw/final SHA256"
- path: research/experiments/w37-partial-general-round24-20261227/results_summary_a22.json
  role: certificate
  note: "a22 homogeneous fully-fixed single binary集約:16807/16807、elapsed892.773秒、nodes15,270,782,727、leaves+ k21:1,075,788 total1,345,806、completions1,345,806,Dleaves14,218,344,exactCalls0,capped0,found0、SHA256"
- path: research/experiments/w37-partial-general-round24-20261227/progress_a21.tsv
  role: data
  note: "a21 raw per-tuple rows。progress_final.tsvはfinalize済みauthoritative"
- path: research/experiments/w37-partial-general-round24-20261227/progress_final.tsv
  role: certificate
  note: "a21 authoritative16807行、sha2567acc56b6…99e2"
- path: research/experiments/w37-partial-general-round24-20261227/progress_a22_final.tsv
  role: certificate
  note: "a22 authoritative16807行、sha256ce74adc2…4736"
- path: research/experiments/w37-partial-general-round24-20261227/pback_general.cpp
  role: solver
  note: "一般化TARGET/NN exact C++ solver、dmask.zero/exactCoverN pointer/foundP line0修正込み。binary pback_general.exe sha25618e3a1ea…49b966、source sha2564b2c6ef3…b3dd4"
- path: research/experiments/w37-partial-general-round24-20261227/pback_ctrl.cpp
  role: verifier
  note: "a24 TARGET24 NN16 positive control source"
- path: research/experiments/w37-partial-general-round24-20261227/control24_progress.tsv.FOUND.json
  role: certificate
  note: "fresh generalized runtime control tuple7890 FOUND valid a24 P/N、hist{0:208,1:192}、common.verify ok"
- path: research/experiments/w37-partial-general-round24-20261227/control24.log
  role: log
  note: "TARGET24 NN16 nodes45617,Dleaves8593,exactCalls1,exactNodes16,foundCount1 elapsed0.238秒。round23 refと一致"
- path: research/experiments/w37-partial-general-round24-20261227/regress_a20_hint.log
  role: log
  note: "a20 generalized regression idx0..11+7890がround23 progress_finalと一致（affected idx4/7 Dleaves7、idx7890 nodes808803/Dleaves588等）"
- path: research/experiments/w37-partial-general-round24-20261227/run_a21.log
  role: log
  note: "homogeneous a21 driver log elapsed1008.82秒 nodes14,270,914,021 found0 capped0"
- path: research/experiments/w37-partial-general-round24-20261227/run_a22.log
  role: log
  note: "homogeneous a22 driver log elapsed892.773秒 nodes15,270,782,727 found0 capped0"
- path: research/experiments/w37-partial-general-round24-20261227/finalize_results.py
  role: verifier
  note: "per-row invariants/連続性/集計/regression/SHA監査"
- path: research/experiments/w37-partial-general-round24-20261227/audit_report.json
  role: verifier
  note: "independent audit_round24.py ok=true: geometry==common.get_geom、16807 tuples skew/cross検証、raw==final、logs==summaries、single-thread再実行一致、cross-target leaf構造、control以外FOUND0"
- path: research/experiments/w37-partial-general-round24-20261227/results_summary.json
  role: certificate
  note: "combined final: a21+a22 totals nodes29,541,696,748、Dleaves16,269,246、exactCoverN invocations2,266,614/15,294,132、exactCalls/exactNodes0、capped/found0"
- path: research/experiments/w37-audit-full-round26-20261227/full_independent_a21_comparison.json
  role: certificate
  note: "round26別実装indep_enumerator.cppがa21全16807行独立再列挙、all_fields_equal true mismatches0、wall303.264秒16workers、totals/extrema一致"
- path: research/experiments/w37-audit-full-round26-20261227/full_independent_a22_comparison.json
  role: certificate
  note: "同独立実装がa22全16807行完全再現 mismatches0。a21/a22/a23合計50,421行zero mismatches"
scope: "Round22でcomputationalに検証したWLOG P0=line0,N1,N13,N19の下、a=21/22各自16807 tuplesを単一fully-fixed pback_general.exeでhomogeneousに全数探索したcomputer-assisted exhaustive exclusion。a21/22ともfound0/capped0/exactCalls0、正control a24発見、a20回帰一致。Round26は別実装indep_enumerator.cppがa21/a22各全16807行を完全独立再列挙しzero mismatches（a23とも合計50,421行zero mismatches）。Normalization/GQ decomposition/early pruning/code実装正しさに依存し、DRAT/Lean/formal proofなし。Partial a20 K3482は二段sound mixだったがa21/22はhomogeneous。Strict combinatorial lower a≥15不変。後続K3517で最後のpartial a23も消去→minimum trade24 conditional computational。新2cover/Y0非存在は意味しない。"
evidence: |
  **(1) 一般aへの分解と完全性**
  Round22 WLOG flags P0=line0,N1,N13,N19。partial trade両side a本が
  pairwise skewで同一8a点を覆う。N交差lineはline0と8点で各1本交差。
  残りpoints3..7の各候補は7本、独立5本で7^5=16,807 tuples。
  Z0=8 crossers上のoff-line0 56点。P側line0＋(a−1)本。
  C=Z0に交点を持つP-lines、k=|C|、CはZ0 exact cover pairwise skew。
  D=(a−1−k)本のP-linesはline0・全crossersにskewなC12から選び、
  NC=8k−56点、R=8d点、Z1=NC∪R=8(a−8)点。
  N-extra lines数NN=a−8はC12−DからZ1をexact partition。
  a21: NN13,d=20−k、a22:NN14,d=21−k。
  実装は全C-covers→D subsets→N exact-cover。exactCoverN関数呼出しは
  a21 2,266,614回・a22 15,294,132回あるが、これはearly necessary checksを含む
  呼出し数。Early reject通過後MRV再帰engineへ進んだ回数exactCallsとそのnode数
  exactNodesは両run全行0。全部が候補不足/Z1点候補0のearly rejectで完結。
  TARGET24 NN16の既知a24 hint tuple7890 controlでengineが実valid tradeを
  発見できることをfresh generalized runtimeで確認。

  **(2) a21 homogeneous fully-fixed run**
  `pback_general.exe`（binary SHA256 `18e3a1eaf6ceed9db0a3835eb6a0567b410bdb3b52ff632decd8929bf124b966`、
  source `pback_general.cpp` SHA256 `4b2c6ef3b792cdee99af80c53c8c76f30e97f1df4793098e98d264866ecb3dd4`）
  TARGET21 NN13、16 threads、raw progress_a21→final progress_final.tsv。
  ```
    tuples completed              16,807 /16,807  missing0
    elapsed                      1,008.82秒 (16.81分)
    nodes                        14,270,914,021  min789,639@6320 max1,854,350@9219
    capped tuples                0
    leaves by k                  k16:126 + k18:8,820 + k19:45,360 + k20:215,712 =270,018
    completionsTried             270,018
    D-leaves                     2,050,902
    exactCoverN invocations      2,266,614 (early checks含む)
    recursive exactCalls/Nodes   0 /0
    found                        0
    rows with leaves             11,046
    rows with k<20 leaves        6,342 (=rows with Dleaves)
  ```
  final SHA256 `7acc56b6f126ba4413196c673280e9e6f60c6dc393703fe47464d1df118689e2`。

  **(3) a22 homogeneous fully-fixed run**
  同一pback_general.exe TARGET22 NN14、16 threads、raw progress_a22→
  progress_a22_final.tsv。
  ```
    tuples completed              16,807 /16,807  missing0
    elapsed                      892.773秒 (14.88分)
    nodes                        15,270,782,727  min844,862@6320 max2,321,980@9219
    capped tuples                0
    leaves by k                  k16:126 + k18:8,820 + k19:45,360 + k20:215,712 + k21:1,075,788
                                 =1,345,806
    completionsTried             1,345,806
    D-leaves                     14,218,344
    exactCoverN invocations      15,294,132 (early checks含む)
    recursive exactCalls/Nodes   0 /0
    found                        0
    rows with leaves             16,758
    rows with k<21 leaves        11,046 (=rows with Dleaves)
  ```
  final SHA256 `ce74adc26df6b5a7bfda32beab77c63a6ff02a1aa331278b3774b536c1664736`。
  両run全row invariants ok、invariant violations[]。

  **(4) Controls・regression**
  - Fresh generalized a24 control（TARGET24 NN16）tuple7890:
    nodes45,617、tuplesCapped0、leaves k20:4,k21:14,k22:47,k23:75、
    completions140、D-leaves8,593、exactCalls1、exactNodes16、foundCount1、
    elapsed0.238秒。Round23 ref logと一致しP/N各24 valid、common.verify ok、
    hist{0:208,1:192}。
  - Generalised binary a20 regression: idx0..11 + idx7890がround23
    progress_final countsと全一致（affected idx4/7 Dleaves7、
    idx7890 nodes808,803・Dleaves588等）。a21/a22 single hint/prefix12
    regression logsも保存。
  - Round23で発見・修正したdmask.zero、exactCoverN remainder pointer、
    foundP line0等をsourceに反映済。本roundはhomogeneous single binaryで
    affected rerun混成は不要。全16807行same binary/source。
  - **Round26 full independent reproduction**: round25の別実装auditを拡張し、
    unmodified tracked indep_enumerator.cpp（別source/algorithm、sha9bc623c7…0e22）
    を独立compileし16process poolで両target全数再列挙。a21 wall303.264秒・
    a22も全16807行を比較し、**各全8fields+cappedが完全一致、mismatch0**、
    totals/extrema/leaf distribution/summary/log一致。a23 K3517とも合わせ
    3 target50,421行zero mismatches。Computational独立再現でありformal proof
    ではないが、信頼を単一worker実装から構造の異なる2実装一致へ強化。

  **(5) 帰結 — general下界a≥23 conditional**
  Partial-spread: a15..19 round9 CP-SAT UNSAT、a20 K3482 exhaustive excluded、
  a21・a22本項homogeneous exhaustive excluded ⇒ **partial-spread下界a≥23
  conditional computational**。
  Nonpartial: a20 K3476,a21 K3478,a22 K3480,a23 K3483全消去 ⇒
  **nonpartial下界a≥24 conditional computational**。
  よって **general all-trades computational下界a≥23 conditional**。
  a24未満で唯一残る可能型は **partial-spread a23**（round9 partial_a23/
  partialL_a23 UNKNOWN、本round未探索）。nonpartial a23は消去済。
  a24以上は探索範囲外（既知明示a24 trade2種あり）。
  Strict combinatorial下界a≥15は不変。Custom C++ exhaustive backtrackingで
  normalization/GQ decomposition/early pruning/実装正しさにconditional、
  DRAT/Lean/独立第二実装なし。新2cover・非対称2cover・固定Y0非存在を
  意味しない。tracked `w37-partial-general-round24-20261227`3.25MB scripts/
  source/progress/control/regression/logs/results summaries。
---

## 要約

Round23のa20 exact crosser-backtrackingをTARGET21/22へ一般化し、**単一の
fully-fixed `pback_general.exe`によるhomogeneous run**で両方を全数探索しました。
各16,807 tuples完走、capped0・missing0・exactCalls0・**found0**。

- a21: 1008.82秒、nodes14,270,914,021、C-covers270,018、D-leaves2,050,902
- a22: 892.773秒、nodes15,270,782,727、C-covers1,345,806、D-leaves14,218,344

Fresh a24 positive controlはtuple7890で実valid tradeを発見・独立verify、
a20 generalization回帰もround23と一致。両runの生progress・SHA256・row invariantを
保持しています。これでpartial-spread a≤22がconditional computationalに消去済。
Round24 K3483のnonpartial a≤23消去と合わせ、
**general all-trades下界a≥23 conditional computational**へ前進しました。
Nonpartial限定下界はa≥24 conditional。**a24未満で残るのはpartial-spread a23のみ**で、
strict a≥15不変、formal proof/第二独立実装なし、新2cover/Y0非存在は意味しません。
