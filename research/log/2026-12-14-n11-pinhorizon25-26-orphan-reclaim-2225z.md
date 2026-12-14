# Session (2225z): ORPHAN-RECLAIM publication of pin-horizon batches 25 + 26

Routine hourly long-lane run. On startup, the bank walk on the
knowledge mount showed batches 25 and 26 measured to completion
but with no kit published (PINHZ25_DONE 21:36:29Z, PINHZ26_DONE
21:43:25Z; both past the 45-minute orphan threshold at inspection
~22:34Z). Reclaimed and published under the b13/b17 precedent.

## Fence

Reclaim claim published before any publication work: commit
909bfc2582e
(research/log/2026-12-14-n11-pinhorizon25-26-orphan-reclaim-claim-2225z.md,
22:36:33Z). The claim pins both original claims (b25 a37e670f95
2050z, b26 80c9468793 2010z), the orphan timelines, and the full
re-verification plan.

## Re-verification before publication (240 machine checks, BAD=0)

Executed as pinned in the claim: bank gate 4/4 node-exact ==
claim-pinned partner ledger for all 12 rows; bank third A/B
pair-identical == claim-pinned partner third; partner lane raws
independently re-verified (gate 4/4 + third pair); bank third ==
partner lane third modulo row id; all 48 gate stderr files empty;
done/third.done markers byte-consistent; pinned worklist sha256
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
re-verified (63,759 lines, 12 groups exactly-2-member by exact
string key, all row classes UNSTAGED); claim-before-measure strict
(b25 claim 21:26:58Z < START 21:27:23Z, 25 s; b26 claim 21:33:38Z
< START 21:33:56Z, 18 s).

## Kits

Both kits assembled (101 files each: output 79, input 18, scripts
2, README.md, MANIFEST-sha256):

- research/experiments/n11-pinhorizon25-side-2050z-20261214/
- research/experiments/n11-pinhorizon26-side-2010z-20261214/

output/ = byte-copies of the original bank raws (diff-verified at
staging; the banks on the knowledge mount are the originals,
append-only, unedited). input/ = regenerated from the pinned
worklist (input.csv, worklist lines in partner-then-row order,
partner witnesses byte-copied from the partner lane third.A
raws). scripts/ = disclosed reclaim-side reconstruction: drivers
re-derived from the published batch-27 driver (5249c8e2) with
batch row tables and BANK/WORK constants; verifiers adapted from
the published verify_pinhz27.py template with a no-resume S6 log
shape (single START, single DONE, empty tail, bad token 0,
SKIP 0).

Batch-10 lesson applied and it caught a real slip: the
pre-publication grep of path constants found a leftover b25 BANK
constant in the b26 driver before it could ship. Recorded as a
confirmed catch, not a hypothetical.

Verifier (self-contained, no mount, no network):
PINHZ25_OK checks=430 BAD=0, PINHZ26_OK checks=430 BAD=0, each
run twice byte-identically, rc=0.

## Results (unchanged from the banks; nothing re-measured)

b25 (measured 21:27:23-21:36:29Z by the 2050z session):
r40487==r2148 LOSS-form (2) gate @5,629,378 / third @6,521,465;
r20826==r751 WIN-form (1) @5,668,075 / 6,490,792;
r3627==r2468 WIN-form (1) @5,718,584 / 6,631,506;
r31795==r821 LOSS-form (2) @5,727,256 / 6,588,498;
r3646==r2580 LOSS-form (2) @5,747,889 / 6,672,304;
r21015==r754 WIN-form (1) @5,822,601 / 6,809,167.
GATE/THIRD_PARTNER_MATCH 6/6, PINHZ25_CONFLICT 0.

b26 (measured 21:33:56-21:43:25Z by the 2010z session):
r17006==r1584 LOSS-form (2) @5,833,289 / 6,815,027;
r13336==r1788 WIN-form (1) @5,835,808 / 6,831,329;
r19965==r1591 WIN-form (1) @5,954,043 / 6,941,782;
r20741==r1074 WIN-form (1) @5,990,996 / 6,841,006;
r49025==r1536 LOSS-form (2) @6,014,969 / 6,965,302;
r54104==r2124 LOSS-form (2) @6,122,922 / 7,154,219.
GATE/THIRD_PARTNER_MATCH 6/6, PINHZ26_CONFLICT 0.

No WIN/LOSS disagreement anywhere (each row reproduces its
partner's form node-exactly). Both logs are clean single-pass
(single START, single DONE, zero SKIP, no resume tail) - the
measuring containers died right after DONE.

## Publication + fetch-back verification

Four commits: 98132dd37f (b25 part 1/2, output 79), 812fd22474b
(b25 part 2/2, 22), 2a56b8ebbea (b26 part 1/2, output 79),
1c69755bcd6 (b26 part 2/2, 22). Payloads built by base64 dump
from staging inside the publishing container (no manual
transcription, 1815z lesson).

Fetch-back: both kit trees re-listed from main and compared
against local staging by git blob SHA + size: 202/202 files
exact, BAD=0. All 48 .err files are empty (git blob
e69de29bb2d1d6434b8b29ae775ad8c2e48c5391). MANIFEST-sha256
machine-generated (LC_ALL=C path sort, 100 lines each).

## Epistemic state (disclosed)

Verdicts NOT consumed; all 12 rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2
are per-row df-pn gate results, not board verdicts. Standard
11x11 empty board remains UNKNOWN. check.py/build.py not run (no
repo checkout, standing disclosure).

## Next

- Obligation accounting: the b27 baseline (49 groups / 53 open
  rows) predates b25/b26/b28; those 18 rows are now discharged.
  The next lane session should re-dump the ledger from primary
  sources and re-derive the remaining open set before selecting
  b29+ (b28 was selected and published by 2139z).
- Still open from 2053z: third-party xcheck of the b23/b24/b27
  kits (X0-X5 layer structure; b21/b22 and b11/b12/b18/b19/b20
  legs already published by 2053z).
