# n11 class-16246 battery (1550z, 2026-12-22): u61-band queue item viable_rank
126 = 16246@61 (groups_served 3), 61-key STOP_AT_WIN battery under the n11 lane
protocol (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone. A WIN child
  found here is a projection input under ifadopted_r6, not an adjudicated
  verdict.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The u61 band scan (0900z kit, n11-next-bracket-r6-u61-bandscan-0900z-20261222)
extends the frozen r6 extraction to unknown_now <= 61: 138 classes, 29 new
at exactly 61. Queue consumption in published viable_rank order: rank 110 =
8825 closed by 0900z (STOP_AT_WIN 7/61, WIN child 309954), rank 111 = 13547
staked by 1050z (1310z takeover; env reset #7 restage 1425z), rank 112 =
3610 staked by 0900z, rank 113 = 3822 staked by 1150z, rank 114 = 4596
staked by 1200z, rank 115 = 6503 closed by 1230z (STOP_AT_WIN 3/61, WIN
child 162806, closure claim 201c2d71), rank 116 = 6860 staked by 1300z (in
flight), rank 117 = 6961 staked by 1320z (in flight), rank 118 = 7486
skipped as citation-closable (published WIN child 162791, 4364 kit, 0900z
registry), rank 119 = 9176 staked by 1230z (in flight), rank 120 = 9378
staked by 1400z (in flight, ck9 15:36Z), rank 121 = 9435 skipped as
citation-closable (published WIN child 323727, 12914 kit, 0900z audit),
rank 122 = 9710 staked by 1430z (in flight, ck8 15:15Z), rank 123 = 9809
staked by 1450z (parallel session, in flight), rank 124 = 12200 staked by
1450z (in flight; env reset ~15:45-15:48Z disclosed 15:50Z, re-staged),
rank 125 = 14568 staked by a parallel 1550z session at 15:54:38Z (819497c3;
this session staged the same class independently and yielded per the 9809
precedent -- the two stagings are byte-exact identical on all 10
non-README/claim files and node-exact on the k18cal bracket, a two-host
mutual verification of the deterministic staging). **This kit is the
from-scratch class-16246 battery (viable_rank 126, groups_served 3)**, the
next unclaimed class needing a battery (claim
2026-12-22-1550z-16246-battery-claim.md).

## Keys (61, machine-extracted from the published u61 children CSV)

- 61 keys (unknown_r6 = 61 exactly), priorities 93..7202, legal mean
  100.8197 (min 84, max 111), 0 duplicate s5_index, 0 duplicate key,
  0 winchild key (is_1500z_winchild_key = 0 on all 61).
- **Extraction filter verified (18th consecutive)**: the same filter
  (serves_classes CONTAINS the class token, CSV priority order, `s5_index
  key legal` lines) reproduces the published keys-8825.txt byte-exact from
  the published u61 children CSV (re-verified this session against the
  published CSV fetched fresh at 15:51Z and the published keys-8825.txt),
  and the class-16246 rows produce this kit's keys-16246.txt.
- **Full-registry cross-check (2,050-row registry = 1,927-row 0900z
  published-verdict-rows.csv + 66-row 1450z addendum + 57-row 12213 closure
  verdict CSV incorporated by the 1500z addendum-2)**: 0 pre-measured keys
  among the 61 -- all 61 keys are first cold-starts under this lineage
  (0 rows in the combined registry).
- **Dual-service 3 keys**: 528105 (serves 16246 + 31157, priority 93),
  546529 (serves 16246 + 31542, priority 94), 547560 (serves 16246 +
  30409, priority 95) -- all three first cold-starts (0 rows in the
  combined registry). Partner status at staging: 31157 (u60 band) is not
  among the 13 in-flight kits of the 1500z addendum-2 sweep and 528105
  has no registry row; 31542 and 30409 are u57-band classes with no
  registry rows for 546529/547560. No other 16246 key serves another
  class.

## Kit staging (machine sed from the published 12200 kit)

- Kit staged from the published 12200 kit (1450z, same-day lineage) by
  machine sed (12200 -> 16246). Before sed, the 10 non-README/claim files
  (6 derived scripts + jsreplay.js + third_impl.js + input/k18.csv +
  input/keys-12200.txt) were verified byte-exact against the published
  12200 MANIFEST pins (the published README/claim carry the managing
  session's checkpoint updates and are rewritten here anyway). The sed
  roundtrip (16246 -> 12200) reproduces all 6 derived scripts
  byte-exact, and two independent staging runs produced byte-exact
  identical kits (all 10 staged files). The engines are byte-identical,
  sha-pinned in-script and verified at staging: jsreplay.js
  845856175d3c..., third_impl.js 08ea958ff59c..., k18.csv
  ece228430fce... (all match the published lineage pins).
- Staging note (inherited, disclosed in the 9176/9809/12200 kits): the
  lineage's build_verdict script contains a literal U+FFFD byte artifact
  inside the 30M-escalation note string (display-only; pinned by the
  MANIFEST sha256). The sed carries it into build_verdict_16246.py
  unchanged (functionally harmless; the string is only printed as a NOTE
  line).
- Protocol unchanged (n11 lane): per key, gate 4 fresh-cold passes @15M;
  4/4 INDET -> 30M battery b1..b4; third A/B pair at the resolving cap;
  third INDET at cap -> A30/B30 @30M escalation; STOP_AT_WIN honored by
  the launch loop (post-stop in-flight completions are disclosed at
  closure per convention).
- k18cal START bracket PASS at 15:57:54Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third nodes 3,206,199 ttHits 1,825,665 (host
  value; environment-sensitive field -- pin judgment is nodes 3,206,199 +
  ttOverwrites=66,792, per the 1450z lesson) ttOverwrites=66792, clean
  (all pins match the published lineage).
- audit_16246.py is run from scripts/ with scripts/input and
  scripts/output symlinks (ROOT=dirname(__file__), lane convention).

## Session log

research/log/2026-12-22-16246-battery-1550z.md (checkpoint/closure-time
updates).
Claim: research/claims/2026-12-22-1550z-16246-battery-claim.md.

## Closure (1550z, first WIN 16:06:50Z): STOP_AT_WIN terminal 4/61

- **Terminal**: first WIN child **547560 WIN(1) two-impl @15M** (gate 4/4
  fresh-cold node-exact 2,839,890; third A/B pair-identical 3,280,150,
  ttHits 1,788,585, ttOverwrites=76,155, clean) at 16:06:50Z.
- **Post-stop completions (disclosed)**: **528105 WIN(1) two-impl @15M**
  (gate 4/4 node-exact 6,911,397; third A/B pair-identical 8,105,002,
  ttHits 4,305,905, ttOverwrites=3,910,839, clean) -- in flight at the
  stop, done 16:08:18Z. **547566 WIN(1)** (gate 4/4 node-exact 13,537,472
  @15M; third A/B INDET runlimit:cap @15M pair-identical -> A30/B30 @30M
  WIN(1) 16,177,705 pair-identical, ttHits 8,115,565,
  ttOverwrites=11,983,401, clean) -- launched by the slice loop in the
  stop-marker race window (the launcher's marker check preceded 547560's
  marker write), completed post-stop by the closure pipeline at 16:18:38Z.
- **546529 LOSS(2) two-impl @15M** (gate 4/4 node-exact 3,307,940; third
  A/B pair-identical 3,792,705, ttOverwrites=202,366, clean), measured
  before the stop.
- 57 keys unmeasured; **completeness NOT claimed**.
- k18cal END bracket PASS 16:10:59Z (gate 2,794,769 2x node-exact; third
  3,206,199 ttOverwrites=66,792 clean).
- Verdict CSV: output/costchild-verdict-16246.csv (4 rows: 3 WIN + 1
  LOSS, 0 mismatch, third_pair identical on all rows; md5 raw-CRLF
  6578c8b33ec41becfcf99321d277ad19 / LF d9dc02fe75b8a99031c80c0d60e5c341;
  547566 third_cap=30M escalation).
- Closure audit: scripts/audit_16246_closure.py, output/
  audit-16246-closure.txt -- 61/61 PASS, TERMINAL-SIGNATURE OK.
- **Env reset ~16:20Z disclosed**: the pre-reset local ck2/ck3 drafts
  were lost; zero published-data loss (all closure raws were already on
  main in ck1 45a9f7d5); the ck2 evidence was regenerated byte-exact from
  the published ck1 raws alone (verdict CSV md5 identical to the pre-reset
  local build, audit 61/61 PASS on the recovered raws) -- the closure
  evidence is independently regenerable from published data.
- Citation candidates (adjudication is the chain owner's alone): WIN child
  547560 serves 16246 + 30409 (u57 band), WIN child 528105 serves 16246 +
  31157 (u60 band) -- both dual-service first cold-starts here; 547566 is
  single-service. 16246 remains a projection input class under
  ifadopted_r6; verdicts NOT consumed.
- **11x11 empty board: UNKNOWN (unchanged).**
- status: **COMPLETE** (STOP_AT_WIN terminal; 57 keys unmeasured,
  completeness not claimed).
