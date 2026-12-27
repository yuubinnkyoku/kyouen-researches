---
id: K3575
title: "D7-SLICE LAW v7 OOS拡張: 1937z (K3573) の [3^j,2^2] OOS構造則「j>=5: k≡σ・k<=j-4→flip」は j>=7 で反証（実測は k=1 (σ奇)/k=2 (σ偶) のみ・正しい則は class A 統一公式 B=min(mR-1-(mR≡σ?1:0), σ-13) の mR=3 行）、r0 n2=1 mR>=4 と r1 n2=0 mY>=4 の統一シグネチャ則 B=m-3-(m≡σ?0:1)（k≢σ・k<=B→flip・m≡σのときk=Bは2・mR/mY=8..11をs=25..36プローブで確定し1937z未テスト外挿行を実測化）、[3^j] j偶>=8 k=4→flip・[3^j,2] j奇>=7 k=3→flip・[3^j,1] j奇>=5 k=2→flip の表一般化、k=31..40 全ギャップ埋め（s=1..24全族293,480点bad 0）・s=25..42プローブ~160族"
kind: theorem
status: machine-verified
topics: [grundy, residual-games]
aliases:
  - "D7-SLICE LAW v7 OOS-EXTENSION (2026-12-27 2020z fast lane): kappa=1 residual game H(pi;X;rho), sigma=sum(X), r=#1s, Y=X∖1, R=Y∖2, n2=#2s in Y, mR=min(R), mY=min(Y), base=sigma%2, flip=(sigma+1)%2. FALSIFICATION (finite counterexamples): the K3573 row '1-free [3^j,2^2]: j>=5 flip at k congruent sigma up to j-4' is FALSE for j>=7 - measured on [3^j,2,2] at sigma=25/28/31/34 (j=7..10, k=1..40) the only deviation is k=1 (sigma odd) / k=2 (sigma even); the rule holds at j=5,6 (positive controls). CORRECTED LAW (class A unified formula, r0 |R|>=3 n2=2): B = min(mR-1-(mR≡sigma?1:0), sigma-13), flip at k≡sigma k<=B; absorbs the K3573 'sum(R)>=11: k<=mR-1' row AND the all-3s [3^j,2^2] rows (sigma-13 term absorbs the sum condition); exceptions [3,3,3,2,2]@13 k=8->2 and [3,3,3,3,2,2]@16 clean. UNIFIED SIGNATURE LAW (r0 n2=1 mR>=4 and r1 n2=0 mY>=4, one formula): B = m-3-(m≡sigma?0:1), flip at k not congruent sigma k<=B EXCEPT k=B -> 2 when m≡sigma; absorbs the K3573 mR-table (mR=4 row + mR>=5 arithmetic window k0=(sigma even?1:2), J=(m-4)//2 or (m-5)//2, terminal-2 rule = m≡sigma); mR/mY=8..11 CONFIRMED by s=25..36 probes (28 families, r0 [R,2] and r1 [R,1]) - the K3573 untested extrapolation rows mR>=8 are now measured. TABLE GENERALIZATIONS (probe-confirmed): [3^j] j even >=8: k=4->flip (j=8,10,12,14), j odd clean (7,9,11,13); [3^j,2] j odd >=7: k=3->flip (j=7,9,13), j even clean (6,8,10,12); [3^j,1] j odd >=5: k=2->flip (j=5,7,9,13), j even clean (6,8,10,12). CLASS C (r1 |R|>=3 n2=1): B = max(k0, min(mR-2, f)), k0=(sigma odd?1:2), f=sigma-16 (odd)/sigma-18 (even), flip at k≡sigma k<=B; visually equivalent to the K3573 'k<=mR-2' rule in the sigma=25..30 probe range (f binds only in-sample). GAP CLOSURE: k=31..40 verified for ALL families s=1..24 (63,840 + 229,640 pts bad 0; K3573 stopped at k<=30, s=24 at k<=20 - the s=24 k=21..30 gap also closed, 47,250 pts). PROBE BATTERY: ~160 families s=25..42 k=1..40 (class A/C sigma=25..30, signature m=8..11, [3^j]-system j<=14, [4,3^t], large [m,2^j]/[m,1^r]/[2^j,1^r], r0 R=[a,b] n2>=3 cap, r1 n2=2 clean checks). MACHINE (verify_ext.js, deterministic, fail-closed, per-phase child processes, sha pins engine=K3513 blob 865b2f71... claims v7 a475ab45...): P0 5,420 / P1 47,880 / P2 172,230 (census s=19..24 k<=30 chunks) / P3 63,840 / P4 229,640 (k<=40 chunks) / P5 6,400 (probes) = 525,410 checks bad 0, TAMPER 8 variants all detected (T1 = re-implementation of the falsified j-4 rule, detection = machine guarantee of the falsification; T2 unified-law bound m-2; T3/T6 [3^j]/[3^j,2] window shifts; T4 [3^j,1] shift; T5 class-A bound -1; census T1/T2), byte-identical x2 sha256 f1e95233...; independent Python xcheck_ext.py (raw recursion, v7 claims re-implemented from the report statement): 6,672 checks bad 0 (X1 3,252 census / X2 3,200 probes k<=20 covering all deviation windows / X3 90 falsification audit with positive controls / X4 82 signature-law B and terminal-2 direct audit / X5 48 exception spots), byte-identical x2 sha256 7fd68b27... EPISTEMIC: v7 is a CONJECTURE (finite verification); the falsification is a finite counterexample set refuting the K3573 row as stated; v7 and K3573 v4.2 are visually equivalent on s<=24 except the falsified row; this kit is an extension/correction patch, not a replacement. 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is the chain owner's exclusive right"
relations:
  - type: extends
    target: K3573
    note: 1937z D7-SLICE LAW の拡張キット。[3^j,2^2] OOS構造則を反証・修正し、mR>=8 未テスト外挿行をプローブで実測化、k=31..40 ギャップを埋め、[3^j] 系表を一般化
  - type: related
    target: K3513
    note: engine pin (sha256 865b2f71...)。本キットの engine.js は 1937z キットと同一 blob
artifacts:
  - path: research/experiments/d7-slice-oos-ext-2020z-20261227/engine.js
    role: code
    note: K3513 pin engine (sha256 865b2f71...)
  - path: research/experiments/d7-slice-oos-ext-2020z-20261227/claims_d7.js
    role: code
    note: D7 law 主張実装 v7 (sha256 a475ab45...)
  - path: research/experiments/d7-slice-oos-ext-2020z-20261227/probes_ext.js
    role: code
    note: プローブ電池 160族 + TAMPER T1..T6 (sha256 cbd40c40...)
  - path: research/experiments/d7-slice-oos-ext-2020z-20261227/iterate_ext.js
    role: code
    note: census 子チェッカー (SMIN/SMAX/KMAX/TAMPER env)
  - path: research/experiments/d7-slice-oos-ext-2020z-20261227/verify_ext.js
    role: verifier
    note: 主検証器 P0..P6・525,410チェック bad 0・TAMPER 8種全検出・fail-closed・決定的 (sha256 89151c25...)
  - path: research/experiments/d7-slice-oos-ext-2020z-20261227/xcheck_ext.py
    role: verifier
    note: 独立Python生再帰・v7主張は報告書文から再実装・X1..X5 6,672チェック bad 0 (sha256 1f1b1b2e...)
  - path: research/experiments/d7-slice-oos-ext-2020z-20261227/report.md
    role: proof
    note: 正本記録 (反証の実測表・v7 差分・ギャップ埋め・検証・限界)
  - path: research/experiments/d7-slice-oos-ext-2020z-20261227/output/verify-audit.txt
    role: data
    note: 主検証器実測値正本 (2回実行 byte-identical・sha256 f1e95233...)
  - path: research/experiments/d7-slice-oos-ext-2020z-20261227/output/xcheck.txt
    role: data
    note: 独立検証結果正本 (2回実行 byte-identical・sha256 7fd68b27...)
  - path: research/experiments/d7-slice-oos-ext-2020z-20261227/MANIFEST-sha256
    role: data
    note: 全 blob sha256
---

# D7-SLICE OOS拡張キット: [3^j,2^2]則の反証と修正・表の一般化・ギャップ埋め

K3573 (1937z) の D7-SLICE LAW への拡張キット。主な内容:

1. **反証**: 1937z の [3^j,2^2] OOS構造則「j>=5: k≡σ, k<=j-4 → flip」は
   j>=7 で偽。[3^j,2,2]@25/28/31/34 の実測偏差は k=1 (σ奇) / k=2 (σ偶)
   のみ。正しい則は class A 統一公式 B=min(mR-1-(mR≡σ?1:0), σ-13) の
   mR=3 行。j=5,6 は陽性対照として成立（則の一部のみ偽）。
2. **統一シグネチャ則**: r0 n2=1 mR>=4 と r1 n2=0 mY>=4 が同一式
   B=m-3-(m≡σ?0:1)（k≢σ, k<=B → flip、m≡σ のとき k=B は 2）。
   1937z の mR表を1式に吸収し、mR/mY=8..11 を s=25..36 の28族で
   確認（未テスト外挿行の実測化）。
3. **表の一般化**: [3^j] j偶>=8: k=4→flip。[3^j,2] j奇>=7: k=3→flip。
   [3^j,1] j奇>=5: k=2→flip。各 j偶/奇の清浄側も確認。
4. **ギャップ埋め**: k=31..40 を s=1..24 全族で bad 0（293,480点）。
   s=24 の k=21..30 も埋めた（1937z は k<=20 まで）。
5. **プローブ電池**: s=25..42 の ~160族（class A/C σ=25..30、
   シグネチャ m=8..11、[3^j] 系、[4,3^t]、大型族、キャップ確認）。

## 検証

verify_ext.js: 525,410チェック bad 0（P0 pin+H/Hraw 5,420 / P1 47,880 /
P2 172,230 / P3 63,840 / P4 229,640 / P5 プローブ 6,400 /
TAMPER 8種全検出。T1 は反証された j-4 則の再実装で、検出=反証の機械保証）。
2回実行 byte-identical (sha256 f1e95233...)。
xcheck_ext.py: 6,672チェック bad 0（独立Python生再帰・v7主張は
報告書文から再実装。X3 反証監査・X4 シグネチャ則直接監査つき）。
2回実行 byte-identical (sha256 7fd68b27...)。

## 限界・次課題

- v7 は予想（有限検証）。統一則 m>=12、class A σ>=31、[3^j] j>=15 は未テスト。
- v7 と 1937z v4.2 は s<=24 で可視的に同値（反証行を除く）。本項は
  置き換えでなく拡張・修正パッチ。
- 次ラング: D8-SLICE LAW（超過 k>=1）。統一シグネチャ則の r0/r1 対称性は
  D8 側構造の反映可能性が高い（1937z §6 予測と整合）。

## 慣例開示

11×11 空盤 UNKNOWN 不変・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain-owner 専権・check.py/build.py 未実行。
scheduled task 実行（PC 到達不可）。repo へは github_app connector 経由。
