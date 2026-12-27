---
id: K3482
title: "Partial-spread a=20 tradeをnormalized exact crosser-backtrackingで全数消去: WLOG P0=line0,N1,N13,N19固定、残り5本のN交差lineは各7候補→7^5=16,807 tuplesを全数探索。C-side nodes13,200,615,552、C-covers54,306（k16:126,k18:8,820,k19:45,360）、completion tries54,306、D-leaves161,532、exactCalls0、capped0、found0。Custom C++ exhaustive computational（bug影響を全1,890 tuple再実行で修復、a24正control発見）。K3476 nonpartial消去と合わせa20 trade不存在conditional computational→general all-trade下界a≥21 conditional（round25 K3517 capstone: general a≥24・partial a≥24・nonpartial a≥24・minimum trade volume exactly24 conditional computational、strict a≥15不変）"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- no partial-spread trade of volume20 in W(3,7) by exhaustive normalized crosser backtracking
- all16807 crosser completions for normalized a20 partial trade exhausted no solution
- computational general all-trade lower bound a>=21 conditional
- B-anti/eigen new directions not used in this enumeration
relations:
- type: depends_on
  target: K3476
  note: "round22で証明したWLOG正規化P0=line0,N1,N13,N19とa20 nonpartial compact350負を利用。nonpartial a20消去＋本項partial a20全数computational消去→a20不存在conditional computational"
- type: related
  target: K3480
  note: "round23 a22 nonpartial1050/1050解決負→nonpartial下界a≥23 conditional。しかしpartial a21/a22がOPENのためround23時点general下界は合計でa≥21 conditionalに留まる"
- type: related
  target: K3481
  note: "同じround23の別方向: eigen/B-splitで新cover探索系。本項のa20 trade下界は新2cover/Y0非存在を意味しない"
artifacts:
- path: research/experiments/w37-partial-exhaustive-round23-20261227/README.md
  role: source
  note: "完全探索の証明概要・provenance表・5 bug修正監査・positive control24・reproduction"
- path: research/experiments/w37-partial-exhaustive-round23-20261227/results_summary.json
  role: certificate
  note: "16807/16807 contiguous, missing[], nodes13,200,615,552, leaves54306, D-leaves161,532, exactCalls0,capped0,found0, source_counts8294+1890+6623"
- path: research/experiments/w37-partial-exhaustive-round23-20261227/progress_final.tsv
  role: certificate
  note: "authoritative16807行、各tuple nodes/capped/leaves/completions/Dleaves/exactCalls/found/source。idx0..16806 contiguous"
- path: research/experiments/w37-partial-exhaustive-round23-20261227/pback.cpp
  role: solver
  note: "最終sound C++ source: crosser tuple DFS、C-cover列挙、D-subset禁止bitset dmask.zero、exactCoverN rem pointer引数修正、TARGET20/NN12。SHA256406a4f03…35201"
- path: research/experiments/w37-partial-exhaustive-round23-20261227/pback_ctrl.cpp
  role: verifier
  note: "同一code parameterised TARGET24/NN16 positive control。tuple7890で実a24 partial trade発見"
- path: research/experiments/w37-partial-exhaustive-round23-20261227/control24_progress.tsv.FOUND.json
  role: certificate
  note: "正control FOUND: P,N各24、tuple7890、common.verify ok sizes24/24 hist{0:208,1:192} partial_spread true。a20の証拠ではなくエンジン検証"
- path: research/experiments/w37-partial-exhaustive-round23-20261227/progress_fixed_affected.tsv
  role: certificate
  note: "完全修正binary pback_fixed.exeによるdmask影響1,890 tuple全再実行。nodes1,508,209,174、Dleaves161,532、exactCalls0,founds0"
- path: research/experiments/w37-partial-exhaustive-round23-20261227/affected_indices.txt
  role: log
  note: "k<19 leavesを持つ可能性があるaffected1,890 indices（k16/k18 leafあり）。これらは全件fixed binaryでauthoritative"
- path: research/experiments/w37-partial-exhaustive-round23-20261227/finalize_results.py
  role: verifier
  note: "provenance mixをprogress_final.tsvへ集約、連続性/集計/D-leaves増加を監査"
- path: research/experiments/w37-partial-exhaustive-round23-20261227/verify_control24.py
  role: verifier
  note: "独立control24 P,N検証"
- path: research/experiments/w37-audit-a20-round27-20261227/results_a20_round27.json
  role: certificate
  note: "round27別実装indep_enumerator.cppがa20全16807行独立再列挙。mismatches0 all_fields_equal true、nodes13,200,615,552 leaves54,306 Dleaves161,532 invocations206,892 exact一致"
- path: research/experiments/w37-audit-a20-round27-20261227/compare_a20.log
  role: log
  note: "16worker wall292.516秒で全16807行zero mismatches、raw provenance8294+1890+6623独立再現、dmask old→new Dleaves111852→161532増加1721/equal169/decreased0"
- path: research/experiments/w37-audit-a20-round27-20261227/progress_all_a20.tsv
  role: data
  note: "独立実装が出力したa20全16807行"
- path: research/experiments/w37-audit-a20-round27-20261227/README.md
  role: verifier
  note: "round27独立full再現の要約・方法・scope（最終版）"
scope: "WLOG正規化（round22で明示transvection群位数・orbit完全性からcomputationalに検証）の下でのcustom C++ exhaustive backtracking。16807 tuple全数、capped/found0、正control a24発見。ProofはBF完全性・GQ削減・early pruning soundness・C++実装正しさに依存するcomputer-assisted computational exclusion。最終certificateは単一homogeneous fixed-binary runではなく、bug到達不能を証明した8294+6623行と全affected1890行のfixed再実行のsound mix。Round27に構造の異なる別実装indep_enumerator.cppがa20全16,807行を独立再列挙しzero mismatches（sound mix各source count・D-leaves増加まで一致）。Custom backtrackingのDRAT/Lean/formal proofではなく、WLOG/GQ分解は共有数学的前提としてconditional。nonpartial a20はK3476 compact CP-SAT依存。Round25–26 K3517/K3484でpartial a21–23消去、nonpartial a20–23 K3476/K3478/K3480/K3483消去→minimum trade24 conditional computational。厳密組合せ下界a≥15は不変。新2cover/Y0非存在は意味しない。"
evidence: |
  **(1) 正規化と完全性還元**
  Round22 K3476で明示symplectic transvection群|G|=138,297,600、
  stabilizer orders345744/6174/126/3、orbit候補49/42全一致から、
  任意partial-spread trade a≥8を WLOG `P0=line0`, `N1=N13=N19=1`
  （それぞれline0とpoint0,1,2で交差）へ正規化できることをcomputationalに確立。
  Partial trade k_p∈{0,1}では各side a本がpairwise skew、同一8a点を覆う。
  Nのline0交差lineは8本。固定3本以外のpoints3..7で各交差lineは、既fixed
  N-crossersと交わる唯一lineがline0であるGQ事実から、その点を通る他7本全てが
  候補。異なるpoints3..7の候補同士はline0と三角形を作れないため自動skew。
  よって残り5本の選択は独立に7^5=**16,807 tuples**で完全。

  各tupleで Z0 = 8本N-crossers上のoff-line0 56点（8×8−line0上8点）。
  Valid P側はline0＋19本のline0にskewなlines。CをZ0に交点を持つP-line集合、
  k=|C|とするとCはZ0をexact onceで覆いpairwise skew。残りd=19−k本の
  P-lines Dはline0と全8crossersにskewなC12からなり、12本のN-extra linesと
  共に96点集合Z1をpartitionする。実装は全C-covers、NCとdisjointな
  pairwise-skew D subsetsを列挙し、C12−DからZ1の12-line exact cover Nを検査。
  両方向の同値はREPORTに記載。Early rejectはN候補不足/Z1点の候補0等の
  necessary conditionsのみ。exactCoverN recursionへ進むのはearly reject通過後
  (`exactCalls`はその時点でincrement)。全16,807行でexactCalls=0。

  **(2) 最終集計（progress_final.tsv、idx0..16806 contiguous）**
  ```
    tuples expected/completed    16807 / 16807   missing0
    C-DFS nodes                  13,200,615,552  (tuple別 min730,146 / max1,461,072)
    capped tuples                0
    C-side covers (leaves)       54,306 = k16:126 + k18:8,820 + k19:45,360
    completion tries             54,306
    D-leaves                     161,532
    exactCoverN calls           0
    found                        0
    rows with any leaves         6,342
    rows with k<19 leaves        1,890
  ```
  Z1用12 N-extra exact cover engineは全行未到達（early reject済）。C/D列挙は
  既知a24 partial trade positive controlで動作実証。

  **(3) Bug監査とsound certificate provenance**
  Development中5 bugを検出・修正:
  1. crosser列挙がline56を欠落→50..56へ修正（実run前）。
  2. adjacency-forbid testが部分集合交差とmembershipを取違え→実run前修正。
  3. exactCoverN Recがoriginal Z1 pointerを再利用し残差rem2を進めずfalse negative
     可能→pointer引数化。全行exactCalls0でRec未到達、またcontrol24がfixed
     binaryでFOUND。
  4. D-enumerationの初期禁止bitset `dmask`が未初期化、k<19 leavesがある場合に
     のみnon-deterministicにD-leavesを過小count→`dmask.zero()`修正。
     **k<19 leafを持ち得るaffected1,890 tuplesを完全fixed binaryで全再実行**。
     Nodes/leavesByK/completionsはold vs fixed全1,890で一致（mismatch0）。
     D-leavesはold111,852→new161,532へ増（1,721 rows増、169等、0減）。
     Fixed binaryはnodes1,508,209,174、Dleaves161,532、capped/exactCalls/found0。
  5. FOUND出力のP listがline0/最終slot欠落→fixed source修正（main found0なので
     影響なし）。controlは正しい24linesを出力・独立verify。

  最終 `progress_final.tsv` は単一homogeneous runではなく、source別に
  ```
    prefix_exactCalls0_proven             8,294 rows (idx0..9364のうちk<19 leafなし)
    pback_fixed.exe(dmask.zero) rerun      1,890 rows (全affected)
    resume_fixed_exactCover               6,623 rows (idx9365..16806のうちk<19 leafなし)
    合計                                  16,807 rows
  ```
  Prefix旧binaryはexactCoverN bug（未到達exactCalls0）とdmask bug
  （k<19 leafなし＝D path未到達）の両方が到達不能と証明され保持。
  Resume fixed binaryはexactCoverN修正済、k<19 leafなしでdmask未使用。
  全affectedは完全fixed binaryでauthoritative。この到達不能argumentと
  再実行がsound mixの根拠。raw `progress_resume.tsv`, `progress_fixed_affected.tsv`,
  `progress_buggy_exactcover.tsv`等も保持。単一fixed-binary全16807再実行は
  未実施（約16分で再現可能）。

  **(4) 正control a24**
  同一engine `pback_ctrl.cpp`をTARGET=24,NN=16へparameterised。
  `pback_ctrl.exe control24 7890 7891` は **tuple7890**（crossers
  1,13,19,25,31,36,43,51）でFOUND。P,N各24、common.verify ok、
  hist{0:208,1:192}、partial_spread true、disjoint。Elapsed0.271秒。
  これはa20のwitnessではなく、列挙・completion機構が実tradeを見つけられる
  ことのpositive control。

  **(5) 帰結と限界**
  16,807 tuples全数でfound0/capped0、正controlでengine発見能を確認したため、
  **partial-spread a20 tradeはnormalized exhaustive computationalに不存在**。
  K3476のa20 nonpartial350/350 CP-SAT負と合わせ **a20 incidence trade不存在
  conditional computational→general all-trades computational lower bound
  a≥21 conditional**。厳密組合せ下界a≥15は不変。
  Nonpartial closed: a≤22 excluded conditional（a20 K3476,a21 K3478,a22 K3480）。
  Partial closed: a≤20 excluded conditional（a≤19 round9 CP-SAT、a20本項）。
  よって一般openは **a=21..23**。内訳はa21・a22ともpartial-spread型 n2=0のみ
  残り（nonpartialは既にconditional excluded）、a23はnonpartial/partial未探索。
  Partial-spread open a21..23。a21 partial等は未実行。
  本項はcustom C++ exhaustive backtrackingのcomputer-assisted exclusionで、
  DRAT/Lean/第二実装proof checkingなし。Normalization/GQ reduction/early pruning/
  implementation correctnessにconditional。新2cover・非対称2cover・固定Y0
  非存在を意味しない。tracked `w37-partial-exhaustive-round23-20261227`。
  **(6) Round27追記: 別実装がa20全16,807行・sound mixを完全独立再現**
  Worker audit-a20-27がtracked round25 `indep_enumerator.cpp`をunmodifiedで用い、
  mode a20で16process explicit ranges全16,807行を再列挙。Wall **292.516秒**、
  worker wall sum4539.460秒、全exit0・stderr空。
  - Tracked progress_final16807行 vs independent16807行：**mismatches0、
    all_fields_equal true、col0–9 text mismatches0、numeric mismatch0**。
  - Independent aggregate: nodes **13,200,615,552**、leaves54,306
    （k16:126,k18:8820,k19:45360）、completionsTried54,306、
    Dleaves **161,532**、invocations **206,892**（=k19 leaves45,360+Dleaves161,532）、
    exactCalls/exactNodes0、found0、capped0、rows_with_leaves6342。
    Tracked totals/extrema/row classes/summaryと完全一致。
  - **Sound mixの独立再現**: final source counts
    `{prefix_exactCalls0_proven:8294, pback_fixed.exe(dmask.zero) list rerun:1890,
    resume_fixed_exactCover:6623}`が前段prefix9365/resume7442/affected1890から
    独立再構成一致。Affected old Dleaves合計111,852→new161,532、
    increased1721/equal169/decreased0（他fields mismatch0）。
    Independent early-reject bypass等ではなく、独立algorithmが修正済みfinalと
    全行同じ結果。
  - よってかつてweak linkだったa20 sound-mix certificateも、別実装が
    全16,807行完全再現。Round26–27でpartial a20–a23全negativeが
    構造の異なる2実装に完全独立再現された（総計67,228行=4×16,807）。
    Trusted custom backtracking依存はさらに低減。もっともDRAT/Lean/formal
    proofではなく、両実装が共有するWLOG/GQ分解の数学的前提はconditional。
  - tracked `w37-audit-a20-round27-20261227`README/REPORT/results/
    rows_all/progress_all/compare logs/run JSON/16worker logs。
---

## 要約

partial-spread a20を、round22で厳密化したWLOG flags `P0=line0,N1,N13,N19`の下で
exact C++ backtrackingにより全数探索しました。残り5本のN交差lineは各7候補、
7^5=**16,807 tuplesを全数完走**（capped0、missing0）。合計C-DFS nodes
**13,200,615,552**、C-covers54,306、completion tries54,306、D-leaves161,532、
N-exact-cover engine到達0、**found0**。a24 positive controlは同一engine
parameterised版でtuple7890の実valid tradeを発見・独立verifyし、探索能力を確認。
開発中のbugは影響範囲を全数特定し、1,890 affected tuplesを完全修正binaryで
再実行してD-leaves増加を確認しました。これにより **partial-spread a20 tradeは
exhaustive computationalに不存在**。K3476のnonpartial a20消去と合わせ、
**a20 trade不存在conditional computational→general all-trade下界a≥21 conditional**。
これはreverse-engineered証明ではなくcustom C++のcomputer-assisted exclusionで、
normalization/pruning/実装正確性に依存し、第二独立実装やformal proofはありません。
Partial a21..23、nonpartial a23が未解決で、厳密a≥15不変、新2cover/Y0非存在は
意味しません。
