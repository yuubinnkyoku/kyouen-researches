# Declaration — ag2q-oddchar-qplus1-cap-structure (K1423, fast lane)

- Date: 2026-11-29
- Repo HEAD at declaration: 58d11c6abca7533973469959347152cb955f2873
  (own K1422 completion commit; K1423 confirmed unused; no competing commits)
- Kit directory (to follow): research/experiments/ag2q-oddchar-qplus1-cap-structure-20261129/
- Standard 11×11 board: always UNKNOWN; this kit consumes no verdicts and
  makes no game claims about it.

## Scope

Direct continuation of K1422 (odd-q conic-section dichotomy): close the
size-(q+1) slot with a full structure theorem and add the exhaustive AG(2,5)
per-size cap census (complete-cap spectrum, minimal complete cap size).

## Pre-registered predictions (computed by qp1.js and independently
verified by verify_qp1.py before this declaration was written)

census5 (exhaustive over all 245,506 subsets of AG(2,5), sizes 1..6):
perSize caps {1:25, 2:300, 3:2000, 4:6500, 5:6600, 6:1000};
complete {1:0, 2:0, 3:0, 4:0, 5:600, 6:1000};
u-hists {6:25}, {5:300}, {3:2000}, {0:2000,1:3000,2:1500}, {0:6000,1:600},
{0:1000}; size6 joint {"0,1":1000}, externalSectionEqual 1000,
inAnyConic 1000; PG(2,5) nConics 3100, perT [1000,600,1500].

dfs8 (exhaustive DFS, AG(2,7) size-8 caps): total 6,174; uHist {0:6174};
joint {"0,1":6174}; complete 6,174; externalSectionEqual 6,174;
PG(2,7) nConics 16,758, perT [6174,2352,8232].

## Theorems to be published (full proofs in the kit PROOF.md)

- Theorem A [PROOF, cites Segre S1]: q odd: every size-(q+1) cap of AG(2,q)
  is exactly an external conic section (S is a (q+1)-arc ⟹ conic with all
  points affine ⟹ external section); u=0, D=q+1, complete;
  #size-(q+1) caps = q³(q−1)²/2 = perT[0]. Machine corroboration at
  q=3 (54, from K1422 exh3), q=5 (1,000), q=7 (6,174) — each exactly
  perT[0], all u=0, all complete, all equal to external sections.
- Theorem B [MACHINE]: AG(2,5) complete-cap spectrum {5,6}: complete caps
  are exactly the 600 parabola sections (size q) and 1,000 external
  sections (size q+1); minimal complete cap size of AG(2,5) is 5 = q.
  Caps in AG(2,5) have size ≤ 6 (arc in PG(2,5), size ≤ 6), so the census
  is complete. Data points m(3)=4, m(5)=5, m(7)=6 recorded; no trend claimed
  (literature reports much smaller complete caps in AG(2,q) for large q;
  disclosed, not verified here).

## Verification protocol

Dual independent implementations (Node qp1.js; Python verify_qp1.py with
int % fields, frozenset lines, conics re-enumerated by independent
quadratic-form scan with canonical projective representatives), 11 checks
including a full independent re-census at q=5 and independent DFS at q=7.
fresh_run.sh gate: FRESH-RUN-OK + ALL: PASS (11 checks). Fetch-back
byte-comparison before the completion log. Development bugs disclosed:
dfs8 blocked-mask recurrence (initial version returned 0 caps, caught by
the nonzero prediction); verifier projective-representative bug and
JSON key-type mismatches (all fixed pre-publication).
