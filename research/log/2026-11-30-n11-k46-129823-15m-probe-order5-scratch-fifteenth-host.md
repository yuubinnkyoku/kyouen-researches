# n11 k46 (probe_order 5) s5 129823 15M pre-adoption scratch — FIFTEENTH HOST (2026-11-30)

Non-commit pre-adoption scratch measurement of the first
class-5343 worklist candidate that no session had published at this
host's start: probe_order 5, s5 index 129823, key
`1171516445255794692:0`, legal 88, row taken verbatim from the
published k41 415129 premeasure worklist (probe-worklist.csv,
pin `a01c404a...`, line `5,129823,1171516445255794692,0,88,5343,46,4,59,4`).
This is the same non-commit pre-adoption scratch format as the
published k43/k44/k45 scratches.  NOTHING here adopts a row,
consumes a verdict, or claims a board outcome; the formal WIN-row
treatments for k33/k42/k43/k44/k45 (WIN-stop rule) stay with the
chain owner, and the k42..k45 WIN rows must NOT be folded into SCEN
candidates before that decision (k33 precedent).

## Situation at HEAD

At this host's start HEAD was `c675d3ea...` (the parallel
"fourteenth host" run's k45 scratch commit).  This host had just
published its independent-verification log as commit
`faefd6f1...` (fifteenth-host verification of the k41 premeasure
and k42/k43/k44/k45 scratches; k41 SCEN `c49c0eb1...` and all four
output pins byte-exact, k42..k45 node-exact).  The k46 probe row
below was UNPUBLISHED at that point.

## Probe row and input

- worklist row (k41 pm probe-worklist, published bytes):
  `5,129823,1171516445255794692,0,88,5343,46,4,59,4`
  (probe_order 5, serving class 5343, class_unknown_now 46,
  closure_first 4, closure_third 59, membership_class_count 4).
- input csv `target,0,5,1171516445255794692,0,88,0,0,0,0,0`
  sha256
  `cdd84899d9859ea5a2971e96e6d6b313eb0bd1026dc034ea38d392e242f6eddf`.

## Gate measurement (fifteenth-host binary, 4 fresh-cold passes + runner pair)

- Gate binary `53a85ace...` (zig c++ -std=c++20 -O2 from the pinned
  gate trio at commit `154f3b7a...`; k18 calibration raw
  `04975a19...` replayed byte-exactly earlier this session, same
  binary).
- 4 fresh-cold passes at the 15M budget: ALL FOUR
  `replay,0,5,88,0,15000000,1,14303810,<wall>,1171516445255794692,0`
  — **WIN(1), nodes 14,303,810 = 95.4% of the 15M budget** (no
  budget exhaustion), wall_s 28/30/30/29 (raw sha variants
  `a049f7bf`/`781fbf36`x2/`6de0f912`; node fields identical on
  all four).
- Runner (2 fresh-cold passes, pinned expected):
  **GATE-PASS `88,15000000,1,14303810`**; runner pair raw outputs
  byte-identical (`781fbf36`/`781fbf36`, wall_s 30/30).

## third_impl.js pair (independent implementation)

Both passes
`third,r0,5,88,88,1,16976575,8935079,<wall>,1171516445255794692,0,clean,quads=95670,ttOverwrites=12782271,memoPower=22`
— **WIN(1), nodes 16,976,575, expansions 8,935,079, legal 88 ==
88 clean**, pair node-identical (wall 48.54/50.68 s).

Two independent implementations (C++ gate, JS third_impl) agree on
WIN(1) for this row.

## Hypothetical closure implications (owner-pending; NOT adopted)

Measured with the fifteenth-host offline measurer (calibration
against published k36..k40 unions and k39/k40 full frames: ALL
PASS, reproduced again this session).  Hypothetical chain = k41
SCEN `c49c0eb1...` + hypothetical WIN rows k42..k45 (owner-pending)
+ this row's WIN.  Per-step frames reproduced the published k42..k45
hypothetical deltas (owner unions [523,527,2632,5343],
[2042,5343], [3425,3426,5343,27532], [3535,3536,5343,28079]; 5343
direct 26->25->24->23->22), then for this row:

- **owner union of s5 129823 = [3643, 3644, 5343, 28525]**
  (co-owners 3643/3644/28525 OFF-LADDER in the published ladder).
- class 3643: cost 110->109, direct 52->51.
- class 3644: cost 111->110, **direct 64->64 non-drop** (fifth
  instance of the double-non-drop-era pattern after
  k34/k37/k38/k39/k40-style non-drops; same bookkeeping-only
  reading).
- class 28525: cost 109->108, direct 58->57.
- **class 5343: cost 42->41, direct 22->21** — would be the FIFTH
  consecutive class-5343 WIN in the hypothetical chain
  (k42..k46), all owner-pending.  5343 direct is still 21/32 after
  this row: the direct frontier is still far from closure.
- hypothetical cache (this host's row serialization convention)
  `d1ee9a1d...` (6,954 rows).  NOTE: the parallel host's published
  hypothetical cache pins (`ffdf489b`/`dfba0a06`/`7616a450`/`287d73d6`
  for k42h..k45h) use its own serialization convention and are not
  directly comparable to this host's `e42b40d5`/`d70a872b`/
  `9ff566ef`/`d3d608ec`/`d1ee9a1d` pins; every owner-union,
  cost and direct VALUE above matches the published values.

## Host-difference disclosure

Same as the fifteenth-host verification log: this host's gate
binary sha (`53a85ace...` vs the fourteenth host's
`0b949db3...`), clone docstrings, wall_s fields and wall-straddle
raw-sha variants are host-specific bookkeeping.  Every node-level
and verdict-level field is this host's own fresh measurement; there
was no published k46 measurement to compare against at run time.

## Claim status

NO verdict claimed or consumed.  The standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (5343, 3643, 3644, 28525, 12264, 12305, 12344, 34769
and all others): UNKNOWN.  Nodes and wall_s are bookkeeping, never
verdicts.  The k42..k46 WIN rows must NOT be folded into SCEN
candidates before the chain owner's WIN-stop ruling (k33
precedent).

## Reproducibility notes for the next session

- Next probe candidates (class 5343, from the k41 pm worklist):
  probe_order 6 = s5 135236 `1171516445255794696:0` legal 95,
  probe_order 7 = s5 140489 (legal 85),
  probe_order 8 = s5 142299 `1747977197559218176:0` legal 91.
  The 15M budget sufficed for probe_order 5 (14.3M/15M), but the
  k44/k45 precedent (15M exhaustion, 25M WIN) means later rows may
  need 25M; measure 15M first, escalate to 25M on result 0.
- Re-fetch latest main before any further step (hourly parallel
  runs; the parallel host may publish its own k46).
- Gate invocation is `--exact-replay=<csv>` (NOT `--replay-csv`);
  the runner lives at kit `scripts/gate_runner.sh` (not the kit
  root copy, whose `dirname $0/..` resolves differently).
- After an environment reset the working tree
  `/home/user/lane74/` may be lost; every pin needed to rebuild it
  is in the published logs.
