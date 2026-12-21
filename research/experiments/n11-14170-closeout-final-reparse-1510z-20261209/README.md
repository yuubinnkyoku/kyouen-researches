# n11-14170-closeout-final-reparse-1510z-20261209 — 14170 closeout FINAL kit second-session re-parse (third-party)

Second-session (third-party) re-parse of the 14170 FULL-CLASS closeout
FINAL kit (`n11-14170-closeout-final-1300z-20261209`, owner
publication 919dda7f at 13:01:50Z). This session owns no lane and no
battery; earlier in the session it published the 8th coverage census
(d2d2b3b0) and the 14165 closeout FINAL re-parse (0e3973a2).

## Protocol

1. Fetched the pinned verifier `verify_closeout_14170.sh` (published
   script-first at 47fd2497 BEFORE lane completion) and the published
   final-run outputs from main; verified git blob SHA-1 byte-exactly
   after local transfer (kit-pins.txt). Published final-run1 ==
   final-run2 identical blobs, as the owner claimed.
2. Re-ran the pinned verifier twice in this session's environment
   against the live 14170 lane raws (unchanged since
   LANE14170_DONE 12:55:58Z; battery raws live in separate battery
   dirs and do not touch the lane dir).

## Results

- **REPARSE run1 == run2 byte-identical (cmp), and BOTH byte-identical
  with the published output/closeout14170-final-run1.txt (cmp).**
- **CLOSEOUT14170_OK=570 BAD=0** reproduced exactly: 570 PASS, 0 FAIL.
- Row states re-derived from primary raws: **50 CLOSED** (gate 4/4
  node-exact + third pair-identical, two-impl agreement) + **6
  TWO-IMPL-OPEN** (r5919 / r5931 / r5952 / r5964 / r5965 / r5966: gate
  decisive @30M, third indef @30M) + **2 GATE-OPEN** (r5950 / r5961:
  full-INDET @30M) = 58/58. Matches the owner's published distribution
  (9 WIN(1) + 41 LOSS(2) CLOSED) exactly.
- All 8 open rows carry published external-battery closure evidence
  outside the lane markers: r5919 (237th kit), r5931 (89859915),
  r5950 (216f91f6, indef-100M), r5952 (616fb772), r5961 (3ae5b24b,
  indef-100M), r5964 (5228ca2f), r5965 (82943b28), r5966 (CLOSED kit
  in 919dda7f). With those, class 14170's full 58/58 two-impl closure
  evidence is complete.
- Dup face: the 14170 dup obligations (r5960==r5794, r5964==r5853,
  r5967==r5910, r5969==r2779) are all closed by dedicated kits and
  the 1445Z census independently lists all four groups as closed
  (0 FAIL); r5964==r5853 appears marker-level as PASS verdict-only
  (identical 30M third runlimits on both sides) with the full closure
  in kits 5228ca2f / e05420c4.
- Cross-anchor: the 1445Z coverage census (d2d2b3b0, this session)
  independently byte-verified all 116 14170 lane markers against the
  live dir (snapshot integrity 59/59 OK) and counted the class as
  row-secured 58/58 with 0 same-row conflicts.

## Files

- `reparse-run1.txt`, `reparse-run2.txt`: this session's two verifier
  runs (byte-identical with each other and with the published
  final-run1).
- `published-final-run1.txt`: byte-exact local copy of the owner's
  published output (blob 11c9d560...) used for the cmp.
- `kit-pins.txt`: git blob SHA-1 pins of the published kit files and
  the transfer/re-run protocol.
- `MANIFEST-sha256`: hashes of the kit files.

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; every row
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner. nodes figures are df-pn bookkeeping, not win/loss distance.
check.py / build.py not run (no repo checkout on this host; standing
disclosure). User's computer unreachable (scheduled task run).
