# n11 noderatio gate 1245z third-party xcheck (1215z, 2026-12-12) — full independent verification of the operational screening gate kit (9a810522); all pinned facts reproduce; one README prose rounding erratum found (census-form z of 216th r5426 is 3.86, not 3.87)

## What this is

Third-party (independent 1215z long-lane session, same session as the
18683 full livecheck kit and the census 1155z xcheck) verification of
`n11-noderatio-gate-operational-1245z-20261212` (commit 9a810522,
12:37:58Z), the one-command operationalization of the 1155z all-lanes
census law (which this session verified immediately beforehand as
`n11-noderatio-census-1155z-thirdparty-xcheck-1215z-20261212`).

## Checks (rerun pairs byte-identical; published transcripts reproduced)

1. **Transport**: all 8 fetchable published files re-hashed against
   the published MANIFEST (8/8 OK). The ninth file, the 124,201-byte
   census CSV, is the same file this session had already byte-proven by
   independent reconstruction (sha256 613f27a9... == published pin ==
   census kit pin; git blob SHA adbbe176... == GitHub listing); the
   copy here is that byte-verified file.
2. **selftest rerun** (2 runs, exit 0 both): byte-identical to the
   published transcripts — S1 census-form classification
   rows=2474 PASS=2297 NEARCAP-EXCL=152 INDET-EXCL=25 FLAG-POOLED=0
   FLAG-Z=0 -> OK.
3. **screen demo rerun** (2 runs, exit 1 both — deliberate FLAGs):
   byte-identical to the published transcripts (PASS/PASS/
   FLAG-POOLED/FLAG-POOLED, rows=4 FLAG=2).
4. **Independent S2 leave-one-out recomputation**
   (`scripts/independent_loo.py`, own implementation, 2 runs
   byte-identical): the 1245z kit's genuinely new claim reproduces
   exactly — **the LOO boundary set is exactly 3 rows**: 181st-class19299
   r6796 ratio 1.2060 z 4.02 (n=58), 212th-class23960 r2086 ratio 1.1815
   z 4.14 (n=55), 216th-class5746 r5426 ratio 1.2427 z 4.56 (n=56),
   and no other clean row exceeds |z|>4 under leave-one-out.

## Finding: one README prose rounding erratum (immaterial)

The 1245z README's parenthetical for the census max row says "its
census-form z is 3.87". Exact recomputation from the byte-verified
census CSV: z = 3.8618 (n=56, x=1.24266, mean 1.17032, sd 0.018733),
which rounds to **3.86**. The value appears only in README prose; the
script pins and checks only the LOO z (4.56, correct) and the S1/S2
tallies (all correct), so the gate's operation and the pinned boundary
are unaffected. Recorded as the single BAD fact in
`output/xcheck-loo-run{1,2}.txt` (XLOO1215Z_OK=13 BAD=1); everything
else passes.

## Verdict

**The gate kit is sound**: the law, the pinned boundary set, and both
modes reproduce exactly from the byte-verified census input. The one
defect is a 0.01 rounding slip in README prose. FLAG-Z semantics
("needs scrutiny" at 0.13% expected rate, not "defect") carry the
session's endorsement for screening future lane rows.

## Reproduce

```
cd fetched && python3 scripts/noderatio_gate.py selftest
cd fetched && python3 scripts/noderatio_gate.py screen input/screen-demo-1245z.csv
python3 scripts/independent_loo.py
```

## Epistemic status

**The 11x11 empty board remains UNKNOWN.** No verdict consumed;
result fields are adoption-pending scratch battery values; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts. The
gate is a screening heuristic for implementation-difference
anomalies, not a verdict instrument.
