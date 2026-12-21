id: K2320
title: "定理・計算結果（MASTER族の全称証明・K2319エラッタ）: 残余17状態の4 schemaが単一文法族に統一。**MASTER族** F(p,w,E,π)=(0,0),(0,1)^p,[(1,1),(1,2)^p]^(w-1),(1,1),(1,2)^(E-3),[(2,2),(2,3)^(E-3)]^π が定義域 E≥4, p≥E-2, w≥1, π≥0 で対角線 **m=w(p+2)+(E-1)(π+1)** のみで3ブロック状態 [-(p+1),w-p-2]∪[w+2-E,t]∪[t+E,4m]（t=π+w-E+2）に到達。**2026-12-14 1040z: 全称記号証明完了**（K2323、7変数MP環で10補題+20 seams+14 domain checks+inc閉形式恒等式、57チェック2回byte-identical、全domainで各ステップinc≥4）により status computed→proved 昇格（発見時の有限証拠: 広グリッド8712/8712、全中間状態valid・累積inc一致）。E=4スライスはK2318のDXと完全一致（文法・対角線・状態、252/252）、E=5,6はK2319のG4の真の対角線、**E≥7は新規無限族**。census biconditional（自然定義域、m≤110、cap 20m）: 23220メンバー（E=4:5016、E≥5:18204、E最大55）、0失敗。**K2319エラッタ**: G4の対角線 m=4t-2A+w+5E-17 は偽フィットで、真の対角線との差は E=5: -(p-3)(w-2)（一致軸 p=3∪w=2）、E=6: -((p-3)(w-2)+π)、E=4: -(wp-3w-2p+6-π)。可視7状態は全て一致軸上にあったためbiconditionalは0失敗だった。TB1も偽対角線で、真は **m=pw+2w-p-3**（差=-(p-1)(w-4)、一致軸 p=1∪w=4、可視4状態は全て軸上）。真の対角線ではTB1の定義域は **w≥2, p≥1** に拡大（K2319のw≤3反証3件は全て偽対角線のアーティファクト、w=3は全pでヒット）。DZ q=0行もエラッタ: published状態形は退化（空ブロック）、実際は4ブロック状態 [-(p+1),w-p-2]∪{w}∪[w+2,4m-2]∪[4m,4m+1]（replay 752/752、biconditional 0失敗）。残余17状態は DZ1 4 + TB1* 4 + TB2 2 + MASTER 7 で全て文法replayでユニーク被覆。ドメイン鋭性: p<E-2ではmaster形状は全m走査で一度も出現しない（90ケース、0ヒット）。l3_master.py 9チェック、2回実行byte-identical"
kind: proposition
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, residual-census, census-reachability, grammar-family, diagonal-family, erratum, unification]
aliases: [master-family, g4-true-diagonal, tb1-corrected-diagonal, dz-q0-4block]
relations:
  - type: corrects
    target: K2319
    note: "G4対角線 m=4t-2A+w+5E-17 は偽フィット（E=5のみ一致軸 p=3∪w=2、E=6は (p-3)(w-2)+π=0 の線上のみ）。TB1対角線 3(w+p+1)-10 も偽フィット（真は pw+2w-p-3、一致軸 p=1∪w=4）。TB1のw≤3反証・G4の域外10失敗・G4のE∈{7,8}失敗は全て偽対角線でのテスト結果であり、真の対角線では0失敗（T8b）。DZ q=0のpublished状態形は退化、実際は4ブロック状態。K2319の可視メンバー・適合・biconditional結果は全て維持される（一致軸上にあるため）。"
  - type: extends
    target: K2318
    note: "MASTER族のE=4スライスはDXと文法・対角線・状態が完全一致（T2、252/252）。K2318のDX定理はE=4スライスの全称証明を既に与えており、MASTER族の一般のEに対する記号証明は2026-12-14 1040zに完了（K2323: 7変数MPモジュール、最終フェーズ (1,2)^(E-3) はC11/C12midのc=w再利用+新規MF12zero、ペアフェーズは新規MP22/MP23mid/MP23end/MP23last、seed/cycle lemmaはK2318から流用）。"
  - type: extends
    target: K2316
    note: "K2316のR6/R4の残余17状態の内、G4に再分類された7状態（E∈{5,6}）はMASTER族のE=5,6スライス、TB1の4状態はTB1*、DZの4状態はDZ1（q=1）、TB2の2状態はTB2で、全て単一文法replayで被覆（T4、17/17ユニーク）。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-master-family-1000z-20261214/scripts/l3_master.py
    role: verifier
    note: "主検証スクリプト（9チェック、2回実行byte-identical）。T1: master広グリッド8712/8712（replay+状態+inc）。T1b: 対角線正確性+ドメイン鋭性（p≥E-2でhits==[m*]、p<E-2で0ヒット）。T2: DX同一性252/252。T3: census biconditional 23220メンバー0失敗。T4: 残余17のユニーク被覆。T5-T7: TB1*/TB2/DZのドメイン走査+biconditional。T8/T8b: エラッタ因数分解と反証記録の再解釈。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-master-family-1000z-20261214/output/master-log.json
    role: log
    note: "機械ログ（全チェックの計数・失敗数・E別メンバー数）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-master-family-1000z-20261214/output/master-run1.log
    role: log
    note: "実行ログ1回目（master-run2.logとbyte-identical）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-master-family-1000z-20261214/output/master-run2.log
    role: log
    note: "実行ログ2回目。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-master-family-1000z-20261214/README.md
    role: manifest
    note: "キットREADME（THEOREM MASTER + 修正済み残余族 + エラッタ + 認識状態）。MANIFEST-sha256同梱。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-master-universal-1040z-20261214/scripts/l3_master_proof.py
    role: verifier
    note: "全称記号証明スクリプト（1040z、57チェック、2回実行byte-identical）。10補題（S0,Smid,C11,C12mid,C12end,MF12zero,MP22,MP23mid,MP23end,MP23last）+20 seams+G1-G8大域含意14 checks+inc恒等式+replay 8712+14点+census biconditional+DX同一性。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-master-universal-1040z-20261214/output/masterproof-log.json
    role: log
    note: "証明キットの機械ログ（MASTERPROOF_OK checks=57）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-master-universal-1040z-20261214/README.md
    role: manifest
    note: "証明キットREADME（定理・証明構造T1-T9・方法ノート・認識論的スコープ）。MANIFEST-sha256同梱。"
