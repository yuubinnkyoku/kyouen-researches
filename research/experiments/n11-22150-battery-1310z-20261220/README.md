# n11 class-22150 battery (1310z, 2026-12-20): direct df-pn
measurement of the 58 unknown cost children of class 22150 -
viable_rank 65 under ifadopted_r6, the next unclaimed r6
fail-closed queue item (from-scratch start, no prior claim)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- Any "22150 excluded_now" reading is a PROJECTION conditional on
  measurement adoption (WIN child found), not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Target and keys

Class 22150: viable_rank 65, unknown_now 58, u58 band,
groups_served 3 (per-class-summary row 65,22150,58,58). No prior
claim existed on this class (from-scratch start under
`research/claims/2026-12-20-1310z-22150-battery-claim.md`,
pushed claim-before-battery, cfa75f7b). Queue state at stake:
9274/34796/6271/13811/6345/14620/6439/10056/8316/12549
WIN-excluded projections (8816 winchild flag carries over) plus
26776 (WIN child 831029), 13616 (WIN child 319774, 1150z) and
18958 (WIN child 633849, 1250z; the same child also serves
19659), 13397/22886/33576/34217/25487+26776 COMPLETE, 9330
(1100z takeover) / 11735 (0955z) / 11905 (1040z) / 17103 (1240z)
in flight.

Keys: the 58 class-22150-serving rows of the published u58 worklist
(`n11-next-bracket-r6-u58-worklist-0040z-20261220`,
`output/next-bracket-children-r6-u58.csv`; worklist priorities
12..3451), extracted in priority order with the s5_index as key id.
Machine-checked at staging: 0 duplicate keys, 0 1500z winchild
keys. Mean legal 96.6 (min 78, max 105).

**Dual-service disclosure**: 3 of the 58 keys serve 2 classes each
- 715421 (22150+22886, priority 12, legal 88), 716120 (22150+23426,
priority 13, legal 78) and 528158 (16310+22150, priority 17, legal
82). 22886 is COMPLETE (all-LOSS free-closure candidate), 23426
and 16310 are u56/u57-band classes measured or in flight
(adoption-pending); measuring the 22150 side here is an
independent re-measurement (append-only, separate kit) that
disturbs no in-flight battery.

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after; pins: gate
  `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792).
  END bracket run manually at a stop-at-first-WIN halt (known
  2315z/2330z stop-exit gap).
- gate: 4 fresh-cold passes @15M node budget, node-exact on replay
  fields (legal,is_or,budget,result,nodes); 4/4 INDET -> 30M
  battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); third INDET
  (runlimit:cap) at the gate's resolving cap -> A30/B30 escalation
  @30M (mechanical in the driver).
- STOP_AT_WIN=1: halt at the first fully-resolved WIN (gate 4/4
  node-exact result 1 at the resolving cap AND third A/B
  pair-identical), then run the k18cal END bracket manually.
- Primary engine: jsreplay.js (sha256
  845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df),
  the published node-exact replica of the cpp exact-replay path.
  Third engine: third_impl.js (sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998).
  Both sha-pinned fail-closed in the driver; staged from the
  published 13616 kit (1150z) lineage and sha-verified at staging
  (byte-exact against the lane pins).
- Resume-safe: per-key done markers + append-only raw transcripts,
  skip-grep per pass, maxpar=1. Background slices via
  setsid+nohup with a wall budget; state survives across slices.
- **Env-reset lesson applied**: the kit skeleton is published
  immediately at staging (this checkpoint), before the measurement
  completes; raw transcripts are republished at every natural halt.

## Layout

- `scripts/measure_22150.sh` - driver (gate/battery/third/k18cal,
  resume-safe, STOP_AT_WIN=1)
- `scripts/build_verdict_22150.py` - verdict CSV builder from raw
  transcripts (deterministic; md5-checked across rebuilds)
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `input/keys-22150.txt` - 58 keys (s5_index key legal), priority
  order
- `input/k18.csv` - k18cal probe rows
- `input/gate-<kid>.csv` - per-key gate probe rows
- `output/raw/` - append-only transcripts (raw-gate-passes.txt,
  raw-third.txt, raw-k18cal-gate.txt, raw-k18cal-third.txt),
  per-key done markers, legal probes
- `output/costchild-verdict-22150.csv` - verdict CSV (published at
  closure or halt; columns row,key,legal,cap,verdict,nodes,
  third_verdict,third_nodes,third_cap,third_pair)

## Status

IN PROGRESS at publication of this README (kit skeleton checkpoint,
published immediately after staging per the env-reset lesson).
See the session log (published at closure) and the MANIFEST-sha256
for content digests.

## Status update (1515z takeover, checkpoint 3: 15/58 banked, all LOSS(2) two-impl)

- 1310z stall: last push ck2 13:15:33Z (8/58), ~2h silence (no
  kit commits 13:15Z-15:18Z). 1515z takeover under claim
  `research/claims/2026-12-20-1515z-22150-resume-claim.md`
  (7014e357); the 1310z claim stays as the chain root.
- Audit-first re-parse (all PASS): 37 published files fetched,
  35 byte-exact vs MANIFEST-sha256 (plus the intentional
  empty-marker k18cal-start.done and the MANIFEST self-entry,
  both carrying the empty-file sha as published). 8 done keys
  re-parsed from the published merged raws: all LOSS(2) two-impl
  @15M, gate 4/4 node-exact, third A/B pair-identical,
  gate==third 8/8, 0 WIN, 0 INDET. k18cal START pp1/pp2 + third
  all pin node-exact.
- MANIFEST gap repaired (disclosed in the claim, same failure
  mode as the 9330 315089 gap): input/gate-695210.csv and
  output/raw/legal-695210.txt were listed in the published
  MANIFEST but absent from main. Both regenerated
  deterministically by the resume driver itself (gate CSV
  rewritten by gate_pass, legal probe re-run by the pinned
  third_impl.js cap=1); republished with this checkpoint.
- k18cal re-calibration (1515z, run BEFORE any resume
  measurement): rp1/rp2 both `88,0,15000000,2,2794769`
  node-exact, third2
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792,
  appended to the k18cal raws.
- Resume progress at this checkpoint (7 new keys, all LOSS(2)
  two-impl @15M): 695210 (pp1/pp2 partials from the published
  raws preserved, pp3/pp4 + third fresh, gate @3774589), 440725,
  698256, 701207, 704104, 706962, 709736. 15/58 banked, 0 WIN,
  0 legal mismatch. In flight: 714860.

## Status update (2215z takeover, CLOSURE: 58/58 COMPLETE, all LOSS(2) two-impl)

- 1855z stall: last push ck12 20:47:31Z (51/58), ~1.8h silence at the
  2215z stake, matching today's env-reset death wave (34922 ~21:20Z,
  12235 ~22:05Z) and implying ~7 missed checkpoints at the 1855z
  10-16 min cadence. Takeover under claim
  `research/claims/2026-12-20-2215z-22150-resume-claim.md`
  (764a712c); the 1310z/1515z/1520z/1855z claims stay as the chain
  root.
- Audit-first re-parse before the stake (all PASS): all 51 published
  done keys re-parsed from the per-key raws - all LOSS(2) two-impl
  @15M, gate 4/4 node-exact, third A/B pair-identical (all fields
  except tag/wallS), gate==third 51/51, legal 51/51, 0 WIN, 0 INDET,
  0 30M battery, 0 A30/B30. Merge rebuild had the published merged
  raws (stale at the 24-key 1520z ck5 state, disclosed) as byte-exact
  prefixes; the rebuilt merged raws are republished with this
  closure (232 gate rows / 116 third rows).
- k18cal on this host: re-calibration BEFORE any measurement (v1/v2
  gate + third5, all pin node-exact) and END bracket after 58/58
  (e1/e2 gate + third6, all pin node-exact; k18cal-end.done
  written). Cumulative k18cal raws: 12 gate rows / 7 third rows, all
  pin-exact.
- Measurement of the remaining 7 keys (716329, 716698, 486398,
  406793, 106970, 316020, 215661): all LOSS(2) two-impl @15M, 0 WIN
  (no STOP_AT_WIN), 0 INDET escalation, 0 30M battery, 0 A30/B30,
  legal 7/7. Driver disclosure: slices 1-2 used the merged-raw driver
  (measure_22150.sh, appending to raw-gate-passes.txt /
  raw-third.txt); the per-key gate/third files for 716329/716698/
  486398/406793-partial were then extracted deterministically from
  the append-only merged raws with a merge round-trip byte-exact
  check (rebuild == pre-extraction merged content, cmp 0/0). Slices
  3-4 used the per-key pattern (parallel_slice_22150.sh +
  measure_one_22150.sh, maxpar=2). Two bash-timeout kills (290s/295s)
  recovered resume-safe with zero partial lines (tail-byte checks);
  406793 resumed at pp4, 106970 at third A, 316020 at pp4, 215661
  from its legal probe.
- Verdict CSV (output/costchild-verdict-22150.csv): 58 rows, all
  verdict=2 / third_verdict=2 / third_pair=identical / cap=15000000,
  0 gate==third mismatches, 0 pair mismatches; builder deterministic
  (md5 9ac8eb8b0292e80695743bd98ba50e6a, 2 runs byte-identical).
- scripts/audit_22150.sh added: the audit-first re-parse verifier
  used by this session (gate 4/4 node-exact, third pair, legal,
  done-marker, k18cal pin, merged-prefix checks) so the audit is
  independently re-runnable.
- **class 22150 is a free-closure candidate under ifadopted_r6 (58/58
  cost children LOSS(2), 0 WIN children). Class-level adjudication
  is the chain owner's only. Verdicts are NOT consumed.**
- **11x11 empty board: UNKNOWN (unchanged).**
