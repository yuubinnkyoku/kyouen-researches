# n11 k320/k321 class-16930 WIN scratches (probe_order 6/7, gate 4/4 + third pairs, two-impl agree) - FIFTY-FOURTH HOST (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes remain UNKNOWN. Nothing in this log adopts a verdict,
flips a class status, or claims a board outcome. Both new rows are
adoption-pending pre-adoption scratch; node counts are df-pn
bookkeeping only and never encode a distance.

## Environment rebuilt and verified (54th host, after sandbox reset)

Latest main re-fetched before work (HEAD at session start 2fe06299;
the 53rd-host third log is the last n11-lane publication, k319 is the
last measured row). Everything rebuilt from published bytes only:

- zig 0.13.0 tarball sha256 d45312e61ebcc48032b77bc4cf7fd6915c11fa16e4aad116b66c9468211230ea (verified),
- pinned gate source trio taken at repo commit 154f3b7a: root 9193f5b6 / micro 5976935d / quarantine 2e36d694 (all three file shas verified),
- `zig c++ -std=c++20 -O2` host build,
- gate_runner 9e483210 and third_impl 08ea958f sha-verified from the published k08 / k07 kits,
- k18 calibration BYTE-EXACT: input csv 40a6aa78, gate raw sha 04975a19 x2 (nodes 2,794,769, result 2, wall_s 5), third_impl corroboration LOSS(2) nodes 3,206,199 (exact published value). Gate trusted on this host.

Lesson recorded: the pinned gate source trio is NOT at main's
cpp/solvers HEAD (root there is a0786acb); it is pinned at repo
commit 154f3b7a. Fetch trio files at that commit, not at main.

## Measurements k320/k321 (adoption-pending scratch, 15M)

Protocol as published: `--n=11 --memo=22 --only=5
--exact-order=count --exact-replay=<csv>
--exact-replay-budget=15000000`, FOUR fresh-cold passes (one
process each), plus the two-implementation third_impl pair (r0/r1,
cap 400M, wallcap 260, memo-power 22). Both targets are k314-end
refresh worklist probe_order 6 and 7 (class 16930). Both closed
WIN(1) inside 15M, zero cutoffs, node-identical across all six runs
per target; third tt state clean in every run; legal derived ==
legal input in every run.

| row | probe | target | key | legal | verdict | gate nodes | third pair nodes (r0/r1) | third tt | csv sha |
|-----|-------|--------|-----|-------|---------|-----------|--------------------------|----------|---------|
| k320 | 6 | s5 548469 | 1152921504673955840:66624 | 90 | WIN(1) | 6,965,914 | 8,082,110 / 8,082,110 | 4,480,604 clean | ba3f6175 |
| k321 | 7 | s5 5507xx | 1152921504875282432:784 | 80 | WIN(1) | 7,162,952 | 8,254,567 / 8,254,567 | 4,746,452 clean | 48fb6091 |

gate wall_s per pass: k320 13/13/13/13, k321 14/14/14/13; third
wall_s: k320 23.80/23.91, k321 24.30/24.50 (wall_s is
resource-dependent). Raw 16-hex shas (this host, for the record):
k320 p1..p4 4bad782f x4 (fully byte-identical); k321 p1..p3
637c00e8, p4 687a931a (wall_s 13-vs-14 straddle, replay fields
node-identical). third rows: k320 r0/r1 identical output rows
(23.80/23.91 wall only); k321 r0/r1 identical (24.30/24.50).

Two consecutive class-16930 WIN rows (after the k315..k319 five
consecutive LOSS scratches); class 16930 stays UNKNOWN (wins alone
do not close a class and no win-hit is adopted here), and no class
status changed. These are the first WIN rows on this class since
k309 (51st host, also adoption-pending).

## Status guards

- 11x11 empty board: UNKNOWN (unchanged).
- All k320/k321 rows are adoption-pending scratch; no verdict
  adopted, no class flipped; WIN-row adjudication (k33 precedent,
  WIN-stop rule) is the chain owner's, not this lane's.
- Node counts are df-pn bookkeeping, not distance or depth claims.
- Both targets closed under the 15M cap with no cutoff rows.
- The k314-end chain state (81bd431e, 7,222 rows) remains the head
  of record; hypothetical k315..k319-end pins remain owner-pending.
  No extension pins are computed this session (the chain file bytes
  were not rebuilt on this host; a third full rebuild was judged
  lower value than publishing the two-implementation measurement
  promptly against the hourly parallel lanes).

## Next candidates

- probe_order 8+ of the k314-end refresh worklist (class 16930,
  22-24 unknown children remaining after k315..k321, owner-pending):
  requires regenerating the worklist from the canonical k314-end
  cache (refresh clone f306885e recipe, five input pins
  54f9c364/b658290a/954d3a10/78655e94/81d23160), i.e. a third
  logs-only chain rebuild or owner-published chain bytes.
- Merge/conflict guard: hourly lanes run in parallel; latest main
  re-fetched immediately before this push (HEAD 2fe06299 at
  03:10Z, path non-overlapping with this log).
