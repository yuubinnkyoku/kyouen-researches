---
id: K3590
title: "OFF0-D10 完全クラス法則 (H(s;X;s-10): ones/[m,1^r]/[2^j,1^r]/[3^j,1^r]/mu5+/mu4/mu3n1/mu3R/mu2a/mu2ab/mu2R3 の11クラス則+EXC 6族+mu3R r0 のmod-6スパイン則 [6,3^j]/[5,4,3^j]/[4,4,4,3^j]→s≡3(mod 6)なら2、[3,3,3,2^j,1]→0 (j>=2)、mu2ab r0 j=1 スパイン b=3:a∈{4,5}→1/a>=8→0、mu2a r1 j>=3 a=5→0他1) — census s=1..24 (7,337族) + OOS s=25..30 (21,291族) 全族 engine bad=0、far-OOS s=31..37 (92,141族) でも bad=0・失敗境界未検出、OFF0-D10-REDUCTION (A子=公開OFF0-D9法則 K3588・B子=OFF0-D8点・C子=deficit-1 D10点) 2,713族 0不一致、電池 34,084チェック+独立Python xcheck 12,080チェック ALL PASS"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "OFF0-D10 LAW (2026-12-28 0100z fast lane): kappa=1 residual game H(R;X;z), s=sum(X), r=#1s, Y=X∖1, mu=min(Y), n2=#2, n3=#3, R=Y∖2, sp=s%2. CLAIM (conjecture, machine-verified s=1..30, probed to s=37): H(s;X;s-10) = off0d10par(s,X) (claims_d10.js v5), complete parametric class laws over the same 11-class (r,Yclass) classification as OFF0-D9, with values in {0,1,2}: [1^s] (s偶→0, s奇 s<=9→1, s>=11→2); [m,1^r] per-m tables (m=2..7 explicit, m>=8: r=0 m=9→1他0, r∈{1,3}→1, r∈{2,4}→0, r>=5→2sp); [2^j,1^r] (j=2 r偶0/r奇r<=5→1,r>=7→2; j=3 r=0→0他1; j>=4 r=1→1,r偶→0,r奇>=3→2); [3^j,1^r] (j=2..4 explicit, j>=5 r=0→0,r=3→1,r=4→0,他2sp); mu5+ (r=0 mu=5→2sp/mu>=6→0, r∈{1,3}→1, r∈{2,4}→0, r>=5→2sp); mu4 (r=0 n4=1→1, [5,4^j]→1, [4,4,4]→1, 他2sp; r=1 [4,4,1]/[5,4,1]→1他2sp; r=3→1; r∈{2,4}→0; r>=5→2sp); mu3n1 (r=0 n4=0→1([5,3]→0), n4=1 [4,3]/[5,4,3]→1他2sp, n4=2 [4,4,3]→1他2sp, n4>=3→2sp; r=1→0([5,3,1]→2); r=3→1; r=4→0; r=2,r>=5→2sp([4,3,1,1]→0)); mu3R (r=0→0 but MOD-6 SPINE LAW: Y=[6,3^j]/[5,4,3^j]/[4,4,4,3^j] (j>=2) → 2 iff s≡3 (mod 6), else 0 — unifies 3 census EXC families and their OOS/far continuations; r=1 [4,3^j,1]→0他2sp; r=3→1; r=4→0; r=2,r>=5→2sp); mu2a [a,2^j,1^r] (r=0 j=1 a∈{4,6}→0他1, j=2 a=3→1/a=5→2/他0, j>=3→2sp([3,2^3]→0); r=1 j=1 a=4→1他0, j=2 a>=6→1他0, j>=3 a=5→0他1; r=2 j=1 a=3→1/a<=5→2sp/a>=6→1, j>=2 a=3→1他2sp; r=3 j=1 a∈{3,4}→1他2sp; r=4→0([3,2,1^4]→1); r>=5 j=1 a=3→1([3,2,1^r] spine)他2sp); mu2ab [a,b,2^j,1^r] (r=0 j=1 b=3: a∈{4,5}→1, a>=8→0, a∈{3,6,7}→2sp; b=4: a<=5→1他2sp; b>=5→1; j=2→0; j>=3→2sp; r=1 j=1 (b=3,a>=4)→2sp他0, j>=2 [4,3,2^j,1]→0他1; r=2 j=1→1; r=4→0; r=3,r>=5→2sp); mu2R3 [R,2^j,1^r] |R|>=3 (r=0 j=1 minR=3→0/minR=4→2sp/minR>=5→1, j=2→0, j>=3→2sp; r=1 j=1 minR=3→2sp/minR>=4→0, j>=2 [3,3,3,2^j,1]→0他1; r=2 j=1→1; r=3→2sp; r=4→0; r>=5→2sp). EXC table (6 census-only families, s=9..11): [3,2,2,2]@9→0, [3,2,1,1,1,1]@9→1, [5,3,1]@9→2, [4,3,1,1]@9→0, [4,3,3]@10→1, [5,3,3]@11→1. VERIFIED ENVELOPE (engine-direct): census s=1..24 (7,337 fams, 45.0% deviate from base parity; hist 0=4092/1=1478/2=1767) + OOS s=25..30 (21,291 fams, 46.3% deviate) all bad 0; far-OOS probe s=31..37 (92,141 fams: 6,842+8,349+10,143+12,310+14,883+17,977+21,637) ALL bad 0 — no failure boundary up to s=37 (total 120,769 families). The mod-6 spine law confirmed at s=15,21,27,33 (JS) and s=39 (Python raw engine); [3,3,3,2^j,1]→0 confirmed j=2..13. OFF0-D10-REDUCTION (V2, s=1..20, 2,713 fams, 0 mismatches vs claim AND engine): v10(s,X) = mex{ off0d9claim(s-1,Y) A-children (published OFF0-D9 law K3588 — the A-structure is fully determined by the neighboring published law), H(s-1,X∖1,s-9) B (an OFF0-D8 point; engine — OFF0-D8 law extraction is the next rung), 1^H(s-1,X,s-11) C (deficit-1 D10 point; engine, s>=11) }. BATTERY (verify_d10.js, ALL PASS 34,084 checks): X0 engine pin sha256 865b2f71; V0a census bad 0 + recomputed dump byte-identical to published (TAMPER); V0x OOS bad 0 + dump byte-identical; V1 determinism double-run byte-identical; V2 reduction; V3 TAMPER 8 perturbations all detected (flip-base det=4036, all-ones det=7, mu2ab-spine det=59, mod6-spine det=8, 3332j det=6, mu2a-j3 det=21, EXC det=5, 43j1 det=3); V4 mod-6 spine audit s=1..30 (18 fams). INDEPENDENT PYTHON XCHECK (xcheck_d10.py, raw-recursion H, separate code path, 12,080 checks 0 bad): Y1 census s=1..24; Y2 OOS s=25,26; Y3 reduction s=1..12; Y4 spot audit (EXC rows + spines j=2..9 + [3,3,3,2^j,1] j=2..10). JS/Py claim equivalence implied by both matching the engine on all checked points. EXTRACTION: census s=1..24, residual iteration v1 bad=1,318 → v2 1,102 → v3 331 → v4 3 → v5 0; OOS first-try failures were exactly the 3 mod-6 spine continuations at s=27 (unified, not EXC'd). TECH: s=35 single-process dump OOM-killed (exit 137, ~1GB container cap) — 5,000-family fresh-process batching via dump_batch.js; dump_off0d10.js arg order is (smin smax outfile). NEXT: OFF0-D8 law (B-child claim-only reduction), far-OOS s>=38, deficit-1 D10 points (C-child), OFF0-D11, D10-slice (k>=1) using this law as C-child supply."
---

# OFF0-D10 完全クラス法則

H(s; X; s-10) (s=sum(X)) の完全パラメトリック法則。OFF0シリーズの
第2ラング (OFF0-D9 = K3588 の続き)。D10 スライス (H(s+k;X;s-10)) の
k=0 点 = C子供供給源。

## 検証状態

- census s=1..24 (7,337族) + OOS s=25..30 (21,291族): engine 直接 bad=0。
- far-OOS s=31..37 (92,141族): bad=0。**失敗境界は s=37 まで未検出**
  (主張エンベロープは s<=30 と明示、s=31..37 はプローブ証拠)。
- REDUCTION: A子 = 公開 OFF0-D9 法則 (K3588)、B子 = OFF0-D8 点 (engine)、
  C子 = deficit-1 D10 点 (engine)。s=1..20 で claim・engine 両方と一致。
- 電池 34,084チェック ALL PASS + 独立 Python xcheck 12,080チェック 0 bad。

## キット

`research/experiments/off0-d10-0100z-20261228/` (claims_d10.js・verify_d10.js・
xcheck_d10.py・output dumps・MANIFEST-sha256)。

11x11 空盤 UNKNOWN 不変・verdicts 不消費・全 row adoption-pending
scratch・WIN/LOSS adjudication は chain owner 専権・check.py/build.py
未実行・PC 到達不可 (scheduled task)。
