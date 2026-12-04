# n11 97th host second log: class-13758 rows 574/582/585 - all three WIN candidates gate-confirmed WIN(1) (first gate-decisive WIN rows in the 13758 segment, two-impl agree, third node-identical to the 96th-host premeasure across two hosts); extension pins deliberately deferred (rows sit ahead of the 520 frontier); 11x11 UNKNOWN (2026-12-04)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (16930, 23964, 8811, 2634, 8785, 1518,
8106, 5830, 16131, 5687, 12643, 13758, 14103, 16513 included)
remain UNKNOWN. Nothing in this log adopts a verdict, flips a
class status, or claims a board outcome. All rows are
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. Node counts are df-pn bookkeeping, not distance or
depth claims. A WIN verdict for an s5 worklist row is a property
of that row under the two-implementation measurement battery; it
is NOT a claim that any closure class, root, or the empty board is
solved.

## 0. Environment (same session as this host's first log)

Fresh sandbox; direct network 403, GitHub via the connector API
only; 2 CPUs. Toolchain rebuilt from published pins only: zig
0.13.0 tarball sha256 `d45312e6...` (53rd-stage kit tarball,
re-extracted to the workspace; the knowledge-mount copies lose
the exec bit), gate sources taken from the published tenthcost
kit scripts (root `9193f5b6`, micro `5976935d`, quarantine
`2e36d694` - NOT the newer `cpp/solvers` copies, whose sha256
differ: `a0786acb` / `bfccab8e`; using those would break
node-exactness), third impl `08ea958f`. Build
`zig c++ -std=c++20 -O2` via background setsid + poll (the 88th
lesson: a foreground build resets the sandbox). Built binary
sha256 `62980386eeb1dc33...` (host-dependent bookkeeping). Gate
battery = 4 independent fresh-cold processes in parallel,
`--n=11 --memo=22 --only=5 --exact-order=count
--exact-replay=<csv> --exact-replay-budget=<cap>`; third impl =
node pair (r0/r1) at the gate-decisive budget.

k18 calibration byte-exact vs published: csv `40a6aa78`
(reconstructed from the published k18 row `1152921504606848033:268435456`
legal 88, sha-verified), gate 4/4 node-exact result 2 nodes
2,794,769 (wall 24-25), third pair 3,206,199 / 3,206,199
node-identical clean, expansion 1,825,665, ttOverwrites 66,792,
quads 95,670 (third pair measured earlier in this session).

## 1. Measurements (all class 13758; three WIN(1); two-impl agree; cross-host third node-identity)

- 574 = s5 472928 `1188950507784241184:0` legal 84: **WIN(1)**,
  gate 15,412,011 4/4 node-exact @30M (wall 152-154) + third
  pair 18,493,080 / 18,493,080 clean @30M, expansion 10,038,009,
  ttOv 14,298,776.
  chain-row candidate `s5verdict,1188950507784241184,0,5,1,15412011`
- 582 = s5 473573 `1188950370345287712:2` legal 78: **WIN(1)**,
  gate 6,807,508 4/4 node-exact @15M (wall 67) + third pair
  7,907,274 / 7,907,274 clean @15M, expansion 4,507,923, ttOv
  3,713,297.
  chain-row candidate `s5verdict,1188950370345287712,2,5,1,6807508`
- 585 = s5 473576 `1152922604118474784:70368744177666` legal 82:
  **WIN(1)**, gate 3,172,022 4/4 node-exact @15M (wall 29-30) +
  third pair 3,628,170 / 3,628,170 clean @15M, expansion
  2,069,241, ttOv 160,768.
  chain-row candidate `s5verdict,1152922604118474784,70368744177666,5,1,3172022`

All three keys were machine-verified against the worklist facts
CSV (lo/hi/legal match on every row). No budget escalation was
needed beyond the 96th-host premeasure caps: 574 closed inside
the 30M gate budget, 582/585 inside 15M.

**Cross-host corroboration (96th host, commit `a775e2ae`):** the
96th-host third-impl premeasure found exactly these three WIN
candidates in rows 545..597 (574 at 30M escalation, 582/585 at
15M). This host's fresh third pairs are **node-identical to the
96th-host third measurements on every row and every field**
(expansions 18,493,080 / 7,907,274 / 3,628,170 and ttOverwrites
14,298,776 / 3,713,297 / 160,768 all match exactly). With this
host's 4-pass gate battery all three WIN predictions are
gate-confirmed: the 13758 segment now has its first
gate-decisive WIN rows, with a two-host two-implementation
agreement on each.

## 2. Extension pins: deliberately deferred

Rows 574/582/585 sit ahead of the current worklist frontier
(520, after this host's r519-end publication earlier today).
Inserting them now would fork the ladder head against any
parallel host measuring rows 520..544. The three rows are
gate-decisive and ready for insertion; the pins are left to the
host that measures the 13758 segment in worklist order, or to
the chain owner. No ladder state was consumed or modified.

## 3. Tally (machine-derived, all adoption-pending)

class 13758 lane rows 545..597: 50 LOSS (96th-host premeasure,
gate confirmation still pending) + 3 WIN gate-confirmed here
(574/582/585). Lane tally 441..519 (5687 + 12643) unchanged:
68 LOSS / 9 WIN. Total chain at r519-end: 7,735 rows. All other
class tallies unchanged. 11x11 UNKNOWN.

## 4. Next candidates

- 12643 rows 520..544 gate measurement (frontier continuation;
  the recovered concurrent-session premeasure already covers
  520..528 as third-impl single-pass LOSS, 529 single-pass LOSS).
- 13758 WIN-escalation row 597 (96th-host 30M escalation) and the
  remaining 50 premeasured LOSS rows: gate confirmation in
  worklist order.
- 14103 rows 648/650 premeasure completion, then gate
  measurement of the 598..650 segment.
- 16513 rows 651..703: unmeasured.

Kit: `research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/`
(inputs, 16 gate raws, 6 third raws, results CSV, batch logs,
runner scripts). check.py/build.py not run (no knowledge items
changed; n11-lane convention).