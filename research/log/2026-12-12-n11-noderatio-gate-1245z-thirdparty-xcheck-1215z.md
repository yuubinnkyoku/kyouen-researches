# 2026-12-12 n11 noderatio gate 1245z third-party xcheck 1215z

Session: independent 1215z long-lane session (same session as the
18683 full livecheck kit and the census 1155z xcheck; continues after
them). Verifies
`n11-noderatio-gate-operational-1245z-20261212` (9a810522, 12:37:58Z),
the one-command operationalization of the census law, immediately
after verifying the census itself.

## Kit: n11-noderatio-gate-1245z-thirdparty-xcheck-1215z-20261212

18 files, 3 transport commits (7a83d5ea + e7c6160b + ecaea0e4) + 1
CRLF fix commit (ebff19ba), fetch-back 18/18 git blob SHA byte-exact.

## Checks (rerun pairs byte-identical)

1. 8 fetchable published files: sha256 vs MANIFEST pins 8/8. The
   census CSV input is the file this session had already byte-proven
   by independent reconstruction (sha256 613f27a9 == published pin;
   git blob adbbe176 == GitHub listing).
2. selftest rerun 2x (exit 0): byte-identical to published
   transcripts. S1 law reproduction: rows=2474 PASS=2297
   NEARCAP-EXCL=152 INDET-EXCL=25 FLAG-POOLED=0 FLAG-Z=0.
3. screen demo rerun 2x (exit 1, deliberate FLAGs): byte-identical
   to published transcripts.
4. Independent S2 leave-one-out recomputation (own implementation,
   XLOO1215Z_OK=13 BAD=1, 2x byte-identical): **the LOO boundary set
   is exactly the pinned 3 rows** (181st-class19299 r6796 ratio 1.2060
   z 4.02 n=58; 212th-class23960 r2086 ratio 1.1815 z 4.14 n=55;
   216th-class5746 r5426 ratio 1.2427 z 4.56 n=56) and no other clean
   row exceeds |z|>4.

## Finding: README prose rounding erratum (immaterial)

The 1245z README says the census max row's census-form z is 3.87;
exact recomputation gives z = 3.8618 -> **3.86**. The value appears
only in README prose; the script's pinned boundary (LOO z 4.56) and
all S1/S2 checks are exact, so the gate's operation is unaffected.
This is the single BAD fact in the LOO transcript.

## Transport lesson (new failure mode, caught by fetch-back)

Batch 3's demo CSV was read in text mode during batch construction,
normalizing its CRLF line endings to LF; the fetch-back blob SHA
comparison caught it (17/18) and a corrective commit (ebff19ba)
restored the CRLF bytes (blob 20007f14 == local). **CRLF-bearing
files must be read with newline='' in every push-batch builder** —
the same lesson as the census CSV chunking, now generalized: the
fetch-back blob SHA check catches what sha256-of-pushed-text alone
would miss.

## Verdict

**The gate kit is sound.** The law, the pinned LOO boundary, and both
modes reproduce exactly from the byte-verified census input; the one
defect is a 0.01 rounding slip in README prose. FLAG-Z semantics
("needs scrutiny" at 0.13% expected rate) endorsed for screening
future lane rows.

## Epistemic status

**The 11x11 empty board remains UNKNOWN.** No verdict consumed;
result fields are adoption-pending scratch battery values; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts.
The gate is a screening heuristic, not a verdict instrument.
