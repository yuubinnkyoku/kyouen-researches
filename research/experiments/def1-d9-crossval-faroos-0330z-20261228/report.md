# DEF1-D9 cross-validation, s=10 edge, far-OOS s<=37, and V3''/V3''' claim-only batteries (0330z lane, 2026-12-28)

## Epistemic status (repo convention)

CLAIM, not a theorem. All evidence is finite exhaustive enumeration against the pinned
engine (`engine.js`, sha256 `865b2f7168e311792d9c49dd1e96a0ae7f30db6e372631a8d948493dca29b48d`,
the K3513-lineage pin). Envelope of verified agreement: `s <= 37` for both DEF1-D9
formulations below. 11x11 empty-board status: UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain owner's exclusive right.

## What this kit is

An independent re-derivation of the DEF1-D9 point law (deficit-1 D9 point
`H(s-1, X, s-10)`) that started in parallel with the 0200z lane's K3594 publication.
The 0200z lane published first (commit `2e4f2f56`, kit
`research/experiments/def1-d9-law-0200z-20261228/`, envelope s>=11), so this lane's
own extraction is NOT re-published as a competing law. Instead this kit contributes
four addenda that are new relative to K3594:

1. **Cross-validation of the two independent extractions** (`crossval.js`):
   my sig-split-mu2 formulation (`claims_def1d9.js`, envelope s>=10) vs the K3594
   parity-unified formulation (verbatim copy in `claims_k3594.js`). Pointwise
   law-vs-law agreement on the full census s=11..30: **28,490 families, 0 mismatches**.
   Both agree with the engine on all s=11..30 census rows and all s=31..34 OOS rows
   (`oos_dual.js`, 37,644 families, both bad=0). The two mu2 tables (sig-split vs
   parity-unified) are structurally equivalent reformulations.

2. **s=10 edge layer** (`s10edge.js`): K3594's published envelope is s>=11. On the
   s=10 layer (42 families) the K3594 rules, evaluated at s=10, disagree with the
   engine on **6 families**: `[5,3,2] v=2`, `[4,4,2] v=0`, `[4,3,3] v=0`,
   `[3,1^7] v=0`, `[2,2,2,2,1,1] v=2`, `[2,2,1^6] v=0`. This is NOT an error in
   K3594 (s=10 is outside its stated envelope). My formulation (`claims_def1d9.js`)
   covers s=10 correctly: census s=10..30 all 28,532 families bad=0, plus independent
   Python xcheck (`xcheck_def1d9.py`, raw mex recursion without the empty-fiber
   shortcut) 28,532 bad=0, plus TAMPER 14/14 tampered-branch injections detected
   (`tamper_def1d9.js`). Net effect: the DEF1-D9 law envelope extends to **s>=10**.

3. **Far-OOS extension of BOTH formulations to s<=37** (`gen_chunks.js`,
   `oos_chunk_worker.js`, `dual_chunk_worker.js`): s=35 (14,883), s=36 (17,977),
   s=37 (21,637), each checked against both my law and the K3594 law, all bad=0
   (54,497 families x 2 laws). Chunked fresh-process workers because single-process
   enumeration OOMs at s>=35 in the ~1GB container. This lifts the verified-agreement
   envelope of the DEF1-D9 law (either formulation) from s<=34 to **s<=37**.

4. **V3''/V3''' claim-only batteries for the DEF1-D10 point** (`verify_v3dprime.js`,
   `verify_v3dprime2.js`, using `claims_def1.js` = K3593 DEF1-D10 C-child law,
   engine pin verified):
   V3'': `def1d10 = mex{ def1d9claim(A), H-engine(B: DEF1-D8 point H(s-2, X\1, s-10)),
   1^engine(C: DEF2-D10 point H(s-2, X, s-12)) }` verified against the full engine
   DEF1-D10 value on all families s=11..30: 28,490 families, badEngine=0, badClaim=0.
   This is complementary to the K3594 kit's OFF0-D9 C-child reduction: it exercises
   the A-child (DEF1-D9 claim) inside the D10 mex while B and C stay on the engine.
   Note s=11 has z=0 so the C-child does not exist there (C move requires z>=1);
   the battery handles this structurally.
   V3''' (NEW, uses K3596's published `claims_def1d8.js`, sha256-verified against
   the K3596 MANIFEST): the B-child point H(s-2, X\1, s-10) is exactly a DEF1-D8
   point with s_B = s-1 (needs s_B >= 11, i.e. s >= 12), so B can be claimed:
   `def1d10 = mex{ def1d9claim(A), def1d8claim(B), 1^engine(C) }` verified on all
   families s=12..30: 28,434 families, badEngine=0, badClaim=0. The DEF1-D10 point
   is now reconstructed from published claims alone except the C-child (DEF2-D10
   point H(s-2, X, s-12)); DEF2-D10 law is the natural next target. This composes
   three independent laws (K3593 output, K3594 A-child, K3596 B-child) in one mex.

## Files

- `engine.js` — pinned engine (sha256 above).
- `claims_def1d9.js` — this lane's DEF1-D9 law, envelope s>=10 (sig-split mu2).
- `claims_k3594.js` — verbatim copy of the K3594 law (envelope s>=11) for
  cross-validation only; not authored by this lane.
- `claims_def1d8.js` — verbatim copy of the K3596 DEF1-D8 law (sha256
  `1721c08d3b12d11501d6caca28c2f9d27a6ae0f0fa0dec683945089394086f0e`, matches the
  K3596 MANIFEST); dependency of `verify_v3dprime2.js`.
- `claims_def1.js` — K3593 DEF1-D10 C-child law (sha256
  `eb70982a3164d87e12143c8d392d956901fcc2aa681a6ecbd8964eaffab00036`), dependency of
  `verify_v3dprime.js`.
- `census_def1d9.js`, `check_census.js` — census s=10..30 dump and checker.
- `oos_def1d9.js` — single-law OOS runner (s=31..34).
- `oos_dual.js` — dual-law OOS runner (both formulations, s=31..34).
- `gen_chunks.js`, `oos_chunk_worker.js`, `dual_chunk_worker.js` — chunked far-OOS
  machinery for s=35..37 (dual worker checks both laws per chunk).
- `crossval.js`, `s10edge.js` — cross-validation and s=10 edge listing.
- `verify_v3dprime.js` — V3'' battery (A-child claim-only).
- `verify_v3dprime2.js` — V3''' battery (A+B children claim-only).
- `tamper_def1d9.js` — 14-case tamper detection battery for `claims_def1d9.js`.
- `xcheck_def1d9.py` — independent Python re-implementation (raw mex recursion).
- `output/` — captured stdout of every run cited above.
- `MANIFEST-sha256` — checksums.

## Reproduction

```
node census_def1d9.js > census_d9.json        # s=10..30 dump (not in kit, ~1.1MB)
node check_census.js                          # tot=28532 bad=0
node crossval.js                               # law-vs-law + engine, s=10 edge count
node s10edge.js                                # the 6 s=10 edge families
node oos_dual.js 31                            # ... 34 (both laws)
node gen_chunks.js 35 3000 chunks_35
node --max-old-space-size=1400 dual_chunk_worker.js chunks_35/c000.json
node verify_v3dprime.js 30                     # V3'' battery s=11..30
node verify_v3dprime2.js 30                    # V3''' battery s=12..30
node tamper_def1d9.js
python3 xcheck_def1d9.py 10 20                 # parts: 10..20, 21..26, 27..30
```

## Relation to published items

- K3594 (DEF1-D9 law, 0200z lane): confirmed by independent re-derivation; envelope
  extended to s>=10 (with 6 s=10 families requiring the extended rules) and verified
  agreement extended to s<=37.
- K3593 (DEF1-D10 C-child law): its claim is exercised inside the V3'' battery.
- K3596 (DEF1-D8 law): its claim is exercised as the B-child of the V3''' battery (done here, s=12..30 bad=0).
