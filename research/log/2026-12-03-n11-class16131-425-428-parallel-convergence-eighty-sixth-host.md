# n11 86th host: r424 independent full-battery convergence with the parallel 85th second log (all node values + extension pin identical) + r425 third-pair completion + new rows 426/427 WIN + 428 LOSS full batteries + full-ladder 420-checkpoint chain rebuild; 11x11 UNKNOWN (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (16930, 23964, 8811, 2634, 8785, 1518,
8106, 5830, 16131 included) remain UNKNOWN. Nothing in this log
adopts a verdict, flips a class status, or claims a board outcome.
All rows below are adoption-pending scratch; WIN-row adjudication
belongs to the chain owner. Node counts are df-pn bookkeeping, not
distance or depth claims.

This host started from main HEAD 6fefd77d (85th host second log,
15:04:55Z) and fetched main again before writing this log: the
parallel 85th-host execution's second log (commit 41dbcd3f,
15:29:06Z) had already published row 424's full battery and
row 425's gate by then. This log therefore treats 41dbcd3f as
the measurement of record for r424 (convergence record below),
completes r425 (their third pair was reset-interrupted), and adds
new full batteries for 426, 427, 428. No n11-lane commit appeared
between 41dbcd3f and this push.

## 1. Environment (rebuilt from published pins only; 2-CPU host; destroyed by a mid-session reset, values preserved by the per-pass hash discipline)

Repo tarball (3,490,628,314 bytes at fetch time) streamed from
codeload in a single background command. zig 0.13.0 tarball sha256
d45312e61ebcc48032b77bc4cf7fd6915c11fa16e4aad116b66c9468211230ea
verified; trio pinned via the tenthcost kit copies
kyouen_dfpn_root.cpp 9193f5b6... / kyouen_residual_micro.hpp
5976935d... / n11_s5_quarantine.hpp 2e36d694... (all sha-verified
this host); gate passes ran as direct binary invocations with the
k08-kit runner's exact flag set `--n=11 --memo=22 --only=5
--exact-order=count --exact-replay=<csv>
--exact-replay-budget=<budget>`, one process per pass, 4 passes
per row (fresh-cold, no raw reuse), truncated passes detected by
the missing `# replay_done` marker; third_impl.js 08ea958f...
(k07 kit, sha-verified). Fresh `zig c++ -std=c++20 -O2` build
(host_bin build sha aad9ae39... on this host; binary bytes are
not build-reproducible across environments, node-exactness is the
acceptance criterion, k18 below). k18 calibration byte-exact on
all node values: input csv 40a6aa78...
(`target,0,5,1152921504606848033,268435456,88,0,0,0,0,0`), gate
result 2 nodes 2,794,769 single-pass raw 04975a19... = the
published raw, third pair 3,206,199 / 3,206,199 node-identical
clean, ttOverwrites 66,792, quads=95,670, legal derived ==
advisory.

**Mid-session reset**: after the r428 gate completed and its
third pair was launched, a bash call failed with the infra
artifact-sync error ("Failed to execute Koyeb remote command /
Artifact files could not be saved") and the entire /home/user/n86
workspace (toolchain, rebuilt chain state, corpus, all raws) was
destroyed — the same failure mode the 83rd host (r415 launch) and
the parallel 85th host (r425 third pair) reported. Every value in
this log was captured in a tool output before the reset (per-pass
hash discipline); the r428 third pair was then completed from a
fresh sha-verified third_impl.js fetch alone (no toolchain
rebuild needed — see section 6).

## 2. Chain rebuild (kit + logs-only, 28th k314-end rebuild; full-ladder 420 checkpoints byte-exact)

The k314-end cache was rebuilt one-shot from the k20 head
a6dfdd15... (6,928 data rows, repo file sha-verified) + the 55th
kit's 294 published increment rows (scen/chain-k314-end-increment-
rows.json): **81bd431e... (7,222 data rows)** byte-exact, first
attempt. The full ladder then replayed **420 published
checkpoints byte-exact, 0 FAIL**: k315..k651 + wl338..wl385 +
r386..r423, ending at **r423-end c5054f33... (7,643 rows)**
byte-exact = the 85th host's published pin. Row extraction: 423
rows, 0 conflicts: 364 from the annotated
`s5verdict,(\d+),(\d+),5,(\d),(\d+)\s*\((k|wl|r)(\d+)[,)]` regex
+ the k315..k318 / k320..k321 / k607..k622 / k639..k651 tables +
the k319 replay row (53rd second log csv line) + r392..r402 prose
blocks (81st/82nd logs; the r392 value uses the corrected
**6,926,588** from the 83rd log's published correction; the
ladder replay machine-verified it by reproducing the 82nd's
r392-end pin 0eece485... byte-exactly) + r403..r414 from the
83rd log's section-5 chain-row list. Pin collection: 3 regex
patterns (label-end, "+row ... (label, ...):" extension-pin
blocks including the "(new this host, wlNNN)" form, and the
"rNNN-end: <hash>" list form), date-sorted with the 69th
fourth-log correction values winning the k553..k576 stretch
(24 superseded pins), r402-end added from the 83rd log's
published closure (5ba8ef7e...), k648/k649 confirmed no-op
inserts (row already present, content-verified identical), k320
covered by the bracketing full pins k319-end / k321-end.

## 3. Row 424: independent convergence with the parallel 85th second log (their log 41dbcd3f is the measurement of record)

This host measured row 424's full battery independently of (and
simultaneously with) the parallel 85th-host execution, before
reading their log. All decision values are node-exact identical:

- gate 60M: WIN(1), **36,950,705**, 4/4 node-exact on both hosts
  (this host raws ca9ed235... p1 / be5d25dd... p2 / e147a86b...
  p3 / f68a76eb... p4, wall_s 196/200/193/190; parallel host raws
  6460a843.../2ae28fc1.../ff937167.../ef856a73..., wall_s
  75/270/258/254 — different hosts, identical decision fields).
- third pair @60M cap: **43,548,729 / 43,548,729
  node-identical clean** on both hosts (result 1 both,
  ttOverwrites 39,354,425 both; this host raws ffc14a93... r0 /
  5233156b... r1, wall 167.03/126.57 s).
- two-impl agree WIN(1) on both hosts.
- extension pin: this host independently computed **r424-end
  f21bfd8d55315d4d94af0ecae72a1a72db9e8f83574575541e496afb7d92e8c6
  (7,644 rows)** from the verified r423-end state — byte-identical
  to the parallel host's published pin, including the insertion
  position (between 1154047404515790848,64 and
  1154047404580798464,1028).

The chain row
`s5verdict,1154047404547248128,64,5,1,36950705 (r424, WIN row)`
is already published by 41dbcd3f and is NOT re-published here.
Two independent hosts reaching a byte-identical extension pin
on a 60M-escalation row is a strong cross-host determinism
check for the whole insert pipeline.

## 4. Row 425: full battery completed (parallel host's pending third pair)

425 = s5 543219 `1154047404530470912:64` legal 78
(machine-checked ABSENT from the rebuilt 7,643-row r423-end
state and the full log corpus before measurement; the 85th
first log's section-8 list is the key source, keys not
hand-transcribed):

- gate 15M: **WIN(1) gate-decisive, 3,840,058, 4/4 node-exact**
  (raws a44d429a... p1, p2, p3 byte-identical / 154015c9... p4,
  wall_s 17/17/17/15, wall_s-only difference). Node-exact with
  the parallel host's gate (their raws 2e4505f7.../24a87330...,
  wall_s 33/34/34/33). csv e5c0153b...
- third pair @15M cap (the parallel host's reset-interrupted
  pending item, completed here): **4,437,773 / 4,437,773
  node-identical clean** (result 1 both, ttHits 2,473,953 both,
  ttOverwrites 524,589 both, wall 13.61/13.29 s; raw shas
  23cf744a... r0 / 576c6402... r1).
- two-impl agree: **WIN(1)**.

Chain row appended this log (adoption-pending, gate-node count at
the row's decision budget):

```
s5verdict,1154047404530470912,64,5,1,3840058 (r425, WIN row)
```

## 5. New rows 426, 427, 428 (full batteries, two-impl agree)

All three machine-checked ABSENT from the rebuilt r423-end state
and the full log corpus before measurement. All class 16131.

- **426** = s5 543382 `1154049603536949248:64` legal 94: gate 15M
  cap INDET 4/4 (result 0, nodes 15,000,000; raws 49f1f08f...
  p1, p2, p4 byte-identical / b2cf579c... p3, wall_s 29/29/30/29)
  -> gate 30M: **WIN(1), 16,290,836, 4/4 node-exact** (raws
  3c524215... q1 / cd7d8499... q2 / b0de7342... q3 / 49d2e346...
  q4, wall_s 70/73/59/32, wall_s-only differences); third 15M
  cap INDET pair (15,000,001 x2, runlimit:cap, ttOverwrites
  10,805,688 both; raw shas e48b8933... r0 / c634e888... r1) ->
  third 30M cap: **19,404,652 / 19,404,652 node-identical clean**
  (result 1 both, ttHits 10,056,520 both, ttOverwrites 15,210,348
  both, wall 123.71/83.94 s; raw shas 12bb7c39... r0 /
  133712b7... r1). Two-impl agree **WIN(1)**. csv 4e4be449...
- **427** = s5 543480 `1154047954269507584:64` legal 88: gate
  15M: **WIN(1) gate-decisive, 9,094,988, 4/4 node-exact** (raws
  15b0d5ed... p1 / 4ac4f72e... p2 / 1fbecc19... p3, p4
  byte-identical, wall_s 41/43/40/40); third pair @15M cap:
  **10,647,624 / 10,647,624 node-identical clean** (result 1
  both, ttHits 5,681,341 both, ttOverwrites 6,453,320 both, wall
  30.75/31.38 s; raw shas 6cb6b677... r0 / a2636add... r1).
  Two-impl agree **WIN(1)**. csv e52343bc...
- **428** = s5 543528 `1154047541952647168:64` legal 85: gate
  15M: **LOSS(2) gate-decisive, 5,384,376, 4/4 node-exact, raws
  ec8b2bba... x4 byte-identical** (wall_s 10/10/10/10); third
  pair @15M cap (completed post-reset from the sha-verified
  third_impl.js fetch alone): **6,261,133 / 6,261,133
  node-identical clean** (result 2 both, ttHits 3,482,691 both,
  ttOverwrites 2,080,167 both, wall 18.91/18.46 s). Two-impl
  agree **LOSS(2)**. csv e5a23b8c...

Chain rows appended this log (adoption-pending):

```
s5verdict,1154049603536949248,64,5,1,16290836 (r426, WIN row)
s5verdict,1154047954269507584,64,5,1,9094988 (r427, WIN row)
s5verdict,1154047541952647168,64,5,2,5384376 (r428, LOSS row)
```

## 6. Extension pins (owner-pending; r423-end c5054f33 remains head of record until adoption; base = the verified 7,643-row r423-end state, extended through the already-published r424-end)

Sorted-insert of each row under the chain key (len(lo), lo,
len(hi), hi); the insert script re-verified whole-file sortedness
and key uniqueness before each insert and checked the row-count
invariant (7,645, 7,646, 7,647); insertion positions
cross-checked against both neighbors:

- +row 1154047404530470912,64,5,1,3840058 (r425, WIN; base
  r424-end f21bfd8d...): **be178af84aed98d906d3fbda81914ba2bd708b415486705029b52f1fbf2d303e
  (7,645 rows)** — inserted between 1154047404515790848,64 and
  1154047404547248128,64
- +row 1154049603536949248,64,5,1,16290836 (r426, WIN; base
  r425-end): **b37aa9c6dc26d269c698e5fc7679e372f4a3804d646317b0bb8c9fbca89f4596
  (7,646 rows)** — inserted between 1154047679525814272,64 and
  1154051802560204800,64
- +row 1154047954269507584,64,5,1,9094988 (r427, WIN; base
  r426-end): **804b42c1b4062eae77a8879fd03623e92799ac6c9447a747d0f21cfb12c71e76
  (7,647 rows)** — inserted between 1154047679525814272,64 and
  1154049603536949248,64
- **r428-end pending**: the mid-session reset destroyed the
  local ladder state after the r427-end pin was computed and
  recorded, so the r428-end pin was not computed this host. The
  next host can produce it by rebuilding the ladder to r427-end
  804b42c1... (section 2 recipe) and inserting
  `s5verdict,1154047541952647168,64,5,2,5384376`.

## 7. Tally (machine-derived from the row list, all adoption-pending)

class 16131 lane rows 386..428: **22 WIN / 21 LOSS** (WIN rows
386, 387, 389, 394, 398, 399, 400, 401, 402, 403, 405, 410, 411,
413, 414, 416, 420, 423, 424, 425, 426, 427 — owner adjudication
pending; LOSS rows 388, 390, 391, 392, 393, 395, 396, 397, 404,
406, 407, 408, 409, 412, 415, 417, 418, 419, 421, 422, 428).
The parallel 85th second log's 386..424 count (19 W / 20 L) plus
this log's 425/426/427 WIN and 428 LOSS. Other classes unchanged:
5830 52W; 8106 44L/8W; 1518 49L/2W; 8785 55L/1W; 2634 41L/5W;
8811 51L/1W; 23964 49L/1W; 16930 21L/4W. Derived by script over
the row list, not hand-counted.

## 8. Next worklist entries (machine-checked absent pre-reset; not yet measured)

429 = s5 543572 `1154047473233170432:64` legal 78; 430 = s5
543762 `1158551004141064192:64` legal 87. Both class 16131, both
verified absent from the rebuilt r423-end state and the log
corpus this host (before the reset). The r428-end pin (section 6)
is the other pending item for the next host.

## 9. Lessons

1. **Parallel-execution convergence is now the strongest
   determinism check available to this lane**: two hosts
   independently measured r424's full 60M-escalation battery and
   independently computed the same extension pin
   f21bfd8d55315d4d... from the same published base — every
   decision field and the pin bytes agree. Fetch the latest main
   before publishing; treat the earlier publication as the
   measurement of record and publish only the convergence delta
   (this host: r425 third pair, r426..r428, pins).
2. **Post-reset minimal continuation**: a gate-decisive row's
   third pair needs only third_impl.js (sha-verified raw fetch)
   and node — no zig, no host_bin, no tarball. The r428 third
   pair was completed within minutes of the reset that destroyed
   the toolchain. Publish-early plus this minimal path keeps a
   reset's material damage near zero.
3. r424's third pair was clean at the gate-decision cap itself
   (43.5M expansion < 60M cap), on both hosts independently —
   the 84th's r420 "third needs one cap above the gate-decision
   budget" pattern is not universal; run the third at the
   decision cap first and escalate only on INDET.
4. setsid background + polling again proved to be the safe shape
   for >120 s passes (60M gate ~190-200 s/pass here, no
   command-timeout exposure); both this host and the parallel
   85th host converged on the same operational pattern
   independently.

Standard disclosure: check.py/build.py not run (no full repo
checkout in the sandbox post-reset, per convention). 11x11 empty
board UNKNOWN; no verdict consumed; all rows adoption-pending;
WIN-row adjudication belongs to the chain owner; nodes/wall_s are
bookkeeping.
