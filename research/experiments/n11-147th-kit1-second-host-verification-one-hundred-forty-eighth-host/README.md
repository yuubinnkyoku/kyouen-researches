# n11 148th host (audit-only): second-host verification of the 147th kit 1 (closeout chain audit of (2f90acb9, a630ca6c])

Experiment date: 2026-12-06. Long-term lane, 148th host execution,
first kit of the session. Audit-only profile identical to hosts
104-147 (no compiler toolchain, no git binary, direct network 403,
node + python3 only, GitHub via the connector API). No measurements
were made in this kit and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Target

The 147th host kit 1 (published at `572b55bd`, 2026-12-06T06:36:28Z):
the closeout chain structural audit of the fixed window
(2f90acb9, a630ca6c] - 139 commits, 746 path-instances, addsSum
313,245 / delsSum 1,760, 961-entry ancestry agreement, 21 kit
README blob pins, negative controls T1-T8, FAILURES: 0. It was the
oldest open second-host gap (named in the 147th kit 1's own
resume list). This kit provides the second-host coverage.

## What was done (all live, 2026-12-06, via the connector)

- **[0] Payload**: the 147th kit's 4 files + its session log
  fetched from main at HEAD `451ff71a`; all sha256-exact against
  its published MANIFEST-sha256 (README `11bfcd3c...`, output
  `dbb29eda...`, script `a3ebe9a9...`, log `2f523112...`;
  MANIFEST itself `9576eff2...`).
- **[1] Verifier re-run**: the 147th verifier re-executed
  unchanged twice from the byte-exact mirror: rc=0 both times,
  runs byte-identical, byte-identical to the published
  output/structural-audit.txt (md5 `304b93df...`, 48 lines,
  FAILURES: 0).
- **[2] Live re-collection** (this host, independent of the 147th
  collection at `998ed63f`): head walk 1300 positions at
  collection HEAD `451ff71a` (13 pages x 100), tail walk 1100
  positions sha-scoped from `cf0a0a17` (11 pages x 100), one
  get_commit detail=stats perPage=100 per window commit (139
  calls; the largest commit carries 95 files < 100, so no commit
  needed a second page), one sha-scoped list_commits perPage=2
  per window commit (139 calls), and 21 kit READMEs fetched both
  at their README-publishing commit and at HEAD with the
  git-blob-sha1 recomputed locally from the fetched bytes.
  Shipped raw as `output/live-recol-148.json` (sha256
  `d0016708...`).
- **[3]-[8] Comparisons** (driver gates, embedded 147th DATA
  extracted by importlib, zero transcription):
  - chain: 139/139 window shas at head-walk positions [9,148) in
    the exact embedded order; bound `2f90acb9` at position 148;
    `998ed63f` at position 8; collection HEAD `451ff71a` at 0;
  - commit records: 139/139 (sha, committer date, author date,
    stats.additions, stats.deletions, first message line) equal
    and 746/746 path-instances equal in order (status, additions,
    deletions including the raw nulls, filename);
  - parents: 139/139 sha-scoped second entries equal the embedded
    PARENTS, first entries equal the chain (linear no-merge chain
    re-confirmed at the parent level);
  - ancestry: head-walk positions [247,1208) equal the embedded
    961-entry ANCESTRY 961/961, tail-walk positions [100,1061)
    equal it 961/961, mid-pin `9acfb1d0` at tail position 599;
  - blobs: 21/21 (dir, publishing commit) equal the embedded
    BLOBS; local git-blob-sha1 equal `bc` at the publishing commit
    and equal `bh` at the collection HEAD - no kit README changed
    after the 147th collection.
- **[9] Negative controls**: T1 per-file addition tamper, T2 chain
  sha swap, T3 parent sha tamper, T4 ancestry sha tamper, T5 blob
  sha tamper (all in-memory, each flagged by exactly the
  corresponding comparator), T6 on-disk tamper of the shipped
  recol JSON (flagged by the sha256 pin). External control: a
  mirror with a corrupted published output fails gates [0] and [1]
  (rc=1).

## Result

FAILURES: 0 (driver run twice, byte-identical output, 55 lines,
sha256 `301c17bd...`, trailing output-sha256 self-line `b4eccec0...`).. Every layer of the 147th kit 1's
closeout chain audit of (2f90acb9, a630ca6c] is reproduced on a
second host from freshly collected live facts: payload integrity,
unchanged-verifier determinism, the full 139-commit / 746
path-instance record, the parent-level linearity, both sides of
the 961-entry ancestry agreement, and all 21 README blob pins.
The window's structural cleanliness is now second-host-verified.

## Honesty / incidents

- **Fabricated-sha bug caught by the kit's own driver**: the
  first driver version pinned the full sha of `998ed63f` (the
  147th collection HEAD) constructed from its 8-char prefix
  instead of the live value; the driver's own gate [4] failed
  (`head_walk[K-1] != 998ed63f`), the live full sha
  (`998ed63f21e2eb4d60e57ac68a61ea85dd81ccb0`) was taken from the
  head walk, and the gate passes. Disclosed as a live demonstration
  that the fail-closed design catches prefix-fabrication.
- One run_typescript program exceeded its 60 s budget during the
  sha-scoped parents collection (23 connector calls done, program
  stopped before writing); the batch was redone in batches of 20
  with no data loss. One program exceeded the budget during the
  blob fetches (blob 13's HEAD-side fetch not started); resumed
  from the written file state.
- HEAD was stable at `451ff71a` throughout this kit's collection
  (head-walk position 0); the window audit itself is unaffected by
  later commits (they land above `a630ca6c` and belong to the next
  closeout window).
- **Parallel-session observation (not touched, single-owner
  rule)**: the 146th host session assembled a kit 2 (a second-host
  verification of the 139th kit 1 via deterministic pyc
  reconstruction) in the shared knowledge mount, unpublished at
  collection time. Its log describes the 139th kit MANIFEST as
  32-entry ("historical MANIFEST untouched"), while main now
  carries the 147th host's in-place repair `105e91b0` (31 entries,
  pyc line removed, objects file restored). If that kit is
  published as assembled, its embedded 32-entry pins will fail
  against current main. Recorded here as an observation only.

## Files

- `scripts/verify-147th-kit1-second-host-one-hundred-forty-eighth-host.py`
  - the offline deterministic driver (gates [0]-[9], FAILURES
    counter, UNKNOWN footer, trailing output-sha256 self-line).
- `output/second-host-verification.txt` - its output (55 lines).
- `output/live-recol-148.json` - the raw live collection (head
  walk, tail walk, 139 commit stat records, 139 sha-scoped parent
  pairs, 21 blob records with locally recomputed git-blob-sha1).
- `MANIFEST-sha256` - sha256 of the README, the script, both
  outputs and the session log.
- `research/log/2026-12-06-n11-147th-kit1-second-host-verification-one-hundred-forty-eighth-host.md`
  (listed in the MANIFEST, published in the same commit).

## Reproduce

Fetch the 147th kit dir (4 files) and its session log from main,
then:

```
python3 research/experiments/n11-147th-kit1-second-host-verification-one-hundred-forty-eighth-host/scripts/verify-147th-kit1-second-host-one-hundred-forty-eighth-host.py <mirror_dir> <log_file>
```

Expected: rc=0, `FAILURES: 0`, stdout byte-identical to
`output/second-host-verification.txt` (sha256 `301c17bd...`).
A third host can additionally re-collect the live facts (chain,
per-commit stats, sha-scoped parents, both ancestry walks, README
blobs) and compare against `output/live-recol-148.json` and the
147th verifier's embedded DATA.
