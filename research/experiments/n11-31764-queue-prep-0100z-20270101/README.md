# n11 31764 queue-prep re-verification (0100z lane, 2027-01-01)

Prep-only re-verification of the u63 rank-254 spare class 31764
(the next spare after the adjudication-pending 31762 battery),
extending the 1945z queue prep fe4b3f14
(n11-u63-queue-prep-250-258-1945z-20261231) to the current
19-battery landscape. No stake, no runner launched; the 31762
battery remains adjudication-pending halted (916580 STOP_FIRST_WIN
23:45:38Z, runner restart forbidden while stop-first-win.txt exists).

## What changed since fe4b3f14 (why a re-check was needed)

- fe4b3f14 checked 31764's kids against 14 in-flight batteries
  (INFLIGHT_OVERLAP_TOTAL 0). Since then five more u63 batteries were
  staked: 30645 (1950z), 30653 (2100z), 30688 (2100z), 33673 (2230z),
  31762 (2300z).
- Two of 31764's duals acquired published in-band prior measurements:
  926832 {31762,31764} (31762 ck1, 7eda7947) and 905001 {30688,31764}
  (30688 ck5, a0b480d3).

## Result (output/prep-31764-0100z.log, fail-closed, negative tests 2/2)

- input/keys-31764.txt fetch-back reproduction: sha256
  61fc85978e14a82255ea1e936562a6fd7ccb50341ad4b4b7b6843a19fe5f647e
  == the fe4b3f14 pin, 63 rows, 0 dup kids, 0 dup keys, legal
  96..115 mean 108.396825 (all identical to the fe4b3f14 findings).
- Kid overlap vs ALL 19 current u63 battery keysets (fetched
  byte-exact from each kit's published input/keys-<cls>.txt this
  session): EXACTLY {31762: [926832], 30688: [905001]}, 0 for the
  other 17. No new overlap from the five new stakes beyond the two
  already-known duals.
- Dual prior classification (9 duals, unchanged set from fe4b3f14):
  - 5 SAME-ENGINE PRIORS, all LOSS(2) @15M - the 17025 protocol
    applies (cold re-measure first, node-exact confirmation
    expected):
    - IN-BAND 926832 {31762,31764}: 31762 ck1, nodes 7,917,738.
    - IN-BAND 905001 {30688,31764}: 30688 ck5, nodes 10,026,449.
    - OUT-OF-BAND 916578 {31157,31764}: 31157 battery 0750z-20261222
      done raw (res15=2).
    - OUT-OF-BAND 901584 {30409,31764}: 30409 battery
      1430z-20261219 done raw (res15=2).
    - OUT-OF-BAND 923940 {31542,31764}: 31542 battery
      0830z-20261219 done raw (res15=2).
  - 4 FRESH-COLD NO-KIT (repo-wide path search: no published
    measurement): 547568 {16246,31764}, 926836 {31764,31765},
    887283 {30613,31764}, 495348 {17081,31764}.
- Audit measured-set intersection (vs the 0005z census 19-audit
  snapshot): exactly {926832, 905001} - no other 31764 kid has any
  published u63 measurement.
- Unchanged since fe4b3f14 (frozen-CSV properties, cited not
  re-derived): WINCHILD_ROWS 0, not citation-closable,
  WITNESS_OVERLAP 0, WINKEY_SWEEP_OVERLAP 0, POST1515Z_WIN_OVERLAP
  0, priority range 59-14673.

## Stake-readiness note (for the next session, after adjudication)

31764 is stake-ready from the prep side: 0 unexpected overlap, both
in-band duals' priors published (the 2230z deferral reason "905001
in flight with 30688" is resolved - the measurement is published),
5 duals to be cold re-measured first per the 17025 same-engine
protocol, 4 fresh-cold duals. Stake still requires the standard
kit-build steps (engine pins jsreplay 845856175d / third_impl
08ea958ff5 / k18.csv ece22843, k18cal REPRO) and is forbidden while
any stop-first-win hold is active per the operating discipline.

## Epistemic state

Prep note, NOT a stake claim. 11x11 empty board UNKNOWN. Verdicts
NOT consumed. All rows adoption-pending scratch. WIN/LOSS
adjudication is the chain owner's exclusive right.
