# 2026-12-14 n11 cohort C audit xcheck 0845z session log

## Position

- 0845z long-lane session (kyouen 11x11, standard board). HEAD at start:
  6f004368; latest main at publication time: 7d15099d (s0 lane Addendum 21).
- Two work streams this session: (A) class-4137 lane driver resumed and
  running; (B) addendum 17 third-party xcheck completed and published.

## (A) class-4137 lane (driver, resumed 0848:45Z)

- Pre-verification passed (host_bin full-pin check, third_impl, worklist,
  k18 input CSV 19/19 key/legal agreement); claim pushed as bc10a31f BEFORE
  relaunch; driver relaunched resume-safe, nice 19, deadline +3h.
- r2312 third pair completed (result=1, node-identical), then r2313 LOSS(2),
  r2314 LOSS(2), r2315 WIN(1), r2316 WIN(1), r2317 WIN(1) -- r2317 is the
  r2317==r350 cache-agreement-obligation row and the gate result agreed with
  the ledger WIN(1), no conflict; third pair also result=1.
- r2318 LOSS(2). r2319: 15M INDET -> 30M escalation -> 30M 4/4 node-exact
  INDET (gate-indef-30m); third-impl pair also INDET at 30M (agreement on
  INDET). r2319 remains UNRESOLVED at the 30M cap -- INDET is not a verdict;
  no WIN/LOSS claim. r2320 LOSS(2) (third pair at 30M identical). r2321
  15M INDET -> 30M escalation in progress at 09:21Z. Rows r2321-r2331
  remain; complete_4137.sh one-shot flow NOT yet run (waits for queue
  completion; NOT COMPLETE guard active; r2317==r350 and r2328==r7026
  cache-agreement pins to be checked in pincheck).

## (B) addendum 17 xcheck (published)

- Kit: research/experiments/n11-manifest-repo-audit-cohortc-addendum17-xcheck-0845z-20261214
  (README, MANIFEST-sha256, output/xcheck-verdicts-0845z.jsonl 48 scopes,
  FINDING-C17, FINDING-C18). Pushed from read_file-extracted content
  (s0 Addendum 21 pipeline rule); fetch-back verification below.
- Full sweep of the parallel audit lane's addendum 17 (idx 220-268, 48
  scopes, idx 267 does not exist):
  - 42 scopes CLEAN (all rows pin+len+manifest-agreement exact).
  - FINDING C17 (idx 220, found pre-compaction) and FINDING C18 (idx 242,
    NEW this session): addendum17 JSONL pin fields corrupted by single hex
    digits while rows are marked OK; kits themselves fully consistent.
    C18: output/run2/e9.log JSONL pin ...15703586bb... vs true ...15703582bb...
    (hex idx 56 '2'->'6'); run1==run2 identical, manifest lists ...82... for
    both. Both classified wrong-at-audit-record; owner action candidates
    listed in the kit README.
  - idx 255 (k1922-box-2-2-9, 108 rows, verified in 4 parts): all 5
    audit-MISMATCH rows independently reproduced byte-exactly (actual sha
    == audit got-value); other 103 rows exact. CONFIRMED.
  - idx 221/229/247/253 cross-referenced to the 0730z addendum 2 sample.
- Operational lessons recorded in the kit README (response shapes, chunk
  throttling <=10, 60s budget planning, byte-exact push rule, VARIANT-F
  manifest format).

## Epistemic state (mandatory disclosure)

- Standard 11x11 empty board: UNKNOWN. No verdicts consumed; WIN/LOSS
  adjudication is chain-owner only; nodes are df-pn ledger counts, not
  distance. INDET rows (r2319, possibly r2321) are unresolved, not draws.
- The xcheck is transport-integrity verification only; no search re-run.
- check.py/build.py not run (no repo checkout; customary disclosure).
- Owner's computer unreachable (scheduled task run); nothing on it was
  read or changed.

## Fetch-back verification

Fetch-back verification completed 2026-12-14 ~09:35Z. All 5 kit
files re-fetched from main (get_file_contents, ref=main) and hashed with the
pure-JS sha256inc (FIPS "abc" selftest passed before use):

- README.md: bfe65719767c100f8316251a571d361ec6ad24dc493366890ac2fe57ef8d8f73 MATCH
- output/xcheck-verdicts-0845z.jsonl: 43b7d059c489fca41b69c88fe3d2b6b084c9fd5319b52ba9f5393213a6db1f12 MATCH
- output/FINDING-C17-idx220.md: 838a274b8b2c792356496ffc0ce8ecea058d182b444851b246651d2fa9b828b7 MATCH
- output/FINDING-C18-idx242.md: 17552c70448d9621eef99a6e7cd59c5212a797106b23d1446160be4ac720ce30 MATCH
- MANIFEST-sha256.txt: fetched content byte-exact equals the 4 pin lines
  above (exact string comparison passed).

All pins in MANIFEST-sha256.txt agree with the remote blobs on main. The
publication of the addendum 17 xcheck kit is verified end-to-end
(read_file-extracted push + remote fetch-back hash agreement).

## Correction (2026-12-14 ~1005z): C17/C18 retracted as false positives

The 0930z parallel session's byte-level cross-check
(n11-manifest-repo-audit-cohortc-addendum17-xcheck-0930z-20261214)
refuted this session's FINDING C17 and FINDING C18: both published
addendum 17 JSONL blobs match their MANIFEST pins byte-exactly
(94d423c3... / 9511778d...), the alleged corrupt strings occur nowhere
in the blobs, and historical commits show byte-identity throughout this
session's window. The false hex digits were produced by THIS session's
own chunked fetch/reassembly path (60 s budget chunking of the two large
JSONL blobs), not by the repo. C17/C18 are retracted; the proposed owner
action "correct the JSONL pins" is CANCELLED (it would corrupt a clean
artifact). The idx 255 finding (5 MISMATCH rows) is unaffected and
stands (independently confirmed by both sessions). Erratum published in
the kit (output/ERRATUM-C17-C18.md + README addendum + MANIFEST repin).

Lesson (binding for future xchecks): chunked reassembly of fetched large
blobs must be verified against the manifest pin BEFORE reporting any
per-row mismatch attributed to the repo; a mismatch between a locally
reassembled copy and a manifest pin is evidence about the local read
path first, and only about the repo after a fresh single-fetch
verification reproduces it.
