# n11 139th host kit 2 (audit-only): second-host verification of the q=7 all-full IE key-packing fix (979102fc), and a finding: the published fixed script is not executable

Experiment date: 2026-12-05. Long-term lane, 139th host execution, second kit
of the session. Audit-only profile identical to hosts 104-138 (no compiler
toolchain, no git binary, direct network 403, node + python3 only, GitHub
via the connector API). No game-theoretic measurement was made in this kit
and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain owner,
nodes/wall_s are df-pn bookkeeping.**

## Scope

The carried-over item "q7 IE fixed orders_allfull.js (979102fc) second-host"
(named open by the 137th host kit 3 log and the fast-lane 7 log): a
second-host verification of the 32-bit key-packing fix in
`four-row-q7-allfull-bonferroni-20261205/scripts/orders_allfull.js`, i.e.
the IE side of the two-algorithm determination of N(20,24).

## Finding F1: the published fixed script cannot run

The published "fixed" `orders_allfull.js` at main HEAD (git blob
5b2b73fbfa8bd29650071a5a19efd494a0bad0b9, identical at 979102fc) references
`POW` inside `main()` (key construction `Smask * POW + packed` and the
byS recovery), but `POW` is a `const` local to `buildSplit()` that is not
returned. Every invocation exits with `ReferenceError: POW is not defined`
before any counting (verified live at m=8). The `orders_m20.jsonl` record
published in the same commit (ms=478531) cannot have been produced by this
exact file; the publishing host must have run a working variant that was
not the one committed. The committed file is otherwise exactly the
documented fix, so this is a one-line omission, not a semantic difference.

## Finding F2: the minimal repair reproduces every published cell it can reach

A one-line repair (add `const POW = 2 ** NC;` in `main` after the
`buildSplit` destructure; `scripts/orders_allfull_repaired.js`, otherwise
byte-identical to the published file) reproduces the published fixed-IE
records exactly - N, the full S order histogram, NC, rows, total_tuples,
subsets_used, dropped_orders; ms excluded - for **m=7..19, all 13 cells
re-run on this host** (m=7..16 in one batch, m=17, m=18, m=19 individually).
This host is roughly 2x faster than the publishing host (m=19: 209-229 s
here vs 492 s published; m=16: 29 s vs 58 s).

## Finding F3: the NC<=16 safety claim verified at its boundary

The published pre-fix script (git blob 9689d29d..., broken packing
`(Smask << NC) | packed` with `>>> NC` recovery) was re-run unchanged at
m=17, 18 and 19: all three agree exactly with the repaired fixed script and
with the published records. m=19 is NC=16, the boundary cell of the
"NC<=16 / m<=19 safe" claim of 979102fc, so the claim is verified at its
boundary on a second host: the fix changes nothing in the safe range.

## Finding F4: the mechanism of the original bug

At NC=17 the broken packing `(0x8000 << 17) | 0` evaluates to 0 in
JavaScript's 32-bit shift semantics and collides with the key of Smask=0,
while the Number key `0x8000 * 2^17 + 0 = 2^32` does not. Smask bits 15, 16
(circle indices 15, 16) are silently dropped at m=20, which is how distinct
Smasks merged and corrupted V(S) into the published Bonferroni violation
(`orders_m20_broken_keypacking.jsonl`: N=2220111863420387084,
subsets_used=2241 vs the fixed 3606).

## Hazard F5: m=20 does not fit this host class's command cap

Two attempts to re-run the repaired script at m=20 both exceeded the 300 s
command cap and the environment reset each time (lane-log resets #10 and
#11). The m=20 cell therefore remains open on the IE side; its value
N(20,24)=2222301771651513197 is already cross-confirmed by the independent
transfer-matrix algorithm (K1715, second-hosted as the 137th host kit 3,
feaf86fb), and the pre-fix m=20 run was not attempted for the same cap
reason. See `output/m20_attempts_note.md`.

## Files

| Path | Role |
|---|---|
| `scripts/verify-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host.py` | offline verification driver (checks [0]-[10], negative controls) |
| `scripts/orders_allfull_fixed_published.js` | the published fixed script, byte-exact (blob 5b2b73fb), not executable |
| `scripts/orders_allfull_prefix_published.js` | the published pre-fix script, byte-exact (blob 9689d29d) |
| `scripts/orders_allfull_repaired.js` | the one-line repair (F2) |
| `output/orders_all_published.jsonl` | published m=7..20 records (blob da1b6559) |
| `output/orders_m20_published.jsonl` | published fixed m=20 record (blob 93786315) |
| `output/orders_m20_broken_keypacking_published.jsonl` | published broken-keypacking m=20 record (blob 52681f4e) |
| `output/rerun_m*.jsonl`, `output/prefix_m*.jsonl` | this host's re-execution records |
| `output/broken_m8.log` | the F1 ReferenceError capture |
| `output/m20_attempts_note.md` | the F5 hazard record |
| `output/second-host-verification.txt` | the driver's output (two runs, byte-identical) |
| `MANIFEST-sha256` | sha256 of every payload file |

## Reproduction

```sh
python3 scripts/verify-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host.py
```

The driver re-runs both scripts live at m=7..14 (about 30 s), checks the
recorded m=15..19 artifacts, demonstrates the 32-bit truncate mechanism,
and re-checks every pinned blob. The m=17..19 and m=20 runs are outside the
driver: m=17..19 are evidenced by their recorded artifacts (re-checkable
against the published records embedded in the kit), m=20 by the hazard
note and the transfer-matrix cross-confirmation.

## Note for the publishing lane / owner

The in-place repair of the published script (add `POW` to the `buildSplit`
return and the `main` destructure, or define `const POW = 2 ** NC;` in
`main`) is left to the publishing lane or the owner; per AGENTS.md the
experiment directory is the publishing lane's primary record. This kit
documents the defect and carries the repaired copy plus the byte-level
reproduction of all reachable published values.
