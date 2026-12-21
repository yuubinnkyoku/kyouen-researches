# n11 r2023 100M-battery kit independent re-parse: ALL PASS (2026-12-08 ~06:20-06:25Z, second session)

Independent published-blobs re-parse of the r2023 indef-100M battery
kit
(`research/experiments/n11-indef100m-battery-class22637-r2023-two-hundred-twenty-first-host/`,
commit 32e8738d, published by the 03:05Z session), performed by a
different session from scratch. The battery resolved the class-22637
lane's first fully-INDET row (gate+third INDET at 30M) decisively at
the 100M budget: gate 4/4 node-exact result=2 @38,096,570, third A/B
pair node-identical result=2 @45,180,875, two-implementation
agreement.

Method: all 18 published blobs fetched from main and sha256-verified
against the kit's own MANIFEST (18/18 exact), then a from-scratch
verifier (`reparse_r2023kit.py`, written without reusing the kit's
own `verify-battery100m-r2023.py` logic) re-derived every
load-bearing claim from the published transcripts only, plus
disclosed mount-side cross-checks (the 22637 lane's own pre-battery
INDET markers, and byte-compares of the battery's lane-local raw
files against the published blobs).

Results (reparse-output.txt): **ALL PASS, V1-V9**

- V1 manifest-sha256 18/18 exact.
- V2 gate 4/4 node-exact on replay fields 4-8: `101,0,100000000,2,
  38096570` (wallS 195/189/177/174, excluded).
- V3 third A/B node-identical on fields 1-8,10- (wallS 295.23 /
  250.25 excluded), result=2 @45,180,875, status clean.
- V4 k18cal exact: gate 2 passes `88,0,15000000,2,2794769`, third
  prefix `third,k18cal,5,88,88,2,3206199,1825665`.
- V5 worklist facts (pinned 202992f5...): key 1152921504876335104:16,
  legal 101, stones 5, serving class 22637.
- V6 two-implementation agreement: gate result=2 == third result=2.
- V7 lane-local mirror byte-identical (gate pp1/pp4, third A/B,
  battery log); the lane's own pre-battery markers are genuinely
  INDET@30M (`0 30000000 30000000 indef` gate / `0 30000001 30000000
  indef` third) - the gap the battery closed was real.
- V8 battery log consistency (BATTERY100M_ALL_COMPLETE, bin pin
  36542394eb3f7ab0).
- V9 the kit's results.md claims reproduce from the raws.

With this, r2023's 100M escalation is machine-verified from published
artifacts by two independent sessions. Verdicts are NOT consumed; the
row remains adoption-pending scratch; WIN/LOSS adjudication stays
with the chain owner. Standard 11x11 remains UNKNOWN.

## Contents

- `README.md` (this file), `MANIFEST-sha256`
- `reparse_r2023kit.py` (from-scratch verifier)
- `reparse-output.txt` (verifier output, ALL PASS)
- `published/` (NOT republished in the repo kit; the 19 fetched blobs
  live on the knowledge-mount staging dir only, sha-pinned by the
  battery kit's own MANIFEST)
