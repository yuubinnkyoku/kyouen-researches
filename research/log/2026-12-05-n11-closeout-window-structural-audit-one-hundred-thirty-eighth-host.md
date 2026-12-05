# 2026-12-05 n11 closeout window structural audit 138th host (kit 1)

Long-term lane, 138th host execution, first kit. Audit-only; no
measurement; standard 11x11 empty board UNKNOWN at all times; no
verdict consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.

## What was done

The carried-over audit-lane item (137th host kit 3 log: next
closeout window (feaf86fb, next HEAD]) was executed: a structural
closeout audit of the window (feaf86fb, 2f90acb9], where 2f90acb9
was HEAD at live collection time (~21:05Z). The window contains
exactly 2 commits: the merge 2f90acb9 (first parent d9dc0d19,
second parent feaf86fb, carrying exactly the 137th host kit 3
namespace) and the w3q lane's renumber commit d9dc0d19 (its own
K1715 -> K1717 move).

Live collection on this host: list_commits chain order; one
get_commit per window commit (detail=stats, perPage=100); sha-scoped
list_commits runs for the parent structure (branch point caaa8302);
8 get_file_contents blob-SHA pairs (merge side vs feaf86fb, and
d9dc0d19 side vs the merge); the K1715-w37 rename source confirmed
absent (404); the K1715/K1716/K1717 items and the w3q README
fetched for the renumber consistency layer; the merge file list
live-paginated at perPage=2 (2+2+1 = 5).

## Verified facts (all gates PASS, verifier run 3x byte-identical)

- Window shape 2 commits; arithmetic 2/2 commits exact on additions
  and deletions (8 path-instances, raw addsSum 446).
- Timestamp monotonicity 1/1.
- Kit isolation: d9dc0d19 touches 0 n11 paths; the merge's 5 n11
  paths are exactly the left-bound commit's own kit namespace (the
  documented exception).
- Merge characterization at the blob level: the merge's 5 files /
  438 additions are exactly feaf86fb's own commit's 5 files / 438
  additions, and all 5 files are git-blob-identical at 2f90acb9 and
  feaf86fb. Zero new content; new-content addsSum 446-438=8,
  new-content path-instances 8-5=3. Cross-window addsSum aggregation
  must not add the merge's 438 twice. First-parent side preserved:
  d9dc0d19's 3 files blob-identical at the merge.
- Pagination: max 5 files per commit < 30 default cap; perPage=2
  live run demonstrates pagination-aware collection.
- Renumber consistency (deep layer): K1717 item present with
  bidirectional K1716<->K1717 references, w3q README references
  updated, zero stale K1715 mentions in the 3 w3q-lane files,
  rename source absent on main, surviving K1715 = the q7
  transfer-matrix item, untouched by d9dc0d19.
- Negative controls T1-T8 all fail-closed.

## Hazards and honesty

- The window is small (2 commits); the deep layer for the merge
  side is vacuous because the carried namespace is the 137th host
  kit 3 (already second-host verified by its own publication and
  byte-pinned here at the blob level), and d9dc0d19 is a metadata
  renumber with no executable kit script. The renumber consistency
  layer was added so this window's audit is not purely structural.
- Commits after 2f90acb9 (if any parallel lane pushed during this
  session) belong to the next window, (2f90acb9, next HEAD].
- Environment: no compiler toolchain, no git binary; direct
  network 403; GitHub via the connector API only. No long-running
  CPU job was needed for this kit.

## Artifacts

- research/experiments/n11-closeout-window-structural-audit-one-hundred-thirty-eighth-host/
  (README.md, MANIFEST-sha256, output/structural-audit.txt,
  scripts/closeout-window-structural-audit-one-hundred-thirty-eighth-host.py)

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 central-reply roots,
two-stone root {60,27}, third move {100,108}, S2, and all closure
classes (12643, 13758, 14103, 16513 included) are UNKNOWN at every
point of this kit. This kit audits session-chain integrity and
published arithmetic only; no measurement was made and no verdict
was consumed.
