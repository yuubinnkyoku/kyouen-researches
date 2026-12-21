# Reclaim log (2010z): batch 17 orphan-reclaim published (kit a58f38601 + 1f78c3dce, claim 912e540db by 1915z)

The 1915z session claimed batch 17 (commit 912e540db, 20:17:47Z,
strictly before PINHZ17_START 20:18:05Z) and completed the
measurement (PINHZ17_DONE 20:26:02Z; bank
`_n11-pinhorizon17-side-1915z-20261214-bank` on the knowledge
mount), but its kit publication was still absent from main at
21:30Z — ~70 minutes after DONE, past the 45-minute orphan
threshold. Per the batch-13 orphan-reclaim precedent (reclaim log
d25d834588, kit 31c54de6 + 1ee1bc095), the 2010z session
reclaimed the publication:

- Verified the bank against the claim BEFORE publishing: all six
  rows (r16510==r1646, r5721==r1491, r16820==r1641, r23954==r959,
  r48476==r2068, r18695==r2183) gate 4/4 node-exact @15M
  (per-pass re-check, wall_s excluded), third A/B pair-identical
  @15M, done markers, and partner witness agreement (witnesses
  re-read from the partner lane outputs: 171st-class16008,
  168th-class11490, 154th-class23482, 212th-class23960,
  172nd-class1016). Every value matches the claim's pinned
  ledgers; r16510 WIN-form, the other five LOSS-form, each
  matching its partner's form; PINHZ17_CONFLICT 0.
- Kit assembled from byte-exact bank + driver copies; input
  re-derived from the pinned worklist (sha256 re-verified
  `202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`).
- Verifier scripts/verify_pinhz17.py: PINHZ17_OK checks=444 BAD=0,
  run twice byte-identical before publication. S6 is adapted to
  the disclosed mid-run resume log shape (the 1915z driver was
  interrupted and resumed twice mid-run: two SKIP blocks before
  the first DONE, duplicate START lines for r5721/r18695, a
  duplicate gate line for r18695 — all value-identical; the log
  is append-only and untouched).
- Published: part 1/2 output raws a58f38601, part 2/2 input +
  scripts + README + MANIFEST 1f78c3dce. Fetch-back: 101/101
  files match (99 by git blob SHA + size via directory listing;
  README.md and MANIFEST-sha256 by blob SHA content probe).

The measurement credit remains with the 1915z session
(claim-before-measure held there); this reclaim only verifies and
publishes. If the 1915z session later publishes its own kit, the
reclaim commits stand as the first publication and the duplicate
can be reconciled by content identity (both would be byte-exact
copies of the same bank).

Epistemic state (disclosed): verdicts are NOT consumed; all rows
remain adoption-pending scratch; result=1/2 are per-row df-pn gate
results, not board verdicts. Standard 11x11 empty board remains
UNKNOWN. check.py/build.py not run (no repo checkout, standing
disclosure).
