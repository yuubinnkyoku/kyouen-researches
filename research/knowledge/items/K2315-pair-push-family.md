---
id: K2315
title: "THEOREM（ペアプッシュ族P(r,d)）: 0610z調査のU/V 11ラインは単一2パラメータ族の切片と判明し全称証明。P(r,d)(m)=[-d,r-d]∪[r+1,m-1-(r+1)d]∪[m-(r+1)d+1,4m]（r,d≥1、m≥r+2+(r+1)d）。文法: entry (0,0),(1,1)→P(1,1)=T_1（m≥5）、r-loop (1,1): P(r',1)→P(r'+1,1)（m≥2r'+5）、d-loop (0,1),(1,2)^r: P(r,d')→P(r,d'+1)（m≥2r+3+(r+1)d）、計(r+1)dステップで全中間状態は有効。元素勘定: W第1ブロックの0..rのr+1個を各々d下に、上位(r+1)d個を各々1上に押す。inc=(r+1)d(2m-r(d+1))（3変数Faulhaber恒等式、norm差と厳密一致）。全ステップinc≥4（単調）→VIS（K2310）でr=inc、可視はcap c·mでちょうど{inc≤c·m}、cap-20mで全ライン可視⟺2(r+1)d≤20、それ以外は窓m≤r(r+1)d(d+1)/(2(r+1)d-20)。証明法: 出版sym_applyの多変数多項式端点(m,r,d,s)上への逐語ミラー+コーナー代入オラクル（比較多項式はmについて線形→m=下界Bで代入し、変数シフト鎖で非負orthantへ写像し係数展開を厳密判定、不定はProofFailで即中断、この族では全比較が確定）。対応: P(r,1)=T_r（K2298 T_t族のd=1列、状態・inc形式とも厳密一致）、11ラインはU1=P(1,2),U2=P(1,3),U3=P(2,2),U4=P(1,4),U5=P(3,2),U6=P(2,3),U7=P(1,5),U8=P(4,2),V1=P(5,2),V2=P(3,3),V3=P(2,4)（調査の2部分族=r=1列とd=2行、V2/V3は内部点、inc形式・窓も全一致）、**新規窓付きスライス(1,6)[15,21],(4,3)[21,24],(6,2)[22,31],(7,2)[25,28]の25状態**（閉形式で予言しcensusで確認）。[1,110] cap-20mでR3=2,529・K2313 3ブロックラダー被覆1,473・未被覆1,056（0610zエラータムと完全一致）、P可視1,964状態（うちT列1,081、未被覆側883=11ライン858+新規25）、PとK2313ラダー点は互いに素、Pに一致する出版族はT_tのみ。残り173状態（エラータムの198−25、うちm<12の49個はエラータムと同一集合で全てPの外）、canon depth 1..17、top canon 3-prefix (0,0),(0,1),(0,1)が101状態(58%)→3ブロック側L3族化の直接入力"
kind: theorem
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, residual-census, ladder-families, census-reachability, closed-form-visibility, windowed-visibility, pair-push-family, multivariate-symbolic-proof]
aliases: [pair-push-family, theorem-pp, P-r-d-family]
relations:
  - type: generalizes
    target: K2298
    note: "T_t族（Theorem T）はP(r,d)のd=1列P(r,1)=T_rに他ならない。状態形式・inc形式2(t+1)(m-t)とも厳密一致（t=1..12でテンプレート照合、classify(P(r,1))==T_tをサンプル点で確認）。本定理はT列をrとdの2方向へ一斉に拡張し、inc閉形式(r+1)d(2m-r(d+1))はd=1でT列の式に縮退。"
  - type: extends
    target: K2310
    note: "Theorem VISの消費: 全5補題の各ステップinc≥4を記号証明（entry 2m,2m-4 / R1 2m-4r-4 / d-loop 2m-2rd',2m-2rd'-4s）→r=inc→可視メンバーはcap c·mでちょうど{inc≤c·m}。T5: [1,110]の14,492個の(r,d,m)点でcensus所属⟺inc≤20m・BFS inc==閉形式が0不一致。窓閉形式（全ライン可視⟺2(r+1)d≤20、それ以外m≤r(r+1)d(d+1)/(2(r+1)d-20)）はK2314のB_k/E_3窓付き族の3ブロック対応物。"
  - type: related
    target: K2313
    note: "0610zエラータム調査（未被覆R3 1,056中858を覆う11アフィン3ブロックライン、次回セッションの定理目標）の完全解決: 11ラインは全てP(r,d)の切片（U1=P(1,2)..V3=P(2,4)、2つの部分族はr=1列とd=2行、V2/V3は内部点）。T6でR3=2,529・ラダー被覆1,473・未被覆1,056を再計算しエラータムと完全一致、P可視883（11ライン858+新規スライス25）で残りは173（エラータムの198−25、m<12の49個は同一集合）。PとK2313 3ブロックラダー点は互いに素（T6で主張・検証）。"
  - type: related
    target: K2314
    note: "4ブロック側の窓付き可視族B_k（k=6..10）・E_3と対をなす3ブロック側の窓付き構造: P(r,d)は2(r+1)d>20で窓付き（cap傾き20を超えるinc傾き）、閉形式m≤r(r+1)d(d+1)/(2(r+1)d-20)。新規4スライス(1,6),(4,3),(6,2),(7,2)は3ブロックcensusでの初記録。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-pair-push-family-0615z-20261214/scripts/pair_push_family.py
    role: verifier
    note: "検証キット本体（148,411チェック、2回実行byte-identical、約1秒）。T1: 出版sym_applyの多変数多項式端点(m,r,d,s)ミラー+コーナー代入オラクルで5補題（entry/R1/D_first/D_mid/D_last）を全称証明、不定比較はProofFailで即中断。T2: Faulhaber norm恒等式+望遠鏡（2変数・3変数多項式恒等式）。T3b: T列対応。T4: 具体リプレイ965点（domain≤110全(r,d)×m∈[dom,dom+2]+窓超過36点、全中間有効・ステップinc形式一致）。T5: census biconditional 14,492点0不一致。T6: R3被覆+11ライン検証+新規スライス。T7: leftover分析。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-pair-push-family-0615z-20261214/scripts/q20_extract.py
    role: verifier
    note: "出版pin（sha256 de8329e2...、K2306 XRキットMANIFESTとbyte-exact）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-pair-push-family-0615z-20261214/scripts/family_visibility.py
    role: verifier
    note: "出版pin（sha256 7dd6ffac...、K2310 VISキットとbyte-exact）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-pair-push-family-0615z-20261214/scripts/anchor_ladders.py
    role: verifier
    note: "出版pin（sha256 1ade95ab...、K2313アンカーラダーキットとbyte-exact）。3ブロックラダー点（TL/BJ/BJp）のdom/st/inc関数とclassifyをT6/T3bで使用。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-pair-push-family-0615z-20261214/output/pair-push-log.json
    role: log
    note: "機械ログ（全note・補題ごとのdomain/grammar/inc形式・survey11行別集計・新規スライス・被覆数値・leftover分析）。2回実行byte-identical。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-pair-push-family-0615z-20261214/README.md
    role: manifest
    note: "キットREADME（定理・文法・証明法・対応・被覆・機械チェックT1-T7・再現手順・認識状態）。MANIFEST-sha256同梱。"
