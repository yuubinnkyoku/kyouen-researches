---
id: K3573
title: "D7-SLICE LAW (行σ-7の超過位置: all-onesはσ=6 k=2→1・σ=7 k=4→0・σ奇(>=9) k=4→0・k=8→2・σ偶(>=8) k=2,6→1、1-free単一[m]はm<=8清浄・m>=9はk≡σでk<=m-8 flip、1-free μ=3 n3=1は統一則k≢σ・k<=u-3値2（u=min{y>3}）、[4,3^j]はn3偶k=1→2、[3^j]は固有例外表（OOSでj=8@24 k=4→1を拡張）、μ>=5はk≡σ・k<=μ-4 flip、all-2s [2^j]・R=[a]/[a,b]/|R|>=3のn2別・r=1/r=2/r>=3行、r0/r1のmR等差窓表（mR>=5: k0=(σ偶?1:2), J, 終端2則）、r=1単一Y [m,1]はk≢σ・k<=m-6 flip（階段d=7断片）) + OFF0-D8則 (d=8境界点H(σ;X;σ-8)全族値・s=1..24センサス+完全OOS s=25..30全21,291族bad 0) + D7-REDUCTION (定理) + D6含意電池 (有限step-rewrite: {D5,D4,D7,OFF0(d7)}⟹D6・d<=6タワー崩壊確定)・d<=7タワーの残障害がd=8スライスに精密化"
kind: theorem
status: machine-verified
topics: [grundy, residual-games]
aliases:
  - "D7-SLICE LAW + OFF0-D8 + D7-REDUCTION + D6-IMPLICATION (2026-12-27 1937z fast lane): kappa=1 residual game H(pi;X;rho), sigma=sum(X), mu=min(X), r=#1s, Y=X∖1, R=Y∖2, n2=#2s in Y, n3=#3s in Y, mR=min(R), mY=min(Y), base=sigma%2, flip=(sigma+1)%2. D7-SLICE LAW (conjecture, machine-verified s=1..18 all 1596 families k=1..30 = 47,880 pts bad 0, PLUS OUT-OF-SAMPLE s=19..24 = 131,484 pts 5741 families bad 0): row rho=sigma-7 beyond-sum positions H(sigma+k;X;sigma-7) = base EXCEPT (i) sigma<=5 constant; (ii) all-ones: sigma=6 k=2->1, sigma=7 k=4->0, sigma odd >=9 k=4->0 and k=8->2, sigma even >=8 k=2,6->1; (iii) 1-free single [m]: m<=8 clean, m>=9 flip at k congruent sigma up to m-8; (iv) 1-free mu=3 with exactly one 3: UNIFIED rule value 2 at k not congruent sigma up to u-3 where u = min{y in Y: y>3} (absorbs the old [a,3]/[a,b,3] B-bounds; single exception [4,4,3]@11 k=2,4->2); [4,3^j] j>=2: n3=2 k=1,3->2, n3 even >=4 k=1->2, n3 odd clean; other n3>=2 clean; (v) mu=4: only [4,4,4]@12 k=3,5->2; (vi) mu>=5: flip at k congruent sigma up to mu-4; (vii) [3^j] own exception table j=3@9 k2->0 / j=4@12 k4,6->1 / j=5@15 k10->2 / j=8@24 k4->1 (OOS) / j=6,7 clean; (viii) all-2s [2^j]: j=4 k2->1, j=5 k5->1, j=6 k8->1, j=7 k11->2 (OOS), j>=8 clean; (ix) R=[a] and [a,b] by n2 with [3,3,2]/[4,3,2]/[4,4,2]/[3,3,2,2]/[3,3,2,2,2] exceptions; (x) [3^j,2]: j=3@11 k3,5->0, j=4@14 k9->2, j=7@23 k3->flip (OOS), j=5,6 clean; [3^j,2^2]: j=3@13 k8->2, j=4 clean, j>=5 flip k congruent sigma up to j-4 (OOS structural); [3^j,2^n2] n2>=3 j>=5 flip at k congruent sigma up to 1; (xi) r0 |R|>=3 non-all-3s n2=1 mR-TABLE: mR=3 clean, mR=4 sigma even k=1->2, mR>=5 arithmetic-progression window k0=(sigma even?1:2), j=(k-k0)/2 in [0,J], J=(mR-4)//2 (sigma even) or (mR-5)//2 (sigma odd), in-window flip, terminal j=J -> 2 iff mR in sigma parity class; n2=2: sum(R)>=11 flip k congruent sigma up to mR-1; n2>=3 flip at k congruent sigma up to 1; (xii) r1 single Y [m,1] m>=7 flip k not congruent sigma up to m-6 = staircase d=7 fragment; [2^j,1] exception chain j=3@7 k1->0 / j=4@9 k4->0 / j=5@11 k7->0 / j=6@13 k10->2; (xiii) r1 |R|>=3 n2=0 non-all-3s: SAME mR-table structure as r0 (new d=7-specific symmetry); n2=1 unified flip k congruent sigma up to mR-2 (exception [3^3,2,1]@12 k7->2); n2>=2 clean; (xiv) r2/r>=3 rows as tabulated in report.md. OFF0-D8 LAW (conjecture, s=1..24 all 7337 families bad 0 PLUS COMPLETE OUT-OF-SAMPLE s=25..30 all 21,291 families bad 0 - the census-derived exception classes [1^s] s odd>=9, [m] m odd>=9, [3^j] j odd>=5, [4,3^j], [2^j,1] j>=4, [m,1^r] rows ALL extrapolate): H(sigma;X;sigma-8) full classification as tabulated in report.md. D7-REDUCTION (THEOREM, coordinate classification, V2 8,112 pts bad 0): d7 = mex{ d6(A-child,k), d5(X∖1,k), 1 XOR (D8(X,k-1) / off0_d8 (k=1)) } - note the C-child of a d7 point is a d8 point, so OFF0-D8 is the driver of the D7 mu=3 exceptions. D6-IMPLICATION (finite step-rewrite battery, NOT yet a hand proof: V3 s=1..14 k=1..16, 8,112 steps, D6 claim = mex{D5 claims, D4 claims, 1 XOR (D7 claim(k-1) | off0 d7 claim)} with 0 mismatches vs claim AND engine): IF {D5 law (K3557), D4 law (K3549), D7 law, OFF0(d=7)} hold THEN D6 law (K3563) holds; combined with K3563 published implications this yields {D7 law, OFF0(d=2..7)} => {D1..D6} (d<=6 tower collapse; the D6-implication link is machine-verified over the battery range, the other links as published). OBSTRUCTION (V4: 8,112 steps 0 mismatches): D7 claim exactly rebuilt from {D6 claims, D5 claims, OFF0(d8) claim} + ENGINE d8 values, so the single remaining rung for the d<=7 tower is the d=8 slice (OFF0(d8) now lawed here; missing piece = D8-SLICE LAW at k>=1). Staircase extended: K3548 [m,1] conjecture verified through d=11 (m=2..14, k=1..16, bad 0), d=7 fragment = D7 r=1 single-Y rule. MACHINE (verify_d7.js, deterministic, fail-closed, self-contained engine-direct, per-phase child processes): X0 1,248 / V0a 47,880 / V0x 131,484 (out-of-sample) / V0o 7,337 / V0ox 21,291 (OFF0-D8 complete out-of-sample) / V1 12,768 / V1x 17,223 / V2 8,112 / V3+V4 8,112 steps each x2 checks / V5 2,496 / TAMPER 8 variants all detected; total 282,295 checks bad 0; audit byte-identical sha256 95310c5a...; independent Python xcheck_d7.py (raw recursion from the game definition, D7/OFF0-D8 claims re-implemented from the report statement, D5/D6 reused from K3564 artifacts): 8,273 checks bad 0 (Y1 3,252 / Y2 2,713 / Y3 1,380 / Y4 271 k=1-column claim-only rewrite / Y5 208 x2 / Y6 125+5 / Y7 106+5), byte-identical sha256 e0eed1cf... 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is the chain owner's exclusive right"
relations:
  - type: extends
    target: K3563
    note: K3563 が残した d<=6 タワーの唯一の残ラング「d=7 スライス（超過 k>=1）」を法則化し、D6含意電池で K3563 の D6 主張を {D5,D4,D7,OFF0(d7)} から再構成。OFF0(d8) まで法則化し残障害は d=8 に前進
  - type: related
    target: K3557
    note: D5 主張が D6含意の供給源（A子の評価）
  - type: related
    target: K3549
    note: D4 主張が D6含意の供給源（B子の評価）
  - type: related
    target: K3548
    note: [m,1] 階段予想を d=11 まで拡張検証し、d=7 断片が D7 r=1 単一Y 則と一致
  - type: related
    target: K3513
    note: engine pin (sha256 865b2f71...)・階段の整合検証
  - type: related
    target: K3564
    note: claims_d6.js（D6/OFF0-D7 主張実装）を本キットの依存として再利用。[3^j,2,2] C 振動は同項で解決済み
artifacts:
  - path: research/experiments/d7-slice-1937z-20261227/engine.js
    role: code
    note: K3513 pin engine (sha256 865b2f71...)
  - path: research/experiments/d7-slice-1937z-20261227/claims_d6.js
    role: code
    note: K3563/K3564 キットの D6+OFF0-D7 主張実装（verify_d7.js の依存・sha256 dce94add...）
  - path: research/experiments/d7-slice-1937z-20261227/claims_d7.js
    role: code
    note: D7 law + OFF0-D8 主張実装 v4.2/v2 (sha256 e43eee7e...)
  - path: research/experiments/d7-slice-1937z-20261227/verify_d7.js
    role: verifier
    note: 主検証器 (X0/V0a/V0x/V0o/V0ox/V1/V1x/V2..V5・TAMPER 8種・fail-closed・決定的・フェーズ別子プロセス)。282,295チェック bad 0・V3/V4 step-rewrite 8,112ステップ mismatch 0
  - path: research/experiments/d7-slice-1937z-20261227/check_d7.js
    role: verifier
    note: D7 law census チェッカー (s範囲・k上限を引数で指定)
  - path: research/experiments/d7-slice-1937z-20261227/check_off0.js
    role: verifier
    note: OFF0-D8 law census チェッカー (s=1..30 全族 bad 0)
  - path: research/experiments/d7-slice-1937z-20261227/xcheck_d7.py
    role: verifier
    note: 独立Python生再帰 (主張独立再実装・Y1-Y7全PASS 8,273チェック・2回 byte-identical)
  - path: research/experiments/d7-slice-1937z-20261227/report.md
    role: proof
    note: 正本記録 (法則・則・還元・D6含意電池・OOS構造の発見経緯・電池・限界)
  - path: research/experiments/d7-slice-1937z-20261227/output/audit.json
    role: data
    note: 主検証器実測値正本 (2回実行 byte-identical・sha256 95310c5a...)
  - path: research/experiments/d7-slice-1937z-20261227/output/xcheck.txt
    role: data
    note: 独立検証結果正本 (2回実行 byte-identical・sha256 e0eed1cf...)
  - path: research/experiments/d7-slice-1937z-20261227/MANIFEST-sha256
    role: data
    note: 全成果物のsha256正本
---

# D7-SLICE LAW + OFF0-D8 + D7還元 + D6含意電池

K3563 が残した次ラング「d=7 スライスの法則化」に答え、OFF0(d8) まで
完全法則化して残障害を d=8 に前進させた。主な内容:

1. **D7-SLICE LAW (予想・s=1..18/k=1..30 + アウトオブサンプル s=19..24)**:
   行 ρ=σ-7 の超過位置 H(σ+k;X;σ-7) の全クラス値は report.md の表のとおり。
   核となる新構造:
   - μ=3 n3=1 の統一則 k≢σ, k<=u-3 → 2（u=min{y>3}）が
     [a,3]/[a,b,3] の旧 B-bounds を吸収。
   - r0 と r1 の |R|>=3 に同じ mR 等差窓表（k0, J, 終端2則）が出現
     （D6 には現れなかった D7 固有の対称性）。
   - [3^j] 例外表の OOS 拡張: j=8@24 k=4→1、[3^7,2]@23 k=3→flip、
     [3^7,1]@22 k=2→flip、[2^7]@14 k=11→2。
   - [3^j,2^2] j>=5 と [3^j,2^n2] n2>=3 j>=5 の構造則は OOS で確定。
2. **OFF0-D8 則 (予想・本項のもう一つの核心)**: H(σ;X;σ-8) の全族値。
   s=1..24（7,337族）センサス + **完全アウトオブサンプル s=25..30
   （21,291族）** で 0 不一致。census 由来の例外クラスがすべて外挿成立。
3. **D7-REDUCTION (定理)**: d7 = mex{d6(A子,k), d5(X∖1,k),
   1⊕(D8(k-1)|off0_d8)}（V2: 8,112点、engine 値で照合、0 不一致）。
   D7 の C子は D8 点であり、OFF0-D8 が D7 側 μ=3 例外の駆動源。
4. **D6含意電池 (V3)**: D6 主張 = mex{D5主張, D4主張,
   1⊕(D7主張(k-1)|OFF0(d7)主張)} が s=1..14・k=1..16 で 0 不一致
   （主張・engine 両方）。K3563 の公表含意と接続し
   **{D7, OFF0(d=2..7)} ⟹ {D1..D6}**（d<=6 タワー崩壊。このリンクは有限検証）。
5. **残障害の精密化 (V4)**: D7 主張は {D6主張, D5主張, OFF0(d8)主張} +
   engine d8 値から正確に再構成。d<=7 タワーの残る唯一のラングは
   **d=8 スライス**（OFF0(d8) は本項で法則化済み、残りは超過 k>=1 の D8 law）。
6. **階段の拡張 (V5)**: K3548 の [m,1] 階段予想を d=11 まで検証（ALL PASS）。
   d=7 断片は D7 law の r=1 単一Y 則と一致。

## 検証

verify_d7.js: **282,295チェック bad 0**（X0 1,248 / V0a 47,880 /
V0x 131,484 アウトオブサンプル / V0o 7,337 / V0ox 21,291 OFF0-D8
完全アウトオブサンプル / V1 12,768 / V1x 17,223 / V2 8,112 /
V3・V4 各8,112ステップ mismatch 0 / V5 2,496 / TAMPER 8種全検出）。
フェーズ別子プロセス構成で engine memo のヒープを分離
（決定性保持・audit 2回 byte-identical sha256 95310c5a...）。
xcheck_d7.py: **8,273チェック bad 0**（独立Python生再帰。D7/OFF0-D8
主張は報告書文から再実装、D5/D6 は K3564 成果物から流用。
2回 byte-identical sha256 e0eed1cf...）。

## 限界・次課題

- D7/OFF0(d8) は予想（有限検証）。D7 は s>=25・k>=31、OFF0(d8) は
  s>30 が未検証（ヒープ制約）。R3 表の mR>=8 行と OFF0(d8) の
  s>30 外挿はパターンの予想（未テスト）。
- D6含意は有限 step-rewrite 検証（s<=14, k<=16）。全称化には
  K3549 型の手 mex 解析が必要。
- 次ラング: **D8-SLICE LAW（超過 k>=1）**。D7 側 μ=3 例外の
  d8 由来解析（V4 の C項構造）が手がかり。

## 慣例開示

11×11 空盤 UNKNOWN 不変・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain-owner 専権・check.py/build.py 未実行。
scheduled task 実行（PC 到達不可）。repo へは github_app connector 経由。
