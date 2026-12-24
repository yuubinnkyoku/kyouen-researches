# n11 7626 closure cross-host xcheck (2140z, 2026-12-24): independent
re-measurement of the STOP_AT_WIN terminal keys + closure artifact audit

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows are adoption-pending scratch.
  56097 remains a WIN costchild *witness* for class 7626, an
  ifadopted_r6 projection input; adjudication is the chain owner's
  alone. This xcheck confirms the *measurement*, not a verdict.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Cross-host xcheck of the n11-7626 battery closure (1940z session,
STOP_AT_WIN terminal 47/62 CLOSED, WIN witness 56097), per the 1500z
cross-host xcheck convention, from an independent host (2140z session).
The original kit
(research/experiments/n11-7626-battery-0510z-20261223/) was not
modified; every file of it used here was fetched byte-exact from main
and verified by git blob sha1 (engines additionally by their sha256
pins: jsreplay 845856175d3c..., third_impl 08ea958ff59c...).

## Checks and results (all computed on this host)

1. **Staging verification (17 files)**: scripts (jsreplay.js,
   third_impl.js, measure_one_7626.sh, k18cal_7626.sh, audit_7626.py,
   build_verdict_7626.py, merge_raw_7626.sh), input (keys-7626.txt) and
   the published closure artifacts (raw-gate-passes.txt 70,286 B,
   raw-third.txt 14,753 B, costchild-verdict-7626.csv 4,157 B CRLF,
   stop-first-win.txt, raw-k18cal-gate.txt, raw-k18cal-third.txt, the
   per-key raws of 56097 and 274524) all match their GitHub blob sha1
   (0 FAIL). Note: costchild-verdict-7626.csv uses CRLF line endings
   (Python csv module default); the LF-normalized fetch restores
   byte-exactly to blob 238cb2f6...
2. **k18cal START bracket PASS (21:44:53Z)**: gate pp1/pp2 node-exact
   `replay,0,5,88,0,15000000,2,2794769`; third nodes 3,206,199
   ttHits 1,825,665 ttOverwrites=66,792 clean quads=95,670 memoPower=22.
   All pins matched on this host (gate 14 s/pass, third 9.6 s).
3. **56097 WIN witness re-measured independently: EXACT MATCH.**
   measure_one_7626.sh 56097 1152921783918133248:0 78 (STOP_AT_WIN=1):
   legal probe derived=78; gate pp1-pp4 4/4 fresh-cold WIN node-exact
   **5,007,531** result=1 @15M budget==cap; third A/B pair-identical
   WIN **5,814,136** / ttHits 3,247,607 / ttOverwrites 1,646,861 /
   clean; done marker capres=15000000 res15=1; STOP_FIRST_WIN. Every
   deterministic field identical to the published raws (compare-56097.txt;
   only wall fields differ, host-sensitive).
4. **274524 (first third-escalation record) re-measured
   independently: EXACT MATCH.** measure_one_7626.sh 274524
   1152921783817469952:0 99: legal probe derived=99; gate pp1-pp4 4/4
   LOSS(2) node-exact **12,911,805** @15M; third A/B @15M
   pair-identical INDET runlimit:cap **15,000,001**; escalation
   A30/B30 @30M pair-identical LOSS(2) **15,209,022** clean
   ttOverwrites 11,014,718; done marker capres=15000000 res15=2.
   Every deterministic field identical to the published raws
   (compare-274524.txt; walls differ only).
5. **Closure artifact audit (xcheck_closure_audit.py, 61 checks ALL
   PASS)**: merged raw-gate-passes.txt = 196 kid rows (45 keys x4 @15M
   + 2 keys x8 battery, no k18cal rows), merged raw-third.txt = 102 kid
   rows; per-key gate 4/4 node-exact at the resolving cap, legal and
   key fields consistent across gate/third/keys for all 47 done keys;
   costchild-verdict-7626.csv re-derived from the merged raws by an
   independent implementation of the published extraction rules:
   **47/47 rows identical in all 10 columns**; closure claims
   reproduced (45 LOSS(2), 1 WIN 56097, 1 INDET@30M 274934, 4
   third-escalation notes 274524/274926/274934/274958, 0 verdict or
   pair mismatches).
6. **Per-key audit of the two terminal keys (perkey_audit.py, 27
   checks ALL PASS, 2030z cross-battery template invariants)**: gate
   budget==cap, stones=5, is_or=0, pinned flags; third A/B
   pair-identical (wall-excluded, tag-excluded payload), clean /
   runlimit reasons; legal probe 7th field = 2 (probe status, not a
   result); done marker == slice KEY_DONE line; stop-first-win.txt is
   exactly one STOP_FIRST_WIN line naming 56097; merged raws contain
   both per-key files byte-exact as blocks and the 47 key blocks follow
   the keys-7626.txt priority order.
7. **k18cal bracket file audit**: the published raw-k18cal-gate.txt
   holds 8 bracket pairs (16 rows) and raw-k18cal-third.txt 8 rows,
   every row on the pins (gate 2,794,769 result=2 @15M; third
   3,206,199 / 1,825,665 / 66,792 clean). The closure README's
   "4 brackets (START x3 + END)" counts only the 1940z-lineage
   brackets; the file additionally carries the earlier 0510z/1520z
   lineage brackets (all pin-exact, benign).

## Conclusion

- The 7626 closure is independently reproducible on a different host:
  the WIN witness 56097 and the first third-escalation record 274524
  re-measure to identical node counts, verdicts, TT statistics and
  statuses, and the closure CSV re-derives exactly from the merged
  raws. The cross-host xcheck that the 1940z closure left pending is
  now complete and consistent.
- This confirms measurements only. 56097 stays adoption-pending
  (ifadopted_r6 projection input); the 11x11 empty board stays
  **UNKNOWN**; verdicts are not consumed.

## Kit

research/experiments/n11-7626-closure-xcheck-2140z-20261224/
(MANIFEST-sha256 self-line empty-hash convention. scripts/ carries the
sha-pinned engines and the per-kit scripts byte-exact from the
published 7626 kit plus the two audit scripts written for this xcheck;
output/raw/ carries THIS host's fresh measurement raws and k18cal START
bracket; output/ carries the audit transcripts and the field-level
comparisons; pubraw/ is not republished here, it is the published 7626
kit itself.)

## Addendum (2140z, same session): 274934 60M supplement - INDET at 60M

- The battery's only INDET key 274934 (gate 15M INDET, 30M battery
  INDET, third A/B and A30/B30 all runlimit:cap at 30,000,001 nodes)
  was run at the 60M supplementary cap as an A60/B60 pair
  (scripts/supp60_274934.sh, the disclosed addendum escalation that
  build_verdict_7626.py supports): **pair-identical INDET,
  runlimit:cap at 60,000,001 nodes** (ttHits 29,155,412,
  ttOverwrites 55,805,686, engine sha pins enforced, wall 173.6 /
  173.9 s, output/supp/third-274934-60m.txt).
- The 60M lane does NOT resolve 274934: the key remains INDET at the
  60M supplementary cap (adoption-pending scratch; the published
  costchild-verdict CSV row INDET@30M stands unchanged - this is a
  supplement, not a verdict). Resolving this key needs either a much
  deeper budget or a different technique; it is the deepest INDET
  observed in the u62-band batteries so far (30M gate + 30M third +
  60M third all cap-limited).

## Addendum-2 (2140z, same session): 274934 200M supplement - first resolution signal, pair-identical LOSS at 89.7M nodes

- The 60M supplement left 274934 INDET (runlimit:cap 60,000,001). The
  next disclosed escalation step is a 200M supplementary third pair
  (scripts/supp200_274934.sh, same engine sha pin as
  measure_one_7626.sh): **A200/B200 pair-identical LOSS (result=2,
  reason=clean) at 89,673,482 nodes - resolved well below the
  200,000,000 cap** (ttHits 42,985,314, ttOverwrites 85,479,178,
  wall 264.0/263.3 s, 22:08:47Z-22:17:35Z,
  output/supp/third-274934-200m.txt, output/supp200-run.log).
- This is the FIRST non-INDET signal for the battery's only INDET key:
  the third lane resolves it as LOSS between the 60M and 200M caps.
  The gate lane record stands unchanged (gate INDET @15M/@30M).
- scripts/supp200_projection.py re-implements the build_verdict_7626.py
  extraction rules with one more disclosed escalation step (200M) and
  prints the projected verdict row for 274934
  (output/supp200-projection.txt): verdict 0 (gate INDET@30M,
  unchanged), third_verdict 2, third_nodes 89,673,482,
  third_cap 200000000, pair identical, note
  third-INDET-at-60M-escalated-200M-supp. The published
  build_verdict_7626.py is NOT modified (kit scripts stay byte-exact
  from the published battery kit).
- The published costchild-verdict-7626.csv row INDET@30M stands
  unchanged: this is a supplement and a projection only, NOT a verdict.
  All rows stay adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's alone. 11x11 empty board stays UNKNOWN.

## Addendum-3 (2140z, same session): serves_classes independent verification (56097 single-service)

- The 1940z closure claim states: WIN witness 56097 has serves_classes
  {7626} only (no dual-closure partner), and the 4 dual-service keys
  169215/274962/250354/272612 all measured LOSS(2). Both statements
  are now independently verified on this host against the published u62
  children CSV (byte-exact fetch: git blob sha1 121584c039ce...,
  sha256 a1a7bdf6... per the band-scan kit MANIFEST, CRLF restored;
  transcript output/serves-verify-56097.txt):
  - 56097 row: priority 4861, key 1152921783918133248:0, legal 78,
    serves_count=1, serves_classes='7626' exactly; the key is unique
    in the CSV; the battery keys-7626.txt row agrees. The
    keys-7626.txt extraction filter reproduces the published file
    byte-exact on this host (62 lines, sha256 879c403b...).
  - class-7626 composition: 62 serving children = 58 single-service +
    4 dual-service (274962/9274, 250354/13170, 272612/10502,
    169215/4508); all 4 dual-service rows are LOSS(2) in the battery
    CSV (169215's raws identical to the 4508 battery row; 272612
    already recorded as pre-measured LOSS(2) in the 10502 battery
    claim).
  - 274934 is also single-service to 7626.
- Consequence: no second-class closure opportunity exists via the 7626
  terminal keys (WIN 56097, INDET 274934); classes 9274/13170/10502/
  4508 inherit LOSS child verdicts only (adoption-pending scratch,
  adjudication is the chain owner's).
