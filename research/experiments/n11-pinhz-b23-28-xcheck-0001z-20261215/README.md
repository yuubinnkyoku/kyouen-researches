# n11 pin-horizon kits b23-b28 third-party xcheck (0001z, 2026-12-15)

Independent third-party xcheck of the six previously un-xchecked
pin-horizon forward-side kits, published by the 2050z / 2010z / 2115z /
2139z / 2225z sessions:

- b23 `n11-pinhorizon23-side-2050z-20261214` (kit 56982f3e + af1571c7)
- b24 `n11-pinhorizon24-side-2010z-20261214` (kit 7f058e1c + 232f3204f)
- b25 `n11-pinhorizon25-side-2050z-20261214` (orphan-reclaim kit
  98132dd37f + 812fd22474b; original claim a37e670f95 by 2050z)
- b26 `n11-pinhorizon26-side-2010z-20261214` (orphan-reclaim kit
  2a56b8ebbea + 1c69755bcd6; original claim 80c9468793 by 2010z)
- b27 `n11-pinhorizon27-side-2115z-20261214` (kit 79d9d16ecc + 5249c8e2b3)
- b28 `n11-pinhorizon28-side-2139z-20261214` (kit c5473f3456 + a7c7103bd87)

## Environment disclosure (material)

This 0001z run is a scheduled task WITHOUT desktop-app access: the
knowledge mount (banks, lane ledgers, done-marker tree) was
UNREACHABLE the whole session. No measurement, no bank write, no
ledger walk was possible. The xcheck was therefore restricted to
repo-only layers; the mount-dependent layers are explicitly NOT
claimed:

- X2 full (partner lane ledgers re-read from the mount originals,
  not the kit witness copies): NOT RUN.
- X3 bank conflict scan (far-row markers present only in their own
  bank, partner rows absent from other contexts): NOT RUN.
- X5 obligation recount from the mount ledger: NOT RUN.

What IS claimed below is repo-only and machine-verified.

## X0 transport (PASS, 606/606)

All 101 files of each of the six kits were fetched from main via
github_app get_file_contents (first-fetch content; directory-listing
git blob SHA + size as the oracle). Empty .err files (24 per kit,
size 0, git blob sha
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`) cannot be transported by
the connector (upstream schema error on empty content) and were
created locally as empty files; an empty file with that blob SHA is
byte-exact by definition of the oracle. Every one of the 606 files
matches the listing oracle on BOTH git blob SHA and size
(output/x0-blobcheck.log, 2 runs byte-identical). Listing snapshots
are pinned in evidence/listing-*.json.

Lesson reconfirmed (2225z addendum): while scripting the empty-file
creation this session initially used the SHA-256-of-empty-string
constant `e69de29bb2d5fb9c7...` in place of the git empty-blob SHA
`e69de29bb2d1d6434...`, creating zero files silently. The X0 oracle
caught it (144 MISSING) before any verification step consumed it;
no false PASS was possible. This is the exact confusion the 2225z
session warned about, now with a second occurrence on record.

## X1 published verifier re-run (PASS, 6/6, 2x byte-identical)

Each kit's published verifier was re-run twice against the X0-clean
local staging; both runs byte-identical, exit 0, stderr empty
(output/x1-verifier-rerun.log):

- PINHZ23_OK checks=434 BAD=0
- PINHZ24_OK checks=444 BAD=0
- PINHZ25_OK checks=430 BAD=0
- PINHZ26_OK checks=430 BAD=0
- PINHZ27_OK checks=434 BAD=0
- PINHZ28_OK checks=444 BAD=0

Check counts match the publishing sessions' disclosures exactly.

## X2-lite independent cross-check (PASS, 1098 checks BAD=0)

scripts/x2lite.py (zero import of kit code, independent claim parser)
re-derives, for every one of the 36 far rows across the six kits,
from the CLAIM LOGS (research/log/*-claim-*.md) against the kit raws:
gate pin == gate.fields4-8 == all 4 replay passes fields 4-8
(node-exact); third A/B pair-identical on fields 3-8,10- and equal to
the claim-pinned third; partner witness core == far-row third core;
done/third.done markers consistent; WIN/LOSS form agreement far vs
partner; input.csv key == claim table; worklist group exactly-2-member
with exact string key, far+partner both present; row class == claim
table; cross-kit far-row uniqueness; START/DONE present in
measure.log. 1098 checks, BAD=0, 2 runs byte-identical
(output/x2lite.log). b25/b26 are checked against their ORIGINAL
claims (a37e670f95 / 80c9468793), not the reclaim claim.

## X4 claim-before-measure (PASS, 6/6)

Claim commit author dates strictly precede PINHZ*_START for all six
batches (margins 18-54 s), and all six claim files are byte-identical
(git blob SHA) to their versions at the claim commits, i.e. the pins
verified by X2-lite are exactly the pins published before measurement
(output/x4-claim-before-measure.txt).

## X3-lite series-wide duplicate-claim scan (1 new FINDING)

scripts/x3lite.py extracts every far row from every pin-horizon claim
commit message on main (33 claims, 181 distinct far rows) and finds
all duplicate claims (output/x3lite.log, 2 runs byte-identical):

- 8 rows double-claimed in the early-series parallel-session chaos
  (1540z/1545z/1600z, 15:39-15:46Z): ALREADY disclosed by the 1620z
  xcheck as "unplanned two-context confirmation" (kit cdf314d2ab).
- **r19133, r52025: claimed AND measured twice, NOT previously
  disclosed anywhere -> FINDING F1 (new).**

## FINDING F1 (disclosed here for the first time)

b16 (claim 7ad8320c03, 2026-12-14T20:09:00Z, 1915z session) claimed
and measured r19133==r1029 and r52025==r1065. The 1530z session had
ALREADY claimed the same two rows (b4e0172d9b, 15:33:09Z) and
measured + published them (kit 2aa7bc5a, 15:39:19Z, PINHZ_OK 213
checks). The b16 claim and kit README describe the r1029/r1065 groups
as "newly-qualified" with no mention of the 1530z prior claim or
measurement; the 1545z claim (370db849ee) had explicitly EXCLUDED the
same 1530z rows "by construction", so the series convention existed
and b16 is the only batch that re-claimed them. No log, kit, or
addendum on main mentions this overlap (searched: "double-claim",
"re-measured", all r19133/r52025 occurrences in research/log).

Verification (scripts/f1_doublecheck.py, output/f1-doublecheck.log,
18 checks BAD=0, 2 runs byte-identical): the two independent
measurements AGREE NODE-EXACTLY. r19133: gate
`82,0,15000000,2,546705` 4/4 identical in both kits; third core
identical (result=2, nodes 630003, secondary 342125). r52025: gate
`81,0,15000000,2,791879` 4/4 identical; third core identical
(result=2, nodes 915860, secondary 486031). Only wallS differs
(expected). done/third.done markers identical.

Assessment: NO correctness conflict, NO WIN/LOSS discrepancy, no
epistemic harm to the dup-pin obligations (if anything this is an
unplanned two-context confirmation in the 1620z precedent's sense,
and it independently replicates both rows). The finding is a
claim-uniqueness / accounting miss: the b16 obligation snapshot
counted two already-measured rows as unmeasured ("newly-qualified"),
~2 rows of redundant compute were spent, and the duplicate-claim
provenance went undocumented for ~4 hours until this xcheck.
Root cause NOT determined (mount unreachable): the 1530z bank dir
`_n11-pinhorizon-side-1530z-20261214-bank` is inside the `_n11*`
glob per the published driver, so a simple glob miss is unlikely; a
stale or incomplete ledger index / side-bank coverage gap in the
1915z walk, or the claim-fence exclusion ("after batches 1-15") not
being applied to the 1530z rows, cannot be distinguished from here.
The third 1530z row r3625==r1416 was NOT re-claimed.

Recommended follow-ups (for a mount-enabled session): (a) check the
1915z-era ledger index for the 1530z bank markers of r19133/r52025;
(b) add the claim index (all claim logs) as a second exclusion source
next to the ledger walk, so a lost/invisible bank cannot reopen a
claimed row.

## Conventions disclosure

- This xcheck is xcheck-only: no claim log was published before the
  verification work (no obligation claimed, no mount write, nothing
  measured), following the 2053z precedent for xcheck-only sessions,
  disclosed here as there too.
- b29/b30 (2245z session, published 23:13/23:37Z) were NOT xchecked:
  the publishing session claimed batch 31 at 23:43:24Z and may still
  be active; per the 2053z convention, xcheck waits for the
  publishing session to quiet down. They remain the next candidates.
- Verdicts are NOT consumed here; all rows remain adoption-pending
  scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
  per-row df-pn gate results, not board verdicts.
- **Standard 11x11 empty board remains UNKNOWN.**
- check.py / build.py not run (no repo checkout; standing disclosure
  for this series).
- All scripts are stdlib-only Python 3, zero import of kit code.
