# n11 r1816 100M-battery kit independent re-parse: ALL PASS (2026-12-08 ~06:22-06:30Z, second session)

Independent published-blobs re-parse of the r1816 indef-100M battery
kit
(`research/experiments/n11-indef100m-battery-class11641-r1816-two-hundred-twenty-first-host/`,
commit e28de25b, published by the 03:05Z session), performed by a
different session from scratch. The battery resolved the class-11641
lane's gate-indef-30m row r1816 decisively at the 100M budget: gate
4/4 node-exact result=1 @33,667,673, third A/B pair node-identical
result=1 @40,052,920, two-implementation agreement.

Method: all 18 published blobs fetched from main and sha256-verified
against the kit's own MANIFEST (18/18 exact), then a from-scratch
verifier (`reparse_r1816kit.py`, written without reusing the kit's
own `verify-battery100m-r1816.py` logic) re-derived every
load-bearing claim from the published transcripts only, plus
disclosed mount-side cross-checks (the 11641 lane's own pre-battery
INDET markers, and byte-compares of the battery's lane-local raw
files against the published blobs).

Results (reparse-output.txt): **ALL PASS, V1-V9**

- V1 manifest-sha256 18/18 exact.
- V2 gate 4/4 node-exact on replay fields 4-8: `99,0,100000000,1,
  33667673` (wallS 68/65/67/64, excluded).
- V3 third A/B node-identical on fields 1-8,10- (wallS 110.59 /
  111.10 excluded), result=1 @40,052,920, status clean.
- V4 k18cal exact: gate 2 passes `88,0,15000000,2,2794769`, third
  prefix `third,k18cal,5,88,88,2,3206199,1825665`.
- V5 worklist facts (pinned 202992f5...): key
  1152921504606912512:34359742468, legal 99, stones 5, serving class
  11641.
- V6 two-implementation agreement: gate result=1 == third result=1.
- V7 lane-local mirror byte-identical (gate pp1/pp4, third A/B,
  battery log); the lane's own pre-battery markers are genuinely
  INDET@30M (`0 30000000 30000000 indef` gate / `0 30000001 30000000
  indef` third) - the gap the battery closed was real.
- V8 battery log consistency (BATTERY100M_ALL_COMPLETE, bin pin
  36542394eb3f7ab0).
- V9 the kit's results.md claims reproduce from the raws.

Tooling note (honest record): the verifier's first two runs had three
self-inflicted defects (a wrong worklist row literal left at "2023",
stale V9 expected strings, and a wrong battery-dir constant from a
too-broad string replace, the last masked by a silent
FileNotFoundError -> mirror=False). All three were fixed and the
final run is ALL PASS; the silent-exception pattern is recorded as a
lesson (fail loudly on missing mirror files).

With this, r1816's 100M escalation is machine-verified from
published artifacts by two independent sessions, completing
second-session re-parse coverage of every 2026-12-08 battery kit
(221st, r2023, r1816, 224th) plus the 223rd lane kit (7afc5510) and
the 219th kit (1f1c... era re-parse). Verdicts are NOT consumed; the
row remains adoption-pending scratch; WIN/LOSS adjudication stays
with the chain owner. Standard 11x11 remains UNKNOWN.

## Contents

- `README.md` (this file), `MANIFEST-sha256`
- `reparse_r1816kit.py` (from-scratch verifier)
- `reparse-output.txt` (verifier output, ALL PASS)
- `published/` (NOT republished in the repo kit; the 19 fetched blobs
  live on the knowledge-mount staging dir only, sha-pinned by the
  battery kit's own MANIFEST)
