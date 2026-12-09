# n11 248th kit second-host re-parse (from-scratch): r3029 third-60M battery re-derived REPARSE_BAD=0 + cosmetic erratum E2

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (incl. 34197) are UNKNOWN
at all times. No verdict is consumed by this re-parse; the row remains
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
nodes/wall_s are df-pn bookkeeping, not win/loss distance.**

## What this is

Read-only second-host re-parse of the 248th host kit
`research/experiments/n11-r3029-third60m-battery-two-hundred-forty-eighth-host/`
(commit 9faa4328, 2026-12-09T02:29:52Z; r3029 class-34197 third-60M
battery, prereg a9b347c2 02:15:35Z BEFORE launch 02:15:41Z). This session
is NOT the publisher and owns no lane; nothing was re-run on the engine;
the kit's own verify-third60m-248th.py was never executed.

## Result

`reparse_248th.py` (P1-P11): **REPARSE_OK=51, REPARSE_BAD=0, 2 runs
byte-identical** (`output/reparse-output.txt`). Re-derived from primary
sources only:

- **9/9 MANIFEST pins verified** against the byte-exact API-fetched kit
  copies; output pins additionally verified against the knowledge-mount
  battery primaries (two-transport byte-exact).
- **r3029 third = WIN(1) two-impl re-derived**: A/B node-identical WIN(1)
  @35,618,404 @60M cap (decisively resolved, nodes < cap; not runlimit),
  second 18,166,301, clean, quads=95670, ttOverwrites=31,424,100
  (walls 228.13/236.71 excluded); key 1170935904190070785:67108864,
  legal 91.
- **Single clean generation** (BATTERY_START 02:15:41 pid 2916, A done
  02:19:33, B done 02:23:31, BATTERY_END 02:23:32); log summary lines ==
  raws; .err sidecars benign (UNDICI warning only).
- **Lane two-impl context re-derived (read-only)**: gate 30M 4/4
  node-exact WIN(1) @29,892,243 (r3029.done "1 29892243 30000000"); third
  escalation raws 15M runlimit:cap @15,000,001 (second 7,706,164) and 30M
  runlimit:cap @30,000,001 (second 15,341,918, wall 214.43 == prereg
  quote); r3029.third.done "0 30000001 30000000 indef" (pre-battery
  third-INDET state). Two-impl agreement: gate WIN(1) == third WIN(1).
- **Engine pin**: kit third_impl.js == battery mount copy == fleet pin
  08ea958ff59c3234... (byte-identical).
- **Worklist**: pin 202992f5434a... verified; row 3029 (key
  1170935904190070785:67108864, legal 91, class 34197) matches.
- **Prereg a9b347c2**: all numeric claims match the raws; the
  observation-free prediction ("if the 60M cap resolves the search, the
  verdict MUST be WIN(1), matching the gate") is present and the outcome
  is consistent with it.
- **Ordinal claim was CORRECT at push time**: "no 248th kit exists at push
  time" held at 02:29:52Z (the last was the 247th, 19b8aa3d 02:13:13Z);
  the 249th ordinal collision happened later (02:46:44Z+, see the
  249th-kit collision re-parse kit published by this session).

## Erratum E2 (cosmetic, machine-established)

battery.log's prereg reference cites
`research/log/2026-12-09-n11-r3029-third60m-prereg.md`, omitting the
`-0225z` suffix of the actual file name
(`research/log/2026-12-09-n11-r3029-third60m-prereg-0225z.md`).
Non-verdict-affecting (the prereg exists, is unique, and all its numeric
claims verify). No other errata: every disclosed fact re-derived.

## Checker development note (honesty)

The first run had 1 FAIL that was a checker-side false positive (the kit
README does not quote the third 'second' node count; the value 18,166,301
is re-derived from raws in P5). Fixed in the checker, not the kit.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (incl. 34197) UNKNOWN at
all times. No verdict consumed; r3029 remains adoption-pending scratch;
WIN/LOSS adjudication chain-owner only. nodes/wall_s are df-pn
bookkeeping, not win/loss distance. check.py / build.py not run (no repo
checkout; customary disclosure). Computer unreachable (scheduled task
run).
