# n11 221st-kit independent re-parse: ALL PASS (2026-12-08 ~06:25-06:35Z, second session)

Independent published-blobs re-parse of the 221st host kit
(`research/experiments/n11-third60m-battery-r989-r1814-r2026-two-hundred-twenty-first-host/`,
commit 9a700df3, published by the 03:05Z session), performed by a
different session from scratch. The third-60M battery closed the three
OPEN corroboration gaps of its census: r989 (class 25835), r1814
(class 11641), r2026 (class 22637) - all three resolve WIN(1) with
A/B pairs node-identical at 60M, agreeing with their lanes' 30M gate
verdicts.

Method: all 19 published blobs fetched from main and sha256-verified
against the kit's own MANIFEST (19/19 exact), then a from-scratch
verifier (`reparse_221kit.py`, written without reusing the kit's own
`verify-third60m-221st.py` logic) re-derived every load-bearing claim
from the published transcripts only, plus disclosed mount-side
cross-checks (each row's lane gate marker, and byte-compares of the
battery's lane-local raw files against the published blobs).

Results (reparse-output.txt): **ALL PASS, 19 gates**

- V1 manifest-sha256 19/19 exact.
- Per row r989 / r1814 / r2026: V2 A/B pair node-identical on fields
  1-8,10- (wallS excluded); V3 facts vs the pinned worklist
  (202992f5...) + verdict result=1, status clean - r989 @31,602,512
  (key 1152921504606982208:8, legal 91), r1814 @33,084,666 (key
  1152921504606912512:12292, legal 99), r2026 @34,311,625 (key
  1152921504875548672:16, legal 90); V4 gate agreement with the
  owning lane's r*.done markers (1 @26,328,003 / 1 @27,612,566 /
  1 @29,074,428, all @30M); V5 lane-local mirror byte-identical
  (raws + stderr sidecars); V6 stderr benign.
- V7 log consistency: the published log is the post-~03:14Z-reset
  relaunch generation (disclosed in the kit README): THIRD60M_START
  03:15:29, r989 A/B SKIP guards (measured pre-reset; the raws carry
  the ground truth), r1814 A/B and r2026 A/B done in-generation,
  THIRD60M_DONE 03:30:07, third pin 08ea958ff59c3234.
- V8 summary == exactly the six raw transcript lines.

With this, all three rows' two-implementation corroboration (gate
@30M + third A/B @60M) is machine-verified from published artifacts
by two independent sessions. Verdicts are NOT consumed; rows remain
adoption-pending scratch; WIN/LOSS adjudication stays with the chain
owner. Standard 11x11 remains UNKNOWN.

## Contents

- `README.md` (this file), `MANIFEST-sha256`
- `reparse_221kit.py` (from-scratch verifier)
- `reparse-output.txt` (verifier output, ALL PASS)
- `published/` (NOT republished in the repo kit; the 20 fetched blobs
  live on the knowledge-mount staging dir only, sha-pinned by the
  221st kit's own MANIFEST)
