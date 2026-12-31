# n11-20116 WIN-candidate third-party xcheck (1750z long-term lane, 2026-12-31)

Independent re-verification of the published n11-20116 battery WIN(1)
candidates, keys 556613 (dual {16635, 20116} p143) and 634916 (dual
{18958, 20116} p145), plus the LOSS(2) context key 655221 (dual
{19659, 20116} p144), from published main raws only. Precedents: the
15540 524576 win-candidate xcheck (105/105, 1455z lane), the 14711
144692 win-candidate xcheck (130/0, 1555z lane), the 16081 542699
win-candidate xcheck (204/0, 1700z lane, 6e537b88). This is the first
xcheck covering TWO WIN candidates of a single battery, and the first
where the second WIN candidate arrived through the disclosed
marker-race window.

The 20116 battery is STOPPED at 3/63 (STOP_AT_WIN fired on its first
key 556613 at 17:01:50Z; the marker-race window had already launched
634916, which measured as the second WIN candidate; ck1/ck2 published
by the 1700z lane, commits 76abee56 / ec9b3298; stake d5f97cd0);
chain-owner adjudication of both WIN candidates is pending. This
xcheck does NOT consume the verdicts: it re-verifies the published
evidence package so the adjudication decision can rest on
independently checked raws.

## Scope and result

- Inputs: 25 published files of
  `research/experiments/n11-20116-battery-1700z-20261231`, fetched
  byte-exact from main (kit claim.md, ck1/ck2 logs, keys file, all 3
  done keys' per-key raw sets gate/third/legal/done/slice,
  stop-first-win.txt, audit-ck1/ck2 logs, runner-r1 log, the
  raw-k18cal pair). No local/unpublished state used. The 20116 kit
  MANIFEST-sha256 is START-era and does not pin the ck1/ck2 raws;
  input fidelity is therefore verified by fetch-back against the
  main tree at publish time (see the log entry).
- `xcheck_20116_wincand.py` (stdlib only, fail-closed): 247 checks,
  0 issues, exit 0 (`output/xcheck.stdout.txt`).
- Verified, all PASS:
  - keys rows: 63 keys; 556613 / 655221 / 634916 each exactly once,
    key fields pinned, legal 96, and they are the top-3 priority rows
    in the order 556613, 655221, 634916 (p143/p144/p145);
  - legal probes: legalDerived == 96 == expected for all 3 keys,
    runlimit:cap;
  - gate 556613: pp1-pp4 @15M 4/4, budget-exact, result=1 (WIN at
    15M, no 30M battery rows), node-exact 3,437,913, legal 96 every
    row, one replay row per pass;
  - third 556613: A/B @15M pair-identical excluding tag and wall_s,
    result=1, nodes 4,028,218, ttHits 2,066,348, ttOverwrites
    307,348, clean, legalA=legalB=96;
  - gate-third WIN concordance at the resolving cap 15M;
  - done marker capres=15000000 res15=1; stop-first-win single line,
    timestamp-identical to KEY_DONE 17:01:50Z (STOP_AT_WIN protocol
    honored);
  - slice log 556613: complete ONE_START -> LEGAL -> GATE pp1..pp4 ->
    THIRD A/B -> KEY_DONE -> STOP_FIRST_WIN -> ONE_END sequence,
    ordered, no BATTERY30M / no third escalation;
  - gate 634916: pp1-pp4 @15M 4/4, budget-exact, result=1,
    node-exact 6,373,924, legal 96, one replay row per pass, no
    battery rows;
  - third 634916: A/B @15M pair-identical, result=1, nodes
    7,474,851, ttHits 3,894,186, ttOverwrites 3,281,353, clean;
  - done 634916 capres=15000000 res15=1 17:08:52Z; slice 634916 with
    ONE_START at 17:01:50Z (the marker-race second) and its own
    STOP_FIRST_WIN line, no battery/escalation rows;
  - context key 655221: 15M gate 4/4 node-exact 13,326,404 result=2;
    third A/B @15M INDET budget-exact 15,000,001 runlimit:cap
    pair-identical ttOverwrites 10,805,686 -> A30/B30 @30M
    pair-identical result=2 nodes 15,698,928 ttHits 8,424,571
    ttOverwrites 11,504,624 clean (third-escalation record, A30
    result == gate result); done capres=15M res15=2; slice sequence
    with THIRD_INDET_AT_CAP, no BATTERY30M, no STOP_FIRST_WIN;
  - runner log: SLICE_START 16:58:19Z -> first wave 556613 + 655221
    -> race launch 634916 in the stop-marker second 17:01:50Z ->
    STOP_AT_WIN_PRESENT 17:01:50Z -> SLICE_END 17:12:43Z done=3/63
    elapsed=864; exactly 3 launches and NO 665386 launch, so the ck1
    marker-race disclosure is concordant with the runner raw
    (15540 ck1 524382 / 16081 ck1 542602 precedent);
  - audit tripwire: ck1 FAIL is exactly the 556613
    WIN-gate-row/WIN-third-row tripwire (done-keys=1 PASS=0 FAIL=1,
    remaining 62 headed by 655221 634916); ck2 FAILs are exactly
    556613 and 634916 with an exact PASS line for 655221
    (done-keys=3 PASS=1 FAIL=2, remaining 60);
  - WIN scan: in the 3-key published raw set, result=1 rows belong
    to 556613 and 634916 only (4 gate + 2 third each, 12 total);
  - k18cal START bracket: gate pp1/pp2 node-exact 2,794,769 result=2
    legal 88; third 3,206,199 / ttHits 1,825,665 / ttOverwrites
    66,792 clean;
  - narrative concordance: the ck1 log's numbers (3,437,913 /
    4,028,218 / 2,066,348 / ttOverwrites=307348 / legal 96 /
    17:01:50Z / {16635, 20116} p143 / 3m31s) and the ck2 log's
    numbers (6,373,924 / 7,474,851 / 3,894,186 / 13,326,404 /
    15,000,001 / 10,805,686 / 15,698,928 / 8,424,571 / 11,504,624 /
    SLICE_END 17:12:43Z / 3/63 / 7m02s / 14m24s) all match the raws;
    claim.md pins 556613 / 634916 / 655221 / STOP_AT_WIN /
    viable_rank 234 / keys sha 9dcaf5b1;
  - file hygiene: every input ends with a newline, no NUL bytes
    (publish-truncation guard, 6526-D1 class).
- Negative tests (`output/negtest-summary.txt`): WIN injection
  (655221 A30 result 2->1), node mutation (gate 556613 pp2
  3437913->3437914), dropped 634916 pp4 replay row, mid-line
  truncation of gate-556613, third pair-identity break (634916 B
  ttHits), stop-marker timestamp mutation, done-marker capres swap,
  k18cal node drift, audit tripwire text removal, runner race-window
  break (634916 launch second shifted), gate result flip (556613
  result 1->2), keys-row legal mutate: 12/12 caught, FAIL as
  designed.
- Dual-key disclosure: 556613 also serves 16635, 634916 also serves
  18958, 655221 also serves 19659 (per the stake claim, none of the
  three partner classes has a battery kit or any prior measurement;
  these are first measurements for those classes as well). If the
  chain owner adopts either WIN candidate, the partner route becomes
  available; this xcheck covers the evidence side of that decision.
- Result: 247/247 PASS, 0 issues. Both WIN(1) candidates' published
  evidence packages are internally consistent, concordant across
  gate/third/audit/slice/runner/narrative, and independently
  re-verifiable from main alone.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain owner's
exclusive right.
