# n11 224th-kit independent re-parse: ALL PASS (2026-12-08 ~06:10-06:20Z, second session)

Independent published-blobs re-parse of the 224th host kit
(`research/experiments/n11-third60m-battery-r1399-two-hundred-twenty-fourth-host/`,
commit baf9aa52, published by the 04:20Z session), performed by a
different session from scratch. The r1399 third-60M battery closed the
last open corroboration gap of the class-5160 lane (gate result=2
@25,884,778 @30M vs third runlimit:cap at 30M -> third A/B pair at 60M
both result=2 @31,336,736, status clean, node-identical).

Method: all 11 published blobs fetched from main and sha256-verified
against the kit's own MANIFEST (11/11 exact), then a from-scratch
verifier (`reparse_224kit.py`, written without reusing the kit's own
`verify-third60m-224th.py` logic) re-derived every load-bearing claim
from the published transcripts only, plus two disclosed mount-side
cross-checks (the lane's own r1399.done / r1399.third.done markers,
and a byte-compare of the battery's lane-local raw files against the
published blobs).

Results (reparse-output.txt): **ALL PASS**

- V1 manifest-sha256 11/11 exact.
- V2 A/B pair node-identical on fields 1-8,10- (wallS excluded; A
  383.49 / B 330.89).
- V3 result=2, nodes=31,336,736, status=clean, both sides.
- V4 worklist facts: key 1153485622791372804:0, legal 94, stones=5,
  row 1399 (pinned worklist 202992f5...).
- V5 gate agreement: lane gate marker (2, 25884778, 30000000) agrees
  with the battery result; V5b the pre-battery lane third marker was
  genuinely INDET@30M (`0 30000001 30000000 indef`) - the gap the
  battery closed was real.
- V6 lane-local mirror: battery raws, summary and log byte-identical
  to the published blobs (published-blob == lane-local for the whole
  kit).
- V7 stderr benign (node UNDICI experimental warnings only).
- V8 log consistency: two driver generations (the ~04:38Z reset
  incident disclosed in the kit README: pid 423 -> pid 456, A SKIP
  guard confirmed), B done, THIRD60M_R1399_DONE, third pin
  08ea958ff59c3234.
- V9 summary == exactly the two raw transcript lines.

With this, both sides of the r1399 corroboration (gate @30M and third
A/B @60M) are machine-verified from published artifacts by two
independent sessions. Verdicts are NOT consumed; the row remains
adoption-pending scratch; WIN/LOSS adjudication stays with the chain
owner. Standard 11x11 remains UNKNOWN.

## Contents

- `README.md` (this file), `MANIFEST-sha256`
- `reparse_224kit.py` (from-scratch verifier)
- `reparse-output.txt` (verifier output, ALL PASS)
- `published/` (NOT republished in the repo kit; the 12 fetched blobs
  live on the knowledge-mount staging dir only, sha-pinned by the
  224th kit's own MANIFEST)
