---
id: K3579
title: "D8-SLICE LAW (行σ-8の超過位置: all-onesはσ=6 k=1→1・σ=7 k=3→0・σ偶(>=8) k=1,5→1・k=9→2・σ奇(>=9) k=3,7→0、1-free単一[m]はm<=9清浄・m>=10はk≢σでk<=m-9 flip、μ>=5統一窓T=u-4/u-5・終端2、one-3統一窓B=u-4/u-5（k≡σ側）、[m,1]階段d=8断片k≡σ・k<=m-7 flip、[m,1,1]/[m,1^3]/[m,1^4]類似窓、Lp系[a,2^j]/[a,b,2^j]/[..,c,2^j]窓、[R,2,1]/[R,3,1]/[R,1^r]窓+終端2、k0→2規則群、r>=5混合σ=0 k1→2・[3,1^r] k1→0、[3^j]/[3^j,2^n2]/[2^j]/[2^j,1^r]/[4^f,...]固有census-fit表) + D8-REDUCTION (定理) + D7含意電池 (有限step-rewrite: {D6,D5,D8,OFF0-D8}⟹D7) + D8がD7/D6主張のobstruction精密化であることの確定 (V4) + OOS劣化プローブ: s=25..26で失敗尾0.026-0.08%・[3^7,2,2]@25がD6(k=4)/D7(k=3)/D8(k=2)の3法則連続オフセットで共通失敗点"
kind: theorem
status: machine-verified
topics: [grundy, residual-games]
aliases:
  - "D8-SLICE LAW + D8-REDUCTION + D7-IMPLICATION + OBSTRUCTION-REFINEMENT (2026-12-27 2140z fast lane): kappa=1 residual game H(pi;X;rho), sigma=sum(X), r=#1s, Y=X∖1, mu=min(Y), base=sigma%2, flip=(sigma+1)%2, k0=(sigma even?1:2). D8-SLICE LAW (conjecture, machine-verified): row rho=sigma-8 beyond-sum positions H(sigma+k;X;sigma-8) = base EXCEPT the rule set in claims_d8.js: (i) all-ones defects (sigma=6 k=1->1, sigma=7 k=3->0, sigma even >=8 k=1,5->1 up to s-3 and k=9->2, sigma odd >=9 k=3,7->0 up to s-2); (ii) 1-free single [m]: m<=9 clean, m>=10 flip at k not congruent sigma up to m-9; (iii) unified mu>=5 window T=u-4 (u not congruent sigma) / u-5, flip at k not congruent sigma up to T, terminal k=T -> 2 iff u not congruent sigma; (iv) unified one-3 window B=u-4/u-5 flip at k CONGRUENT sigma (mirror of D7's one-3 rule which fires on the opposite parity), exacts [4,4,3] k≡σ k<=3 and [4,4,4,3] k6,8->2; (v) [m,1] staircase d=8 fragment: m<=7 clean, m>=8 flip at k≡σ k<=m-7 (stairClaim consistency machine-checked); (vi) [m,1,1] k!≡σ k<=m-5 flip; [m,1^3] k≡σ k<=m-5 flip; [m,1^4] k!≡σ k<=m-5 -> 2 ([3,1^4]@7 k1->0 exact); (vii) Lp windows [a,2^j] k≡σ k<=a-6, [a,b,2^j]/[..,c,2^j] arithmetic windows with terminal-2 rules, mixed [a,3,2]/[a,b,3,2]/[a,4,3,2] windows; (viii) [R,2,1]/[R,3,1] three-regime windows with terminal-2, [R,1^r] pure windows, k0->2 rules for [R,3^j,2^n2] families, sigma=0 k1->2 mixed rule r>=5, [3,1^r] r>=5 k1->0 + sigma=0 k3->2; (ix) census-fit exact tables (NO generalization claimed): [3^j] j=3..8, [3^j,2^n2] j/n2 grid, [2^j] j>=4 (j=5..7 k=3j-11->1, j=8 k13->2), [2^j,1^r] r-regime, [4^f,2^n2], [4^f,3^j,2^n2], [a,3^j] a<=9 17-rule block / a>=10 T=2..3, [a,b,3^j] two regimes, [a,b,c,3^j] Tq=3+σ (c∈{5,6} σ=0 -> 5), [R,3^j,...,1^r] entries, isolated quirks ([6,4,3^4]@22 k1 only, [5,4,4,3^3]@22 k1 only, [5,5,3^4]@20 k1 only, [4,4,4,4,3,3] k1, [5,4,4,4,3,3] k2, [4,3,3,2,2] k0, [4,3,2] k1->0, [4,3,2,2] {k2,k4}, [4,2,2,1] k2, [4,4,1] k1->0, [4,4,4,1] k4,6->2, [4,2,1] clean, a=5 regime specials). VERIFIED ENVELOPE: in-sample s=1..18 k=1..30 all 1596 families 47,880 pts + OOS s=19..23 k=1..24 (4166 fams) 99,984 pts + s=24 k=1..20 (1575 fams) 31,500 pts = 179,364 unique points bad 0 (the 417,028 census line count included duplicate lines from concatenated extraction runs with consistent values). D8-REDUCTION (theorem, V2 8,112 steps bad 0): d8 = mex{ H(s-1+k,Y,s-8) A-children = D7 points of children at offset k, H(s-1+k,X∖1,s-7) B = D6 point of Z at offset k, 1⊕H(s+k-1,X,s-9) C = d9-offset point (s>=9) } — the D8 slice closes over the D7/D6 child slices plus the d9-offset C-term. D7-IMPLICATION (V3, finite step-rewrite, 8,112 steps 0 mismatches vs claim AND engine): the published D7 law (K3573 v4.2) is rebuilt exactly from CLAIMS {D6, D5, D8, OFF0-D8} only, no engine values — {D6,D5,D8,OFF0-D8} jointly imply D7 on s=1..14 k=1..16. OBSTRUCTION REFINEMENT (V4, 8,112 steps 0/0): the D8 claim rebuilt from {D7,D6 claims} + ENGINE d9 values matches the D8 claim and engine exactly — the D8 law IS the obstruction refinement of the published D7/D6 laws (A/B children are D7/D6 slice points, C-child is the d9-offset point). STAIRCASE EXTENSION (V5): [m,1] stairClaim verified d=1..12 (d=12 beyond the d7 kit's d<=11, m=12..14) + d8claim ≡ stairClaim(m,8,k). TAMPER: 8 perturbations all detected (flip-base 5638, all-ones 19, [m] stair 9, threshold m-10 5, [m,1] stair 12, [3,1^r] 7, [a,3^j] block 1, [4^f,3^j,1^4] 2). TOTAL BATTERY 223,884 checks bad 0. OOS DEGRADATION PROBES (beyond census, k=1..8 all families, engine-direct, REPORTED AS RESULTS): s=25 12/15,664 failures (0.077%), s=26 5/19,488 (0.026%), concentrated in 3-rich families ([3^7,2,2] k2, [3^8,2] k1, [3^8,1,1] k1, [3^6,2^4] k1, [4,3^7] k4, [4^4,3^3] k2, [11,5,3^3] k4, [10,6,3^3] k4, [7,7,7,2,2] k4,6, ...); comparison probes: D7 law s=25 1/15,664, D6 law s=25 1/15,664, D6/D7 s=26 0 each — CROSS-LAW FINDING: [3^7,2,2]@25 deviates from ALL THREE census-fit laws at consecutive offsets (D6 k=4, D7 k=3, D8 k=2), the D6/D8-side analogue of the K3575 D7 falsification; the law's claimed domain is s<=24, probes bound extrapolation quality (>=99.92% at k<=8) and locate where census-fit tables stop generalizing. INDEPENDENT PYTHON XCHECK (xcheck_d8.py, raw-recursion H, separate code path): Python port of the law machine-verified EQUIVALENT to claims_d8.js on all 179,364 envelope points (0 mismatches), batteries Y1 s=1..12 k=1..12 (3,252), Y2 OOS s=19..21 k=1..6 (11,454), Y3 D8-REDUCTION PyH (1,380), Y4 staircase d=1..12 + consistency (1,716), Y5 quirk spot audit (204) = 18,006 checks bad 0. EPISTEMIC: the law is a CONJECTURE (finite verification on s<=24); census-fit table rows are engine-exact entries inside the envelope only; 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is the chain owner's exclusive right"
relations:
  - type: extends
    target: K3573
    note: D7-SLICE LAW の C子スライス(D8点)の法則化。V3 で D8主張+下位スライス主張から D7主張が claim-only で再構成され、V4 で D8主張が D7/D6主張の obstruction 精密化と確定
  - type: related
    target: K3575
    note: 並走レーンの D7 OOS拡張。[3^7,2,2]@25 の3法則共通失敗点(D6 k=4/D7 k=3/D8 k=2)は K3575 の [3^j,2^2] j-4行反証の D6/D8 側類推。本キットの claims_d7.js は K3573 v4.2 blob(検証域 s<=24 内で v7 と視覚的等価)
  - type: related
    target: K3513
    note: engine pin (sha256 865b2f71...)。本キットの engine.js は d1..d7 キットと同一 blob
artifacts:
  - path: research/experiments/d8-slice-2140z-20261227/engine.js
    role: code
    note: K3513 pin engine (sha256 865b2f71...)
  - path: research/experiments/d8-slice-2140z-20261227/claims_d8.js
    role: code
    note: D8-SLICE LAW 主張実装 (see MANIFEST-sha256)
  - path: research/experiments/d8-slice-2140z-20261227/claims_d6.js
    role: code
    note: K3563 kit blob (sha256 dce94add...)
  - path: research/experiments/d8-slice-2140z-20261227/claims_d7.js
    role: code
    note: K3573 kit blob (sha256 e43eee7e...)
  - path: research/experiments/d8-slice-2140z-20261227/verify_d8.js
    role: verifier
    note: 主検証器 X0/V0*/V0ox/V0od7/V2/V3/V4/V5/V6・223,884チェック bad 0・TAMPER 8種全検出・fail-closed・決定的
  - path: research/experiments/d8-slice-2140z-20261227/check_d8.js
    role: verifier
    note: engine-direct チェッカー(グループ化不一致レポート・sLo/sHi/KMAX引数)
  - path: research/experiments/d8-slice-2140z-20261227/d8claim_py.py
    role: code
    note: 法則の Python 機械検証移植(全 179,364 点で JS と 0 不一致)
  - path: research/experiments/d8-slice-2140z-20261227/xcheck_d8.py
    role: verifier
    note: 独立 Python クロスチェック電池 Y1..Y5・18,006チェック bad 0
  - path: research/experiments/d8-slice-2140z-20261227/report.md
    role: report
    note: 法則記述・構造則/census-fit表の正直な分割・電池結果・OOS劣化プローブ・quirk一覧
  - path: research/experiments/d8-slice-2140z-20261227/output/audit.json
    role: data
    note: verify_d8.js 全電池監査(フェーズ別・OOSプローブ失敗18点は情報として記録)
  - path: research/experiments/d8-slice-2140z-20261227/output/xcheck.txt
    role: data
    note: xcheck_d8.py 出力
  - path: research/experiments/d8-slice-2140z-20261227/MANIFEST-sha256
    role: data
    note: 全キットファイルの sha256