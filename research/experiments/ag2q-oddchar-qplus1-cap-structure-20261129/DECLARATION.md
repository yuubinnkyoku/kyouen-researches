# DECLARATION — ag2q-oddchar-qplus1-cap-structure-20261129 (K1423)

Pre-registered predictions (computed by qp1.js, independently verified by
verify_qp1.py before this file was written). Pushed before the kit
(publish-then-execute). Standard 11×11 board: always UNKNOWN, no verdict
consumed, no game claims.

## Predictions

census5 (exhaustive over all 245,506 subsets of AG(2,5), sizes 1..6):
- perSize caps {1:25, 2:300, 3:2000, 4:6500, 5:6600, 6:1000}
- complete {1:0, 2:0, 3:0, 4:0, 5:600, 6:1000}
- u-hists: {6:25}, {5:300}, {3:2000}, {0:2000,1:3000,2:1500},
  {0:6000,1:600}, {0:1000}
- size6: joint {"0,1":1000}, externalSectionEqual 1000, inAnyConic 1000
- PG(2,5): nConics 3100, perT [1000,600,1500]

dfs8 (exhaustive DFS over AG(2,7) size-8 caps):
- total 6,174; uHist {0:6174}; joint {"0,1":6174}; complete 6,174;
  externalSectionEqual 6,174; PG(2,7): nConics 16,758, perT
  [6174,2352,8232]

## Theorems claimed (proofs in PROOF.md)

- Theorem A [PROOF, cites Segre S1]: q odd: every size-(q+1) cap of AG(2,q)
  is exactly an external conic section; u=0, D=q+1, complete;
  #=q³(q−1)²/2 = perT[0]. Machine at q=3 (K1422 exh3: 54), q=5 (1,000),
  q=7 (6,174).
- Theorem B [MACHINE]: AG(2,5) complete-cap spectrum {5,6}; minimal
  complete cap size 5 = q. Data points m(3)=4, m(5)=5, m(7)=6; no trend
  claimed (large-q small complete caps in the literature: disclosed,
  unverified).

## Verification protocol

Dual independent implementations; verify_qp1.py recomputes the full q=5
census and the q=7 DFS independently (11 checks). fresh_run.sh gate:
FRESH-RUN-OK + ALL: PASS (11 checks). Fetch-back byte-comparison before the
completion log. Development bugs (dfs8 blocked-mask recurrence; verifier
projective-representative and key-type fixes) disclosed in PROOF.md.
