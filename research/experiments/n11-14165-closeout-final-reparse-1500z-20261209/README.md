# n11-14165-closeout-final-reparse-1500z-20261209 — 14165 closeout FINAL kit second-session re-parse (third-party)

Second-session (third-party) re-parse of the 14165 FULL-CLASS closeout
FINAL kit (`n11-14165-closeout-crosscheck-1305z-20261209`, owner
publication ce00c8fe at 13:36:56Z). This session owns no lane and no
battery; earlier in the session it published the 8th coverage census
(d2d2b3b0).

## Protocol

1. Fetched the pinned verifier `verify_closeout_14165.sh` (published
   script-first at 9df5d2ad BEFORE r5846-r5853 completion) and the
   published final-run outputs from main; verified git blob SHA-1
   byte-exactly after local transfer (kit-pins.txt). Published
   final-run1 == final-run2 identical blobs, as the owner claimed.
2. Re-ran the pinned verifier twice in this session's environment
   against the live 14165 lane raws (unchanged since
   LANE14165_DONE 13:35:31Z; the r5849/r5853 third-60M battery raws
   live in separate battery dirs and do not touch the lane dir).

## Results

- **REPARSE run1 == run2 byte-identical (cmp), and BOTH byte-identical
  with the published output/closeout14165-final-run1.txt (cmp).**
- **CLOSEOUT14165_OK=567 BAD=0** reproduced exactly: 567 PASS, 0 FAIL.
- Row states re-derived from primary raws: **54 CLOSED** (gate 4/4
  node-exact + third pair-identical, two-impl agreement) + **4
  TWO-IMPL-OPEN** (r5796 gate WIN(1) decisive @30M, r5840 / r5849 /
  r5853 gate LOSS(2) decisive @30M, all with third indef @30M) = 58/58.
- All 4 two-impl-open rows carry published external-battery closure
  evidence outside the lane markers: r5796 (third-60M battery CLOSED,
  prereg e373b101 lineage), r5840 (kit 3471b4b1 + independent
  re-parse 3f425a11), r5849 and r5853 (CLOSED kits fbbb3d7d,
  third-party bash verifier 16fa4cee OK=30 BAD=0). With those, class
  14165's full 58/58 two-impl closure evidence is complete.
- Dup face re-confirmed in-run: T9 two-impl agreement PASS for the
  in-lane dup rows r5813/r5830/r5838/r5844/r5850/r5851; r5853's third
  is indef at 30M in-lane (its dup obligation r5853==r5964 is closed
  by the dedicated kits e05420c4 / 5228ca2f, and the 1445Z census
  independently lists the group as closed with 0 FAIL).
- Cross-anchor: the 1445Z coverage census (d2d2b3b0, this session)
  independently byte-verified all 116 14165 lane markers against the
  live dir (snapshot integrity 59/59 OK) and counted the class as
  row-secured 58/58 with 0 same-row conflicts.

## Files

- `reparse-run1.txt`, `reparse-run2.txt`: this session's two verifier
  runs (byte-identical with each other and with the published
  final-run1).
- `published-final-run1.txt`: byte-exact local copy of the owner's
  published output (blob 8bee4a0a...) used for the cmp.
- `kit-pins.txt`: git blob SHA-1 pins of the published kit files and
  the transfer/re-run protocol.
- `MANIFEST-sha256`: hashes of the kit files.

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; every row
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner. nodes figures are df-pn bookkeeping, not win/loss distance.
check.py / build.py not run (no repo checkout on this host; standing
disclosure). User's computer unreachable (scheduled task run).
