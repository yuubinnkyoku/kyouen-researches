# n11 180th host kit 3: second-host verification of the 177th exploratory 100M battery (class-5690 r1079/r1112/r1119)

Verification date: 2026-12-07. Long-term lane, 180th host execution
(same session as kits 1-2; host ordinal re-checked against main at
publish time).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class are UNKNOWN at all
times. No verdict is consumed by this verification; every row remains
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner; nodes/wall_s are df-pn bookkeeping.**

## Scope

The 177th host published an exploratory 100M battery for the three
gate-indef-30m rows of the class-5690 segment 1075-1127 battery
(r1079, r1112, r1119), claiming all three resolve to result=2 at the
100M budget with two-implementation agreement
(`n11-indef100m-battery-class5690-r1079-r1112-r1119-one-hundred-seventy-seventh-host`).
This kit is an independent second-host verification of those claims.
It does NOT re-run the search (both CPU slots were occupied by the
12857 and 8956 lane drivers); it re-derives every verdict-relevant
claim from the published raw transcripts with an independently
written verification script, and cross-checks the upstream 175th
battery records.

## Method

- All 27 published files fetched byte-exact via
  `github_app.get_file_contents` (`resource.text`, the
  line-wrap-safe path established in kit 1; `open_url` is not used).
- G1: every MANIFEST-sha256 entry re-hashed: **27/27 exact, 0
  missing, 0 mismatched**.
- G2-G8: `verify_177th_battery.py` (written fresh for this kit, not
  derived from any 177th code; the 177th published no verification
  logic) re-derives from the raws only:
  - G2 k18 calibration pins exact (gate fields 4-8
    `88,0,15000000,2,2794769` on both passes; third prefix
    `third,k18cal,5,88,88,2,3206199,1825665`).
  - G3 gate 4/4 node-exact per row at budget 100000000, result=2,
    nodes equal to the published values (38,396,204 / 31,866,257 /
    34,012,801).
  - G4 third A/B pair node-identical on fields 1-8,10- (wallS
    excluded), result=2, nodes equal to the published values
    (45,704,905 / 38,062,933 / 40,873,188).
  - G5 two-implementation agreement per row (gate result == third
    result == 2).
  - G6 row identities: key_lo:key_hi and legal match the published
    row identities in every gate pass and both third sides.
  - G7 the lane EXPLORATORY lines carry the same results/nodes as the
    raws.
  - G8 30M-consistency: every resolving node count strictly exceeds
    the 30M budget.
- Upstream cross-check (`upstream-crosscheck.txt`): the 175th
  results-gate-5690.csv records the three rows as verdict=0 (INDET)
  at cap 30M with nodes=30M and third_verdict=None, with identical
  keys/legal — exactly the gate-indef-30m claims the 177th README
  cites, and mutually consistent with the 100M resolutions.

## Result

**ALL PASS, FAIL=0** (`verify-report.txt`). The published exploratory
battery's verdict-relevant claims are independently confirmed:
all three rows measure result=2 at the 100M budget on both
implementations, with 4/4 gate node-exactness and A/B third pair
identity. The pinned 15M/30M battery records remain unchanged (the
177th did not re-publish them and neither does this kit). The rows
remain adoption-pending scratch; no verdict is consumed.

## Incident note (from the 177th README, confirmed consistent here)

The 177th records an environment reset at ~10:0xZ that killed the
first driver mid-battery; the relaunch (10:12:52Z) resumed via the
per-pass replay_done guards (SKIP lines in battery100m.log). The
published log shows the resume banner and SKIP lines; determinism
makes the merged run equivalent to a single run, and every raw
transcript was re-hashed and re-parsed here regardless of which
driver fragment produced it.

## Files

- `README.md` — this file.
- `verify_177th_battery.py` — independent verification script (G1-G8).
- `verify-report.txt` — its output on the fetched published files.
- `upstream-crosscheck.txt` — 175th records vs 177th claims.
- `MANIFEST-sha256` — sha256 pins of the kit files above.

## Reproduction

Fetch the 27 files of the 177th experiment from main (paths in its
MANIFEST-sha256), place them under `published/` relative to the
script, run `python3 verify_177th_battery.py` (exit 0 iff FAIL=0).
