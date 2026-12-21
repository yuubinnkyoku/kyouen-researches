# class-5842 / class-5596 dup-key horizon census — 2026-12-14 1250z

Worklist-structural dup-key census for the classes around the current
lane frontier, run by the 1230z long-term-lane session after
discharging the r2328==r7026 forward pin (kit
`n11-r7026-duppin-side-1230z-20261214`). The census discovered one
previously-undocumented pin (r7027==r351), which the same session then
discharged by side measurement
(`n11-r7027-duppin-side-1250z-20261214`).

## Findings (all machine-checked, C1-C6)

- **C1**: full-worklist dup census reproduces the 2026-12-07 census
  exactly: 63,758 rows, 59,962 unique keys, 3,597 dup groups
  (3,398 pairs + 199 triples), 7,393 involved rows (11.59%).
- **C2**: class 4137 (rows 2276-2331, 174th lane, complete) has
  exactly 2 dup pairs: r2317==r350 (class 5830) and r2328==r7026
  (class 5842). Both are covered by the 1105z completion pincheck
  (r2317 backward CORROBORATED; r2328 forward DISCHARGED by the
  1230z side kit) — **the 4137 pincheck coverage is complete**.
- **C3**: class 4725 (rows 2332-2387, 175th lane, running) has
  exactly 2 dup pairs: r2377==r363 (class 5830, backward
  cache-sourced) and r2380==r7038 (class 5842, forward). Both are
  documented in `pincheck_4725_completion.sh` — **the 4725 pincheck
  coverage is complete**.
- **C4**: class 5596 (rows 2388-2443, 56 rows, the NEXT lane after
  4725) has **zero dup pairs** — the 176th lane staging needs no
  pincheck obligations and expects no free cross-checks from dup
  keys.
- **C5**: class 5842 (rows 7014-7072, 59 rows, lane not staged, many
  lanes away) has exactly 3 dup pairs, with per-pair status:
  - r7026==r2328 (class 4137) — DISCHARGED 2026-12-14 (1230z side
    kit, commit fd621400: gate 1 @3,771,369, third pair 1 @4,391,254,
    node-exact both ways).
  - r7027==r351 (class 5830) — **discovered by this census; present
    in no pincheck script or dup ledger on main** (the 12-09
    dup-ledger closure covers only the 14165/14170 family).
    DISCHARGED 2026-12-14 (1250z side kit, commit 2384c995: gate 1
    @10,602,098, third pair 1 @12,400,367, ttOverwrites 8,206,063 —
    identical to the 78th-host r351 ledger, which was itself
    cross-reset verified).
  - r7038==r2380 (class 4725) — forward pin, arms when the running
    lane4725 measures r2380 (documented in
    pincheck_4725_completion.sh).
  The future class-5842 lane's pincheck should include all three
  pins; two of the three are now pre-verified by independent side
  measurements.
- **C6**: frontier class sequence (run-length encoded, rows
  2276-2500): 4137 [2276-2331], 4725 [2332-2387], 5596 [2388-2443],
  6239 [2444-2499], 7791 [2500]. The 176th lane is class 5596, the
  177th class 6239.

## Method

`scripts/dup_horizon_census.py <probe-worklist.csv> <output.json>`:
reads the pinned worklist, indexes rows by key (lo:hi; legal agrees
within every dup group — verified: unique-key counts are identical
with and without legal), and checks C1-C6 with hard assertions.
**DUPHORIZON_OK checks=26 BAD=0, two runs byte-identical**
(`output/run1.log`, `output/run2.log`); the JSON output is
deterministic (regenerated identically by both runs; the recorded
`worklist` field is the basename, so the output is independent of
where the pinned copy lives).

## Files

- `input/probe-worklist.sha256` — pin of the worklist this census ran
  against: sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa.
  The worklist itself is NOT republished here, per kit convention
  (same convention as the 2026-12-07 dupkey-census kit); it is the
  same pinned copy every lane staging carries.
- `scripts/dup_horizon_census.py` — the census driver.
- `output/dup-horizon-census.json` — machine-readable results
  (C1-C6, per-pair details).
- `output/run1.log`, `output/run2.log` — verifier twins.

## Reproduction

```
python3 scripts/dup_horizon_census.py /path/to/probe-worklist.csv out.json
# expect: DUPHORIZON_OK checks=26 BAD=0, twice, byte-identical JSON
```

## Epistemic state

Standard 11x11 empty board UNKNOWN (unchanged). This kit is a
machine-checked structural fact about the pinned worklist plus
status bookkeeping for already-published measurements; no new
mathematical claim, no verdict consumed, no WIN/LOSS adjudication
(chain-owner only), all rows adoption-pending scratch. check.py /
build.py not run (no repo checkout in sandbox; n11-lane convention).
User's computer unreachable (scheduled task run).
