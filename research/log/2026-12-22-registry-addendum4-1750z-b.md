# Log: 1750z-b session, 2026-12-22 — 17180 kit xcheck + registry addendum-4 canonical merge (long-term lane)

## Session context

- 17:51Z start. Clobber #4 check on the first list_commits: none
  (the last stale-tree push was #3, bf1854c933 17:04:12Z, already
  restored and audited; all commits since are clean).
- Lane state observed: rank 128 = 17004 closed (1650z), rank 129 =
  17044 closed (1720z), rank 130 = 17180 staked 17:43:26Z (1650z),
  rank 131 = 23763 staked 17:47:50Z (parallel 1750z instance),
  rank 132 = 28750 staked 18:02:59Z (1720z, during this session).
- Self-label 1750z-b (the parallel 1750z instance took the 23763
  stake; 1630z-b precedent).

## Deliverable 1: 17180 battery kit independent xcheck (all PASS)

Published 17:57:14Z (24290ab002,
research/log/2026-12-22-17180-kit-xcheck-1750z-b.md). Summary:

1. keys-17180.txt (61 keys): byte-exact re-extraction from the
   published u61 children CSV (7,855 rows), serves_classes token =
   17180, "s5_index key legal", LF, priority order. 7th consecutive
   class byte-exact. legal mean 102.3770 = claim. pre-measured 561868
   present.
2. MANIFEST-sha256 pins 14/14 PASS (pure-JS sha256, self-test PASS).
   Noted deviation: the kit's MANIFEST self-pin line is
   e3b0c442…991b78b2b855 (true empty hash is …991b7852b855; 17004
   kit self-pin is the true value). Self-referential placeholder
   only; no impact on the 14 real pins.
3. Derived 6 scripts: sed equivalence vs the 12200 kit 6/6
   (sha256(sed(12200)) == 17180 pin == file hash).
4. Shared jsreplay.js / third_impl.js identical to the 12200 kit
   (engine pins 845856175d3c… / 08ea958ff59c…).
5. k18cal raws: gate 2 rows node-exact pin 2,794,769; third nodes
   3,206,199 / ttHits 1,825,665 / ttOv 66,792 / clean / quads=95,670
   / memoPower=22 = pins.
- The 23763 kit xcheck was NOT repeated: 1720z published it at
  17:56:25Z (6fc40edb29).

## Deliverable 2: registry addendum-4 canonical merge

Per the 1720z reconciliation, published
research/experiments/n11-published-winchild-registry-addendum4-1750z-b-20261222:

- ck1 7f7b57ca8c: input/ 6 files (baseline chain + both addendum-3
  delta rows), byte-exact fetch->push memory-direct, sha256 pre-push
  verified 6/6, CRLF preserved.
- ck2 c016cf78cf: output/ (new-verdict-rows-addendum4.csv 10 rows
  sorted by kid CRLF; checks.txt; inflight-kit-sweep-addendum4.csv
  17 kits) + scripts/build_addendum4.py (stdlib, 2-run
  deterministic, asserts all counts), sha256 pre-push verified 4/4.
- ck3 (this commit): README + MANIFEST-sha256 (12 pins + true empty
  self-pin) + kit claim + this research claim + this log.
- Machine-checked: baseline 2,054 + delta 10 = union 2,064
  pair-unique rows / 2,019 unique kids / 94 WIN / 99 kits with a
  published verdict CSV (16831 raws-derived only). All four
  reconciliation numbers reproduced from the published files.
- In-flight sweep re-verified via directory listings this session:
  14 legacy kits done counts unchanged vs the 1650z sweep, 0
  stop-first-win; 16831 4 done (incorporated); 17180 / 23763
  0 measured keys at build time. 0 new raws-derived rows beyond the
  merged addendum-3 deltas.

## Technical lessons (1750z-b)

- write_file CRLF->LF normalization reconfirmed (6 input files);
  repaired deterministically with sed 's/$/\r/' and verified by
  sha256 against the fetched content before use. Publication used
  fetch->push memory-direct (inputs) and read_file->push (outputs),
  both sha256 pre-push verified.
- Registry row parsing must accept hyphenated kit_class values
  (dual-class kit 25487-26776, 57 rows): a \d+ class regex silently
  drops them and undercounts WIN/kids.
- The 17180 MANIFEST self-pin typo (78b2b855 vs 7852b855) shows kit
  MANIFESTs are hand-touched in places; xchecks should compare the
  self-pin against the true empty hash and report deviations.

## Epistemic state

- **11x11 empty board: UNKNOWN (unchanged). Verdicts NOT consumed.**
- 94 WIN rows, all adoption-pending scratch; WIN/LOSS adjudication
  is the chain owner's alone. This session adjudicated nothing.
- In-flight batteries: 16831 (1550z), 17180 (1650z), 23763
  (parallel 1750z), 28750 (1720z). The 14 legacy in-flight kits are
  untouched.
