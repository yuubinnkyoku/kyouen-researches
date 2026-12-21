# n11 r7027 dup-pin side-measurement claim (1230z session, addendum; 2026-12-14)

Session: 2026-12-14 ~12:55Z long-term-lane session (1230z, second
claim of the session). Claim published BEFORE any measurement start,
per the 0845z claim protocol. The first claim of this session
(r7026, commit 817dd678) is complete and harvested; this addendum
claim extends the same method to a second, previously-undocumented
pin.

## Scope claimed

1. **r7027==r351 backward dup pin: discovery + early discharge by
   side measurement of r7027.** A worklist-structural dup census
   (this session, kit to follow) found that class 5842 (rows
   7014-7072, 59 rows, lane not staged) has exactly 3 rows with
   duplicate keys: r7026==r2328 (discharged this session, kit
   fd621400), r7038==r2380 (forward pin, arms when the running
   lane4725 measures r2380; already documented in
   pincheck_4725_completion.sh), and **r7027==r351 (class 5830) —
   present in NO pincheck script or ledger found on main (searched
   r7027 / r351 / the key; the 12-09 dup-ledger closure covers only
   the 14165/14170 family)**. r351 was measured by the 78th host
   (2026-12-03, log 2026-12-03-n11-class5830-wl351-wl356...): WIN(1),
   gate 10,602,098 nodes 4/4 fresh-cold @15M, third pair 12,400,367
   / 12,400,367 clean @15M (ttOverwrites 8,206,063), cross-reset
   node-exact on both sides of an infra reset, chain row
   `s5verdict,1729945206864740352,128,5,1,10602098`, extension pin
   b05bcbd5f7cfb1804846ec599caa5d3a1e8d5a8e4ac8d9ab5b5e90266d8e8087.
   r7027 (worklist line 7028: s5_index 153617, key
   1729945206864740352:128, legal 92 — identical to r351's) is
   unmeasured. This claim discharges the pin early: r7027 must
   reproduce r351's node-exact values at the same caps.

Protocol (identical to the r7026 side measurement and the lane
protocol at the same caps):
- gate: 4 independent fresh-cold passes @15M, node-exact on replay
  fields 4-8, expected exactly `92,0,15000000,1,10602098`.
- third: pinned third_impl.js A/B pair @15M, node-identical on
  fields 1-8,10- (wallS excluded), expected result=1 nodes=12,400,367
  pair-identical, ttOverwrites=8,206,063, clean.
Any deviation (WIN/LOSS conflict or node mismatch) is reported as a
FINDING, never smoothed. If the reproduction FAILS, that is a
two-implementation cross-context conflict on a chain-adopted-pending
WIN row and is flagged immediately.

## Pre-start checks (machine-checked this session)

- worklist `probe-worklist.csv` sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
  (pin match). r7027 line 7028 and r351 line 352: identical
  s5_index 153617, lo 1729945206864740352, hi 128, legal 92 — dup
  key confirmed from the pinned worklist, both directions.
- bin/host_bin sha256
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb
  (pin match), third/third_impl.js sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (pin match) — the same staged binaries as the r7026 measurement
  (re-verified by sha256 at run time by the driver).
- No running r7027/class-5842 process; no prior claim on main
  (searched; HEAD at claim time is this session's own publications).
- CPU budget: 1 concurrent gate/third process, nice -n 19,
  foreground (this environment kills background processes at shell
  exit — lesson from the r7026 launch incident). The parallel 1221z
  session runs lane4725 (1 driver); combined load within the ~4
  guideline.
- Input derived from the pinned worklist: `r7027.input.csv` =
  `target,0,5,1729945206864740352,128,92,0,0,0,0,0` (same 11-field
  format as the 4137/4725 lane inputs and the r7026 input).
- Expected wall: ~3 minutes total (gate ~4x20s at 10.6M nodes/pass,
  third ~2x25s at 12.4M nodes/pass).

## Epistemic state

Standard 11x11 empty board UNKNOWN. r351/r7027 results are per-row
df-pn gate results for one specific probe position, not board
verdicts; nodes are df-pn ledger counts, not distances; both rows
remain adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication is chain-owner only. The class-5842 lane, when staged,
will still measure r7027 lane-side in due order; that future
measurement must reproduce the same values (r2312 precedent), and
the lane's pincheck should include all three pins (r7026, r7027,
r7038). check.py/build.py not run (no repo checkout in sandbox;
n11-lane convention). User's computer unreachable (scheduled task
run).
