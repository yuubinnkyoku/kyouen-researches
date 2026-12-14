id: K2329
title: "命題（残余67会計クローズの機械監査）: 残余67の全状態が証明済み到達witnessの上に載ったことが独立機械監査で確定。67をcensusから再構築（K2316 R1定義・16+51+0のm分割再現）し、証明済み全族（DX/Ds K2318・DZ q=1 K2327・TB1* K2326・TB2 K2325・MASTER K2323・G1/G2/H/JP/KT/M/L K2322・J/N K2324）の閉形式メンバーを自然定義域で列挙して被覆を検証: 66/67が族メンバー（raw被覆は重複あり・MASTERのE=4スライスはDXと同一等・36マルチタグ）、残る1状態 **S2={-1},{1},[4,5]@m=1** は明示2ステップトレース W(1) --(0,1)--> (-1),(2,3),(5) --(1,1)--> (-1),(1),(4,5)（sym_apply精確・中間状態valid・inc 10と4で各≥4・計14=norm差・cap 20内）で到達が検証済み。公開会計の分割（K2321 T5: 34 DX/Ds + 17 [DZ1 4+TB1* 4+TB2 2+MASTER 7] + 2 TB2小m + 14 [13族メンバー+S2]）はmax-flow feasibilityで66/66・全バケットquota厳密充足として検証（Lはquota 0: S8=G1(1)@3=L(1)@3はG1側に割当・両族とも証明済み）。**DZ q=0スライス（K2328）の位置づけ確定**: 4ブロック族で376メンバー（m≤110）・可視2・3ブロックである67には0被覆——67側のDZ被覆はq=1スライス（K2327）のみで、DZ schemaは両スライスで証明済みだが67会計のクローズに必要なのはq=1のみ。censusスコープ（m≤110・cap 20m）内の列挙は有限計算（本キットで再構築・K2316 R1と一致）、各メンバーの到達可能性は証明済み、S2は明示トレース。"
kind: proposition
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, residual-census, accounting-closure, census-reachability, max-flow-feasibility, explicit-trace, residue67-closure]
aliases: [residue67-closure-audit, residue67-partition-feasibility, s2-explicit-trace, dz0-slice-position]
relations:
  - type: extends
    target: K2316
    note: "K2316 R1の67（3ブロックcensus状態・m≤110・cap 20m・anchor/ladder3/P_vis/10族被覆の残差）を本キットがcensusから独立再構築し、count 67・m分割 16+51+0 を再現。残余67の構造記述（R1-R6）の基礎が再確認された。"
  - type: extends
    target: K2321
    note: "K2321 T5の会計分割（34+17+2+14・17内訳 DZ1 4+TB1* 4+TB2 2+MASTER 7・sporadic 13+S2）をmax-flow feasibilityで機械検証: 66/66・全バケットquota厳密充足。K2321自体の主張（replay+censusによる解体）はcomputedレベルのままだが、その会計の全要素が証明済みwitnessの上に載ったことが確定。"
  - type: extends
    target: K2319
    note: "K2319の残余17 schema適合（DZ/TB1/TB2/G4・computed）の全schemaが証明済み族（K2325/K2326/K2327/K2323）に昇格した後の、会計全体のクローズを監査。K2319のTB1/G4対角線の誤りはK2320エラッタ（TB1*・MASTER）で修正済み。"
  - type: extends
    target: K2318
    note: "DX/Dsの67内被覆34状態（DX 28+Ds 6）が閉形式メンバー列挙で再確認され、C5分割の34バケットを担う。"
  - type: extends
    target: K2327
    note: "DZ q=1スライスの67側役割を確定: 67のうち10状態がDZ1メンバー（raw被覆・重複含む）、C5分割では17側の4状態を担う。"
  - type: extends
    target: K2328
    note: "DZ q=0スライスの会計上の位置づけを確定: 4ブロック族・376メンバー（m≤110・K2328 T8と一致）・可視2・67（3ブロック）への直接被覆0。DZ schemaは両スライス証明済み、67会計クローズに必要なのはq=1のみ——「残余67の最後のcomputed schema」という枠組みの厳密化。"
  - type: extends
    target: K2322
    note: "9 sporadic族（G1/G2/H/JP/KT/L/M）の状態形式・domain述語を本キットが再利用し、67のsporadic側13メンバーの被覆を検証（Lの67側可視メンバーS8はG1と二重所属・G1側に割当）。"
  - type: extends
    target: K2324
    note: "J/N族の状態形式を再利用し、67のJ 1・N 1被覆を検証。"
  - type: extends
    target: K2326
    note: "TB1*の67側被覆4状態（17側）をtb1s_members列挙で再確認。"
  - type: extends
    target: K2325
    note: "TB2の67側被覆4状態（17側2+小m 2）を再確認。"
  - type: extends
    target: K2323
    note: "MASTERの67側raw被覆35状態（E=4スライス=DX 28含む）のうち、C5分割では17側の7状態（E∈{5,6}行=旧G4）を担う。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-residue67-closure-audit-1400z-20261214/scripts/closure_audit.py
    role: verifier
    note: "監査スクリプト（CLOSURE_OK checks=7、2回実行byte-identical）。C1: 67再構築（leftover 173・uncovered 67・16+51+0）。C2: 証明済み全族のメンバー列挙（m≤110・自然定義域: DX 5016・Ds 36・DZ1 366・DZ0 376・TB1* 376・TB2 55・MASTER 23220・G1 108・G2 110・H 9075・J 72247・JP 54・KT 55・M 24200・L 54・N 54）。C3: 66/67被覆・102タグ・36マルチタグ。C4: S2明示トレース（inc 10+4=14）。C5: max-flow 66/66・全quota厳密。C6: prover map。C7: DZ q=0の位置づけ（376メンバー・可視2・67へ0被覆）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-residue67-closure-audit-1400z-20261214/README.md
    role: document
    note: "監査対象の主張・手法（被覆監査であって到達可能性の証明ではない）・依存キットpin（0930z q20_extract/l3_cover/l3_resid/l3_dxe_core、1000z l3_master、1020z l3_spor、1130z l3_tb1s_proof）。"
