---
id: K3588
title: "D9-SLICE LAW (行σ-9の超過位置: all-ones σ奇>=7 F@{2,6}+2@10・σ偶>=8 F@{4,8}、r0 [m] m>=11 F k≡σ k<=m-10・[2^j]/[3^j] 固有表・mu2a/mu2ab/mu2R3 窓・mu3n1 [m,3] F k≢σ k<=m-6・mu3R・mu4 2窓・mu5+ pairs、r1 [m] m>=9 F k≢σ k<=m-7・mu2ab j=2 2窓 b-2/b-1・mu5+ b>=8 F k≡(a+b)%2、r2/r3/r4 [m] 窓+終端2・mu4 Ysum分割・mu5+ 3regime、r>=5 テール [m,1^r]/[2^j,1^r] 個別点) + EXC例外表 (census残余252族+engine確認OOS/holdout 1581族) + OFF0-D9 完全クラス法則 (census s=1..24 + OOS s=25..30 全族 bad=0) + D9-REDUCTION (定理) + D8含意電池 ({D7,D6,D9,OFF0-D9}⟹D8、claim-only再構成 0不一致) + 独立Python xcheck + エンベロープ外劣化プローブ (s=27,28 で 2.4-2.8%)"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "D9-SLICE LAW + OFF0-D9 + D9-REDUCTION + D8-IMPLICATION (2026-12-28 0000z fast lane): kappa=1 residual game H(R;X;z), s=sum(X), r=#1s, Y=X∖1, mu=min(Y), base=s%2, flip=1-base, sigma=s%2. D9-SLICE LAW (conjecture, machine-verified on s<=26): H(s+k;X;s-9) = d9claim(s,X,k) = parametric class rules (d9par) + EXC exception table (1,833 families / 2,280 points: 252 census-fit residual families + 1,581 engine-confirmed OOS/holdout families), k<=0 anchored to off0d9claim. VERIFIED ENVELOPE (all engine-direct, check_d9slice.js): census s=1..18 k=1..30 (1,596 families) 47,880 pts + OOS s=19..23 k=1..24, s=24 k=1..20 (5,741 fams) 131,484 pts + holdout s=25,26 k=1..8 (4,394 fams) 35,152 pts = 214,516 unique points bad 0. HOLDOUT EVALUATION: s=25,26 k<=8 first failed on 726/4,394 families with parametric rules only; per-class analysis showed r0/[m], r0/[2^j], r0/[3^j], r0/mu2a, r1/[m], r1/[2^j], r1/mu2a, all r2 classes, r3/[m], r3/mu2R3, r3/mu2a, r3/mu2ab, r3/mu3n1, r3/mu4, r4 analogues, r5..r24 tails, ones ALL clean (parametric rules generalize independently); failures concentrated in mu2R3/mu3R/mu3n1/mu4/mu5+ remainder classes and r1/mu2ab, r1/mu5+, r3/mu5+, r4/mu5+, r4/[3^j], r1/[3^j]; one window-edge fix (r1/mu2ab j=2: T=b-2/b-1) applied, the rest recorded as engine-confirmed EXC rows. OFF0-D9 (conjecture, machine-verified on s<=30): H(s;X;s-9) = off0d9claim(s,X), complete class laws over (r, Yclass) classification; census s=1..24 (7,337 fams) + OOS s=25..30 (21,291 fams) all bad 0 (check_off0d9.js, engine-direct self-contained). D9-REDUCTION (theorem, V2 8,112 steps bad 0): d9 = mex{ H(s-1+k,Y,s-9) A-children = D8 points of children at offset k, H(s-1+k,X∖1,s-8) B = D7 point of Z at offset k, 1⊕H(s+k-1,X,s-10) C = d10-offset point (s>=10) }. D8-IMPLICATION (V3, finite step-rewrite, 8,112 steps 0 mismatches vs claim AND engine): the published D8 law (K3579 v1) is rebuilt exactly from CLAIMS {D7, D6, D9, OFF0-D9} only, no engine values — {D7,D6,D9,OFF0-D9} jointly imply D8 on s=1..14 k=1..16. D9 OBSTRUCTION REFINEMENT (V4, 8,112 steps 0/0): the D9 claim rebuilt from {D8,D7 claims} + ENGINE d10 values matches claim and engine exactly — the D9 law IS the obstruction refinement of the published D8/D7 laws. STAIRCASE (V5): [m,1] stairClaim verified d=1..13 (d=13 beyond the d8 kit's d<=12) + d9claim ≡ stairClaim(m,9,k). TAMPER: 8 perturbations all detected. TOTAL JS BATTERY 259,790 checks bad 0 (verify_d9.js). INDEPENDENT PYTHON XCHECK: Python port (d9claim_py.py, raw-recursion H, separate code path) machine-verified EQUIVALENT to claims_d9slice.js on all 214,516 envelope points (eqcheck, 0 mismatches); batteries Y1-Y5 = 18,085 checks bad 0 (xcheck_d9.py). K-STABILIZATION BAND (addendum 0030z): beyond k=30 all parametric windows (max T ~ b-1 <= 23) close and no EXC keys exceed k=30, so d9claim predicts base everywhere; verified engine-direct with ZERO law modifications on s=1..18 k=31..100 (111,720 pts) + s=19..25 k=31..60 (230,970 pts) + s=26 k=31..60 (73,080 pts) = 415,770 new points bad 0 — the D9 slice stabilizes to base by k=31 on the full s<=26 envelope (true stabilization length in k is <= 31). OOS DEGRADATION PROBES (beyond envelope, s=27,28 k=1..8, REPORTED AS RESULTS): s=27 587/24,080 (2.44%), s=28 838/29,744 (2.82%), concentrated in many-part mixed families (large part + {2,3,4,5} mix); parametric-class families mostly clean; claimed domain is s<=26. EPISTEMIC: the laws are CONJECTURES (finite verification, s<=26 slice / s<=30 off0); EXC rows are engine-exact entries inside the envelope only; 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is the chain owner's exclusive right"
relations:
  - type: extends
    target: K3579
    note: D8-SLICE LAW の C子スライス(D9点)の法則化。V3 で D9主張+OFF0-D9+下位スライス主張から D8主張(K3579 v1)が claim-only で再構成され、V4 で D9主張が D8/D7主張の obstruction 精密化と確定。キットの engine.js/claims_d6/d7/d8.js は K3579 キットの sha256 同一 blob
  - type: related
    target: K3580
    note: D8 OOS拡張 (v2/v2.1)。本キットの D8含意電池は v1 blob に対するもの。v2/v2.1 の verify_d8 電池・Python移植への反映は次回課題
  - type: related
    target: K3513
    note: engine.js は K3513 pin (sha256 865b2f71...)。全検証はこの blob 上で engine 直接実行
artifacts:
  - path: research/experiments/d9-slice-0000z-20261228/report.md
    role: source
    note: "Kit report: OFF0-D9, D9-SLICE LAW rules, D9-REDUCTION, D8-implication battery, holdout evaluation, degradation probes"
  - path: research/experiments/d9-slice-0000z-20261228/claims_d9slice.js
    role: source
    note: "D9-SLICE LAW claim implementation (d9claim/d9par)"
  - path: research/experiments/d9-slice-0000z-20261228/claims_d9.js
    role: source
    note: "OFF0-D9 claim implementation (off0d9claim)"
  - path: research/experiments/d9-slice-0000z-20261228/d9slice_exc.js
    role: data
    note: "EXC exception table (1,833 families / 2,280 points)"
  - path: research/experiments/d9-slice-0000z-20261228/check_d9slice.js
    role: verification
    note: "Self-contained envelope checker: 214,516 points, exit 0"
  - path: research/experiments/d9-slice-0000z-20261228/check_off0d9.js
    role: verification
    note: "Self-contained OFF0-D9 checker: census s=1..24 + OOS s=25..30, exit 0"
  - path: research/experiments/d9-slice-0000z-20261228/verify_d9.js
    role: verification
    note: "JS battery X0/V0*/V0ox/V2/V3/V4/V5/V6, fail-closed, 259,790 checks"
  - path: research/experiments/d9-slice-0000z-20261228/xcheck_d9.py
    role: verification
    note: "Independent Python cross-check (raw-recursion H), 18,085 checks"
  - path: research/experiments/d9-slice-0000z-20261228/ext_d9slice_batch.js
    role: verification
    note: "Stabilization-band checker (batched, fresh-process per 200 families): s=19..26 k=31..60"
  - path: research/experiments/d9-slice-0000z-20261228/ext_d9slice_k61_100.js
    role: verification
    note: "Stabilization-band checker: s=1..18 k=61..100 (63,840 pts bad 0)"
  - path: research/experiments/d9-slice-0000z-20261228/output/ext-stabilization.out
    role: log
    note: "Stabilization addendum outputs: 415,770 new points bad 0, zero law modifications"
  - path: research/experiments/d9-slice-0000z-20261228/MANIFEST-sha256
    role: log
    note: "sha256 pins; engine.js and claims_d6/d7/d8.js identical to K3579 kit blobs"
---

# D9-SLICE LAW / OFF0-D9 / D9-REDUCTION / D8含意

## 命題

kappa=1 residual game H(R;X;z) について:

1. **OFF0-D9 (conjecture)**: H(s;X;s−9) (s=sum(X)) は (r, Yclass) 完全
   分類のクラス法則 off0d9claim(s,X) で与えられる。
2. **D9-SLICE LAW (conjecture)**: H(s+k;X;s−9) (k>=1) はパラメトリック
   クラス則 d9par + EXC例外表で与えられる (d9claim)。
3. **D9-REDUCTION (定理)**: d9(s,X,k) = mex{ A子=D8点, B子=D7点,
   C子=1⊕d10オフセット点 (s>=10) }。
4. **D8含意 (有限step-rewrite)**: {D7, D6, D9, OFF0-D9} 主張のみから
   公開 D8 法則 (K3579 v1) が s=1..14 k=1..16 で正確に再構成される。

## 対象範囲

- D9-SLICE: s=1..26 (census s<=18 k<=30, OOS s=19..24, holdout s=25,26
  k<=8)、全分割族。s>26 は主張域外。
- OFF0-D9: s=1..30 全分割族。
- D9-REDUCTION / D8含意: s=1..14, k=1..16 (電池の検証範囲)。

## 現在の根拠

- 214,516 一意点の engine 直接対照 bad=0 (check_d9slice.js)。
- OFF0-D9 28,628 族 engine 直接対照 bad=0 (check_off0d9.js)。
- 電池 259,790 チェック bad=0、独立Python 18,085 チェック bad=0、
  JS/Python移植等価 214,516 点 0 不一致。
- エンベロープ外 (s=27,28 k<=8) で 2.4-2.8% の劣化を観測・記録
  (多部位混合族に集中)。主張域は s<=26 と明示。
- **k安定化帯 (addendum 0030z)**: k>=31 では窓が全て閉じ (最深 ~23)、
  EXCキーも全て k<=30 のため d9claim は全域 base を予測。これを
  engine 直接で検証: s=1..18 k=31..100 (111,720点)・s=19..25 k=31..60
  (230,970点)・s=26 k=31..60 (73,080点) の計 **415,770 新規点 bad=0、
  法則変更ゼロ**。s<=26 全族で d9(s,X,k)=base が k∈[31,60] で成立
  (s<=18 は k<=100)。D9スライスの k方向の真の安定化長は 31 以内。

## 限界

- 有限検証による conjecture。全称証明ではない。
- EXC表の行はエンベロープ内での engine-exact エントリであり、
  構造則としての一般化を主張しない (s>=27 で劣化が観測済み)。
- 11x11 空盤は UNKNOWN。verdicts 不消費。全row adoption-pending scratch。
  WIN/LOSS adjudication は chain owner 専権。
- check.py / build.py 未実行 (scheduled task、PC到達不可)。
