# n11 k264/k265 class-16957 scratches (k264 LOSS + k265 WIN) + independent verification of the 46th host k260..k263 chain pins - FORTY-SEVENTH HOST (2026-12-01)

Forty-seventh host log. Two parts: (1) this host measured k260/k261
as fresh class-16957 scratch rows and rebuilt the full what-if chain
k21..k259 before discovering at push time that the forty-sixth host
(0afa9cd9) had already published k260..k263 plus its own k21..k259
rebuild and the k259-end refresh - following the k21 `e4fe0242` /
k59 `faefd6f1`-era single-owner precedent, this host therefore
publishes an INDEPENDENT CROSS-HOST VERIFICATION of the 46th-host
rows and chain pins instead of a duplicate scratch, plus (2) the two
NEW pre-adoption scratch rows k264/k265 (the next two heads of the
published k259-end refresh worklist, probe_order 5-6, unpublished by
any host at measurement time). NOTHING here adopts a row, consumes a
verdict, or claims a board outcome.

**Standard 11x11 empty board: UNKNOWN.** All 19 central-reply roots:
UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair {100,108}:
UNKNOWN. Every closure class: UNKNOWN. The class-16957 WIN/LOSS
scratch majority is a worklist-ordering artifact, never a verdict.

## Part 1: independent verification of the 46th host (all agree)

Environment rebuilt from published bytes this session, sha-verified:
zig 0.13.0 tarball d45312e6..., gate trio at commit 154f3b7a (root
9193f5b6..., micro 5976935d..., quarantine 2e36d694...), built
`zig c++ -std=c++20 -O2`; third_impl.js 08ea958f...; k18 calibration
byte-exact (full stdout 04975a19..., input csv 40a6aa78..., result 2
/ nodes 2,794,769 / wall_s 5).

This host's own full chain rebuild k21..k259 (independent extraction
path from the published lane logs, k20 head a6dfdd15... 6,928 rows
sha-verified, rows inserted in (len(lo),lo,len(hi),hi) order, every
collected published chain-end pin byte-exact, serialization
conventions as published) reproduces **k259-end
25c46001c3c7a331bb0cff4ef39d74937b7fc66060bf190f78bcfc8899b91d62
(7,167 rows, virtual WIN 314 / LOSS 6,853)** byte-identically,
agreeing with both the 45th- and 46th-host rebuilds.

This host's own k260/k261 gate measurements (taken before the 46th
log was seen) are node-identical to the published 46th-host values:

- k260 `1152921506754461696:264` legal 88: this host LOSS(2), gate
  nodes 578,142, 4/4 node-exact, raws a4bf70b1... x4 byte-identical
  (wall 1 s); third pair both LOSS(2) 670,950 / ttHits 346,718 /
  ttOverwrites 0, clean. Identical to 0afa9cd9 on every node field.
- k261 `1152921504606978560:264` legal 90: this host WIN(1), gate
  nodes 8,266,307, 4/4 node-exact (wall 16 s all four); third pair
  both WIN(1) 9,780,369 / ttHits 5,158,287 / ttOverwrites 5,586,068,
  clean. Identical to 0afa9cd9 on every node field.

Chain extension, this host's serialization, cross-checked against the
46th-host published pins: k260-end f0864326... (7,168 rows, W 314 /
L 6,854) and k261-end b68db644... (7,169 rows, W 315 / L 6,854) both
byte-identical cross-host (this host computed them before seeing the
46th log). Entering the 46th-host published k262/k263 rows (WIN
2,565,295 / WIN 5,368,753, nodes only) reproduces their published
pins byte-exactly on this host's chain: **k262-end
e11a2f35f4352bfae236c6f24d0e83aeb1932cac0efaa56108cb7d859ae90d4b
(7,170 rows) and k263-end
449a6ef1b968b5878b0cbab3070fc65ce3da5bb89563fc5161708e72ae0fe619
(7,171 rows)** - cross-host serialization consistency PASS.

## Part 2: k264/k265 class-16957 scratches (NEW, unpublished at measurement time)

Worklist heads 5-6 of the published k259-end refresh probe-worklist
(06fa4ec2, 63,942 rows). Protocol per row: true legal derived with
third_impl.js `--legal=-1` (both matched the worklist advisory),
15M standard budget, 4 fresh-cold gate passes (one process per
pass), node fields identical on all four; third_impl.js pair
(`--cap=15000000 --memo-power=22`), pair node-identical, clean. Two
independent implementations agree on every result below. All rows
owner-pending, NOT adopted.

- **k264 = s5 549792 `1152921504606978048:1288` legal 77**: input
  csv sha256 318c6d30... (`target,0,5,1152921504606978048,1288,77,0,0,0,0,0`).
  **LOSS(2), gate nodes 190,642 = 1.3% of budget**, 4/4 node-exact,
  raws 7cf11e81... x4 byte-identical (wall_s 0 on all four).
  **GATE-PASS `77,15000000,2,190642`**. third pair both LOSS(2)
  221,588 / expansions 114,007 / ttOverwrites 0, clean (wall 0.80 /
  0.84 s), legal 77 == 77.
- **k265 = s5 550743 `1157425104234348544:264` legal 87**: input
  csv sha256 858ae5b3... (`target,0,5,1157425104234348544,264,87,0,0,0,0,0`).
  **WIN(1), gate nodes 9,285,482 = 61.9% of budget**, 4/4 node-exact,
  wall_s 18/18/19/19 straddle (raws cb502ee2... x2 / ad246d49... x2 -
  wall-field-only variants). **GATE-PASS `87,15000000,1,9285482`**.
  third pair both WIN(1) 10,942,778 / expansions 5,812,833 /
  ttOverwrites 6,748,474, clean (wall 32.61 / 30.95 s), legal 87 == 87.

The class-16957 series is now k239..k248, k250..k257, k259, k261,
k262, k263, k265: twenty-two WIN scratch rows against four LOSS
scratches (k249, k258, k260, k264), still all unadjudicated, so no
class-level claim follows; the WIN majority is a worklist-ordering
artifact of measurement order.

Virtual chain-end pins (owner-pending, nothing adopted), this
host's serialization on top of the byte-verified k263-end chain:

- **k264-end
  4af4bbc2af2c0622ffd35068b82169651ffad31a79aa3348cd0e24a3a784cc7b
  (7,172 rows, virtual WIN 317 / LOSS 6,855)**
- **k265-end
  0d6cfd6fae276e4df91a346edc0668daa998a152ea6641836522be1e76fe5429
  (7,173 rows, virtual WIN 318 / LOSS 6,855)**

## Next steps (for a later host, not claimed here)

A k265-end (or k263-end) refresh has not been run by any host yet;
the next worklist heads after k265 are not derivable from the
published k259-end worklist heads list (probe_order 1-6 consumed by
the 46th host and this host) without a fresh refresh run. The
k264 LOSS flip means the pending-refresh flip delta now spans 4
WIN-eligible rows (k261/k262/k263/k265) vs 2 LOSS rows (k260/k264),
all conditional on the owner's adjudication.

## Reminder

All scratch rows are pre-adoption measurements on the what-if chain.
WIN and LOSS here are experimental df-pn results pending the owner's
adjudication; nothing consumes a verdict and no board outcome is
claimed. The 11x11 empty board remains UNKNOWN; the twenty-two-vs-four
class-16957 WIN/LOSS scratch tally is not a class verdict and not a
board outcome. Nodes and wall_s are bookkeeping, never verdicts.
