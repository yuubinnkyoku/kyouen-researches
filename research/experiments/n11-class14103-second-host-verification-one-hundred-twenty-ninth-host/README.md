# n11 class-14103 second-host verification (129th host, 2026-12-05)

Second-host verification of the 128th-host class-14103 premeasure
kit (commit `a4303bed`). This host planned the same segment
premeasure (rows 598..650, class 14103), detected the 128th host's
publication of the identical task before pushing, renumbered per
the 94th/101st precedent, and completed its own independent
full re-measurement of all 53 rows anyway. The two hosts ran the
same pinned third_impl.js on independent environments; the
outcome is a **complete two-host replication of the segment**:

- **All 124 raw lines (61 passA incl. 8 INDET + 53 passB) are
  field-identical across the two hosts, wallS excluded: 0 diffs.**
- The results CSV is **byte-identical** (sha256
  `0e45559bd0d7ac885ac654be0031d177f1709cf299fdb8b316bdc282f07ee4f2`
  in both kits), as is the queue (sha256
  `b880a26155c5a48277206a544314721331a13ccff9022759197b40edbf5f37d1`).
- k18 calibration byte-exact with the published k18 third
  calibration on both hosts (3,206,199 / ttOv 66,792 / result 2).

Verdicts (unchanged from the 128th host, now double-host-confirmed):
**11 WIN(1) + 42 LOSS(2)** - the WIN set is exactly the 11 WIN
candidates of the 102nd-host input-kit premeasure notes (598, 599,
601, 608, 617, 618, 622, 635, 636, 638, 649). Escalations at 30M:
606, 608, 611, 616, 617, 618, 644, 648 (fresh row 648: 15M INDET
-> 30M LOSS(2) 22,209,499; fresh row 650: 15M LOSS(2) 14,622,943).
Largest row: 608 (WIN(1) 28,316,904 @30M). Segment third-node sum:
455,281,366 (bookkeeping). This host's 51/51 exact agreement with
the published premeasure notes (verdict + nodes on every
premeasured row) independently reproduces the 128th host's
cross-check.

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (12643, 13758, 14103, 16513 included)
remain UNKNOWN. Nothing in this kit adopts a verdict, flips a
class status, or claims a board outcome. All rows below are
premeasure scratch pending gate confirmation; WIN-row adjudication
belongs to the chain owner (r544-end `21f6bf7f...` remains the
ladder frontier pin until adoption). Node counts are df-pn-free
minimax bookkeeping, not distance or depth claims.

## 0. Environment (audit-class host, third-impl channel only)

Same constraint class as the 93rd/127th/128th hosts: direct
network 403, no compilers (zig/gcc/clang), node v22.23.5 +
python3 only, GitHub through the connector API alone. Pinned
third_impl.js (k07 kit, sha256
`08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`,
recovered byte-exact from the local knowledge mount - 28 identical
copies, all sha-verified - and matching the published pin).
check.py/build.py not run (no full repo checkout, per convention).

## 1. Calibration

k18 row `1152921504606848033:268435456` legal 88, run twice:
`third,k18cal,5,88,88,2,3206199,1825665,...,quads=95670,ttOverwrites=66792`
both times - byte-exact with the published k18 third calibration
(pair identical excluding wallS). Raw retained in
`output/calibration-k18.txt`.

## 2. Queue and protocol

Queue = worklist rows 598..650 (class 14103, in_chain 0, 53 rows)
built from the local 115th-recovery-kit facts CSV
(`worklist-facts-492-703-r491end.csv`) and cross-checked
mechanically, per row, against the published 102nd-host input kit
manifest (53/53 exact agreement on lo/hi/legal and s5 index, all
serving_class 14103, all in_chain 0, 53 distinct keys within the
segment). Protocol identical to the 93rd/127th hosts: third_impl.js
at cap 15M, escalate to 30M on INDET, every resolved row run twice
at the resolving cap, pair comparison on fields 1-8,10- (wallS
excluded). Driver `scripts/driver14103.sh` (adapted from the
127th-host driver13758.sh; deadline-checked, synchronous in-call
execution only). quads 95,670 throughout; legal derived = legal
declared on every row (53/53). All 53 pairs node-identical on this
host as well (0 mismatches).

## 3. Second-host verification of the 128th kit

`scripts/verify-vs-128th.py <this-output> <128th-raws> <this-kit>
<128th-kit>` compares every raw line field-by-field (wallS
excluded) and the results CSV / queue byte-for-byte. Run output
retained in `output/crosscheck-vs-128th.txt`:

```
PASS raw-passA.txt: 61 lines, wallS-excluded field diffs: 0
PASS raw-passB.txt: 53 lines, wallS-excluded field diffs: 0
PASS raw-indet-15m.txt: 8 lines, wallS-excluded field diffs: 0
PASS calibration-k18.txt: 2 lines, wallS-excluded field diffs: 0
PASS output/results-class14103-rows598-650.csv: byte-identical sha256=0e45559b...
PASS scen/queue14103.csv: byte-identical sha256=b880a261...
FAILURES: 0
```

The 128th host's files were fetched via the connector API and
sha256-verified against the 128th MANIFEST before comparison
(6/6 exact, including raw-passA `6511836d...`, raw-passB
`978d25c8...`, raw-indet `b4036a0a...`, calibration `da2fcf2e...`);
sha-verified reference copies are included under
`reference/128th-kit/` with `reference/128th-kit/PROVENANCE.txt`
so the crosscheck is re-runnable without network access.

The 128th host's README discloses a mid-run sandbox reset that
destroyed its first instance's raws (rows 598..605 plus a 606 15M
INDET pass, all PAIR_MATCH on the lost instance, re-measured from
row 598 on a new instance). This host's clean single-instance run
of the full segment, converging wallS-excluded-field-identical on
every line, independently confirms that the published 128th data
carries no residue of that reset.

## 4. Cross-checks

1. **51/51 exact agreement with the published premeasure notes**
   (102nd-host input kit): verdict and node count identical on
   every row that had a premeasure; the two fresh rows (648, 650)
   had none and are measured here for the first time.
2. **Row 628 = the 580/628 duplicate key** `1189231845321998368:0`
   (legal 82): LOSS(2) 2,511,005 @15M, pair node-identical -
   node-exact convergence with the 93rd host's published
   measurement, the 127th host's row-580 measurement, and the
   128th host's row-628 measurement. The key is now
   **quadruple-measurement-confirmed by third impl across four
   hosts**; a single gate run closes both worklist rows 580 and
   628.
3. k18 calibration byte-exact with the published k18 third
   calibration (Section 1).

## 5. Segment coverage (conditional, no status claim)

All 53 worklist rows of class 14103 (598..650) now have
**two-host node-exact measurements** on record (plus the earlier
premeasure on 51 of them). Conditional on gate confirmation, the
segment tally is 11 WIN / 42 LOSS. This is a measurement-order
artifact, not a class claim; the class status stays UNKNOWN and
adoption belongs to the chain owner. Remaining worklist census
after r544-end: 13758: 53 (premeasured by the 127th host,
gate-pending) / 14103: 53 (two-host premeasured, gate-pending) /
16513: 53 (untouched - the last segment without a third-impl
premeasure).

## 6. Publication

Kit `research/experiments/n11-class14103-second-host-verification-one-hundred-twenty-ninth-host/`
(README + MANIFEST-sha256 + output/results-class14103-rows598-650.csv
+ output/raw-passA.txt (61) + output/raw-passB.txt (53) +
output/raw-indet-15m.txt (8) + output/calibration-k18.txt (2) +
output/crosscheck-vs-128th.txt + scen/queue14103.csv (53) +
scripts/driver14103.sh + scripts/verify-vs-128th.py +
reference/128th-kit/ (6 sha-verified reference copies +
PROVENANCE.txt)). Every file sha256-pinned in MANIFEST-sha256;
fetch-back verified after push.

## 7. Lessons

1. The parallel-run detection worked as designed: the latest-main
   re-fetch immediately before pushing revealed the 128th host's
   publication of the identical segment task (commit `a4303bed`),
   and the 94th/101st renumbering precedent applied cleanly. The
   completed independent measurement was not wasted - it upgraded
   the segment to two-host status.
2. The 93rd/127th-host driver quirk reproduced as expected (empty
   exp= on PAIR_MATCH lines for rows whose A pass ran in a previous
   batch); raws are authoritative.
3. Transcription-free comparison matters: the 128th raws used for
   the crosscheck were sha256-verified against the published 128th
   MANIFEST (6/6) before any field comparison, so the crosscheck
   does not depend on transcription correctness.

## 8. Next candidates

(a) A measurement host with the zig gate should confirm the 53
rows (608 needs a 30M gate budget) and adopt them into the chain;
the same host should pick up the 127th host's 53 class-13758 rows
(574 needs 30M) and the shared 580/628 key. (b) The last untouched
segment is 16513 (rows 651..703, 53 rows); its third-impl
premeasure would leave all three post-r544 segments premeasured
and is the natural next audit-class task.

Standard disclosure: check.py/build.py not run (no full repo
checkout in this sandbox, per convention). Standard 11x11 empty
board UNKNOWN; no verdict consumed; all rows adoption-pending
scratch; WIN-row adjudication belongs to the chain owner;
nodes/wall_s are bookkeeping.
