# 2026-12-13 n11 external-pin in-repo resolution (2035Z, long-term lane)

## Session goal

Resume the long-term lane from the 1749z cohort B audit state. Checked
latest main first: the 1815z parallel session had already completed the
cohort B Tier-2 audit (48 kits full, 1824 pins, F-B1/B2/B3 reclassified
documented-external, F-B5 resolved, F-B4 refined as stale pin), and the
1920z/1929z/1949z/1958z parallel sessions are actively grinding the cohort
C residual-scope audit (idx 0-85 of 1110 scopes). To avoid collision with
that active thread, this session took the highest-value non-overlapping
work: byte-verifying the documented-external pins at their actual in-repo
publishing locations, which no prior pass had done beyond two instances.

## What was done

1. Confirmed owner repairs NOT yet published: FINDING-1 (20423 kit
   raw-gate-passes.txt / lane-output-gather-20423.txt still absent),
   FINDING-3 (16513-1000z session-log-addendum.md still absent), no 4725
   r2341 60M esc publication yet (mount snapshot ends 14:17Z, r2341 INDET
   at 30M with indef marker), no 4137 completion kit yet (mount snapshot
   ends 14:28Z, deadline 21:04Z, lane container unreachable).
2. Traced every documented-external pin of the census/coverage kits to its
   in-repo publisher and byte-verified it:
   - census1445z/* (9 pins) -> n11-coverage-census-1445z-50-row-secured-20261209
     (input/raw-done parts 1-5, output/{class-planner,closed-groups,
     key-secured-gain,ledger-v2-report}), all sha256 == pin.
   - ledger-measured-rows.csv.part1of2/part2of2 + results-170th-kit.md +
     results-180th-shv.md (4 pins) -> n11-dupkey-ledger-v2-class-planner-20261207
     (the Dec-7 kit; corrects the 0415z manifest's imprecise "1810Z kit"
     pointer), all sha256 == pin.
   - lane-output-gather-11426.txt (F-B5) -> 11426 final-census kit,
     independently re-verified byte-exact.
   - probe-worklist.csv (202992f5...): confirmed NOT in-repo (the 0545z /
     0800z / planalign kits pin it as a published file but the paths are
     absent; filename search 0 hits); grounded on 4 byte-identical
     knowledge-mount copies (2 stagings + 11426/11779 lane inputs; sha256
     equal + common git-blob sha1 82b0acec...).
   - 11779 verify/run1.log hashes to the run2.log twin pin (28b093ed...).
   - planalign-0830z external pins: ledger/results resolve as above;
     repaired-joint-plan-update8.json and dependency-graph.json.gz remain
     unresolved (OPEN, not in-repo).
   - Mount-side: 19 staging hashes all equal pins; snapshot parts-of-5 and
     parts-of-6 concatenate byte-exactly to the full snapshots.
3. Published `resolve_external_pins.py` (checkout-runnable, deterministic)
   and executed it twice against a byte-verified mirror of the repo paths
   (fetched at main 8266fde5 via the contents API; sandbox has no git /
   no general network; every mirrored file hash-verified, CRLF-bearing
   class-planner.csv restored and hash-verified): both runs byte-identical,
   exit 0, `RESOLVE_OK s1=35 s2=14 s3=1 s4=3 bad=0`.

## Published

- `research/experiments/n11-external-pins-inrepo-resolution-2035z-20261213/`
  (README, MANIFEST-sha256, scripts/resolve_external_pins.py,
  output/resolve-run1.txt, output/resolve-run2.txt,
  output/mount-verification.txt)
- This log.

## Epistemic state

11x11 empty board UNKNOWN. Transport-integrity verification of published
pins only; no search re-run, no verdict consumed, no WIN/LOSS adjudication.
Nodes are df-pn ledger counts, not distances. check.py/build.py not run
(no repo checkout, scheduled-task convention). Lane container unreachable
(scheduled task run): 4137/4725 driver states not recoverable this session.

## Next resume points

1. 4725 r2341 60M esc: verify with the xcheck_4725.py pattern once the
   owner publishes (r2340 pattern).
2. 4137 completion (deadline 21:04Z): third-party xcheck + pincheck
   r2317==r350 when the completion kit appears.
3. FINDING-1 / FINDING-3 / F-B4 owner repairs still open.
4. Cohort C audit continues in the parallel thread (idx 86+ of 1110).
5. Consider asking the owner whether probe-worklist.csv (3.6 MB) should be
   published once (it is the fleet-wide worklist pin, currently
   mount-resident only) - would close the last EXTERNAL pin class.

## Addendum 2 (same session, ~2020Z): F-B1 final item closed, 11779 census independently re-run end to end

The 11779-final-census manifest documents output/constructed-post11779-planner.csv
(pin 0fd0e9e8...) as regenerable via the kit's own scripts/final_11779_census.py
(S6), unpublished by policy. This addendum closes the last F-B1 item by
actually regenerating it:

1. Staged the kit's full input set (20 pinned files) from independent
   sources: 7 kit input files re-fetched from repo main via the contents
   API, ledger parts + census1445z 9 files from the byte-verified mirrors,
   probe-worklist.csv from the knowledge-mount staging copy. All 20 S0
   input pins re-hashed MATCH.
2. Executed the full S0-S7 script twice against the staged inputs and the
   knowledge-mount lane outputs (11779/11426/9001/5746/1016 lanes),
   including the published drain_check.py subprocess: both runs
   byte-identical, exit 0, FINAL11779CENSUS_OK=1407 BAD=0 NOTES=3.
3. The S6-regenerated planner hashes to 0fd0e9e8... == manifest pin,
   byte-exact, identical across runs. The planner is NOT republished
   (source kit policy).
4. Cross-check: this session's re-run log is byte-identical to the
   published verify/run1.log of the 11779 kit (shared sha256 28b093ed...,
   the documented twin pin), so the published verification is now
   independently reproduced end to end.

F-B1 final status: all 14 pins byte-verified (11 in-repo + probe-worklist
mount-grounded + planner regenerated byte-exact + run2 twin reproduced).
Kit updated in place: README addendum 2, MANIFEST-sha256 regenerated,
output/final11779-rerun-run1.log, output/final11779-rerun-run2.log,
output/final11779-planner-regen-verification.txt added.

11x11 empty board UNKNOWN (unchanged). No search re-run, no verdict
consumed, no WIN/LOSS adjudication. check.py/build.py not run (no repo
checkout, scheduled-task convention).

## Addendum 3 (same session, ~2025Z): 11426 final-census independently re-run end to end

The 11426 final-census kit (unlike 11779) publishes its constructed
planner and both verify logs, and transports the full 760-file lane
snapshot as byte-exact gather blobs. This addendum re-runs the whole kit
from independently staged inputs:

1. All 23 input pins staged and re-hashed MATCH: 13 published kit inputs
   re-fetched from repo main via the contents API (incl. the 129,784-byte
   lane-output-gather and 8,110-byte partners-gather blobs, sha256 == pin
   after text transport), plus the 10 external pins from the mount
   staging copy and byte-verified mirrors.
2. Full S0-S7 script executed twice: both runs byte-identical, exit 0,
   FINAL11426CENSUS_OK=89 BAD=0 NOTES=3. The 4 optional live engine pin
   re-hashes ran OK against the knowledge-mount lane tree
   (36542394eb3f7ab0/230a86c3/202992f5/08ea958f), matching engine-pins.txt.
3. The re-run log hashes to e477cf05... == the kit's published
   verify/run1.log AND run2.log twin pin: the published verification is
   independently reproduced.
4. The S6-regenerated planner hashes to 7e30e0aa... == the kit's
   published output/constructed-post11426-planner.csv pin, byte-exact,
   identical across runs.

F-B2 final status: the 11426 kit's evidence chain is now independently
reproduced end to end from published inputs alone (gather blobs make the
kit mount-free). Kit updated in place: README addendum 3, MANIFEST-sha256
regenerated, output/final11426-rerun-run1.log, run2.log,
output/final11426-rerun-verification.txt added.

11x11 empty board UNKNOWN (unchanged). No search re-run, no verdict
consumed, no WIN/LOSS adjudication. check.py/build.py not run (no repo
checkout, scheduled-task convention).

## Addendum 4 (same session, ~2035Z): 9001 closeout delta census independently re-run, all three verify logs reproduced

The 9001 closeout delta census kit (drain stage 2) publishes its
constructed planner and three verify logs (run1 == run2 mount-strong +
public-only). This addendum re-runs it from independently staged inputs:

1. 16 public inputs assembled from their publishing kits (census1445z 9
   + ledger parts 2 from the byte-verified mirrors; results-gate-5746.csv
   from the 5746 closeout-preverify kit; results-gate-1016.csv from the
   1850z closeout kit; queue-drain-expectations.csv + partner-recheck.txt
   from the 1810z kit; stage1_rederive.py from the 1955z kit): 16/16
   sha256 == pin. 7 lane blobs re-fetched from the 9001 kit, all == pin.
2. Mount-strong run (with the mount probe-worklist.csv): exit 0,
   DELTA9001_OK=102 DELTA9001_BAD=0, and the log is BYTE-IDENTICAL to the
   published verify/run1.log AND run2.log twin pin (7da5ea6c...) on the
   first run; run 2 byte-identical.
3. Public-only run (no worklist): exit 0, DELTA9001_OK=86 BAD=0, log
   byte-identical to the published verify/public-only-run.log pin
   (07de4631...).
4. The generated planner hashes to 24aabe7b... == the kit's published
   output/constructed-post9001-planner.csv pin, identical across runs.

Drain-chain reproduction status after this session: stage 2 (9001, this
addendum), stage 3 (11426, addendum 3), stage 4 (11779, addendum 2) all
independently re-run with every published verify log and planner
reproduced byte-exact; stage 1 (1016) kit carries the known FINDING C1
publish-time pin errors (owner repair pending), while its blobs consumed
here hash to the 1955z pin table values.

11x11 empty board UNKNOWN (unchanged). No search re-run, no verdict
consumed, no WIN/LOSS adjudication. check.py/build.py not run (no repo
checkout, scheduled-task convention).

## Addendum 5 (21:20Z): r2341 (class-4725) side-escalation re-executed
on a third host - RESOLVED, raws published to the watcher kit

The 4725 60M-esc watcher (kit n11-4725-60m-esc-watcher-1325z-20261213)
dispatched r2341 mode=full at 13:50:57Z but the lane container died
before completion (watcher.log has no finish line), so the escalation
raws were lost. This addendum re-ran the published escalation script
byte-exact and published the raws as the kit's r2341/esc/ follow-up
(the exact outcome the kit README anticipated).

1. Assets re-verified before the run (all sha256 == kit/lane pins):
   host_bin 36542394eb3f7ab0... (full pin), third_impl.js 08ea958f...,
   r2341.input.csv 0a818aa5..., facts row 2341,1729945206860469120:0,102,
   esc_one4725.sh a817a5b0... (kit MANIFEST pin, byte-exact). The
   mount's r2341 lane30m raws also re-hash 12/12 == the kit's published
   pins (mount snapshot == publication).
2. Re-execution of `esc_one4725.sh 2341 full` on this sandbox (x86-64,
   ~2.3x lane speed; the host kills background processes between tool
   calls, so the run was driven as repeated foreground invocations -
   the script's content-validated resume consumed completed passes
   with zero partial-file contamination, visible as `cached:` lines in
   esc.log).
3. Results (all node-exact / node-identical per the lane protocol):
   - gate 60M 4/4 node-exact `102,0,60000000,2,54764901` ->
     result=2 (LOSS-form) @ 54,764,901 nodes;
   - third 60M A/B pair node-identical, INDET (runlimit:cap) ->
     protocol auto-extension;
   - third 90M A/B pair node-identical `...,...,2,65723878,32622836,...`
     -> result=2 @ 65,723,878 nodes, clean;
   - two-impl agreement gate=2 / third=2; node ratio 1.2002 (inside
     the historical band, prior upper 1.206); exit 0,
     R2341ESC_DONE result=2 agrees with gate 2.
4. r2341 is therefore two-impl row-closed (gate-decided,
   third-agreeing), the same FINAL profile as r2340 (result=1) and the
   33 precedent two-impl rows of the 175th lane. Both gate-indef-30m
   rows of the class-4725 segment are now side-resolved. All rows
   remain adoption-pending scratch.

Published: watcher-kit README r2341 addendum section + MANIFEST-sha256
re-pin (50 lines) + r2341/esc/ raws x11 (esc.log, gate 4-pass, third
60M/90M pairs, .esc.gate, .esc.done).

11x11 empty board UNKNOWN (unchanged). No verdict consumed, no WIN/LOSS
adjudication (chain-owner only); nodes are df-pn ledger counts.
check.py/build.py not run (no repo checkout, scheduled-task convention).

## Addendum 6 (21:35Z): 4725 frozen-state raw-level audit kit
(FROZEN4725_OK=706 BAD=0, two runs byte-identical)

The 4725 lane's mount snapshot froze at 14:17Z (r2347 mid-gate) and the
lane deadline (16:24:22Z) passed with no completion kit published. After
the r2341 side-escalation closure (addendum 5 / commit 860aecbb), this
session audited the entire frozen state read-only with a from-scratch
parser (kit n11-4725-frozen-state-rawlevel-audit-2135z-20261213):

1. 15 done rows r2332-r2346: gate 4-pass batteries node-exact at every
   cap (30M escalations for 6 rows, 15M-prefix INDET verified), third
   A/B pairs node-identical (wallS excluded) with 15M runlimit prefixes
   for the 6 escalated thirds, .done/.third.done markers, two-impl
   agreement 13/13, facts/input/key/legal consistency. Frozen verdicts:
   WIN-form 4, LOSS-form 9, INDET 2 (r2340/r2341 - both side-resolved
   off-lane by the watcher esc and the addendum-5 re-execution).
2. k18cal == standard pin; lane log per-row consistency; r2340/r2341
   lane30m raws + inputs re-hash 26/26 == the published watcher-kit
   MANIFEST pins (mount snapshot == publication).
3. r2347 partial state documented (pp1 complete, no .done).
4. The stale 13:29Z consolidate artifacts (12-row CSV +
   verify-report with the r2343 mid-measurement BAD) machine-reconciled
   against the frozen state: snapshot artifact, not a lane defect.
   Dupkey notes (r2377==r363 backward, r2380==r7038 forward) carried
   as pending-row observations.

Result: FROZEN4725_OK=706 FROZEN4725_BAD=0, exit 0, two runs
byte-identical. Five parser-side false BADs during development (regex
greediness, INDEF marker form, k18cal row id, CSV None conventions,
str/int compare); zero lane-data defects.

11x11 empty board UNKNOWN (unchanged). Read-only audit: no verdict
consumed, no WIN/LOSS adjudication, no lane writes. check.py/build.py
not run (no repo checkout, scheduled-task convention).

## Addendum 7 (21:20Z): 4137 frozen-state raw-level audit kit

The 174th class-4137 lane (rows 2276-2331) is likewise unreachable;
mount frozen at 14:28Z (r2312 mid-third, 30M escalation pending), and
its extended deadline (21:04Z) passed unpublished. The 4725 audit
parser was adapted to this lane's conventions (watcher-1002z pins,
0829z quarantine, r2280 triple-START, r2312 partial) and the whole
frozen state audited read-only (kit
n11-4137-frozen-state-rawlevel-audit-2120z-20261213):

1. 36 done rows r2276-r2311: gate 4-pass node-exact at every cap (13
   rows escalated to 30M, 15M prefixes INDET), third pairs
   node-identical 29/29 (20 at 15M, 9 at 30M), .done/.third.done
   markers (INDEF forms for 4 gate-indef + 7 third-indef rows),
   two-impl agreement 29/29. Frozen verdicts: WIN-form 9, LOSS-form
   23, gate INDEF 4 (r2281/r2288/r2301/r2302).
2. k18cal == standard pin; lane log per-row consistency incl. the
   r2280 triple-START (doublewrite restarts, all key/legal identical);
   r2288/r2289 cross-pins 22/22 == watcher-kit MANIFEST; quarantine
   artifact headers-only; r2312 partial documented (gate done @15M,
   third 15M runlimit, no .third.done).
3. Off-lane context: r2280/r2281/r2288/r2289 already side-resolved by
   published kits; r2292/r2301/r2302 remain open esc triggers.

Result: FROZEN4137_OK=1544 FROZEN4137_BAD=0, exit 0, two runs
byte-identical.

11x11 empty board UNKNOWN (unchanged). Read-only audit: no verdict
consumed, no WIN/LOSS adjudication, no lane writes. check.py/build.py
not run (no repo checkout, scheduled-task convention).
