# n11 dup-group machine verification: 8583 / 14170 lanes (2026-12-09 06:17Z)

## What this is

Cross-lane duplicate-key groups involving the 14170 (178th) and 8583
(179th) closure-class lanes, machine-verified from primary raws on
both lane mounts. Session owner per reclaim claim
`research/log/2026-12-09-n11-lane-reclaim-14170-8583-0605z.md`
(commit e4795f65; see that claim for the 0-byte placeholder erratum,
f7e87ad9).

Duplicate pairs were identified at lane-prep time by string-comparing
worklist keys on the pinned probe-worklist (sha256 202992f5..., 63759
rows). This kit re-derives, for every pair with **both sides
measured**, the full gate 4-pass node-exactness and third A/B pair
identity from primary raws, and requires node-exact agreement across
two independent lane drivers (different sessions, same pinned
engines). For pairs with the partner measured and this lane's side
pending, the kit states the node-exact prediction the lane must
reproduce (a strong determinism test, r1717 precedent).

## Result: 26/26 PASS, 0 FAIL (2 runs, byte-identical)

### Fully verified pairs (both sides measured, node-exact on independent drivers)

| pair | class | verdict | gate nodes | third nodes | cap |
|---|---|---|---|---|---|
| r6378 (8583) == r1694 (5535) | 5535 | WIN(1) | 6,836,726 | 7,997,195 | 15M |
| r6379 (8583) == r1780 (6040) | 6040 | LOSS(2) | 3,543,918 | 4,037,547 | 15M |
| r5929 (14170) == r1278 (12857) | 12857 | WIN(1) | 6,295,954 | 7,348,597 | 15M |

All three: key identical in pinned worklist, gate `.done`
node-exact, gate 4/4 passes node-exact both sides, third `.done`
node-exact with `pair-identical` A/B status, third A-side raw fields
identical. r5929==r1278 additionally **fulfils the WIN pin obligation**
recorded in the 193rd-kit (class 12857).

### Open obligations (partner measured, this lane pending)

| pair | class | partner measurement (node-exact prediction) |
|---|---|---|
| r5960 (14170) == r5794 (14161) | 14161 | LOSS(2) gate @11,227,634 / third @13,241,289 (15M) |
| r5967 (14170) == r5910 (14168) | 14168 | LOSS(2) gate @14,766,033 (15M) / third @17,614,366 (30M) |
| r6409 (8583) == r1898 (14338) | 14338 | WIN(1) gate @4,003,684 / third @4,602,586 (15M) |
| r5947 (14170) == r597 (13758) | 13758 | LOSS(2) gate @12,769,284 (15M, gate-only pin) |
| r5954 (14170) == r649 (14103) | 14103 | WIN(1) gate @4,207,891 (15M, gate-only pin) |

When the 14170/8583 drivers reach these rows, their gates must
reproduce the partner numbers node-exact (determinism across
independent sessions and mounts). Any divergence is a WIN/LOSS
conflict alarm, not a measurement.

### No obligation yet

r5969 (14170) == r2779 (14171): both sides unmeasured. Whichever
lane measures first creates the obligation for the other.

## Census note

The two fully-verified 8583 pairs (r6378==r1694, r6379==r1780) are
**new closed dup groups** not yet reflected in the coverage census
(census session `_coverage-census-20261209-0545z/` in flight at kit
time). Census owners should treat these as single coverage events to
avoid double counting.

## Reproduction

```
python3 verify_dup_groups.py        # read-only; exit 0 = all pass
```

Run twice; outputs must be byte-identical. The script reads only lane
mounts under the session workspace (paths pinned in source). No
verdicts are consumed; all rows remain adoption-pending scratch.
WIN/LOSS adjudication belongs to the chain owner only.

## Epistemic status

Standard 11x11 empty board: **UNKNOWN** (unchanged; nothing in this
kit bears on the empty-board verdict). nodes are df-pn bookkeeping
counts, not distances. check.py/build.py not run (no repo checkout;
per lane-kit convention).

## Files

- `verify_dup_groups.py` — verification script (sha256 in MANIFEST)
- `output/verify-output.txt` — run 1 output (26 PASS / 0 FAIL)
- `output/verify-output-run2.txt` — run 2 output (byte-identical)
- `MANIFEST.sha256` — hashes
