# n11 triple-lane frozen-state audit (1200z, 2026-12-16)

Third-party read-only audit of the frozen (driver-dead) states of the
three n11 lanes whose drivers stopped writing at ~11:50-11:51Z on
2026-12-16 (session-container deaths, observed by this session as
24+ min zero-partial-write signatures after the 1100z/1105z/1150z
sessions' containers ended):

- class-8816 lane (`_n11-184th-class8816-lane/`, rows 2612-2667, 56
  rows, FULL CLASS, owner claim cf62cf75): 21/56 rows complete
  (r2612..r2632), death mid-gate on r2633 (START 11:50:49Z, zero
  r2633 partial files at capture).
- class-10237 lane (`_n11-223rd-class10237-lane/`, rows 3060-3115, 56
  rows, FULL CLASS, owner claim 2e2cc975): 18 gate-done / 17
  third-done (r3060..r3076 complete, r3077 gate-only), death
  mid-third on r3077 (third.A in flight, no file at capture).
- class-8247 lane (`_n11-222nd-class8247-lane/`, rows 2556-2611, 56
  rows, FULL CLASS, owner claim c003af73): 41 gate-done / 40
  third-done (r2556..r2595 complete, r2596 gate + third.A-only),
  death mid-third on r2596 after the 1150z resume (third.A@15M
  complete result=2 clean at 11:50:37Z, third.B in flight).

This kit audits exactly the file set captured at 2026-12-16
~12:19:57Z (listings in `evidence/`). Completed rows are immutable
under the resume-safe SKIP guards, so the audit conclusions hold
across the owners' later resumes; in-flight rows (r2633/r3077/r2596)
are pending, not audited as complete.

## Result

`FROZEN_AUDIT_OK PASS=3091 BAD=0`, 3 runs byte-identical
(md5 13a0e7670ba416960691f685f67b5370, stderr empty).

Per-lane coverage (all checks PASS):

| lane | gate-done rows | third-done rows | notes |
|------|----------------|-----------------|-------|
| 8816 | 21 (r2612..r2632) | 21 | two-impl verdict agreement 21/21 |
| 10237 | 18 (r3060..r3077) | 17 | r3077 third pending |
| 8247 | 41 (r2556..r2596) | 40 | r2596 third pending |

Checks per lane: fleet sha256 pins 4/4; queue contiguity (56 rows);
facts completeness; k18cal pins (gate `88,0,15000000,2,2794769` x2 +
third prefix `third,k18cal,5,88,88,2,3206199,1825665`); per gate-done
row: 4/4 pp node-exact on replay fields 4-8, `# replay_done` marker,
.err empty, done-file consistency, key/legal vs facts, escalation
provenance (30M-resolved rows re-verified as 15M 4/4 INDET); per
third-done row: A/B pair node-identical on fields 1-8,10- (wallS
excluded), third.done consistency, key/legal vs facts, and
two-impl verdict agreement with the gate (WIN/LOSS conflict
detection: 0 conflicts found).

Cross-lane pin checks (X):
- 8247 r2558 == 167th-class5160 r1415 backward pin, verified at raw
  level: gate replay fields identical, third raws identical on
  fields 1,3-8,10- (field 2 is the lane-local row id; done pins
  `1 4318696 15000000` + `1 5010375 15000000 pair-identical` exact).
  This corroborates the c003af73 claim's discharge statement from
  an independent vantage.
- 8247 r2560 pin re-verified (`1 4220602 15000000` +
  `1 4836443 15000000 pair-identical`, key 1152922947715858432:128
  legal 88), the obligation recorded for the 6239-lane r2499
  reproduction, which this session's 6239 resume claim 7dcac114
  carries.

Mutation tests (negative controls, staged symlink copy of the 8247
lane under /tmp/mutstage, auditor mount-override argument):
1. r2558.done gate node digit 4318696 -> 4318697: detected (5 BAD:
   4x pp-fields-match-done + X-r2558-gate-pin).
2. r2558 third.B node digit 5010375 -> 5010376: detected (BAD
   third-pair-node-identical).
3. `# replay_done` marker stripped from r2556 pp1: detected (BAD
   pp1-replay_done).
Restored stage re-run: PASS=3091 BAD=0 (mutstage-clean.log).

## Observations disclosed (not lane defects)

- The 10237 lane's 18 gate-done rows include r3077 whose third is
  pending; the census (assembled 11:13-11:46Z) counted class 10237
  at measured=1 because the lane was only minutes old at gather
  time. The lane's own progress supersedes the census snapshot for
  in-flight lanes; the census closeout-queue ranks remain valid.
- 8816's backward dup r2653 (=r128, cache-sourced LOSS(2)) and
  10237's backward pin r3087 (=r1515, gate LOSS(2) @6,064,545 +
  third 2 @6,931,559) are both BEYOND the frozen frontier (r2633 /
  r3077 in flight), not yet measurable, carried for the owners'
  resumes.
- Driver logs: 8816 has its lane log on the mount; 10237 and 8247
  logs are absent (lost with dead containers, c003af73 precedent).
  This audit is marker-based for those lanes, like the c003af73
  orphan evidence.

## Reproduction

```
python3 scripts/audit_frozen_lanes.py            # against the knowledge mount
python3 scripts/audit_frozen_lanes.py <root>     # staged/mutated copy
```

Deterministic: no timestamps, sorted listings; 3 runs byte-identical.

## Epistemic state

Standard 11x11 empty board UNKNOWN. All rows adoption-pending
scratch; verdicts NOT consumed; WIN/LOSS adjudication is
chain-owner only; result=1/2 is a per-row df-pn engine result, not a
board verdict; nodes are ledger counts, not distances. check.py /
build.py not run (no repo checkout in sandbox; n11-lane convention).
Scheduled task; user's computer not reachable.

Session: 1200z long-term lane.
