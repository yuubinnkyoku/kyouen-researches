# n11 11426 mid-flight census second-host re-execution (2230z, 2026-12-09)

Second-host re-execution of the 2150z frozen-scope mid-flight census
(`n11-11426-inflight-census-2150z-20261209`, commit `0d38eafc`) from
its pinned published blobs alone, on an independently synced
knowledge-root snapshot.

## Result

- `MIDFLIGHT11426_OK=303 BAD=0`, exit 0, stderr empty, **both runs**.
- reexec-run1 == reexec-run2 **byte-identical**.
- reexec-run1 == the published `census-run1.txt` / `census-run2.txt`
  **byte-identical** (sha256
  `c0ca073ca4d2ab11f5730026fdbcccd8455820004130fdec0b98ef9687e110a7`).

## What this confirms

1. **Frozen-scope determinism across hosts**: every census check is
   scoped to the frozen row set (r7781-r7804, 311 files + the frozen
   log-line hash), and the re-execution on a different sandbox with a
   different knowledge-root sync reproduces the published output with
   zero byte differences — including all 311 frozen-file sha256 pins
   (S1 immutability), the 23 CLOSED + 1 TWO-IMPL-OPEN (r7784) row
   states, the 3/4 backward-dup node-exact obligations, cross-pair B
   (r7788 == r7721), and the 11779 NOT-launched readiness state.
2. **Sync-pipeline integrity**: two independent sandbox syncs of the
   mount session's lane output delivered byte-identical data for the
   entire frozen scope (any sync corruption would have failed the
   S1 re-hash).
3. The 2150z session's authoring environment is not required to
   reproduce the census (alt-path control at kit level).

## Provenance

- All 13 files of the 2150z kit were fetched zero-transcription
  (single batched fetch -> saved tool-result JSON -> byte-exact
  extraction), and all 12 MANIFEST-sha256 pins verified before use
  (12/12 OK).
- Re-execution inputs: the staged `scripts/midflight_census_11426.py`
  (sha256 `dc1c66a5...`) and `input/freeze-manifest-11426.csv`
  (sha256 `ca0ee60a...`), plus this sandbox's synced knowledge root
  (`/home/user/knowledge/kyouen-research`: the 11426 lane dir, the
  9001 lane raws for r7721, and the 11779 staging).
- This session's lane-log snapshot is frozen at 21:31:03Z (r7805
  START) — the same lag point the 2150z session observed, which is
  why the census outputs match byte-for-byte (the census is
   frozen-scoped by construction, so later lane progress does not
  affect it).
- The r7784 third-60M battery third-party verification (this
  session, commit `98d0e19b`) is complementary: it verifies the
  battery outputs against the pre-registered forms; this kit
  verifies the lane-side frozen census.

## Epistemic state

11x11 empty board **UNKNOWN**. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn ledger values, not distances. check.py/build.py not
run (no repo checkout, per convention); computer unreachable
(scheduled task).
