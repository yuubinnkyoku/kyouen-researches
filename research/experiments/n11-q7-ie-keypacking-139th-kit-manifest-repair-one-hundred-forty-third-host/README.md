# n11 q7 IE key-packing 139th-kit manifest repair — 143rd host (kit 3)

## What this closes

The 139th host kit 2
(`n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host`,
second-host verification of the q=7 all-full IE key-packing fix
979102fc) was published with a payload defect: its own README Files
table lists `MANIFEST-sha256` and `output/second-host-verification.txt`,
and neither file was pushed (defect P1, found by the 141st host kit 2;
its driver crashed at gate [0] with `FileNotFoundError` when run from
main alone). The 141st kit reconstructed the manifest offline from the
published payload and shipped it as pushable; the 143rd host kit 1
verified the 141st kit end to end (ALL GATES PASS, transcript
byte-identical to the 141st publication, md5 `f3b93a0c...`).

This kit performs the in-place repair: the reconstructed
`MANIFEST-sha256` is pushed byte-exact into the 139th kit directory on
main, and the post-repair state is verified from main alone.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain
owner, nodes/wall_s are df-pn bookkeeping.**

## The repair (R1-R5)

- **R1 (pre-push byte verification).** All 17 payload files of the
  139th kit dir were fetched fresh from main and their sha256 compared
  with the 141st kit's shipped reconstruction: 17/17 match. A dry run
  of the 139th driver with the manifest injected into a temp copy
  reported ALL GATES PASS, md5 `5bb0b5d743e395b9e9e823398c484551`
  (byte-identical to the 141st kit's shipped third-host capture).
- **R2 (the push).** Commit `44740513` (2026-12-06T02:00:38Z, parent
  HEAD `02866c21` re-confirmed immediately before the push; no parallel
  push in between) adds
  `research/experiments/n11-q7-ie-keypacking-second-host-one-hundred-thirty-ninth-host/MANIFEST-sha256`,
  1665 bytes, git blob `5416e77e52cad41276c7846f21edcb61037bb81f`,
  sha256 `e05aa3e05c49d022b3cd8be669715bd4f890815c8195c032c0d0534773e952ab`.
  Fetch-back from main is byte-identical. Nothing else in the 139th kit
  directory was touched: the repair is additive metadata only, and the
  file is the one the 139th README already lists.
- **R3 (the purpose is achieved).** The 139th driver re-run from the
  repaired main state alone (no injection) reports ALL GATES PASS,
  twice, byte-identical, md5 `5bb0b5d743e395b9e9e823398c484551`. Before
  the repair this was impossible from main alone (gate [0] crash);
  now any fourth host can verify the 139th kit by mirroring main and
  running its driver unchanged.
- **R4 (the designed cost, recorded honestly).** The 141st driver
  re-run against the repaired state fails exactly one gate, 1.3
  ("MANIFEST-sha256 is absent from main (the defect)"), and passes the
  other 25. This single-gate staleness is the expected and accepted
  consequence of repairing the defect that gate asserted; the 141st kit
  remains the primary record of the defect state at its time. Its
  README already notes the reconstruction "must be rebuilt" if the
  directory changes; gates 1.4, [2], [3] and all payload/record gates
  still pass unchanged.
- **R5 (what was deliberately NOT pushed).**
  `output/second-host-verification.txt` remains absent: it was a
  capture of the 139th host's own driver output and cannot be
  reconstructed from the payload (141st kit P2). Its functional
  equivalents are the 141st kit's `output/driver-rerun/driver_run1.txt`
  and this kit's `output/postrun/driver139_run{1,2}.txt`, all
  byte-identical, md5 `5bb0b5d743e395b9e9e823398c484551`. The 139th
  README row for it stays listed-but-absent, as documented by the 141st
  kit.

## Why the repair is safe

- The manifest content is not new mathematics and not a new claim: it is
  the sha256 table of the 17 payload files as they already sit on main,
  computed by the 141st kit, end-to-end verified by the 143rd kit 1,
  and re-verified against a fresh fetch here before the push.
- The 139th driver's own exclusion spec (gate [0]) already excludes
  `MANIFEST-sha256` and `output/second-host-verification.txt` from its
  recompute, so the pushed file completes the kit exactly as its driver
  and README expect.
- No payload file, no README, no log, and no other host's record was
  modified; the AGENTS.md rule that experiments are primary records of
  their time is respected (the repair adds a file the record already
  claimed to contain).

## Files

| Path | Role |
|---|---|
| `scripts/verify-q7-ie-keypacking-139th-kit-manifest-repair-one-hundred-forty-third-host.py` | verification driver (gates [0]-[4], negative controls) |
| `output/postrun/driver139_run1.txt` | 139th driver re-run from the repaired main state, run 1 (ALL GATES PASS) |
| `output/postrun/driver139_run2.txt` | run 2, byte-identical |
| `output/postrun/driver141_postrun1.txt` | 141st driver against the repaired state, run 1 (exactly gate 1.3 FAIL, the expected staleness) |
| `output/postrun/driver141_postrun2.txt` | run 2, byte-identical |
| `output/manifest_push_record.md` | the R1/R2 transport record (pins, commit, fetch-back) |
| `MANIFEST-sha256` | sha256 of every payload file of this kit |

## Reproduction

```sh
python3 scripts/verify-q7-ie-keypacking-139th-kit-manifest-repair-one-hundred-forty-third-host.py <repo_root>
```

`<repo_root>` must mirror main after commit `44740513`: the repaired
139th kit dir, the 141st kit dir, and the original experiment dir
`four-row-q7-allfull-bonferroni-20261205`. About 2 minutes (the driver
re-runs the 139th driver live once, the 141st driver live once, and
three negative-control runs). Gates: [0] the repaired state and its
pins (manifest sha256 + git blob, 17-entry coverage, payload match,
capture still absent), [1] provenance byte-identity with the 141st
reconstruction, [2] 139th driver live ALL GATES PASS + capture identity
+ cross-host md5 pin, [3] 141st driver live: exactly gate 1.3 fails +
capture identity, [4] negative controls T1 (tampered payload byte ->
gate 0.2 FAIL), T2 (extra unlisted file -> gate 0.1 FAIL), T3 (manifest
removed -> FileNotFoundError, the pre-repair defect). Two runs
byte-identical on this host.

## Epistemic state

Standard 11x11 empty board, 19 central-reply roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes (12643, 13758,
14103, 16513 included) remain UNKNOWN at every point of this kit. This
kit repairs the payload completeness of another host's audit kit and
re-runs finite computations; it performs no game-theoretic measurement
and makes no claim about any verdict.
