# Session log: cohort C audit addendum 1, copied-manifest closure (1929Z, 2026-12-13)

Same session as the 1920z cohort C first publication (this is its
fourth deliverable, after the kit push, the MANIFEST correction, and
the knowledge update).

## Chronology

1. Resumed the audit runner for idx 20; two runs hit what first
   looked like rate limiting. Error-message inspection showed the
   real cause: the copied manifest at
   `n11-1155z-addenda-thirdparty-xcheck-1210z-20261212/input/published-laneside1155z/`
   pins files relative to the ORIGINAL kit root
   (`n11-20417-20423-laneside-xcheck-rawrecord-addendum-1155z-20261212`),
   so per-pin resolution against the copy's tree cannot succeed. A
   kit-root-first candidate ordering was tried and confirmed the
   same conclusion (the pinned files simply do not exist under the
   copy's kit).
2. Classified all copied-manifest scopes in the worklist: 8 total
   (idx 20-24, ~367, ~368, and the indef100m reparse
   published-MANIFEST). The three originals for idx 20-24 are all
   outside the cohort C worklist, i.e. already audited by prior
   cohorts.
3. Fetched the five copies and their three originals; all five
   copies are byte-identical to their originals (lengths 19151, 675,
   3687, 19151, 675). Recorded copy-identity-ok rows, marked idx
   20-24 DONE with `original=` provenance, updated the state index
   to 25/1110 DONE.
4. Published this addendum kit with the results and the updated
   resumable state. The 1920z kit itself is left unchanged (its
   snapshot remains accurate for its publication time).

## Lessons

- Copied manifests (`input/published-*`, `fetched/`, copies of
  another kit's manifest) must be audited by copy-identity against
  the original, not by per-pin resolution against the copy tree.
- The "transient" classification masked a resolution bug: always
  inspect the error text (rate-limit messages vs path-resolution
  messages) before re-running.
- idx 20's earlier "6 ok" reading in the 1920z run summary was a
  cross-scope total (idx 19's 5 ok + idx 20's 1 ok); per-scope rows
  in the res files are the source of truth, run summaries are not.

## Epistemic state

11x11 empty board **UNKNOWN**. No verdict consumed; WIN/LOSS
adjudication chain-owner only; nodes are df-pn ledger counts, not
distances. check.py/build.py not run (no repo checkout, per
convention); computer unreachable (scheduled task).
