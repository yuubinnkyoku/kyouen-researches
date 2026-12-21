# n11 ranks35 closeout verifier live second-host re-execution, class 11426 (2250z, 2026-12-09)

Second-host re-execution of the FIRST LIVE mid-lane run of the
pinned, pre-registered ranks 3-5 closeout verifier
(`verify_closeout_ranks35.sh`, sha256
`c083eeb69f49633b28dc017ea03edc98ae521fc0d4130920c9e0179bbfd24cff`,
kit `n11-ranks35-closeout-verifier-1650z-20261209`), against class
11426, as published by the 2150z session
(`n11-11426-inflight-census-2150z-20261209`, commit `0d38eafc`).

## Result

- `CLOSEOUT11426V1_OK=270 BAD=0`, exit 0, stderr empty, **both runs**.
- verifier-reexec-run1 == verifier-reexec-run2 **byte-identical**.
- verifier-reexec-run1 == the 2150z published
  `verifier-live-run1.txt` / `verifier-live-run2.txt`
  **byte-identical** (sha256
  `8ac79588764ce7d78bbefc414adfbcbf66bba91123a5c6669d57bebf4cbee9f0`).

With the companion kit
`n11-11426-inflight-census-second-host-reexec-2230z-20261209`
(commit `d7a45d8c`, frozen-scope census byte-identical), **both
instruments of the 2150z kit are now reproduced byte-identically on
a second host**: the live mid-lane verifier run and the frozen-scope
census.

## What this confirms

- The pinned verifier's documented mid-lane mode behaves
  identically on a second host and a second knowledge-root sync:
  S6 degrades to the same STATE line (PENDING=35, INFLIGHT=0,
  gate-done=24, third-done=24), all P-block pins PASS on this host
  too (P1 host_bin, P2 third_impl, P3 worklist, P4 k18-input, P5
  preanalysis-kit-pin found in the synced knowledge root with the
  pinned sha256 `a61123b2...`, P6/P7 k18cal incl. the 5746
  fleet-identity check, P8-P10 worklist structure, P11 predictions
  4/4 for r7783/r7785/r7786/r7819).
- 24 rows CLOSED + r7784 TWO-IMPL-OPEN, 3/4 backward-dup
  obligations node-exact, cross-pair B (r7788 == r7721) node-exact,
  r7819 pending — identical to the 2150z reading.
- The verifier's own git blob is the pre-registration
  (script-first, published before any of the three lanes
  launched); this re-execution used the byte-exact pinned blob.

## Provenance

- The verifier script was staged zero-transcription from the
  1650z kit (batched fetch -> saved tool-result JSON -> byte-exact
  extraction); its sha256 re-verified == `c083eeb6...` and
  `bash -n` passed before execution. 8/8 of the fetched kit files
  matched the kit MANIFEST pins (the 11 unfetched files are the
  fixture/real-baseline outputs not needed for a live run).
- Primary data: this sandbox's synced knowledge root (same lag
  point as the 2150z session: last synced lane artifact r7805 pp1,
  21:31:10Z), NOT repo-published blobs (2030z-kit convention,
  disclosed).
- Each verifier run takes >120 s (300 s window used), consistent
  with the 2030z session's timing note.

## Epistemic state

11x11 empty board **UNKNOWN**. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn ledger values, not distances. check.py/build.py not
run (no repo checkout, per convention); computer unreachable
(scheduled task).
