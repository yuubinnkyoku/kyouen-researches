# 2026-12-16 1520z long-lane session: 10237+8247 harvest kits and x5current-1440z third-party xcheck, all-PASS from published data only

Session start ~15:18Z. This session ran as a scheduled task with **no
knowledge mount** (owner PC unreachable; `/local-mount` not attached), so
no lane driving, no measurements, no whole-mount walks were possible.
All work was done from main via the GitHub API: fetch, MANIFEST re-hash,
and fourth-implementation re-derivation from the published raw
transcripts and walk-indexes.

**11x11 empty board: UNKNOWN (unchanged). Verdicts NOT consumed.** All
rows adoption-pending scratch; WIN/LOSS adjudication is chain-owner only;
result=1/2 are per-row df-pn gate results, NOT board verdicts.

## Kit: `research/experiments/n11-10237-8247-harvest-xcheck-1520z-20261216/`

Verified kits: n11-10237-lane-harvest-1420z, n11-223rd-lane-harvest-1330z,
n11-8247-lane-harvest-1420z, n11-x5current-1440z. Headline:
**REDErive10237_OK 86/0 + REDErive8247_OK 21/0 + X5XCHECK1440Z_OK 20/0,
each 3x byte-identical, mutation sensitivity 10/10, zero errata found.**

Key layers (details in the kit README):

- X0 fetch integrity: 17/17 + 15/15 + 17/17 + 11/11 MANIFEST re-hash on
  fetched copies; the 1305z 1-char-drop push-corruption class is ruled out
  for all four kits.
- 10237 re-derivation (new parser, no shared code with the published
  scripts): 56 rows, 4 gate passes/row node-exact, uniform LOSS, r3099
  cross-cap shape exact, two-impl 56/56, results CSV value-exact 56/56,
  k18cal pins exact, driver-log full consistency, cross-kit byte identity
  of all four shared artifacts (independently confirming the 1420z
  addendum), 1330z asm/con 3x byte-identical (cd74f18a/d35e2993).
- **farrow6 claim predictions verified**: all 7 pin values cited by claim
  289a1083 (6 forward partner pins + r3087 backward pin) reproduce
  byte-exact from the published 223rd raws. The predictions were on main
  before the farrow6 lane launched (14:54:39Z claim < 14:54:53Z launch).
- 8247 re-derivation: r2559 gate-side 30M escalation and r2579 third-side
  cross-cap shapes exact, win rows {2558,2559,2560,2587}, 3 cross-dup pin
  rows exact, published PIN_CHECK/LOGVOUT/X5 run logs consistent.
- x5current-1440z: all three published walk-indexes hash-verified
  (c0de406c / f9fd4d88 / b47cd116); +174/0-gone with exact per-directory
  attribution; 6 far rows absent / 6 partners measured at 14:41Z;
  **r63237/r18018 birth boundary independently confined to (13:52Z,
  14:41Z] from published walks alone** (no mount), confirming the 1400z
  session's boundary result by a second route.
- Mutation log: 10/10 single-field corruptions detected (4 x 10237, 3 x
  8247, 3 x X5) on scratch copies; published kits untouched.

## State observed at session start (from main)

- farrow6 lane (all 6 X5 forward-side open far rows): FARROW6_DONE
  15:00:38Z, 6/6 two-impl, dup_pin_exact 6/6 per the harvest claim
  (0b8c0bc7); **farrow6 harvest kit not yet published at 15:30Z** — its
  xcheck remains open (this session verified the claim's predictions, not
  the measurements).
- 4725/8816/6239 orphan-lane resumes re-claimed by the 1505z session
  (11504911); a 1500z session claimed an r2378 indef-escalation battery
  (a54d2975, 4725 lane residue). Mount availability appears restored for
  some parallel sessions.
- 8816 dup pairs r2651=r5494 / r2667=r12397 still unborn at the last
  published walk.

## Next resume

1. farrow6 harvest kit (pending from 1330z): third-party xcheck once
   published — the measurement raws, dup_pin_exact 6/6, and the
   post-farrow6 X5 re-derivation (expected 0 qualifying / 0 exclusions)
   are the open items.
2. Post-farrow6 X5 open-set re-derivation needs a fresh walk (mount) or a
   published walk-index; from published data the 6 far keys' known dup
   structure is closed pairs, consistent with the expected 0.
3. 185th/222nd/223rd lane verdicts adoption: chain-owner judgment
   (two-impl coverage now includes the farrow6 rows' partner pins).
4. Parallel sessions active (丸129, m22-m23, K0795 audit, r2378 battery);
   re-fetch HEAD before any push, fetch-back verify by git blob SHA.

## Addendum 1 (same session): 10237 output-layer L-checks

Appended 6 checks to rederive_10237.py (86 -> 92, all PASS, 3x
byte-identical): the 1420z kit's pin_run1 (PIN_CHECK 10/0 with r3087
values matching the raws byte-exactly, incl. ttOverwrites=2740073 /
memoHits=4057728), logvout_run1 (9/0), x5_run1 (X5HARVEST10237_OK 31/0,
open set identical to the 1440z derivation), walk-summary-1450z (6,968
markers, 9327d442, +37 reconciliation 28+8+2-1), and the published walk
chain monotonicity 6,785 -> 6,882 -> 6,959 -> 6,968. MUT-L (pin_run1
PASS-line corruption) detected. Kit README/MANIFEST updated in the same
push.

## Addendum 2 (same session): log census + r3077/r3085 forensics, 1330z-kit README erratum

Resolved the residual left open in section 1 (38 gate lines vs 40 START
lines in lane10237.log) and found one provenance erratum:

- r3077's gate line is absent because its gate 4-pass (wall sum 73 s)
  predates the log: computed by the 1105z original launch (died
  ~11:50Z); resume-1 silently skipped existing gate raws and ran only
  the third pair (window 21 s = third A+B 19.63 s). Driver model
  confirmed twice: r3085's resume-2 restart also silently skips the
  gate and re-ran third.B only (41 s window ~= B 41.24 s; A kept).
- Bonus forensic: r3085 gate line 13:32:09 + third.A wall 40.86 s =
  13:32:49.9Z = the disclosed resume-1 stall onset ~13:32:50Z to the
  second; resume-2 relaunch 13:56:51Z matches the "23+ min zero-write".
- rederive_10237.py extended 92 -> 98 (R8f census 162=2+42+40+38+39+1,
  R8g/R8h coverage, R8i/R8j/R8k wall arithmetic), 3x byte-identical;
  MUT-M (delete r3085 third log line) rc=1 BAD=4, MUT-N (r3077
  timestamp +60 s) rc=1 BAD=1.
- ERRATUM (1330z kit README): "lane10237.log (full, incl. all 3
  launches...)" - the file has 2 of 3 launches (resume-1, resume-2);
  the 1105z original's segment is absent. Provenance wording only; all
  raws re-derived byte-exact in the parent xcheck; verdicts untouched.
- Cosmetic disclosure (own kit): mutation-log.txt has the X5 mutation
  section twice (first XMUT1 empty, then the full set; parent-push
  assembly artifact). Left as published.
