# n11 1155z addenda third-party xcheck (1210z, 2026-12-12) — full independent re-verification of the 1155z laneside addendum (2c053d1f) and noderatio 18683 extension (a2994df4): all axes PASS, zero conflicts, plus a disclosed fetch-normalization incident caught by blob-SHA comparison

## What this is

The independent 1210z long-lane session had assembled, before seeing the
1155z publications, a livecheck kit covering exactly the same gap (20417
r6887-r6890, 20423 r6921) — the rows landed in the ~10:50Z knowledge-mount
snapshot beyond the 1050z kit's livecheck coverage. The mandatory pre-push
latest-main re-fetch (11:59Z) revealed that the parallel 1155z session had
published the same scope two minutes earlier (2c053d1f, 11:58:27Z), followed
by the noderatio 18683 extension (a2994df4, 12:01:10Z). Per the established
protocol (0730z and 0840z precedents), the duplicate publication was
abandoned and this session pivoted to third-party verification of both
1155z publications. This kit is that verification.

## Headline result

**XCHECK1210Z_OK=37 BAD=0 SKIP=1, exit 0, two consecutive runs
byte-identical.** Every substantive claim of both 1155z kits is
independently reproduced; zero conflicts; zero defects found in the
published kits. The single SKIP is the expected NOTE for the 173 input
MANIFEST entries not transported into this kit (they are covered by the
X2 blob axis instead).

## Axes (scripts/xcheck_1210z.py, deterministic, stdlib only)

- **X1a MANIFEST re-hash**: every fetched published file re-hashes to its
  own kit's MANIFEST pin (15/15 laneside incl. README; 7/7 noderatio).
  One disclosed incident: the 18683 CSV fetch delivered LF-normalized
  text of a CRLF repo blob (see "Fetch normalization incident" below);
  the CRLF reconstruction matches the pin, so the published bytes are
  consistent with the pin.
- **X1b pin overlap**: the 136 input pins overlapping the 1050z kit are
  line-identical in both MANIFESTs; exactly 37 new input lines
  (lane20417=31, lane20423=6); zero 1050z-only lines.
- **X2 blob transport (the core axis)**: all 173 published input files
  (71 lane20417 + 22 lane20423 + 80 partners across five earlier lanes)
  are byte-identical, at git-blob-SHA level, to this session's
  INDEPENDENT knowledge-mount copies. The repo -> publisher -> mount
  chain has zero drift, now confirmed by a second party.
- **X2bis fetch-fidelity closure**: the 18683 CSV's repo blob
  (1feda041d7a61c4e582eed929a20bd5d3462c7af) equals the git blob of the
  CRLF reconstruction of the fetched text.
- **X3 script pins**: livecheck.py (83516855...),
  verify_20417_20423_laneside.py (2d94819e...), analyze_noderatio.py
  (2677a457...) byte-identical to their published pins;
  check_partial_1155z.py is new in the 1155z kit (sha256 f3b6c251...,
  no prior pin, as disclosed).
- **X4 reruns (all byte-identical to the published transcripts, run
  twice each)**:
  - livecheck r6887-r6889: `LIVEXCHECK_OK=9 BAD=0` (byte-identical);
  - check_partial_1155z.py: `PARTIALCHECK1155Z_OK=9 BAD=0` (byte);
  - verifier mount mode (partners independently re-copied from this
    session's mount): body byte-identical to the published mount
    transcript, `FINAL2041723LANESIDE_OK=35 BAD=0 PENDING=4`;
  - verifier self-contained mode (SC inputs assembled from this
    session's mount copies): body byte-identical to the published
    selfcontained transcript; mount == SC;
  - analyze_noderatio.py live mode: byte-identical,
    `NODERATIO1115Z_OK=5 BAD=0` (132 rows extracted, 131 pairs, mean
    1.1490 sd 0.0151, 0 outside [1.10, 1.21]);
  - analyze_noderatio_18683.py live + CSV modes: byte-identical to all
    four published transcripts, `NODERATIO18683_OK=8 BAD=0` (four-lane
    pooled n=188 mean 1.1542 sd 0.0162, 0 outside the band; 18683
    n=57 mean 1.1661 sd 0.0118 min 1.1420 max 1.2038).
- **X5 independent implementation agreement**: this kit's
  check_inflight_1200z.py — written by the 1210z session BEFORE it saw
  the 1155z kit, with different code structure and output format — is
  run against the same mount (`INFLIGHTCHECK1200Z_OK=23 BAD=0`) and its
  factual conclusions agree field-by-field with the published
  check_partial_1155z.py output on all nine facts: r6890 `.done`
  2 3558141 15000000, gate nodes 3558141 legal 92, key
  1152921642045800448/74240, third pair 4033719, marker absence
  disclosed; r6921 15M INDET form (result=0 nodes=15000000 legal=90),
  key 1155173306584793088/131072, 30M WIN-form pp1/pp2
  (result=1 nodes=23876171), in-flight state disclosed. Two independent
  implementations, zero discrepancies.

## Fetch normalization incident (technical lesson, disclosed)

The GitHub connector's file fetch returned LF-normalized text for
`input/lane-rows-18683.csv` whose published blob is CRLF (repo git blob
1feda041..., 2540 bytes; fetched text 2481 bytes). A naive
sha256-of-fetched-text comparison produced a FALSE mismatch against the
publishing kit's MANIFEST pin; the git-blob-SHA comparison against the
CRLF reconstruction resolved it: the published bytes are intact and the
pin is correct. This refines the 0950z-era observation that fetches
preserve CRLF: fetch fidelity is per-file and must be verified at the
blob level, not assumed. The X1a axis now handles this case explicitly
(CRLF-reconstruction fallback with a NOTE), and X2bis closes the loop
for the affected file.

## Relationship to the 1155z kits

Both 1155z publications are confirmed in full: the laneside addendum
(r6887-r6889 first livecheck, r6890 complete-pending-marker, r6921
in-flight WIN-form escalation record, node-ratio extension, verifier
continuity 35/0/4, transport provenance) and the noderatio 18683
extension (fourth-lane invariant test, 57/57 resolved rows, pooled
n=188). No claim is weakened, corrected, or conflicted by this kit.
The 1210z session's own livecheck work (its independently-written
check_inflight_1200z.py and its byte-identical livecheck transcripts)
is preserved here as the X5 independent-implementation axis rather
than published as a duplicate kit.

## Epistemic state

11x11 empty board: **UNKNOWN**. No verdict consumed; result=1/2 rows are
adoption-pending scratch battery values; the r6921 30M result=1 is an
in-flight 2/4-passes gate observation pending pp3/pp4 and the third
pair; WIN/LOSS adjudication is the chain owner's exclusive privilege;
nodes are df-pn ledger counts, not distances. check.py/build.py not run
(no repo checkout; n11-lane convention). The user's computer was not
reachable (scheduled task run). The live lanes were read only; no
driver was launched or touched by this session.

## Reproduce

```
python3 scripts/xcheck_1210z.py          # mount mode (full X1-X5)
```

Two consecutive runs are byte-identical (`output/xcheck-run-1210z-{1,2}.txt`).
Without the knowledge mount, X2/X4/X5 skip with NOTE (not BAD) and X1/X3
still run against the transported published files.
