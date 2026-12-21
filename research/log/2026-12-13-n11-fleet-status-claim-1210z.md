# n11 lane fleet status + 16513 third-derivation crosscheck (2026-12-13 1100z session, 12:10Z)

1100z long-term-lane session status claim. Epistemics unchanged: the
standard 11x11 empty board remains UNKNOWN; no verdict consumed; all
lane rows are adoption-pending scratch; WIN/LOSS adjudication is
chain-owner-only; nodes are df-pn ledger counts, not distances.

## 16513 completion kit: third independent derivation, byte-identity

The 1000z and 1050z sessions published the class-16513 completion kits
(research/experiments/n11-16513-lane-completion-1000z-20261213/ and
...-1050z-20261213) with dual-kit byte-identity closure (d9bda549).
This session (1100z, separate container) re-ran the full derivation
from the lane raws on the knowledge mount as a third derivation:

- assemble_lane16513.py run twice: byte-identical outputs both times
  (deterministic), BAD=0, rows_total=53 measured=53 pending=0,
  win=46 loss=7 indef=0, two_impl 51/51 agree, 4 forward dups
  documented (r668=r1136, r703=r1137 pinned; r659=r3013, r696=r3014
  class-34197 forward anchors).
- pincheck_lane16513.py: checked=53 pending=0 BAD=0; r668 gate pin
  PASS @5,638,052 / third @6,602,327; r703 gate pin PASS @3,306,094 /
  third @3,804,765 (both reproduce the 173rd kit / 205th SHV pins).
- Fresh gather build: 794 files / 253,384 bytes, sha256
  9bcad35cd5dad3d76c66b326e4828bfb6d6e5ec380eced4391624d5f5678a2ac;
  verify_gather_parse_exact.py PARSE_EXACT_OK 794.
- All five key files are git-blob-sha1-identical to BOTH published
  kits: results-gate-16513.csv c3eaba30, verify-report-16513.txt
  598fa2a4, raw-gate-passes.txt c18cc3c2, raw-third.txt e0ecab2b,
  raw-k18cal.txt 09495caa.

Erratum (minor, no action needed): the 1000z kit README states the
gather as "231,221 bytes"; the actual gather size is 253,384 bytes
(repo listing and this derivation agree). The sha256 pin in that
README is correct; verifiers should use the sha, not the prose size.

## 20418 completion toolchain pre-staged (mid-flight validated)

The 227th class-20418 lane (rows 8194-8252, 59 rows) had no
completion toolchain; this session staged it in the lane scripts dir
(knowledge mount, durable):

- build_gather_20418.sh (adapted from the 7791/20423 kits),
- verify_gather_parse_exact.py (generic, copied from the 7791 lane),
- complete_20418.sh one-shot: 59/59 guard -> assembler ->
  consolidate -> gather -> parse-exact verify -> pincheck_20418.py ->
  kit staging to /home/user/kwork/20418-completion-kit.

Mid-flight dry-runs (driver alive, r8225 in progress):
- assemble_lane20418.py: two_impl_measured=31 agree=31, BAD=1 only on
  the in-flight row (r8225 15M passes incomplete), pending 8226-8252.
- pincheck_20418.py: 2 of 7 backward pins already DISCHARGE OK with
  exact node counts (r8203=r817 gate 1@3,670,429 third 1@4,219,297;
  r8205=r1997 gate 2@6,566,159 third 2@7,889,833), 5 PENDING,
  PINCHECK_BAD=0. r8252==r6952 (gate 2@6,857,128 third 2@8,107,003)
  is the queue-final row and the most important discharge.
- gather + parse-exact machinery validated, including correct
  detection of live-driver drift (2 files appeared between the
  gather's ls and the verifier's ls mid-flight; at completion the
  driver is dead so no drift is possible).

## Fleet status at 12:05Z (all drivers in this 1100z container unless noted)

- 7791 (224th): 40/56 done, r2539 in progress. Pace ~4-7 min/row ->
  ETA ~13:05-13:20Z, comfortably before its 14:20Z deadline.
  complete_7791.sh one-shot ready. Forward dups: r2504==r3550
  already measured (gate 2@2,589,016 third 2@2,964,101, as expected);
  r2549==r7149 to be recorded at completion. WIN row r2502 ratio
  9,229,597/7,829,581 = 1.1788 (band ~1.185 OK).
- 20418 (227th): 32/59 done, r8225 (backward-pin row) in progress.
  Pace ~6 min/row -> ETA ~14:45Z, which EXCEEDS its 14:20Z deadline:
  the driver will DEADLINE_STOP cleanly before a row with ~4-6 rows
  left. Resume-safe; relaunch with an extended deadline arg (e.g.
  17:10Z = 1797181800) immediately after the stop. This session will
  relaunch if still alive; otherwise the next session should.
- 4137 (174th): 21/56 done, r2296 in progress, watcher (esc4137)
  alive until 15:35Z, driver deadline 15:10Z. Will stop partial;
  relaunch with extended deadline + matching watcher deadline after
  the stop. r2295 resolved via in-driver 30M escalation (result=2
  @22,120,282, third pair @25,992,802).
- 4725 (175th, 1000z container, shared knowledge mount visible here):
  7/56 done, r2335 in progress at 12:00Z. Covered by the 1000z
  session (launch claim 96b54b5b, completion toolchain 6eb27ca5); not
  touched by this session to avoid duplication.

## Host capacity finding: 8522 launch deferred

nproc=2, loadavg ~1.94 with this container's 3 lanes. With 4725
running in the sibling container the fleet is at 4 concurrent lanes,
the top of the ~4-parallel guideline. The 229th class-8522 lane
(rows 6318-6375, 58 rows) is launch-ready with all staging pins
re-verified byte-exact this session (bin 36542394eb3f7ab0...,
third 08ea958ff59c3234..., k18 40a6aa78..., worklist 202992f5...);
launch is deferred until the 7791 lane completes, keeping the fleet
at <=4. Next session: if 7791 is done and 8522 is not yet launched,
launch it (claim first, then nohup bash scripts/lane8522.sh
<deadline> from _n11-229th-class8522-lane).

## Session handoff notes

- All lane outputs live on the knowledge mount (durable across
  container reclaims); /home/user/kwork is NOT durable (lane scripts
  re-copy the bin from LANE/bin on restart by design).
- If this container is reclaimed, the three drivers here die; the
  next session should relaunch each unfinished lane with a fresh
  deadline (resume-safe, zero completed-pass loss) and restore the
  4137 watcher from the published esc kit
  (n11-4137-r2288-r2289-60m-esc-watcher-1002z-20261213/scripts/).
- Completion kit conventions: gather built AFTER all output writes;
  MANIFEST-sha256 excludes itself; paths without ./ prefix; push in
  batches; fetch-back blob-sha1 verify.

Erratum (1218z, same session): the extension example epoch was first
written as "16:30Z = 1797181800"; 1797181800 is 17:10Z (16:30Z would be
1797179400). Fixed in place above. All other deadline epochs in this claim
(14:20Z = 1797171600, 15:10Z = 1797174600, 15:35Z = 1797176100) were
re-verified correct by date -u -d @epoch.
