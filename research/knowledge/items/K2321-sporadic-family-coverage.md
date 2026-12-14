id: K2321
title: "命題・計算結果（sporadic解体）: 残余67状態のうちm≤4の16「sporadic」状態は sporadic ではない。2状態はTB2の小mメンバー（K2320）で、13状態は8つの新無限文法族 **G1(k)=(0,0),(1,2)^k**（k≥1、m=k+2、状態 (-1,k-1)∪[m,4m-k]∪[4m-k+2,4m+1]）、**G2(k)=(0,1),(1,2)^k**（k≥0、m=k+1、(-1,k-1)∪[m+1,3m]∪[3m+2,4m+1]）、**H(a,m)=(1,1)^a**（a≥1、2a≤3m-1、[0,m+a-1]∪[m+a+1,4m-a]∪[4m-a+2,4m+1]）、**J(a,c,m)=(1,1)^a,(1,2)^(ac)**（a,c≥1、3m≥ac+2a+1、[0,m+ac+a-1]∪[m+ac+a+1,4m-a]∪[4m+2+c-a,4m+1+c]）、**JP(a,m)=(1,1)^a,(1,2)**（2a=3m-1、m奇数≥3、[0,m+a]∪[4m-a+2,4m]∪{4m+2}）、**KT(a,m)=(1,1)^a,(1,2),(1,3)**（2a=3m-2、m偶数≥2、[0,m+a+1]∪[4m-a+2,4m]∪{4m+3}）、**M(p,m)=(0,1)^p**（m≤p≤5m-3、{-p}∪[2,5m-p-1]∪[5m-p+1,4m+1]）、**N(m)=(0,0),(0,1),(1,2)^(m-2)**（m偶数≥4、(-2,m/2-3)∪[m/2+1,7m/2]∪[7m/2+2,4m+1]）のメンバー（第9の族 **L(a)=(0,1),(1,1)^a**（a≥1、m=2a+1、(-1,a-1)∪[a+2,4m-1]∪{4m+1}）の可視メンバーは67外で、ladder等に分類済み）。広グリッドreplay 39696/39696（状態式+精確inc、0 bad）、census biconditional（自然定義域、m≤110、cap 20m）52510メンバー・可視576・0失敗。被覆: S1=M(2,1)、S3=G2(0)@1〔兼M(1,1)〕、S4=H(1,1)、S5=G2(1)@2、S6=H(2,2)、S7=KT(2,2)、S8=G1(1)@3〔兼L(1)@3〕、S9=H(4,3)、S10=J(2,1,3)、S11=JP(4,3)、S12=N(4)、S13=G1(2)@4、S14=H(5,4)。残る1状態 **S2={-1},{1},[4,5]@m=1 はL文法の孤立退化witness**（(0,1),(1,1) のm=1スライスはこの可視状態ちょうど1つ、a≥2スライスは(1,1)自己衝突で消滅、off-diagonal走査でも他に一様拡張なし、open micro-task——到達はK2329の明示2ステップトレース W(1) --(0,1)--> (-1),(2,3),(5) --(1,1)--> S2 で検証済み〔2026-12-14更新〕）。**67の全会計確定（全分散・全文法witness付き）**: 67 = 34（DX/Ds、K2318）+ 17（DZ1 4 + TB1* 4 + TB2 2 + MASTER 7、再検証済み）+ 2（TB2小m）+ 14（13族メンバー + 1退化）。構造注記: H/Jの可視メンバーはほぼladder点（H 328/332、J 218/219）でK2313 ladderへの新文法witness、Mの対角線p=mはTB1* w=2 seed sliceと一致し2パラメータ域 m≤p≤5m-3 への拡大、G1/G2/JP/KT/Nはcap限界族（可視 2/2/1/1/1、メンバーのほぼ全てがinc>20m、だから小m sporadicとしてのみ浮上）、off-domain監査でも未会計の可視状態は0。l3_spor.py 6チェック、2回実行byte-identical"
kind: proposition
status: computed
date: 2026-12-14
topics: [s0-parabola-moment-curve, residual-census, census-reachability, grammar-family, sporadic, accounting, ladder-witness, cap-marginal]
aliases: [sporadic-families, g1-g2-families, jp-kt-boundary-families, s2-degenerate-witness, residue67-final-accounting]
relations:
  - type: extends
    target: K2316
    note: "K2316 R1のm≤4 sporadic 16状態の全被覆が確定し、R1のsporadic/51分割は 2(TB2小m)+14(13族+1退化) に細分化された。67の会計は 34 DX/Ds + 17 + 2 + 14 で完結（T5、全分散、全文法replay witness付き）。"
  - type: extends
    target: K2320
    note: "TB2の小mメンバー2状態（B=0@m=2、B=1@m=4）の正体が確定し、TB2の67内被覆は合計4状態（B∈{0,1,2,3}）と判明（B=2,3は17会計側）。T5bで17の内訳 DZ1 4 + TB1* 4 + TB2 2 + MASTER 7 を再検証。"
  - type: extends
    target: K2313
    note: "H(a,m) と J(a,c,m) の可視メンバーはほぼladder点（H: 332可視中328、J: 219可視中218）で、K2313 ladder族に対する新たな文法witnessを与える。"
  - type: extends
    target: K2329
    note: "本項のT5会計分割（34+17+2+14・17内訳 DZ1 4+TB1* 4+TB2 2+MASTER 7）がK2329のmax-flow feasibilityで66/66・全バケットquota厳密充足と機械監査され、残るS2の明示2ステップトレースが追加された。9族の到達可能性は全て証明済みへ昇格（G1/G2/H/JP/KT/L/M: K2322、J/N: K2324、TB2: K2325、TB1*: K2326、DZ q=1: K2327、MASTER: K2323、DZ q=0: K2328）〔2026-12-14追記〕。"
  - type: extends
    target: K2318
    note: "DX/Dsの67内被覆34状態を再確認（T5、dx/dsメンバー58可視中34）。H/J/Mの記号証明は1〜2変数でK2318のpair-push lemmaから直接移植可能と判断（次課題→完了: G1/G2/H/JP/KT/L/M はK2322、J/N はK2324で全称証明済み〔2026-12-14更新〕）。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-sporadic-families-1020z-20261214/scripts/l3_spor.py
    role: verifier
    note: "主検証スクリプト（6チェック、2回実行byte-identical、約25秒）。T1: 9族広グリッドreplay 39696/39696（状態式+精確inc）。T2: census biconditional 52510メンバー可視576、0失敗。T3: 可視メンバー分類（residue67/covered106/ladder/P_vis/classified、R3-other 0）。T4: sporadic 16/16被覆。T5: 67会計（17+2+34+14分散）+ T5b 17内訳再検証。T6: off-domain監査（未会計可視0）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-sporadic-families-1020z-20261214/output/spor-log.json
    role: log
    note: "機械ログ（全チェックの計数・失敗数・分類ヒストグラム・residue67メンバー一覧）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-sporadic-families-1020z-20261214/output/spor-run1.log
    role: log
    note: "実行ログ1回目（spor-run2.logとbyte-identical）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-sporadic-families-1020z-20261214/output/spor-run2.log
    role: log
    note: "実行ログ2回目。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-sporadic-families-1020z-20261214/README.md
    role: manifest
    note: "キットREADME（9族の定義・被覆・会計・構造注記・チェック結果・認識状態）。MANIFEST-sha256同梱。"
