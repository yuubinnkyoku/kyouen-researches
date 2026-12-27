---
id: K3563
title: "D6-SLICE LAW (行σ-6の超過位置: all-onesはσ=5 k=1→0・σ=6 k=3→1・σ奇(>=7) k=1,5→0・σ偶(>=8) k=3→1・k=7→2、1-free単一[m]はm<=7清浄・m>=8はk≢σでk<=m-7 flip、1-free μ>=3はk≢σでk<=B flip（B=μ≡σ?μ-3:μ-4・μ≡σは終端k=B→2）、[3^j]は固有例外表（OOSでj=7@21 k=1→0・j=8@24 k=5→2を拡張）、all-2s [2^j]・R=[a]/[a,b]/|R|>=3のn2別・r=1/r=2/r>=3行、|R|>=3統一則: r0 n2=1はk≡σ・k<=mR-3 flip・r0 n2=2はC-cap（C=min(σ-13, mRを超えない最大のk≢σ)）・r1 n2=1はk≢σ・k<mR値2・r2 n2=0はk≢σ・k<=mY-1偏差+終端mY≡σ値2、r=1単一Y [m,1]はk≡σ・k<=m-5 flip（階段d=6断片）) + OFF0-D7補題 (d=7境界点H(σ;X;σ-7)全族値) + D6-REDUCTION (定理) + D5含意電池 (有限step-rewrite: {D4,D3,D6,OFF0(d6)}⟹D5・d<=5タワー崩壊確定)・d<=6タワーの残障害がd=7スライスに精密化"
kind: theorem
status: machine-verified
topics: [grundy, residual-games]
aliases:
  - "D6-SLICE LAW + OFF0-D7 + D6-REDUCTION + D5-IMPLICATION (2026-12-27 1714z fast lane): kappa=1 residual game H(pi;X;rho), sigma=sum(X), mu=min(X), r=#1s, Y=X∖1, R=Y∖2, n2=#2s in Y, mR=min(R), mY=min(Y), base=sigma%2, flip=(sigma+1)%2. D6-SLICE LAW (conjecture, machine-verified s=1..18 all 1596 families k=1..30 = 47,880 pts bad 0, PLUS OUT-OF-SAMPLE s=19..24 = 131,484 pts 5741 families bad 0): row rho=sigma-6 beyond-sum positions H(sigma+k;X;sigma-6) = base EXCEPT (i) sigma<=4 constant; (ii) all-ones: sigma=5 k=1->0, sigma=6 k=3->1, sigma odd >=7 k=1,5->0, sigma even >=8 k=3->1 and k=7->2; (iii) 1-free single [m]: m<=7 clean, m>=8 flip at k not congruent sigma up to m-7; (iv) 1-free mu>=3 non-[3^j]: flip at k not congruent sigma up to B = mu-3 if mu congruent sigma (terminal k=B -> 2) else mu-4; [3^j] carries its own exception table j=3@9 k1,3->0 / j=4@12 k5,7->2 / j=5@15 k1->0 / j=7@21 k1->0 (OOS) / j=8@24 k5->2 (OOS) / j=6 clean, and [q^j] q>=4 are NOT exceptions (probe-confirmed beyond census); (v) all-2s [2^j]: j<=3 clean, k=1->2, j=4 k=3->1, j=5 k=6->1, j=6 k=9->2, j>=7 only k=1; (vi) remaining r0/r1/r2/r>=3 class rules exactly as tabulated in report.md (R=[a] and [a,b] by n2; r1 single Y [m,1] m>=6 flip k congruent sigma up to m-5 = staircase d=6 fragment; r2 single [m,1,1] m>=6 flip k not congruent sigma up to m-4 with terminal k=m-3->2). FOUR OOS UNIFICATIONS (core of this item): r0 |R|>=3 n2=1 flip at k congruent sigma up to mR-3 (mR>=4, mR=3 clean; [7,6,6,2]@21 k=3->0 exposed the mR=6 deviation); r0 |R|>=3 n2=2 value 2 at k not congruent sigma up to C = min(sigma-13, largest k<=mR with k not congruent sigma), all-equal [q^j] j>=4 separate C = max(j-3, 2q-5) (valid within the verified range s<=24; REFUTED beyond census and superseded by the unified formula + single exception [3^4,2,2]@16 C=1, see K3564); this merges the old |R|=3 and |R|>=4 formulas broken by [6,5,5,2,2]@20 C=5 and [5,4,4,4,2,2]@21 C=4; r1 |R|>=3 n2=1 value 2 at k not congruent sigma with k<mR (absorbs the old sigma-parity branches AND the [3^j,2,1] exceptions j=4,5, exposed by [6,5,5,2,1]@19 k=4->2); r2 |R|>=3 n2=0 deviation at k not congruent sigma up to mY-1, terminal k=mY-1 -> 2 iff mY congruent sigma else flip (collapses the old mY=3/4/>=5 x parity 6-branch split, fixed by OOS [6,6,6,1,1]@20, [7,6,6,1,1]@21, [7,7,7,1,1]@23). [3^j] exception chain extended by OOS: r0 j=7@21 k=1->0 and j=8@24 k=5->2; r1 [3^7,1]@22 k=3->2; n2=1 [3^7,2]@23 k=4->2; [3^9]@27 k=1->0 and [3^9,2]@29 k=4->2 follow the odd-j pattern by probe (claims explicitly encode the verified range). OFF0-D7 LEMMA (conjecture, s=1..18 + OOS s=19..24 bad 0): H(sigma;X;sigma-7) full classification as tabulated in report.md (all-ones sigma<=3 sigma%2 else 0; 1-free single sigma even >=8 -> 1; 1-free mu>=3 / mu=2 / r=1 / r=2 / r>=3 rows). D6-REDUCTION (THEOREM, coordinate classification, V2 8,112 pts bad 0): d6 = mex{ d5(A-child,k), d4(X∖1,k), 1 XOR (D7(X,k-1) / off0_d7 (k=1)) }. D5-IMPLICATION (finite step-rewrite battery, NOT yet a hand proof: V3 s=1..14 k=1..16, 8,112 steps, D5 claim = mex{D4 claims, D3 claims, 1 XOR (D6 claim(k-1) | off0 d6 claim)} with 0 mismatches vs claim AND engine): IF {D4 law (K3549), D3 law (K3548), D6 law, OFF0(d=6)} hold THEN D5 law (K3557) holds; combined with K3557 published implications this yields {D6 law, OFF0(d=2..6)} => {D1, D2, D3, D4, D5} (d<=5 tower collapse; the D5-implication link is machine-verified over the battery range, the other links as published). OBSTRUCTION (V4: 8,112 steps 0 mismatches): D6 claim exactly rebuilt from {D5 claims, D4 claims, OFF0(d7) claim} + ENGINE d7 values, so the single remaining rung for the d<=6 tower is the d=7 slice (OFF0(d7) now lawed here; missing piece = D7-SLICE LAW at k>=1). Staircase extended: K3548 [m,1] conjecture verified through d=10 (m=2..14, k=1..16, bad 0), d=6 fragment = D6 r=1 single-Y rule. OOS UNIFICATION SUMMARY: four class rules were only discoverable out-of-sample and retroactively simplify the in-sample law. METHODOLOGY: the [6,4,4,3,2,2]@21 exception was an eyeball misread of a dense dump (single-family probe showed C=2, unified rule correct); recorded as a lesson: only checker mismatch output and auto-s probe output are trustworthy. OPEN ANOMALY (RESOLVED in K3564): the [3^j,2,2] 'C oscillation' is not an oscillation but sigma-parity via L(mR=3) (j>=5: j odd -> C=2, j even -> C=3, confirmed through j=11); the all-equal special formula max(j-3, 2q-5) is refuted beyond census (17 of 25 measured all-equal families j>=4, s<=40) and superseded by the unified C=min(sigma-13, L(mR)) with the single exception [3^4,2,2]@16 (C=1). MACHINE (verify_d6.js, deterministic, fail-closed, self-contained engine-direct, per-phase child processes to bound the engine memo heap): X0 1,248 / V0 47,880 / V0x 131,484 (out-of-sample) / V1 11,172 / V1x 11,482 / V2 8,112 / V3+V4 8,112 steps each x2 checks / V5 2,288 / TAMPER 7 variants all detected; total 246,120 checks bad 0; audit byte-identical sha256 199d4c5e...; independent Python xcheck_d6.py (raw recursion from the game definition, D6/OFF0-D7 claims re-implemented from the report statement, D3/D4/D5/OFF0-D6 reused from K3557 artifacts): 8,076 checks bad 0 (Y1 3,252 / Y2 1,596 / Y3 1,380 / Y4 1,380 / Y5 208 x2 / Y6 48+4), byte-identical sha256 6931888c... 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is the chain owner's exclusive right"
relations:
  - type: extends
    target: K3557
    note: K3557 が残した d<=5 タワーの唯一の残ラング「d=6 スライス（超過 k>=1）」を法則化し、D5含意電池で K3557 の D5 主張を {D4,D3,D6,OFF0(d6)} から再構成。残障害は d=7 に前進
  - type: related
    target: K3549
    note: D4 主張が D5含意の供給源（A子の評価）
  - type: related
    target: K3548
    note: D3 主張が D5含意の供給源（B子の評価）。[m,1] 階段予想を d=10 まで拡張検証し、d=6 断片が D6 r=1 単一Y 則と一致
  - type: related
    target: K3513
    note: engine pin (sha256 865b2f71...)・階段の整合検証
  - type: related
    target: K3509
    note: all-ones 族の D6 全値は CF (proved・全称) のインスタンス
  - type: related
    target: K3564
    note: 本項が記録した [3^j,2,2] C 振動異常を解決（振動ではなくσ偶奇・all-eq 式の反証と統一式+単族例外への収束）
artifacts:
  - path: research/experiments/d6-slice-1714z-20261227/engine.js
    role: code
    note: K3513 pin engine (sha256 865b2f71...)
  - path: research/experiments/d6-slice-1714z-20261227/claims_d6.js
    role: code
    note: D6 law + OFF0-D7 主張実装 v4 (sha256 dce94add...)
  - path: research/experiments/d6-slice-1714z-20261227/verify_d6.js
    role: verifier
    note: 主検証器 (X0/V0/V0x/V1/V1x/V2..V5・TAMPER 7種・fail-closed・決定的・フェーズ別子プロセスで engine memo ヒープを分離)。246,120チェック bad 0・V3/V4 step-rewrite 8,112ステップ mismatch 0
  - path: research/experiments/d6-slice-1714z-20261227/xcheck_d6.py
    role: verifier
    note: 独立Python生再帰 (主張独立再実装・Y1-Y6全PASS 8,076チェック・2回 byte-identical)
  - path: research/experiments/d6-slice-1714z-20261227/report.md
    role: proof
    note: 正本記録 (法則・補題・還元・D5含意電池・OOS統一則の発見経緯・目視誤読の教訓・電池・限界)
  - path: research/experiments/d6-slice-1714z-20261227/output/audit.json
    role: data
    note: 主検証器実測値正本 (2回実行 byte-identical・sha256 199d4c5e...)
  - path: research/experiments/d6-slice-1714z-20261227/output/xcheck.txt
    role: data
    note: 独立検証結果正本 (2回実行 byte-identical・sha256 6931888c...)
  - path: research/experiments/d6-slice-1714z-20261227/MANIFEST-sha256
    role: data
    note: 全成果物のsha256正本
---

# D6-SLICE LAW + OFF0-D7 + D6還元 + D5含意電池

K3557 が残した次ラング「d=6 スライスの法則化」に答え、OFF0(d7) まで
法則化して残障害を d=7 に前進させた。主な内容:

1. **D6-SLICE LAW (予想・s=1..18/k=1..30 + アウトオブサンプル s=19..24)**:
   行 ρ=σ-6 の超過位置 H(σ+k;X;σ-6) の全クラス値は report.md の表のとおり
   （all-ones・1-free単一・μ>=3・[3^j]例外表・all-2s・R=[a]/[a,b]/|R|>=3 の
   n2 別・r=1/r=2/r>=3 行クラス）。
2. **OOS で法則が統一・拡張された点（本項の核心）**: 4つの統一則
   - r0 |R|>=3 n2=1: k≡σ, k<=mR-3 で flip（mR>=4、mR=3 は清浄）。
   - r0 |R|>=3 n2=2: k≢σ, k<=C で値2。C=min(σ-13, mRを超えない最大のk≢σ)。
     all-equal [q^j] j>=4 は別式 C=max(j-3, 2q-5)（検証範囲 s<=24 では正しいが、
     K3564 でセンサス外反証・統一式+単族例外 [3^4,2,2]@16 に置換）。
   - r1 |R|>=3 n2=1: k≢σ, k<mR で値2（旧偶奇分岐と [3^j,2,1] 例外を吸収）。
   - r2 |R|>=3 n2=0: k≢σ, k<=mY-1 で偏差、終端 k=mY-1 は mY≡σ なら 2。
   [3^j] 系例外の OOS 拡張: r0 j=7@21 k=1→0・j=8@24 k=5→2、
   r1 [3^7,1]@22 k=3→2、n2=1 [3^7,2]@23 k=4→2。
3. **[q^j] (q>=4) は例外ではない**: [4^4..4^7]・[5^4]・[5^5]・[6^4] の r0 は
   すべて一般 μ>=3 則に従う（センサス外 probe で確認。[3^j] のみが例外表を持つ）。
4. **目視誤読の教訓**: [6,4,4,3,2,2]@21 の「例外」は稠密ダンプの目視誤読
   （単一族 probe で C=2・統一則どおり）。checker mismatch 出力と auto-s
   probe 出力のみが信頼に値する。
5. **OFF0-D7 補題 (予想)**: H(σ;X;σ-7) の全族値（report.md 表）。
6. **D6-REDUCTION (定理)**: d6 = mex{d5(A子,k), d4(X∖1,k), 1⊕(D7(k-1)|off0_d7)}
   （V2: 8,112点、engine 値で照合、0 不一致）。
7. **D5含意電池 (V3)**: D5 主張 = mex{D4主張, D3主張, 1⊕(D6主張(k-1)|OFF0(d6)主張)}
   が s=1..14・k=1..16 で 0 不一致（主張・engine 両方）。
   K3557 の公表含意と接続し **{D6, OFF0(d=2..6)} ⟹ {D1..D5}**
   （d<=5 タワー崩壊。このリンクは有限検証）。
8. **残障害の精密化 (V4)**: D6 主張は {D5主張, D4主張, OFF0(d7)主張} + engine d7 値
   から正確に再構成。d<=6 タワーの残る唯一のラングは **d=7 スライス**
   （OFF0(d7) は本項で法則化済み、残りは超過 k>=1 の D7 law）。
9. **階段の拡張 (V5)**: K3548 の [m,1] 階段予想を d=10 まで検証（ALL PASS）。
   d=6 断片は D6 law の r=1 単一Y 則と一致。

## 検証

verify_d6.js: **246,120チェック bad 0**（X0 1,248 / V0 47,880 / V0x 131,484
アウトオブサンプル / V1 11,172 / V1x 11,482 / V2 8,112 / V3・V4 各8,112ステップ
mismatch 0 / V5 2,288 / TAMPER 7種全検出）。フェーズ別子プロセス構成で
engine memo のヒープを分離（決定性保持・audit 2回 byte-identical
sha256 199d4c5e...）。
xcheck_d6.py: **8,076チェック bad 0**（独立Python生再帰。D6/OFF0-D7 主張は
報告書文から再実装、D3/D4/D5/OFF0-D6 は K3557 成果物から流用。
2回 byte-identical sha256 6931888c...）。

## センサス外の未解決異常（記録→K3564 で解決済み）

[3^j,2,2] の all-equal C 式 max(j-3, 2q-5) は j=4..6（census 範囲）では
正しいが、probe では [3^7,2,2]@25 C=2・[3^8,2,2]@28 C=3 と破綻
（C: 1,2,3,2,3 と振動か。j>=9 未測定）。次回の検証対象。
→ **K3564 で解決**: 振動ではなく σ 偶奇（j>=5 は j奇→C=2・j偶→C=3、
j=11 まで確認）。all-eq 式は s<=40 の25族中17族で反証され廃止。
統一式 C=min(σ-13, L(mR)) + 単族例外 [3^4,2,2]@16（C=1）が
全測定値（40族・s<=40・KMAX=14）を再現。

## 慣例開示

11×11 空盤 UNKNOWN 不変・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain-owner 専権・check.py/build.py 未実行。
scheduled task 実行（PC 到達不可）。repo へは github_app connector 経由。
