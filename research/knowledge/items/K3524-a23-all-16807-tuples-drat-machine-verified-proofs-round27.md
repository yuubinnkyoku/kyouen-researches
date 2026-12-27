---
id: K3524
title: "Round27 DRAT機械検証: normalized partial-spread a=23全16,807 tupleについてexact direct-selection CNFをCaDiCaL195でproof logging→deletion-free DRAT追加節のみ保存→独立drat-trimで全件s VERIFIED（16807/16807 UNSAT_VERIFIED、0 SAT/0 proof fail/0 missing、RAT core0）。Integrity再hash全16807 xz+decompress raw bad0、sample209/209再drat-trim bad0、a24 control SAT decoded trade tracked verifier合格、encoding/geometry/tuple監査合格。Raw1.627GB→xz375.2MB、solvesum2873.5s/conflicts21,999,482。Machine-checked per-tuple UNSAT conditional on encoding/checker provenance、Lean/全数学前提formalizationなし"
kind: verification
status: verified
topics: [geometry, verification, search-methods]
aliases:
- all 16807 a23 normalized crosser tuples DRAT verified
- machine-checked a23 partial-spread exclusion proofs
- drat-trim VERIFIED 16807/16807 a23
relations:
- type: depends_on
  target: K3517
  note: "Round25 backtracking capstone a23全tuple found0を、別経路のSAT/DRAT proof certificatesで全16,807件機械検証。Round26–27別実装full再列挙とも独立に一致"
- type: depends_on
  target: K3484
  note: "一般化TARGET23 NN15のtuple/decompositionを直接SAT符号化。Fixed-crossers WLOG/GQ分解・x/y line選択条件の数学的soundnessはencoding監査依存"
- type: related
  target: K3482
  note: "Round23 a20で発見したexact backtracking bug群を受け、round25–27で別実装full再列挙とDRAT proof loggingを重ねた。本項はa23全tupleのみ、a20/a21/a22 DRATは未実施"
- type: related
  target: K3531
  note: "Round29 a20全16807 DRATも完遂→a20–a23全67,228 tuples machine-verified closure"

artifacts:
- path: research/experiments/w37-lrat-a23-round27-20261227/README.md
  role: source
  note: "round27最終要約:全16,807 DRAT VERIFIED、encoding sound/completeness、controls、障害回復、trusted base・scope"
- path: research/experiments/w37-lrat-a23-round27-20261227/REPORT.md
  role: source
  note: "REPORT §2がCNF↔normalized partial-spread trade対応のsoundness/completenessを数学的に証明、encoding/control/audit/limits詳細"
- path: research/experiments/w37-lrat-a23-round27-20261227/full/results_summary_all.json
  role: certificate
  note: "全16807 UNSAT_VERIFIED/VERIFIED exit0/missing0、artifact_integrity checked16807 bad0 all hashes match、aggregate totals/extremes/c12 dist"
- path: research/experiments/w37-lrat-a23-round27-20261227/full/results.tsv
  role: certificate
  note: "authoritative16807 completion-order rows: idx/crossers,nv/base/clauses,status,conflicts,proof hashes/raw+xz sizes,drat-trim stats。Original ledger with one transient exception recorded separately"
- path: research/experiments/w37-lrat-a23-round27-20261227/full/results_sorted.tsv
  role: data
  note: "idx昇順全16807行、sha256 f2995539…8b9"
- path: research/experiments/w37-lrat-a23-round27-20261227/encode.py
  role: verifier
  note: "exact direct-selection CNF encoder。x_l343(Skew0)、y_l=|C12| per tuple、mtotalizer等価制約、a24 control対応。SHA e860a943…5f1d"
- path: research/experiments/w37-lrat-a23-round27-20261227/run_all.py
  role: solver
  note: "chunked parent-managed process pool proof-logged CaDiCaL195→additions-only deletion-free DRAT→xz-6→temp decompress→drat-trim require VERIFIED。SHA19d43077…3804"
- path: research/experiments/w37-lrat-a23-round27-20261227/provenance.json
  role: source
  note: "encoder/runner/checker source hashes、drat-trim upstream commit2e3b2dc…、tracked geometry/progress/witness hashes、versions"
- path: research/experiments/w37-lrat-a23-round27-20261227/audit_tuples.json
  role: verifier
  note: "all16807 tuple map geometry==tracked geom/crossers vs tracked progress zero mismatches、identity C12 checks、c12 m dist96..126"
- path: research/experiments/w37-lrat-a23-round27-20261227/control_verify.log
  role: log
  note: "a24 idx7890 optimized SAT decoded P/N24: tracked verify_found VERIFIED ok sizes24/24 partial/disjoint/equal incidence/skew"
- path: research/experiments/w37-lrat-a23-round27-20261227/control_audit.log
  role: log
  note: "forced projection accepted tracked round25 witness, decoded sets equal; snapshot CNFs equal final for idx0,1,100,7890,16806"
- path: research/experiments/w37-lrat-a23-round27-20261227/a23_idx0_cadical195.drat
  role: certificate
  note: "pilot idx0 additions text DRAT sha4616fdb6…39d0a、drat_trim_a23_idx0.log s VERIFIED。a23_idx0_core.lrat/lrat-check VERIFIED, binary variants tracked"
- path: research/experiments/w37-lrat-a23-round27-20261227/reverify_sample.log
  role: log
  note: "保存proofから独立sample209件再decompress+drat-trim:209/209 bad0 elapsed90.84秒（最難idx9219含む）"
- path: research/experiments/w37-lrat-a23-round27-20261227/full/reverify_sample.json
  role: certificate
  note: "sample209件のCNF再生成SHA一致・drat-trim VERIFIED詳細結果"
- path: research/experiments/w37-lrat-a23-round27-20261227/full/run_summary_20261227_170328.json
  role: log
  note: "chunked resume2 final8454 new rows elapsed853.78秒 workers12 chunk300 pool gens29 bad0 missing0"
- path: research/experiments/w37-lrat-a23-round27-20261227/full/ALERT_EXCEPTION_idx07886.json
  role: log
  note: "attempt1途中のCaDiCaL proof file pointer例外記録。7873 verified保持→resume。最終行は全件検証済みで例外は解消・欠落なし"
scope: "Round27 normalized partial-spread a23 fixed-crosser全16,807 tuplesのSAT UNSATをproof-logged CaDiCaL195で生成しdrat-trimで全件s VERIFIEDしたmachine-checked computational verification。符号化の数学的完全性（WLOG crossers・line選択とtrade対応）はaudit_tuples/control/encoding sourceに依存し、SAT符号化・CNF builder・drat-trim・tuple生成をLean等で形式化したend-to-end proofではない。Proofs本体375.2MB xzはscratch-onlyでledger/hashes/pilot proofのみtracked、再検証はsample209とintegrity再hash。a20/a21/a22のDRAT・nonpartial CP-SATの証明・新2cover/Y0非存在は対象外。"
evidence: |
  **(1) Exact direct-selection encoding for fixed normalized tuple**
  Round25一般分解のTARGET23 NN15をtupleごとにSAT符号化。Fixed crossers K8本、
  line0、Skew0=line0とskewな343 lines、C12=全crossersともskewなline0 skew
  lines（m=|C12|はtuple依存96..126）。
  - x_l (343 vars): line0以外でP-sideに選ぶline。y_l (m vars): N-extraに選ぶ
    C12 line。Cardinality auxiliariesは純Tseitin extensionでdecode時無視。
  - A. 各p∈Z0（crossersのline0外和56点）: その点を通るx-lineちょうど1本。
  - B. Σx_l=22（P側line0以外合計22⇒P23本）。
  - C. line0∪Z0外の336点各p: その点を通るx-lines間AMO、y-lines間AMO、
    各x_l→OR(y through p)、各y_l→OR(x through p)。
  - D. 各l∈C12: ¬(x_l∧y_l)。
  - E. Σy_l=15（A–Dから含意されるredundant propagation aid）。
  AでZ0点はP1+N1=2、Cでoutside点はN/P寄与が双方ある場合のみ1+1=2、
  Dで同じlineがP/N重複しない。P合計1+22=23,N合計8+15=23のpartial-spread
  tradeと1対1（WLOG crossers固定・一般分解の完全性はround24–25数学監査依存）。
  mtotalizer cardinality encoding。Final optimized layout CNF例idx0:
  nv5,078（base_nv4,138=x343+y103+x-card aux3,692＋y-card aux940）、
  36,672 clauses（base12,285＋x-cardinality20,705＋y-cardinality3,682）。
  mtotalizer内訳はa23_idx0_meta.jsonに記録（card_x [3692,20705],
  card_y [940,3682]）。全tuple合計 **84,698,737 variables・611,657,711
  clauses**、base_nv4,131..4,161、total_nv4,985..5,317、clauses35,991..38,339。
  全tuple nv分布
  4985..5317、m分布`{96:504,98:2016,99:3864,100:5292,101:3402,102:672,
  103:504,104:504,111:48,126:1}`。
  
  **(2) Proof-logged CaDiCaL→DRAT→drat-trim全数verification**
  PySAT1.9.dev27 Cadical195(bootstrap CNF, with_proof=True)で各tuple solve。
  CaDiCaL traceから`d ` deletion linesを除いた**additions-only/deletion-free
  DRAT**を生成、xz-6圧縮保存。検証時tempへdecompressし、tracked
  parabola-drat-trim由来source（upstream commit2e3b2dc…）をgcc compileした
  drat-trimで独立check、exit0かつ`s VERIFIED`を必須化。最終ledger:
  ```
    tuples indices0..16806 distinct    16,807 /16,807 missing0
    status                             UNSAT_VERIFIED 16,807
    drat-trim status                   VERIFIED 16,807, exit0 16,807
    SAT / proof failure / missing      0 /0 /0
    proof_mode                         deletion_free 16,807
    drat_rat_core positive rows        0（全proof RAT core0）
    solve_s sum                        2,873.5125秒（mean0.171,median0.1495,min0.0436,max14.2158@9219）
    conflicts sum                      21,999,482（mean1308.95,min304,max206135@9219）
    decisions sum                      26,018,700
    propagations sum                   5,997,186,865
    restarts sum                       292,229
    proof total lines (add+del trace)  146,861,390
      additions                        69,140,860
      deletions                        77,720,530
    stored additions-only raw bytes    1,627,356,324（1.515GiB,mean96,826,max17,923,276@9219）
    stored additions-only xz bytes     375,222,968（357.84MiB,mean22,325,max3,585,236@9219）
    drat-trim time sum                 6,560.811秒（mean0.3904,min0.163,max16.044@9219）
    drat_lemmas sum                    69,157,667
    drat_core_lemmas sum               16,150,729
    drat_resolution steps sum          635,122,438
    proof raw+xz SHA256               全16807行に保存
  ```
  最難idx9219がsolve14.216秒/conflicts206,135/proof3.585MB/drat-trim16.044秒で
  backtracking nodes最大tupleと整合。全体solveはCPU時間合計で並列wallではない。
  
  **(3) 実行provenance・障害回復・integrity**
  - Attempt1 16workers: idx0..7874周辺まで**7,873 rows UNSAT_VERIFIED**、
    proof保持。idx7886でCadical proof file pointer作成例外→partial destructorが
    workerを落としBrokenProcessPool。原因は長時間同一workerのresource/handle
    蓄積と診断。Retained proofsは削除せずresume。
  - Attempt2 max_tasks_per_child40はWindows spawn recycle問題で480追加後stall。
    Attempt3はparent-managed fresh pool per300 tuple chunk（12workers、
    max25 tasks/worker lifetime）で**8,454 new rowsを853.78秒、29 pool
    generations、bad0/missing0**。Attempt1 7,873＋Attempt3 8,454＝16,807。
    Final results.tsv重複なし・idx全連続。
  - **Stored-artifact integrity再監査**（209.42秒）：全16,807 xz file存在、
    xz size/SHA256一致、decompress raw size/SHA256一致、全rawがASCII
    deletion-free DRAT traceで末尾`0`・`d `行なし、additions line count一致、
    unexpected proof file0、**checked16,807 bad0**。raw1,627,356,324bytes／
    xz375,222,968bytes再集計も一致。
  - **独立sample再drat-trim**：deterministic sample209（every100th index＋
    pilot/crash/heavy-tail boundary＋top-10 xz/solve/conflict/drat-time）を
    保存xzから再展開・CNF独立再生成しdrat-trim再実行、**209/209 bad0、
    90.84秒**。最難idx9219含む。
  - 全tuple mapping audit：geometry==tracked geom.txt、idx→crossersがtracked
    progress_finalとmismatch0、C12=r0 identity・skew条件全16807合格（14.4秒）。
    Outside point y候補0の11220 tuplesはencoderが該当x-lineをunit falseにする。
  
  **(4) Controls・decode accepted**
  - a24 idx7890 optimized encoding: SAT、decoded P/N各24本。Tracked
    verify_found.pyが`s VERIFIED`：partial_spread/disjoint/equal_incidence/
    pairwise_skew_both true、sizes24/24,hist{0:208,1:192}。P/Nは別のvalid
    a24 tradeとして受入（original witnessと同一に固定せずSAT任意解）。
  - Forced projection control: tracked round25 FOUND witnessを強制しSAT、
    decoded P,N setsがtrackedと完全一致。
  - Snapshot vs final encoder CNF idx0,1,100,7890,16806で同一。Pilot idx0:
    165,078B text DRAT / binary76,741B、drat-trim VERIFIED、LRAT core
    396,058Bをlrat-checkでもVERIFIED。additions-only pilotもVERIFIED。
  
  **(5) Scope・限界**
  これはRound25 a23 backtracking negativeを**別経路で全16,807件機械検証**
  する強いcomputational evidence。DRAT checkerが各UNSAT traceを独立検証し、
  RAT core0・全件exit0。ただしend-to-end formal proofではなく、符号化の
  完全性/trade対応・crossers正規化・CNF生成・drat-trim実装・ledger集計の
  正しさにconditional。Proofs本体357.84MiB xzはcapacity管理のためscratch-only、
  trackedにはcompact ledger(results.tsv/raw+xz SHA)・summaries・sources・
  pilot proof・control logsのみ。Full proofs再検証はsample209/16,807と
  integrity rehash全件、third-party再実行はscripts+CaDiCaLで可能。
  a20/a21/a22のDRAT、nonpartial CP-SAT、全trade minimum24のLean形式化、
  新2cover/Y0非存在は対象外・未証明。
---

## 要約

Round27はa23 normalized partial-spread全16,807 tuplesについて、exact
direct-selection CNFをproof-logged CaDiCaL195で解き、additions-only DRATを
独立drat-trimで検証しました。**16,807/16,807 UNSAT_VERIFIED、drat-trim
VERIFIED exit0、0 SAT/0 proof failure/0 missing、RAT core positive0**。
Solve合計2,873.51秒・conflicts21,999,482、proof xz357.84MiB（raw1.627GB）、
drat-trim合計6,560.81秒。Integrity再hash全16,807件bad0、sample209件再
drat-trim209/209、a24 control SAT decoded valid trade・forced tracked witness一致・
tuple mapping全件合格。途中pool例外は7873 proofs保持→chunked resumeで欠落なく
完遂。符号化/checker/tuple対応にconditionalなmachine-checked computational
verificationであり、Lean化・a20–22 DRAT・nonpartial・新2cover/Y0非存在は範囲外。
