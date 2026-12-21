id: K2319
title: "命題・計算結果（残余17状態の4 schema適合）: K2318後も未分類だったL3残余17状態（11 Type A + 6 Type B、m∈[6,22]）が4つのパラメータschemaに全てユニーク適合し、各schemaは完備定義域でcensus biconditional（可視⟺census内・inc一致）0失敗。**DZ(w,p,q)**（q∈{0,1}）: [-(p+1),w-p-2]∪{w-1}∪[w+q+1,4m]、m=3q+w(p+2)-1（DXと同形でb2が+1右、ギャップE=3、366有効・23可視・0失敗・残余4）。**TB1(w,p)**（w≥4）: [-(p+1),w-p-3]∪[w,4m-1]∪{4m+1}、m=3(w+p+1)-10（630有効・4可視・0失敗・残余4）。**TB2(B)**（B≥0）: [-1,B]∪[B+3,4m-1]∪{4m+2}、m=2B+2（55有効・4可視・0失敗・残余2、全域で最初からclean）。**G4(A,w,t,E)**（E∈{5,6} かつ w≥2 or A≥-4）: [A,A+w-1]∪[w+2-E,t]∪[t+E,4m]、m=4t-2A+w+5E-17（4301有効・9可視・0失敗・残余7、mのt傾きが4=DX/DX3の3と異なる新対角線族）。定義域制限はF1b型の反証記録で強制: DXEのq≥2拡張は62失敗（q=2:20,3:16,4:12,5:8,6:4,7:2で全てq≥2）、TB1のw≤3は3失敗、G4のw=1∧A≤-5縮退列は10失敗、G4のE∈{3,4}は62失敗（DX/DX3対角線分）・E∈{7,8}は1失敗。l3_dxe.py 10チェック、2回実行byte-identical。残余67の内訳が確定: 34 DX/Ds（K2318証明済み）+17 schema適合（本項目・計算）+16 sporadic（m≤4）"
kind: proposition
status: computed
date: 2026-12-14
topics: [s0-parabola-moment-curve, residual-census, census-reachability, closed-form-visibility, schema-fitting, diagonal-family]
aliases: [dz-tb-g4-schemas, residue-17-schemas, unclassified-residue-fit]
relations:
  - type: extends
    target: K2318
    note: "K2318がDX/Dsで被覆した34/67の残り17未分類（11 Type A + 6 Type B）を4 schemaで全てユニーク適合。DZはDXのb2を+1右にずらしギャップE=3にした形（m=3q+w(p+2)-1はDX対角線-4）、G4はmのt傾き4の新対角線族。文法・全称証明は次回課題（K2318テンプレートでl3_dx.pyを一般化）。"
  - type: extends
    target: K2316
    note: "K2316のR6が提示した『残り17（11 Type A singles + 6 Type B）unclassified』課題を閉じた（計算レベル）。R4のfixed-b1/sliding適合の11 Type A singlesの内4個はDZ（E=3）、7個はG4（E∈{5,6}）に再分類され、6 Type BはTB1（4個）とTB2（2個）に分離。"
  - type: related
    target: K2310
    note: "biconditionalの可視判定はinc≤20m（cap）。各schemaの可視メンバーは全てcensus内でinc一致、census内の可視メンバー（残余外23個）は既存族被覆状態と重複（矛盾なし、T9）。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/scripts/l3_dxe.py
    role: verifier
    note: "主解析スクリプト（10チェック、2回実行byte-identical）。R7: 17状態のschemaユニーク適合（適合外パラメータはG4定義域違反でassert）。R8: 4 schemaの完備定義域biconditional（0失敗）。R8a-c: 反証記録（DXE q≥2=62失敗、TB1 w≤3=3失敗、G4域外=10失敗）。T9: 被覆17/17・残余外可視23個は既存族被覆。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/scripts/l3_dxe_core.py
    role: verifier
    note: "schema定義共有コア（DZ/TB1/TB2/G4の状態形・m式・定義域述語g4_ok・unclassified()）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/output/dxe-log.json
    role: log
    note: "機械ログ（10チェック全文、適合パラメータ全件、可視計数、反証記録）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/output/dxe-run1.log
    role: log
    note: "実行ログ1回目（dxe-run2.logとbyte-identical）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/output/dxe-run2.log
    role: log
    note: "実行ログ2回目。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/README.md
    role: manifest
    note: "キットREADME（THEOREM DX/Ds + 残余17状態の4 schemaセクション + 認識状態）。MANIFEST-sha256同梱。"
