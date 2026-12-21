# Completion — ag2q-oddchar-qplus1-cap-structure (K1423, fast lane)

- Date: 2026-11-29
- Declaration: 7acf3ddc (head pin 58d11c6a, K1423 confirmed unused)
- Kit: 6f54fc4c (9 files), fetch-back 9/9 byte-identical
- Standard 11×11 board: always UNKNOWN; no verdict consumed.

## Delivered

- Theorem A [PROOF + Segre S1]: q odd: every size-(q+1) cap of AG(2,q) is
  exactly an external conic section; u=0, D=q+1, complete;
  #size-(q+1) caps = q³(q−1)²/2 = perT[0]. Machine at q=3 (54, via K1422
  exh3), q=5 (1,000, all 177,100 six-subsets), q=7 (6,174, exhaustive DFS):
  each count exactly perT[0], all u=0, all complete, all byte-equal to an
  external section.
- Theorem B [MACHINE]: AG(2,5) full cap census (sizes 1..6, complete since
  caps are arcs of PG(2,5) with size ≤ 6): caps
  {25, 300, 2000, 6500, 6600, 1000}, complete only at sizes 5 (600) and
  6 (1,000) — exactly the K1422 parabola + external classes; minimal
  complete cap size of AG(2,5) is 5 = q. Data points m(3)=4, m(5)=5,
  m(7)=6 (K1418); no trend claimed (large-q small-complete-cap literature
  disclosed, unverified).

## Verification

qp1.js (Node) + verify_qp1.py (Python, fully independent: int % fields,
frozenset lines, conics re-enumerated by quadratic-form scan) — 11/11 PASS
including independent full re-census at q=5 and independent DFS at q=7
(6,174). fresh_run.sh: FRESH-RUN-OK. Fetch-back 9/9 byte-identical. Dev bug
disclosure: dfs8 blocked-mask recurrence bug (0 caps, caught by nonzero
prediction), verifier projective-representative bug and two key-type
mismatches — all fixed pre-publication.

## Open (next candidates)

- Size-(q−1) slot: structure of size-(q−1) caps at odd q (secant sections
  minus 2 points? other families?), and the count of size-(q−1) caps.
- AG(2,7) full cap census (sizes ≤ 8) to extend the spectrum data to q=7
  (m(7)=6 already known via K1418; the full spectrum is not).
