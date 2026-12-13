# n11 external-pin in-repo resolution: cohort B F-B1/B2/B3/B5 byte-exact closures (2035Z, 2026-12-13)

## What this is

The 1749z cohort B audit (`n11-manifest-repo-audit-cohortb-1749z-20261213`)
reported 33 MISSING manifest pins. The 1815z completion pass
(`n11-manifest-repo-audit-cohortb-completion-1815z-20261213`) reclassified
F-B1/F-B2/F-B3 as EXTERNAL (the manifests disclose non-republication in
comment blocks), resolved F-B5 byte-exact, and refined F-B4 as a stale pin,
leaving the actual bytes of most external pins unverified at their
publishing locations.

This kit completes that line. For every documented-external pin of the
Dec-12 census/coverage kits (plus the cohort A planalign-0830z instance) it:

- S1: confirms the pin line exists in the source kit's `MANIFEST-sha256`
  (35 pin lines across 5 source kits), and
- S2: re-hashes the file at the kit that actually publishes those bytes
  in-repo, asserting sha256 equality (14 unique files, all OK).

One pin (probe-worklist.csv, 202992f5...) is mount-resident only: S4 asserts
it is absent at the three in-repo paths whose manifests list it as a
published file, and the kit records four byte-identical knowledge-mount
copies (sha256 + git-blob sha1). S3 byte-verifies the documented
run2.log-twin claim of the 11779 final-census kit via its run1.log.

`scripts/resolve_external_pins.py` re-runs everything from a plain repo
checkout (no mount, no API): it re-reads the source manifests, re-hashes the
publishing-kit files, and compares. Executed twice in this session,
byte-identical output, exit 0: `RESOLVE_OK s1=35 s2=14 s3=1 s4=3 bad=0`
(`output/resolve-run1.txt`, `output/resolve-run2.txt`).

## Results

27 of the 33 original 1749z MISSING pin instances (F-B1 12, F-B2 12, F-B3 5,
F-B5 1 minus the probe-worklist instances; see the breakdown below) now
resolve byte-exact in-repo. With the 1815z F-B4 refinement (stale pin) and
the two documented non-republication rows of the 11779 kit, the cohort B
finding set is fully characterized with no unexplained bytes.

Publishing locations (all byte-exact against the source pins):

| external pin (file) | publishing kit | path |
| --- | --- | --- |
| census1445z/raw-done-snapshot.txt.part1..5of5 (5 pins) | n11-coverage-census-1445z-50-row-secured-20261209 | input/raw-done-snapshot.txt.part*of5 |
| census1445z/class-planner.csv | n11-coverage-census-1445z-50-row-secured-20261209 | output/class-planner.csv |
| census1445z/closed-groups.csv | n11-coverage-census-1445z-50-row-secured-20261209 | output/closed-groups.csv |
| census1445z/key-secured-gain.txt | n11-coverage-census-1445z-50-row-secured-20261209 | output/key-secured-gain.txt |
| census1445z/ledger-v2-report.txt | n11-coverage-census-1445z-50-row-secured-20261209 | output/ledger-v2-report.txt |
| ledger-measured-rows.csv.part1of2 / part2of2 | n11-dupkey-ledger-v2-class-planner-20261207 | input/ledger-measured-rows.csv.part*of2 |
| results-170th-kit.md / results-180th-shv.md | n11-dupkey-ledger-v2-class-planner-20261207 | input/results-*.md |
| lane-output-gather-11426.txt (F-B5) | n11-11426-final-census-0030z-20261212 | input/lane-output-gather-11426.txt |

Per-finding status after this kit:

- **F-B1** (11779-final-census, 14 pins): 11 resolve in-repo (9 census1445z
  + 2 ledger), probe-worklist mount-grounded, constructed-post11779-planner
  documented regenerable, run2.log documented twin (run1.log byte-verified
  to the shared pin).
- **F-B2** (11426-final-census, 12 pins): 11 in-repo + probe-worklist
  mount-grounded.
- **F-B3** (coverage-census-post-drain-0415z, 5 pins): 4 in-repo
  (2 ledger + 2 results) + probe-worklist mount-grounded.
- **F-B5** (11779-obligations-prereg, 1 pin): in-repo byte-exact
  (independently re-verified here; first resolved by the 1815z pass).
- **F-B4** (20417-20423-laneside session-log.md): stale pin, per the 1815z
  refinement; out of scope here.
- **planalign-0830z** (cohort A instance, 5 of its 7 external pins): ledger
  parts + results files resolve in-repo, probe-worklist mount-grounded;
  repaired-joint-plan-update8.json and dependency-graph.json.gz remain
  unresolved (not found in-repo by filename search; recorded OPEN).

## Pointer erratum (kit files unchanged)

The 0415z kit's external-pin comment says the ledger/results inputs are
"published in the 1445Z census kit ... / the 1810Z kit". The 1445z census
kit does not contain them, and neither does the 1810z queue-drain kit; the
actual in-repo publisher is `n11-dupkey-ledger-v2-class-planner-20261207`
(Dec-7). The pins themselves are correct and now resolve; only the prose
pointer is imprecise. No file is modified by this kit.

## Mount-side evidence

`output/mount-verification.txt` records the knowledge-mount staging copies:
19 sha256 hashes across the 1445z/0415z stagings and the 11426/11779 lane
input dirs (all equal to the pins), the common git-blob sha1
(82b0acec...) of the four probe-worklist.csv copies, and the snapshot
part-concat integrity checks (parts-of-5 and parts-of-6 concatenate
byte-exactly to the full raw-done-snapshot.txt in both stagings). The mount
is session-observed only; the in-repo pins are the anchor, per the
re-parse convention.

## Method and execution environment

- In-repo fetches: GitHub contents API (byte-exact text extraction,
  cross-validated by the cohort C audit line's git-blob-sha1 engine check).
  Every fetched file was hashed (pure-JS sha256, FIPS vectors) and compared
  with the pin before being mirrored.
- The script was executed against a byte-verified mirror of the repo paths
  (fetched at main commit 8266fde5, 2026-12-13 20:06Z), not a git checkout:
  the session sandbox has no git and no general network. Every mirrored file
  the script reads is byte-faithful (size match against the repo listing;
  all 14 resolution files hash to their pins; the CRLF-bearing
  class-planner.csv was restored and hash-verified). From a real checkout
  the script performs the identical checks.
- Two runs, byte-identical, exit 0.

## Reproduce

```
python3 scripts/resolve_external_pins.py /path/to/kyouen-researches
```

Exit 0 iff S1 (35 pin lines), S2 (14 byte-exact resolutions), S3 (twin),
S4 (probe-worklist absence at the three candidate paths) all pass. If a
future owner publication adds probe-worklist.csv at one of those paths,
S4 fails by design and the resolution table should be updated.

## Addendum (same session): OB1-OB6 partner pins mount-grounded

The 11779-obligations prereg kit documents six partner lane output dirs as
primary sources (NOT republished; byte-exactness of the staged copies
pinned by its in-repo `input/partners-sha256-pins.txt`). This addendum
verifies all 48 pins (8 per partner: gate pp1-4, .done, third.A/third.B,
third.done) against the knowledge-mount lane outputs:
OB1 r1697 (172nd/class5535), OB2 r1738 (173rd/class6040),
OB3 r6416 (179th/class8583), OB4 r1899 (205th/class14338),
OB5 r7679 (186th/class9001), OB6 r7822 (187th/class11426).
Result: 48/48 OK, 0 failed (`output/ob-partners-mount-verification.txt`,
`OB_PARTNERS_OK=48 BAD=0`). The obligations evidence chain is now
mount-grounded end to end.

## Epistemic state

11x11 empty board **UNKNOWN**. This kit is transport-integrity verification
of published pins only: it re-runs no search, consumes no verdicts, and
makes no WIN/LOSS adjudication (chain-owner only). Nodes figures in the
referenced kits are df-pn ledger counts, not distances. check.py/build.py
not run (no repo checkout, per the scheduled-task convention). The user's
computer was not reachable (scheduled task run).
