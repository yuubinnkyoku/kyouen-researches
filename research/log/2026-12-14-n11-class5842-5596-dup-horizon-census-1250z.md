# n11 class-5842/5596 dup-horizon census (1230z session, third publication; 2026-12-14)

Session: 2026-12-14 long-term-lane session (1230z slot). This log
covers the session's third and fourth publications: the r7027
dup-pin side-measurement kit (completion record; the pre-start claim
is `2026-12-14-n11-r7027-duppin-side-measure-claim-1250z.md`,
commit fd8167b3) and the dup-horizon census kit that discovered the
r7027==r351 pin in the first place.

## Publication 1 (recap): r7027 dup-pin side kit

- Kit `research/experiments/n11-r7027-duppin-side-1250z-20261214/`
  (22 files, commit 2384c995). Measurement: gate 4-pass @15M 4/4
  node-exact `92,0,15000000,1,10602098` (pass 1 @10,602,098), third
  A/B pair @15M node-identical result=1 @12,400,367, ttOverwrites
  8,206,063, clean — identical to the 78th-host r351 ledger values
  (WIN-form row, cross-reset verified at its own publication).
  R7027DUPPIN_OK 71 checks BAD=0, verifier run twice byte-identical.
  Fetch-back 22/22 verified (string-identical; empty .err files via
  git blob SHA + MANIFEST pin, per the 0-byte get_file_contents
  limitation).
- Epistemic note repeated: result=1 is a per-row df-pn gate result
  for one probe position, NOT a board verdict; nodes are df-pn
  ledger counts, not distances; both rows remain adoption-pending
  scratch; verdicts NOT consumed; WIN/LOSS adjudication is
  chain-owner only.

## Publication 2: dup-horizon census kit (this log's main subject)

- Kit
  `research/experiments/n11-class5842-5596-dup-horizon-census-1250z-20261214/`
  (7 files, commit e50c0849). Driver
  `scripts/dup_horizon_census.py` re-derives, from the pinned
  worklist (sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
  NOT republished per kit convention — same convention as the
  2026-12-07 dupkey-census kit), the complete dup-key structure of
  the classes around the lane frontier. **DUPHORIZON_OK checks=26
  BAD=0, two runs byte-identical** (run1/run2 logs and JSON both
  identical; the JSON `worklist` field records the basename so the
  output is location-independent).
- Findings C1-C6 (all machine-checked):
  - C1: full-worklist census reproduces the 2026-12-07 numbers
    exactly (63,758 rows, 59,962 unique keys, 3,597 dup groups =
    3,398 pairs + 199 triples, 7,393 involved rows).
  - C2: class 4137 (rows 2276-2331) has exactly 2 dup pairs
    (r2317==r350, r2328==r7026) — both now discharged/corroborated;
    the 4137 pincheck coverage is complete.
  - C3: class 4725 (rows 2332-2387) has exactly 2 dup pairs
    (r2377==r363, r2380==r7038) — both already documented in
    pincheck_4725_completion.sh; the 4725 pincheck coverage is
    complete.
  - C4: **class 5596 (rows 2388-2443, the NEXT lane after 4725) has
    ZERO dup pairs** — the 176th lane staging needs no pincheck
    obligations and expects no free cross-checks from dup keys.
  - C5: class 5842 (rows 7014-7072, lane not staged) has exactly 3
    dup pairs: r7026==r2328 (discharged, fd621400), r7027==r351
    (discharged, 2384c995), r7038==r2380 (arms when lane4725 measures
    r2380). The future class-5842 lane pincheck should include all
    three pins; two of three are now pre-verified by independent
    side measurements.
  - C6: frontier class RLE (rows 2276-2500): 4137 [2276-2331],
    4725 [2332-2387], 5596 [2388-2443], 6239 [2444-2499], 7791
    [2500]. The 176th lane is class 5596, the 177th class 6239.
- Fetch-back: all 7 files string-identical to the local kit
  (README 4446B, MANIFEST 539B, sha256 pin 85B, census JSON 1726B,
  run logs 30B x2, driver 7558B).
- Discovery provenance: the r7027==r351 pin was found by this
  census, was present in no pincheck script or dup ledger on main
  at discovery time (the 12-09 dup-ledger closure covers only the
  14165/14170 family), and was discharged the same session by the
  r7027 side measurement (publication 1 above). The claim log
  (fd8167b3) was published before measurement start, per protocol.

## Epistemic state

Standard 11x11 empty board UNKNOWN (unchanged). This kit is a
machine-checked structural fact about the pinned worklist plus
status bookkeeping for already-published measurements; no new
mathematical claim, no verdict consumed, no WIN/LOSS adjudication
(chain-owner only), all rows adoption-pending scratch. check.py /
build.py not run (no repo checkout in sandbox; n11-lane
convention). User's computer unreachable (scheduled task run).

## Next resume

- class-5842 lane (rows 7014-7072) is not staged; when staged, its
  pincheck should carry all three pins (r7026, r7027, r7038), two of
  which are now side-pre-verified.
- The next lane after 4725 is class 5596 (rows 2388-2443, 56 rows,
  dup-zero: no pincheck obligations).
- lane4725 progress/harvest belongs to the lane-owning session;
  the r2380 measurement there arms the r7038==r2380 pin.
