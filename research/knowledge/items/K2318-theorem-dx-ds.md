id: K2318
title: "THEOREM（DX/Ds全称到達可能性）: 0846zキットが残課題としたR6残余schema DX(w,p,q)とDs(t)の全称証明。DX(w,p,q)(m)=[-(p+1),w-p-2]∪[w-2,w+q-2]∪[w+q+2,4m]（p≥2, w≥1, q≥0、対角線m=3q+w(p+2)+3、出版表記A=-(p+1), t=w+q-2ではm=3t-wA+9-2w）は文法(0,0),(0,1)^p,[(1,1),(1,2)^p]^(w-1),(1,1),(1,2),[(2,2),(2,3)]^qでW(m)から到達可能、全ステップ合法・inc≥4、inc=m²+G3(w-p-2)-G3(-p-2)+G3(w+q-2)-G3(w-3)-G3(w+q+1)。Ds(t)(m)=[-2,t-2]∪[t,t]∪[t+3,4m]（t≥0、m=3t+5、R6のt≥2を拡張しt=0,1も成立）は文法(0,0),(0,1),[(1,1),(1,2)]^t,(1,1)で到達可能、inc=m²+G3(t-2)-G3(t+2)+t²+5=対角線で6t²+26t+24。最終(1,2)と最後の(2,3)はqで場合分け（q≥1はm-free補題、q=0とρ=qは対角線補題でブロック消失）、組合せは完全。l3_dx.py 60チェック（補題14+seam 18+大域含意G0-G7/G0-G3+inc恒等式+census biconditional自然定義域5,016+36点0失敗+リプレイ122点+大規模リプレイm≤1,122が0 bad）、2回実行byte-identical"
kind: theorem
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, residual-census, census-reachability, closed-form-visibility, two-step-grammar, staircase-family, diagonal-seam]
aliases: [dx-ds-universal, theorem-dx, theorem-ds, l3-residual-schema]
relations:
  - type: extends
    target: K2316
    note: "0846zキットl3_resid.py R6の計算観察（DX 1,881有効/50可視、Ds 34/6、biconditional 0失敗）を全称定理に昇格。R6グリッド（w≤8, A≥-12）より自然定義域（p≥2, w≥1, q≥0, t≥0）は真に広く、そちらでbiconditionalを再実行（DX 5,016点・Ds 36点、0失敗）。被覆はR6と同じ34/67（DX 28+Ds 6、非交差検証済み）でL3合計被覆140/173、残33=16 sporadic (m≤4)+17未分類（11 Type A+6 Type B、DX/Ds非適合はE≠4・幅不一致・TypeBで確認済み）。"
  - type: extends
    target: K2317
    note: "証明機構はSTKと同一テンプレ（pair_push_family.pyのMP/Dom/Oracle/corner substitution、seamは多項式等式、大域含意はカウンタシフトで非負直交域へ。ペア相のシフトρ:=q-ρ'とρ:=q-1-ρ'は空きmスロット流用=STK慣例）。DXのseed/cycle相はSTK(a,k)のB_c/C_c/mid形式と同型、ペア相(2,2)/(2,3)はF2族のそれ。"
  - type: extends
    target: K2310
    note: "Theorem VISの消費: 全ステップinc≥4（最小はDX/P22とDs/F11でちょうど4、他は6以上）→r=inc→可視メンバーはcap 20mでちゕど{inc≤20m}。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/scripts/l3_dx.py
    role: verifier
    note: "主証明スクリプト（60チェック、2回実行byte-identical）。T1: 補題14個の有効性・apply厳密性・inc≥4。T1b: 組立seam 18本（多項式等式、ループseamはs:=s+1、対角線seamはm代入）。T2: 大域含意DX/G0-G7・Ds/G0-G3。T3: Faulhaber inc恒等式（両出版形が同一多項式、Ds対角線閉形式6t²+26t+24）。T5: census biconditional自然定義域。T6: 被覆34/67・非交差。T4: リプレイ122点。T7: census窓外大規模リプレイ（m≤1,122）0 bad。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/scripts/q20_extract.py
    role: verifier
    note: "出版pin（sha256 de8329e2...、0846zキットとbyte-exact）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/scripts/pair_push_family.py
    role: verifier
    note: "出版pin（sha256 f2cee9c7...、0846zキットとbyte-exact）。MP/Dom/Oracle/sym_apply_poly/subst_state機構を使用。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/scripts/anchor_ladders.py
    role: verifier
    note: "出版pin（sha256 1ade95ab...、0846zキットとbyte-exact）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/scripts/family_visibility.py
    role: verifier
    note: "出版pin（sha256 7dd6ffac...、0846zキットとbyte-exact）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/scripts/l3_cover.py
    role: verifier
    note: "出版pin（sha256 b007d23e...、0846zキットとbyte-exact）。MHI/valid_stateをl3_dx.pyが使用。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/scripts/l3_stk.py
    role: verifier
    note: "出版pin（sha256 b963b526...、0846zキットとbyte-exact）。l3_resid.py経由でstk_state/stk_grammarをl3_dx.pyが使用。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/scripts/l3_resid.py
    role: verifier
    note: "出版pin（sha256 c09e250a...、0846zキットとbyte-exact）。build_leftover/fam_members_all（67未被覆状態）をl3_dx.pyのT6が使用。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/output/dx-log.json
    role: log
    note: "機械ログ（60チェック全文、可視メンバー計数DX 50+Ds 8、被覆28+6、by_w内訳{1:12,2:8,3:6,4:2}）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/output/dx-run1.log
    role: log
    note: "実行ログ1回目（dx-run2.logとbyte-identical）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/output/dx-run2.log
    role: log
    note: "実行ログ2回目。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214/README.md
    role: manifest
    note: "キットREADME（定理2本・中間形式B_c/C_c/mid/G_ρ/E_c・証明構造・機械チェック・再現手順・認識状態）。MANIFEST-sha256同梱。"
