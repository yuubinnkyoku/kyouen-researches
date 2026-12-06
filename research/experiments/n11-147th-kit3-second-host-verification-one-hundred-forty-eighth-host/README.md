# n11 148th host kit 2: second-host verification of the 147th host kit 3 (structural closeout chain audit of the window (a630ca6c, 451ff71a])

Experiment date: 2026-12-06. Long-term lane, 148th host execution, second
kit of the session (kit 1: second-host verification of the 147th kit 1,
commit 2ccc042c). Audit-only profile. No game-theoretic measurement was
made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain
owner, nodes/wall_s are df-pn bookkeeping.**

## What was verified

The 147th host kit 3 audited the 9-commit first-parent closeout window
(a630ca6c, 451ff71a] on main. This kit independently re-verifies that
audit on a second host:

1. **Mirror + unchanged re-run**: the kit 3 payload (README.md and
   scripts/closeout-window-structural-audit-2-one-hundred-forty-seventh-host.py)
   was mirrored from main sha256-exact against the kit's own published
   MANIFEST-sha256
   (README f4885175..., script 731d974e...). Its offline verifier was run
   twice unchanged: rc=0 both runs, the two outputs byte-identical, and
   identical to the published output/structural-audit.txt
   (sha256 d4edd1872fd64d910336272933423934b49c87cd2eb077392832288697d6fd9a),
   all 30 gates PASS (checks [0]-[8] including negative controls T1-T8).
2. **Live re-collection on the second host** (2026-12-06, main HEAD at
   collection 49e8327e): the same window facts were re-collected from
   main via the connector API - 9 x get_commit (detail=stats,
   perPage=100), 9 x sha-scoped list_commits (perPage=2) parent walks,
   perPage=45/35 head-vs-bound ancestry walks, and 5 x get_file_contents
   at sha=451ff71a for the blob pins, each pin cross-checked by an
   independent local git blob sha1 recomputation of the fetched bytes
   (sha1("blob <len>\0" + content)).
3. **Field-by-field comparison** of the live re-collection against the
   data embedded in the 147th kit 3 verifier (extracted verbatim and
   re-embedded in this kit's driver as CLAIMED): 9/9 commit records
   (sha, author_date, committer_date, msg_head, stats), 97/97
   path-instances (filename, status, additions, deletions), 9/9 parents,
   35/35 ancestry positions (head walk prefix at offset 9, deepest
   compared 837be1b9), 5/5 blob pins (triple agreement: claimed pin ==
   API sha at 451ff71a == local git blob sha1). Window aggregates
   re-derived from live per-file data: 97 path-instances, addsSum 29,830,
   delsSum 17. All PASS, FAILURES: 0.

## API zero-value omission convention (recorded live this session)

The connector omits falsy numeric fields: a per-file "additions" absent
means 0, a per-file "changes" absent means 0, and a stats "deletions"
absent means 0. Live per-file deletions are derived as changes - additions.
This derivation was validated: it reproduces all 97 claimed per-file
records exactly, including the three records the API returned with
omitted fields (23fcffd4 verify-hits.txt a=0 d=2; 33dea4eb
branch-0/b35000000/drat-trim.log a=0 d=0; 105e91b0 MANIFEST-sha256
a=0 d=1).

## Negative controls

N1 tampered per-file addition, N2 removed path-instance, N3 swapped
dates, N4 broken parent link, N5 tampered ancestry position, N6 wrong
blob pin, N7 tampered window aggregate - all seven detected by the same
check functions that produce the PASS results (fail-closed).

## Files

| Path | Role |
|---|---|
| `scripts/verify-147th-kit3-second-host-one-hundred-forty-eighth-host.py` | offline verifier (embeds the CLAIMED data extracted from the 147th kit 3 driver; checks [0]-[10], negative controls N1-N7) |
| `output/live-recol-148-kit2.json` | the live re-collected window data (sha256 e0d8945dc5f76f528bb9b2aeef7346e7bf5f76b8e22840f2b63aa2be9159c947) |
| `output/second-host-verification.txt` | the verifier's output (two runs, byte-identical) |
| `MANIFEST-sha256` | sha256 of every payload file |

## Reproduction

```sh
python3 scripts/verify-147th-kit3-second-host-one-hundred-forty-eighth-host.py
```

Offline, no dependencies. A future host re-derives the mirror facts by
fetching the 147th kit 3 payload from main, checking the sha256s against
its published MANIFEST-sha256, re-running its verifier twice, and
re-collecting the window facts live (get_commit detail=stats perPage=100
for the 9 shas, sha-scoped list_commits perPage=2 parent walks,
perPage=45/35 ancestry walks, get_file_contents at sha=451ff71a for the
5 blob pins plus an independent local git blob sha1 recomputation),
then comparing against both the CLAIMED constants embedded in this
driver and the shipped live-recol JSON.

## Epistemic statement

This kit is a structural second-host verification of a repository
closeout-chain audit only. It performs no game-theoretic measurement
and makes no claim about any verdict. The standard 11x11 empty board,
19 roots, two-stone root {60,27}, third move {100,108}, S2 and all
closure classes remain UNKNOWN at every point.
