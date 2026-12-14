# n11 4725 esc-battery resume + lane relaunch claim (1221z session, 2026-12-14)

Session: 2026-12-14 ~12:21Z long-term-lane session (1221z). Claim
published BEFORE any relaunch, per the 0845z claim protocol.

## Scope claimed

1. **esc4725 battery completion + harvest** (bank
   `_n11-4725-4137-residue-esc-0845z-20261214-bank/esc4725/`, rows
   r2348-r2354, started by the 0845z session ~09:48Z without a published
   start claim; observed but not harvested by the 1105z session under
   the start-time rule). State at claim (machine-checked read-only):
   6/7 rows ESC_DONE two-impl row-closed (r2348 1 @40,628,988, r2349 1
   @21,298,718, r2351 2 @3,279,600, r2352 1 @13,118,150, r2353 1
   @15,791,476, r2354 2 @3,019,966 — all third pairs node-identical,
   all agreeing with their 60M gates). **r2350 only is open**: gate
   resolved 1 @45,536,595 (60M 4/4 node-exact, passes cached), third A
   file empty (0 bytes, 10:44Z env death), third B never run.
2. **class-4725 lane relaunch** (driver frozen 2026-12-13 14:16:29Z
   mid-r2347; lane done r2332-r2346 = 15 rows, r2340/r2341 additionally
   side-resolved by the 1325z watcher kit, r2347 unmeasured,
   r2355-r2387 unmeasured).

No other session has claimed either item (searched main for esc4725 /
r2350 / 4725 claims immediately before this push; only the 1105z
observation log mentions the bank).

## Protocol notes (disclosed before the runs)

- The 0845z session's esc4725 variant script bytes are unrecoverable
  (kwork wiped; never published). This session resumes r2350 with a
  **reconstructed disclosed variant** of the published esc_one4725.sh
  (1325z watcher kit): W= moved to the durable bank dir, BIN= staged in
  kwork (FUSE noexec workaround), plus one hardening edit — **empty
  third output is a hard error (exit 1), never an INDET/cap-escalation
  trigger** (lesson from the 12:09Z bogus esc.done incident on r2325,
  1215z session). The variant's sha256 will be pinned in the harvest
  kit README. The bank's existing raws (produced by the 0845z variant)
  are consumed read-only; r2350's cached gate passes are
  content-validated by the resume guards before reuse.
- esc protocol for these rows is mode=full at 60M directly (no lane-side
  15M/30M ladder exists for r2348-r2354 — the lane never reached them);
  the lane relaunch below will re-measure r2348-r2354 lane-side in due
  order as independent confirmation rungs (r2312 precedent).
- Lane relaunch: `scripts/lane4725.sh` unchanged from the audited lane
  (resume-safe, per-pass/per-row guards, reset-safe binary restore),
  nice -n 19, deadline +3h, 1 CPU-bound driver. Combined CPU load of
  this session: lane driver (1) + r2350 third (1) = 2 concurrent, within
  the <=~4 guideline.

## Pre-relaunch checks (machine-checked this session)

- bin/host_bin 36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb
- third/third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
- input/probe-worklist.csv 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
- facts rows2332-2387-facts.txt: r2347-r2354 keys/legal 8/8 exact against
  the bank esc.log START lines (key=...:0 legal=...).
- No running driver or esc process: /proc scan clean; last lane log
  line 14:16:29 2026-12-13 (START r2347); last bank write 10:44Z
  (r2350 empty third A).
- r2350 gate battery: 4/4 node-exact `101,0,60000000,1,45536595`
  re-parsed from the bank's pp1-4 raws this session.

## Epistemic state

Standard 11x11 empty board UNKNOWN. All rows adoption-pending scratch;
verdicts NOT consumed; WIN/LOSS adjudication is chain-owner only; nodes
are df-pn ledger counts, not distances; INDET is not a verdict.
check.py/build.py not run (no repo checkout in sandbox; n11-lane
convention).
