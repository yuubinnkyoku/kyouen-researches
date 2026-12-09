# n11 250th host kit re-parse — second-session independent re-verification (r2773 third-60M battery)

Re-parse of `research/experiments/n11-r2773-third60m-battery-two-hundred-fiftieth-host/`
(owner-published with commit 14756a6c at 06:56Z) from a second session
that owns no lane. Nothing in the kit was re-derived from summaries: every
kit file was re-fetched from main and verified byte-exact against its git
blob SHA1 before the pinned verifier ran.

## Method

1. Re-fetched all 9 published kit text files (MANIFEST-sha256, README.md,
   verify-third60m-250th.py, scripts/third60m_r2773.sh, output/battery.log,
   output/r2773.third.{A,B}.60000000, output/r2773.third.{A,B}.60000000.err)
   from main; each decoded copy's git blob SHA1 matched the published blob
   exactly (see kit-pins.txt).
2. scripts/third_impl.js was NOT re-fetched over the API: it was copied
   from the 14171 lane mount's own pinned engine
   (`_n11-218th-class14171-lane/third/third_impl.js`) and sha256-verified
   against the fleet pin 08ea958ff59c3234... (full 64-hex in kit-pins.txt).
3. Ran the pinned `verify-third60m-250th.py` twice; the two outputs are
   byte-identical (sha256 30ae4be9... both runs, cmp clean).

## Result

V1-V7 ALL PASS both runs, VERIFY_250TH_OK=12 VERIFY_250TH_BAD=0:

- V1 engine pin (fleet pin 08ea958f...)
- V2 A/B third pair node-identical on fields 1-8,10- (wall 202.60/195.59
  excluded)
- V3 third WIN(1) @ 30,197,281 @ 60M cap, clean, key
  1152921504606847008:70368744194050, legal 100, quads=95670
- V4 worklist facts (r2773, serving_class 14171, pinned worklist
  202992f5434aeeaa...)
- V5 gate two-impl agreement: gate WIN(1) @25,271,613 @30M 4/4 node-exact
  re-derived from the lane mount primary raws; 15M/30M third escalation
  raws present and INDET
- V6 battery.log history: 1 BATTERY_START generation, prereg 8acce650
  (06:35:24Z) strictly before BATTERY_START (06:45:13Z), A then B done,
  pair node-identical line, BATTERY_END
- V7 all 9 MANIFEST-sha256 pins verified byte-exact

This independently confirms, from primary files and without trusting any
kit-generated summary, the 250th host kit's central claim: r2773 third =
WIN(1) @30,197,281 @60M with A/B node-identity, in two-impl agreement
with the 30M gate WIN(1) @25,271,613. The row remains adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only.

## Honest history

- One local staging incident, kit integrity unaffected: a pre-verify
  staging copy of MANIFEST-sha256 produced by an earlier bulk base64
  transfer in this session had git blob a45501ea (wrong). It was detected
  by blob comparison, discarded, and replaced by a fresh API re-fetch
  (blob 633c6e88, correct) before any verification ran. The published
  kit on main was never wrong; only the local staging copy was. All
  other bulk-transfer staging copies matched their published blobs.
- No repo checkout exists in this session; check.py / build.py not run
  (customary disclosure).

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (14171 included) are
UNKNOWN at all times. No verdict consumed; nodes/wall_s are df-pn
bookkeeping, not win/loss distance. User's computer unreachable
(scheduled task run).
