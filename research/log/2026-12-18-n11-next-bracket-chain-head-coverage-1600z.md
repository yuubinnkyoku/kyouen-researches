# 2026-12-18 n11 next-bracket chain-head coverage audit (1600z long-lane session)

## Context

- Resume: 1300z second wave state (session-start HEAD 4021ffad, then
  1819548a; fast lane active on K26xx theorems). Lane guidance: reuse
  existing caches/certificates first; short structural wins beat heavy
  measurement.
- Epistemic: 11x11 empty board UNKNOWN; everything below is
  adoption-pending projection or engine row results; verdicts NOT
  consumed; WIN/LOSS adjudication is chain-owner only.

## What was done

**Item 0: claim + battery start (1605z claim, commit 2b18c9a9).**
Took the published next-bracket head class 20421@47 for direct
measurement (47 keys, standard two-implementation protocol; k18cal
bracket reproduced both published pins node-exactly). Completed 3 keys
before the discovery below halted it:

- 38215: LOSS(2), gate 879,510 / third 977,037
- 197253: **WIN(1)**, gate 5,359,994 / third 6,144,044
- 259023: LOSS(2), gate 2,113,678 / third 2,402,323
- 300778: legal probe only (legal 86)

All gate 4-pass node-exact, third A/B node-identical, zero INDET at
the 15M cap.

**Item 1 (the session's real result): the November canonical chain head
already covers the bracket top.** While auditing what the 3 new rows
meant, the session identified that the canonical chain head of record
(k20 adoption 2026-11-29, 6,928 rows WIN 234 / LOSS 6,694, sha256
a6dfdd15..., published on main since November) is a node-exact superset
of the 20261121 base cache that the r5 fail-closed projection consumes,
and that the r5 next-bracket worklist was built WITHOUT it. The joins
(kit `n11-next-bracket-chain-head-coverage-1600z-20261218`, audit
17/17 PASS, deterministic 2-run):

- 440/1,712 bracket keys (25.7%) already in the head (34 WIN / 406
  LOSS). 9 of the top-10 viable classes have their entire r5-unknown
  boundary already measured there.
- Head-adoption projection: free-candidates 23963 (48/48 LOSS), 10324
  (51/51), 12457 (53/53); excluded 20421 (6 WIN), 16757 (3 WIN),
  16371 (2 WIN), 30345 (22 WIN), 12264 (1 WIN), 23101 (1 WIN). Zero
  new measurements for all nine.
- Integrity: head ⊇ base node-exact (0 conflicts), head ∩ ledger = 0
  overlap / 0 conflicts, bracket keys re-verified unknown in
  base+ledger, this session's 3 battery keys and the 1300z residual-5
  rows are ALL node-exact against head rows (A5 3/3, A6 5/5). The
  1230z X4 "missing cache source" hypothesis is resolved: it is the
  November chain.
- Consequence: the 1300z addendum's "~47 measurements per class, the
  near-free well is dry" conclusion is a source-discipline artifact.
  The fail-closed queue now starts at 5343@46.

**Item 2: publication with independent verification.** Kit pushed in 5
commits (32 files, ~484KB; large source caches referenced by repo
path + sha256 only, per lane convention). After the push the upgraded
environment reset and wiped the local scratch (second reset of the
day); verification was therefore done fully from GitHub: all 31
MANIFEST rows fetched back and sha256-matched (31/31 PASS, empty-file
row included). The kit is self-verifying from the repo alone.

**Item 3: claim closure.** The 1605z claim is closed: battery halted
3/47, reason and cross-check value recorded in the claim file.

## Parallel activity recorded

- 1500z session (published 16:17-16:22Z): 8816 win-child (s5_index
  313364, key 5764607797912141824:65600) WIN(1) by direct measurement;
  8816 excluded_now. The key is absent from head/base/ledger, so this
  exclusion is independent of the annex question.
- 1615z claim: 16757 battery in flight (under head-adoption already
  excluded, 3 WIN in head).
- 1630z claim: 23963 battery in flight, stop-at-first-WIN (under
  head-adoption free, 48/48 LOSS in head; no WIN expected). Both
  claims predate this kit's publication; their residual value is the
  node-exact cross-check against the November head rows.

## Lessons

- Ingest ALL published verdict sources before costing a measurement
  queue; "fail-closed" must not mean "blind to adjacent published
  chains". The 47-key battery burned ~40 minutes of gate time on rows
  that were already on main.
- Publish before the environment can reset; verify from the published
  copy, not from local scratch (this session's 31/31 fetch-back is the
  template).
- Empty files in a kit: get_file_contents returns no text; treat
  expected-empty-sha as pass in fetch-back verification.

## Next (resume for the next session)

1. Chain-owner annex decision on the November head (or its 1,071-row
   post-11-21 increment) as a projection source — the decision gates
   3 free + 6 excluded class determinations.
2. Full frontier re-projection with the head as a fifth source
   (graph rebuild + ifadopted_frontier_refresh_r5.py adaptation);
   quantifies free_now / worklist / greedy / per-root fail-closed
   instead of bracket-scoped. The 14 r5 kit pins are all on main.
3. Measurement queue (fail-closed, if the annex is deferred): 5343@46,
   13342@50, 5473/16957@51, 34911@53, 15601/30131@54, then the
   56-band. Avoid 20421/16757/23963/16371/30345/12264/23101/8816
   (determined or in-flight).
4. Cross-check harvest: when the 1615z/1630z batteries publish, join
   their rows against the head (expect node-exact; any mismatch is a
   red-flag fact for the annex decision).

11x11 UNKNOWN. Verdicts not consumed. Head-adoption statements are
projections conditional on the chain owner's annex decision.
