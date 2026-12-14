# n11 r2464 dup-pin side-measurement claim (1230z session, addendum; 2026-12-14 ~13:15Z)

Session: 2026-12-14 long-term-lane session (1230z slot, fourth
claim of the session; the r7026 claim 817dd678, the r7027 claim
fd8167b3 and the lane4725 orphan-reclaim claim 2035e4d4 are all
complete/live). Claim published BEFORE any measurement start, per
the 0845z claim protocol.

## Scope claimed

**r2464==r1430 backward dup pin: early discharge by side
measurement of r2464.** The staged-but-unstarted class-6239 lane
(`_n11-221st-class6239-lane`, staged 2026-12-13 08:30Z, log
`2026-12-13-n11-6239-8247-10237-lane-staging-0830z.md`) documents
exactly one backward pin: r2464 = r1430 (class 5160, key
1153485622791372800:128, legal 84, s5_index 193748 — identical in
the pinned worklist lines 2465/1431, verified both directions this
session from the sha256-pinned worklist). The partner r1430 was
measured by the 167th-class5160 lane: gate 4/4 WIN(1) @3,826,299
@15M node-exact, third A/B pair 1 @4,445,847 @15M pair-identical
(secondary 2,400,744, clean, ttOverwrites 526,125, quads 95670,
memoPower 22). r2464 is unmeasured (class-6239 lane output dir
empty). This claim discharges the pin early: r2464 must reproduce
r1430's node-exact values at the same caps, BEFORE the lane runs;
the lane's own future measurement then gets a third independent
confirmation (r2312 precedent, same as the r7026/r7027 side kits).

Protocol (identical to the r7026/r7027 side kits and the lane
protocol at the same caps):
- gate: 4 independent fresh-cold passes @15M, node-exact on replay
  fields 4-8, expected exactly `84,0,15000000,1,3826299`.
- third: pinned third_impl.js A/B pair @15M, node-identical on
  fields 1-8,10- (wallS excluded), expected result=1 nodes=4,445,847
  pair-identical, secondary 2,400,744, ttOverwrites=526,125, clean.
Any deviation (WIN/LOSS conflict or node mismatch) is reported as a
FINDING, never smoothed. If the reproduction FAILS, that is a
two-implementation cross-context conflict on a chain-adopted-pending
WIN row and is flagged immediately (merge-conflict rule).

## Pre-start checks (machine-checked this session)

- worklist `probe-worklist.csv` sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
  (pin match). r2464 line 2465 and r1430 line 1431: identical
  s5_index 193748, lo 1153485622791372800, hi 128, legal 84 — dup
  key confirmed from the pinned worklist, both directions.
- r1430 ledger re-read this session from the 167th-class5160 lane
  raws: r1430.done `1 3826299 15000000`; r1430.third.done
  `1 4445847 15000000 pair-identical`; third A/B raws
  field-identical modulo wallS; gate pp1 replay line
  `replay,0,5,84,0,15000000,1,3826299,30,...`.
- bin/host_bin sha256
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb
  (pin match), third/third_impl.js sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (pin match) — re-verified by sha256 at run time by the driver.
- No prior r2464 claim/kit on main (searched r2464; the 15 hits are
  the 6239 staging log, the staged-lane dupkey reaudit, and 5160
  closeout kits — none measures r2464).
- CPU budget: the lane4725 driver (1 process, this session's
  reclaim, setsid nice 19) + this measurement (1 foreground
  process, nice 19) = 2 <= the ~4 guideline.
- Input derived from the pinned worklist: `r2464.input.csv` =
  `target,0,5,1153485622791372800,128,84,0,0,0,0,0` (same 11-field
  format as the 4137/4725 lane inputs and the r7026/r7027 inputs).
- Expected wall: ~2-3 minutes total (gate ~4x20s at 3.8M nodes/pass,
  third ~2x25s at 4.4M nodes/pass).

## Epistemic state

Standard 11x11 empty board UNKNOWN. r1430/r2464 results are per-row
df-pn gate results for one specific probe position, not board
verdicts; nodes are df-pn ledger counts, not distances; both rows
remain adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication is chain-owner only. The class-6239 lane, when
launched, will still measure r2464 lane-side in due order; that
measurement must reproduce the same values (r2312 precedent), and
the lane's pincheck already lists this pin (staging README). The
two forward pins of the 6239 lane (r2468==r3627, r2499==r2560) are
NOT touched by this claim. check.py/build.py not run (no repo
checkout in sandbox; n11-lane convention). User's computer
unreachable (scheduled task run).
