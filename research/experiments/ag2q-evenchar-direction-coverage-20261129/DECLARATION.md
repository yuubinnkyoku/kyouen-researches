# DECLARATION — ag2q even-characteristic direction coverage (fast lane)

Date: 2026-11-29 ~08:1xZ. Lane: 高速レーン. Publish-then-execute; scratch-first disclosure below.
HEAD pin at declaration time: `c0180efd` (main, 2026-11-29T08:02:55Z, latest = long-term-lane k12 reaudit completion; no ag2q-lane commits since `5a461c6e`).

In-flight parallel lane check: the q17/q19 lane (declaration `6d8497ab`, 2026-11-29T04:57Z) covers q17/q19 k=8 exhaustion + fixed-triangle census + leaf-count verification + q>=23 upper bounds. **This experiment does not touch any of those topics** (topic: direction coverage of complete caps in AG(2,2^e), e=2..7; no q17/q19, no ecc, no triangle census, no upper-bound witnesses for odd q).

## Claimed results (labels per repo convention)

1. [PROVEN] Parabola theorem: P={(t,t^2)} is a complete cap of size q in AG(2,q), q=2^h, h>=2, determining exactly the q-1 nonzero-slope directions (missing = horizontal + vertical); AGL images prescribe the missing pair. Proof in PROOF.md; computationally double-checked e=2..7.
2. [PROVEN] Lemma 1 + corollaries (undetermined direction ⟹ k<=q; per-direction secant cap ⌊k/2⌋ ⟹ D>=k-1; all-directions ⟹ k(k-1)>=2(q+1); complete caps with k>q cover all directions).
3. [EXHAUSTIVE] Full cap censuses AG(2,4), AG(2,8) with exact complete-cap D spectra; calibration: 1792+1 = 1793, 9,136,800+1 = 9,136,801 caps, maximal {4:120,6:48} / {6:959616,8:20160,10:12544} (match published K1408/K1300). D is k-determined on complete caps at q=4,8 (q4: D=3@k4, D=5@k6; q8: D=9@k6, D=7@k8, D=9@k10). k_all(4)=k_all(8)=6 exact.
4. [EXACT] k_all(16)=9 (K1410's exact min complete cap 9 + our verified all-directions 9-cap witness).
5. [WITNESS/BOUNDS] k_all: q32 ∈ [10,14] (K1414 bounds + published 14-cap all-dirs), q64 ∈ [13,24] (witness 24), q128 ∈ [18,38] (witness 38; corroborates K1416 38-cap observation; greedy2 800 restarts found nothing <= 37 — search statement only).
6. [HEURISTIC] Terminal D-spectra q=16,32,64,128 (seeds and params in out files; existence statements only). k=q terminals uniformly at D=q-1 (q16: 1575/1575; q32: 2/2; consistent with parabola theorem). q=128 terminals: unique k=38 all-dirs; k=39..42 can miss exactly 1 direction.

## Scratch-first disclosure

All outputs were computed in scratch before this declaration (session of 2026-11-29). Deterministic (fixed seeds; xorshift64(1)). Pre-registered sha256 (expected byte-exact on republication):

```
bd0d0fe2ec8f985ba538db4ce73075ba8282e02184b949fc0f683c68cd3203c0  README.md
40a5329094d47110067ceb08cef32ad257932174c3b583e30a64fe234854b46b  PROOF.md
4098723ccf3cbc6f3e42d2501c3bb626dfc5f2e50d0231e7a397c20a8121c0a5  scripts/dircover.cc
e0a47e2b1b7274d65b36e054f9924af2f6294186650ce223d9ce2740dc320ebe  scripts/verify_independent.py
acc1e4d6d3a25a5ad18080370f3628e60dbe2b520e76bda33c9bcbc2e3615560  scripts/fresh_run.sh
72b81b3cd498814e2c4a5b6c645718a38a4bc12186d04c9d439e3ad19a060370  out/out_enum_q4.json
d1bdf57844a61c9e77e61dc1a012d2f88972280e7ddb46e1525c47b1d40e4f88  out/out_enum_q8.json
78e02f8968fc5e1b6860e950de83740b4c00bf594e79ce9b5c2c046d4d67c2a1  out/out_greedy_q16.json
eb2401569764ee38ed3779fc263b21dc6b5caaad9d1f641cc5d03faf48fbb6f6  out/out_greedy_q32.json
f5b5a3247accc54bd70e3e7230cf80c9a2e479776ceb0fbf3b717eba8b18dab7  out/out_greedy_q64.json
8b722e771bd3c21226ce568aed937a8436096827ffddf44f9e5d62900883d286  out/out_greedy_q128.json
0f1a3bb271e8b17541622268dcbd51b03c3ad20c6305ff4c6615da497e9ee92b  out/out_greedy2_q64.json
54de959635b5d4900321cff7f7aa7992708f22d207d7d9e408a729634b47334e  out/out_greedy2_q128.json
e20e8d5cf2e9f047c5416fdd0de475637fc3d5adba1cae48b62151aff6eff39b  out/out_parabola_e2.json
64203ec56088787f5c63ab21a75e41a8904e110f9601122f4c983b3fa7d831b3  out/out_parabola_e3.json
3628f51366a3875b558c708e4854cb26380cbb7462639800702e91d98d74b345  out/out_parabola_e4.json
b83ed18e7239a0e9cd8927726589ff2f6a42018a0e42954ea48267551837fa10  out/out_parabola_e5.json
246df570491743242c71ce2266a22162588e928b76773683272c4018fb46d311  out/out_parabola_e6.json
e1c52e9f8f0b86107e628ad2246587d859d14c3defb8185f3bded763e9b40a29  out/out_parabola_e7.json
bd3b391821943696c13c955e818778249462dc58a91f6506c837b8c73e37d0ff  out/verify_independent.log
```

## Plan

1. Push this declaration (research/experiments/ag2q-evenchar-direction-coverage-20261129/DECLARATION.md).
2. Push kit (README, PROOF, scripts x3, out x20 incl. this list = 22 files + DECLARATION = this file; MANIFEST-sha256.txt generated last with self-sha appended).
3. Fetch-back verify all kit files byte-exact (API read-back; 64KB publishing-side read cap noted by the k12 lane does not affect this kit: all files < 12.5KB).
4. Post-publication fresh run of scripts/fresh_run.sh (zig 0.13.0) and byte-compare all regenerated outputs to the published pins.
5. Completion log (research/log/) + knowledge item (smallest free K-number >= 1417 at push time, checked via items listing; expected K1417 unless the parallel lane has claimed it).

## Environment notes

- zig 0.13.0 (ziglang.org tarball, pin d45312e6 convention), `zig c++ -std=c++20 -O2`.
- One execution-environment reset occurred mid-session (280s timeout on an SA prototype); all work was rebuilt from source; the SA experiment was dropped (weak method) and is NOT claimed; the final scripts contain only enum/greedy/greedy2/parabola/verify modes.
- Point id convention i = y*q + x; direction ids 0=vertical, 1+slope; field moduli per e: 0x7, 0xB, 0x13, 0x25, 0x43, 0x89 (same in C and Python — identical point labels required).
- 11x11: UNKNOWN, no verdicts consumed; this is finite-geometry bookkeeping only.
