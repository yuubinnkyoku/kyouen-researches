# 2026-12-22 registry addendum-2 (1500z session, long-term lane)

Session: 1500z long-term lane. Second deliverable of this session (after
the battery-era WIN-children xcheck, see
research/log/2026-12-22-winchildren-xcheck-1500z.md).

## Context

The 1450z registry addendum left: 1,993 verdict rows / 88 WIN / 94 kits
with verdict CSV / 14 in-flight, with re-aggregation deferred until
further in-flight kits publish verdict CSVs. At 15:25Z the class-12213
battery published its closure verdict CSV (57 rows, 1 WIN 45072, 56
LOSS(2) two-impl), firing the trigger.

## What was done

1. Fetched the 12213 verdict CSV (git blob sha 05e0a5dc..., CRLF as
   published), the 0900z base registry (sha256 dc0be814..., 1,927 rows)
   and the 1450z addendum new-rows CSV (sha256 03988159..., 66 rows);
   all byte-exact vs published pins.
2. build_addendum2.py: incorporated the 57 rows with a kid+kit_class
   duplicate check against the 1,993-row union baseline (0 dups);
   upgraded the 45072 WIN row to verdict-CSV-backed; re-verified the
   in-flight sweep (14 kits, done counts unchanged vs 1450z, 0
   stop-first-win markers). Outputs byte-exact across 2 runs.
3. Cross-referenced the 45072 upgrade with this session's xcheck kit
   (second-host fresh-cold node-exact reproduction of 45072, 162806 and
   309954, 173 checks 0 fails).

## Updated totals

verdict rows 1,993 -> 2,050; WIN rows 88 (unchanged count, 45072 now
CSV-backed); kits with verdict CSV 94 -> 95; in-flight 14 -> 13.
u61/u62 citation-closable sets unchanged.

## Epistemic state

- 11x11 empty board: UNKNOWN (unchanged). Verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's alone.
- check.py/build.py not run (no repo checkout; n11-lane convention). PC
  unreachable (scheduled task).

## Lessons

- (a) The 256KB registry CSV transfers cleanly through the
  fetch -> base64 (12 chunks x 30k chars) -> file_system.bash decode ->
  local file path; sha256 verified against the 1450z addendum MANIFEST
  pin with no CRLF restoration needed (the file is LF-normalized on
  main). The chunked-b64 write path from run_typescript avoids relaying
  large content through the model context.
- (b) The in-flight sweep done counts were identical to the 1450z sweep:
  the 14 old in-flight kits are all stalled (their sessions went silent;
  takeover decisions remain with future sessions per convention).

## Resume notes

- Next re-aggregation: when further in-flight kits publish verdict CSVs
  (watch the u61-band battery closures: 13547, 3610, 3822, 4596, 9176,
  6860, 6961, 9378, 9710, 9809 and successors).
- All four battery-era WIN children (907132, 309954, 162806, 45072) now
  have second-host node-exact reproductions; future WIN children should
  get an xcheck before being treated as registry evidence.
- Artifacts:
  research/experiments/n11-published-winchild-registry-addendum2-1500z-20261222/,
  research/claims/2026-12-22-1500z-registry-addendum2-claim.md.
