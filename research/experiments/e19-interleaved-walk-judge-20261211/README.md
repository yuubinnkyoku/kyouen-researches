# e19 interleaved walk-judge kit + route B mid-flight adoption of the w6k measure (2026-12-11)

## Status of the 11x11 empty board

**UNKNOWN.** Nothing in this experiment decides or narrows the win/loss
question by itself. The wave-6k judgment (neg(17305348,12046613), boundD3 114)
is IN PROGRESS; no W line has been produced. The cycle#1 counts reported below
are intermediate walk/judgment state, not verdicts. verdicts are not consumed;
WIN/LOSS adjudication belongs to the chain owner; pn/dn-style numbers and
"solved" counts are neither distances nor outcomes.

## What this is

The e18 two-pass design (pass-1 measure, then pass-2 judgment) has a structural
failure mode: a cycle whose lambda exceeds any session window can never be
closed by a pass-2 that only checkpoints at cycle boundaries. The w6k measure
made this concrete: cycle#1 landed at lambda_1 = 18,277,526,188 steps
(events=0, 210 groups / 225 classes; M line in
`output/w6k-adoption/w6k-cycle1-landing-M-line.txt`), far beyond a session
window, killing the "finish the measure first" route by measurement.

The e19 kit removes the failure mode by interleaving judgment with the walk:

- **walk A** is the e18 pure-CF walk verbatim (O(1) memory, mid-cycle
  checkpoints every `E19_MID_K` steps);
- an **events=0 cycle is judged FREE at close** via the short-circuit
  (judgment output depends only on phase-A data + lambda; the stride/CP work
  is skipped). This was probed byte-identically against the published
  e15JudgeBranch stride path on all 57 S1 branches, and a garbage-stride
  control run was shown to die immediately, proving the base path really
  reads the stride and the short-circuit omits only work that does not affect
  the result;
- an **events>0 cycle is judged by one targeted re-walk** collecting
  CPev/CPpi/T (also mid-cycle checkpointable);
- total cost ~1.1-1.2 * Sum(lambda) instead of ~2 * Sum(lambda), no stride
  memory ceiling, and cycles longer than a session window are closable.

**Route B (mid-flight adoption)**: an e18 measure walk in progress is adopted
by the e19 driver via `convert_e18_to_e19.py`, so no e18 step is lost:
cycle#1 (already closed, events=0) is judged free at resume, and the in-flight
cycle#2 walk state re-enters via the `walkNext` field (resume at the adopted
pos). The adoption window is hard: cyclesDone == 1 with cycles[0].events == 0
(for k >= 2 the e18 ckpt's flat assigned union no longer records which cycle
each group matched in; an eventful closed cycle's event positions are
discarded at close, so it cannot be adopted).

## Kit components (scripts/, all sha256-pinned in MANIFEST-sha256.txt)

- `e15_block_flat_e19.js` — the published e15 flat block with (E19a) the
  probe-verified events=0 short-circuit and (E19b) the cyc.CPpi map path in
  e15CPat (undefined-guarded; does not affect the published e15 cycle-match
  behavior).
- `e19_driver.js` — e19WalkA (pure-CF walk + mid-cycle ckpt), e19Rewalk
  (single re-walk per eventful cycle collecting CPev/CPpi/T), e19JudgeBranch
  (per-cycle judgment at close; closedPending = adopted-cycle judgment +
  walkNext = in-flight walk resumption; E19_PARTIAL / E19_KILLED /
  E19_KILLED_MID thrown only after the ckpt write).
- `convert_e18_to_e19.py` — e18-measure ckpt to e19-judge ckpt. Accepts both
  the cycle-boundary shape and the in-flight walkA shape; for the latter,
  cycle#1's groups are `assigned` minus `midCycle.matched` (cross-checked
  against the census `groups`), and `walkNext {entryKey, hp, hq, pos, events,
  matched}` is carried verbatim. Hard-refuses cyclesDone != 1, eventful
  cycle#1, complete/capExceeded ckpts, and matched/assigned disagreements.
- `make_e19kit.py` — bundle builder (e11 + e13(1..382) + e15_block_flat_e19 +
  e17_main_resume VERBATIM + e19_driver + S1 + sections), pin-checked.
- `my_sections_e19s1.js` / `my_sections_e19gate.js` / `my_sections_e19w6i.js`
  / `my_sections_e19w6k.js` — S1 cross-validation, kill/resume gate, w6i G1
  byte-reproduction, and w6k production sections.

## Machine-verified gates (output/)

1. **S1 57-branch cross-validation** (`e19-s1-xval3.log`): the e19 judgment
   path (V2 lines) reproduces the published e15JudgeBranch stride path (V1
   lines) byte-identically on all 57 in-scope branches, covering all three
   judgment routes (direct lambda<=256, events=0 short-circuit, events>0
   rewalk+CPpi). Normalized sha256 of the compared output:
   b9fdb9f5967570e7c77063672107071c541f76925d0b3fad1eefe93aedd36509.
   E15_TOTAL_BAD=0.
2. **G2-mini kill/resume equivalence** (`e19-gateB3.log`): pos(2197,1945)
   with E19_MID_K=400000; run A (no kills) vs run B (killed at every
   mid-cycle ckpt, including two kills during the rewalk of the eventful
   cycle) produce byte-identical final S2 blocks (sha256
   48d898e57c4265424321b745fd37902d46f15d728a080f5a5fd3b08091ebd29,
   `gateA2-reference.s2`).
3. **Boundary adoption gate** (`e19-adopt-gate.log`): an e18 KILL_AFTER=1
   boundary ckpt of pos(2197,1945) is converted and resumed; the W line is
   byte-identical to the reference.
4. **walkNext adoption gate** (`e19-adopt2-gate.log`, the exact production
   shape): the boundary ckpt is resumed with E18_KILL_MID=1 E18_MID_K=100000
   to produce a cycle#2 in-flight walkA ckpt (pos=100K, assigned=154), which
   is converted (cycle#1 = 149 matched + entry = 150 groups, cross-checked;
   walkNext pos=100K matched=4) and resumed: cycle#1 judged free, cycle#2
   resumed mid-flight and closed with events=1 (rewalk judgment), cycles#3-4
   walked fresh. The S2 block is byte-identical to the reference
   (`gateA2-reference.s2`), and the final ckpt is complete=true cyclesDone=4
   assigned=432/432 with census [(807820,0,150),(808482,1,120),(404231,0,90),
   (402783,0,72)] — exactly the published cycle facts for pos(2197,1945).

## Route B production: w6k adoption record (output/w6k-adoption/)

At 2026-12-11T03:22Z the w6k e18 measure walker was terminated inside the
adoption window (live ckpt confirmed cyclesDone=1 immediately before the
kill; the process was verified dead and the ckpt byte-stable). The adopted
state: cycle#2 at pos=1.0G with 12 groups matched, assigned=222 (210
cycle#1 + 12 cycle#2).

- `w6k-e18-adopted-frozen.e18m.json` — the frozen adopted e18 ckpt (the
  input of the future byte-pair run 2: an independent conversion + run from
  this same file must reproduce run 1's outputs byte-identically).
- `neg_17305348_12046613_.initial-e19ckpt.json` — the deterministic converter
  output (regenerable byte-identically from the frozen ckpt).
- `w6k-e19-run1-adoption-stream-lines.txt` — the production stream evidence:
  cycle#1 (lam=18,277,526,188, events=0, 210 groups / 225 classes) judged
  free via the short-circuit at resume; the walk resumed at the adopted pos.
- `w6k-cycle1-landing-M-line.txt` — the cycle#1 census fact from the e18
  measure.

The production walker (bundle e19w6k_prod_bundle.js, sha256
06f6561242ea7dcdf39db5d410e620cdc4148f4c4a061079bb973c470bb603e7, built by
`make_e19kit.py` from `my_sections_e19w6k.js`; node --check OK; regenerates
byte-identically) then continued the campaign: cycle#1's judgment recorded
counts unreal=7 catNeither=0 maxLam=18277526188, and cycle#2 advanced past
the adopted pos with mid-cycle checkpoints. The e19m ckpt (walk + judged
state) is the authoritative w6k record; the campaign continues across
sessions with E19_RESUME=1 until a W line lands (no W line exists yet; the
remaining structure is estimated ~1.4T steps at the observed ~12 groups/G
density — an extrapolation, not a measurement).

## G1 (w6i byte-reproduction) — in flight at publication time

A full e19 re-judgment of the published wave-6i branch pos(639097,575521)
(target: byte-identical stdout vs the published w6i run2 except the S2 banner
line) was launched 03:13:10Z and had not completed when this experiment was
staged. The kit evidence above does not depend on it (the S1 cross-validation
already covers the judgment paths byte-identically against the published
stride path); G1's result will be recorded by the lane that collects it.


## G1 result - w6i byte-reproduction PASSED (collected 2026-12-11T04:16Z)

The G1 gate closed. The first attempt (launched 03:13:10Z on the old-driver
bundle e1eb6303) died to the ~03:40Z environment reset at cyclesDone=9
(its partial ckpt is preserved off-tree; nothing was published from it).
A fresh single-shot run on the final driver (launched 03:44:37Z, bundle
e19w6i_g1_bundle.js sha256
e65443059ac6921059e91ed3d7007e453824b2897813094ba589ae85e6f4c747,
regenerated byte-identically from the published pins via make_e19kit.py +
my_sections_e19w6i.js + e19_driver.js 6199d184) completed in a single
generation at ~04:13Z:

- stdout is BYTE-IDENTICAL to the published w6i run2 (w6i-run2.log, sha256
  8c5140f33f6e48fed1f540c08b5e47d9163a1cb5494b0b947417d756f291cb74) after
  removing the intended S2 banner line (diff clean): the W line
  (classes=624 ... neither=4 ... maxlam=484094384), the neither-point lines,
  and S3 (pinned pre-w6c baseline, remaining===6494, E15_TOTAL_BAD=0) are all
  identical. Raw stdout sha256
  4129fd6d2010641305b8f7af6158d009037b5470b5890d64afc7118c0af8dba5
  (12,219 B) differs from the published 8c5140f3... only in that banner, as
  designed.
- ALL 24 closed cycles match the published w6i cycle census exactly
  (lam/events/groups/classes, 24/24): 23 events=0 cycles judged free via the
  short-circuit and the single eventful cycle#20 (lam=484,038,766) judged via
  one targeted re-walk - all three judgment paths exercised on a full
  production branch.
- the complete e19m ckpt (complete=true cyclesDone=24 assigned=624/624,
  counts catNeither=4 prinLive=10 unreal=350 constr=1 maxLam=484,094,384)
  carries the identical judgment state to the published run.

Evidence: output/g1/ (stdout e19-w6i-g2.log, stream diag
e19-w6i-g2-stream-diag.log, complete ckpt pos_639097_575521_.e19ckpt.json).
With G1 the e19 validation stack is closed end to end: S1 57-branch
cross-validation + G2-mini kill/resume + boundary adoption + walkNext
mid-flight adoption (published at staging) + this full-branch byte
reproduction; the w6k route B production walker drives the same verified
driver. G1 is a verification gate, not a judgment: no W line was produced or
consumed, and the 11x11 empty board remains UNKNOWN.

## Reproduction

```
python3 scripts/make_e19kit.py scripts/my_sections_e19w6k.js <bundle.js>
node --check <bundle.js>
# gates: see the env-var documentation at the top of e19_driver.js and the
# sections files (E19_TARGET, E19_RESUME, E19_MID_K, E19_KILL_MID, ...).
# adoption: python3 scripts/convert_e18_to_e19.py <e18 ckpt> <e19 ckpt>
```

All base-block pins (e11, e13, e15 flat, e17 driver, S1 head) are identical
to the published e18 pass-1 splice (Amendment 10); the two new pinned
components are e15_block_flat_e19.js and e19_driver.js.
