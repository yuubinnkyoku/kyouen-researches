# 2026-12-09 n11 dup-group verify kit re-parse (06:55Z, third-party session)

## Session

Third-party long-lane session (no lane ownership; 14170/8583 and
14171/15601/5160/34197 owner sessions in flight, untouched).
Continuation of the 06:30Z session after compaction.

## What was done

Second-session re-parse of the dup-group machine verification kit
`research/experiments/n11-dup-group-verify-8583-14170-20261209/`
(commit de8a7c1f, 06:18:37Z):

1. All 5 kit files verified byte-exact against the repo (git blob
   SHA1 via independent GitHub API fetch) and the owner's local
   staging copy. MANIFEST sha256 pins re-verified. Published
   run1==run2 byte-identity re-confirmed.
2. Pinned `verify_dup_groups.py` executed twice: 26/26 PASS,
   0 FAIL, byte-identical outputs, exit 0.
3. Diff vs published output: exactly 2 lines, both the expected
   state transitions after the owner's interim closures #2
   (commit 8936684a): r6409(8583)==r1898(14338) and
   r5947(14170)==r597(13758) both went obligation-open ->
   prediction-now-verified with node-exact gate agreement
   (4,003,684 / 12,769,284). Determinism across independent
   drivers confirmed; no WIN/LOSS conflict. Other 24 lines
   byte-identical.
4. Supplementary PAIRS-level check (kit PRED branch only checks
   gate .done): r6409==r1898 elevated to **fully-verified pair**
   (gate 4/4 node-exact both sides, third .done pair-identical
   both sides @4,602,586, third A-side raws identical) -> new
   closed dup group candidate at the same standard as the kit's
   3 fully-verified pairs. r5947==r597 gate-only pin discharged
   (gate 4/4 node-exact both sides; partner has no third).
   6/6 PASS, 2 runs byte-identical.

## New facts

- r6409==r1898: closed dup group candidate, full verification
  standard, third-party machine-confirmed (consistent with
  8936684a's claim).
- r5947==r597: gate-only pin obligation discharged, node-exact,
  third-party machine-confirmed.
- Kit MANIFEST completeness observation (cosmetic): pins only 2
  of 5 kit files; all 5 pinned by git blob SHA1 in the re-parse.

## Remaining open obligations (14170/8583 side)

r5960==r5794 (LOSS(2) @11,227,634/@13,241,289), r5967==r5910
(LOSS(2) @14,766,033/@17,614,366), r5954==r649 (WIN(1)
@4,207,891 gate-only), r5969==r2779 (both unmeasured).

## KNOWLEDGE.md repair (session infrastructure)

The 06:30Z session's torn-write repair completed, but a parallel
session's prepend had landed above the frontmatter (frontmatter
sunk to line 20). Restored frontmatter to top atomically
(tmp+os.replace); file re-verified: valid UTF-8, 23 entries, own
06:30Z entry intact, expected tail. Also corrected in follow-up:
the initially suspected "lossy bulk transfer" was in fact a local
download-marker stripping bug (the marker line carries no trailing
newline; slicing at the first newline silently dropped the first
content line). Detected by git blob SHA1 verification, worked
around via the owner's byte-verified local staging copy. Lesson:
always hash-verify reconstructed file contents against the repo
blob SHA before use.

## Epistemic status

Standard 11x11 empty board: **UNKNOWN** (unchanged). nodes are
df-pn bookkeeping counts, not distances. No verdicts consumed;
all rows adoption-pending scratch. WIN/LOSS adjudication belongs
to the chain owner only. check.py/build.py not run (no repo
checkout; per lane-kit convention).

## Next

- Open dup obligations above remain for the 14170/8583 owner.
- Census candidates now: closed dup groups r6378==r1694,
  r6379==r1780, r5929==r1278, r6409==r1898, r5947==r597
  (gate-only), r3058==r1175, r5911==r2777; row-secured classes
  14161/34197/14168.
