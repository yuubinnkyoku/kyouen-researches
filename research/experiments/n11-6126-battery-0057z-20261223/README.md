# n11 class-6126 battery (0057z, 2026-12-23): u62-band queue item viable_rank
142 = 6126@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
lane protocol (long-lane) — STAKED

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone. A WIN child
  found here is a projection input under ifadopted_r6, not an
  adjudicated verdict.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The u62 band (0900z bandscan kit, band-scan-u62) has 211 classes (73 new
at exactly 62, all groups_served 3), 12,082 distinct keys, queue in
published viable_rank order. Rank 139 = 3984 was staked and closed by
the 2105z session lineage (STOP_AT_WIN terminal 1/62, WIN child 145989,
adoption-pending projection); rank 140 = 4508 is staked with the 2115z
session (in flight); rank 141 = 4933 is staked with the 2350z session
lineage (in flight, 1 done at the 01:0xZ re-check). **This kit is the
from-scratch class-6126 battery (viable_rank 142, groups_served 3), the
fourth u62-band queue item** (claim
2026-12-23-0057z-6126-battery-claim.md).

Session-context disclosure (0057z): this session is the 2350z lineage
continuation. The 2350z session completed the addendum-7 registry
publication and the 29004 closure cross-host xcheck, then staked 4933
(kit bbe60810) and measured 185847 = LOSS(2) (ck2 bf718058). An
environment reset (~00:54Z) destroyed the local 4933 workspace; this
session rebuilt the 4933 kit byte-exact from the published repo
(MANIFEST 13/13 OK), restarted the detached runner (143718 and 185861
auto-resumed; their pp1 gate rows match the pre-reset observations
node-exact: 185861 result=2 nodes 12,479,196; 143718 result=0 nodes
15,000,000 full-budget), then staked 6126. No 6126 claim or experiment
directory existed at the immediately-before-push re-check (search_code
0 matches for 6126 in research/claims and for 6126-batchry anywhere).
The 4 citation-closable u62 classes (12253 rank 166 / 26779 rank 193 /
29201 rank 195 / 31765 rank 203) sit behind 6126 in the published
viable_rank order and remain adjudication-pending.

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (blob-sha-verified 121584c039ce...); the
  extraction filter reproduces keys-3984.txt AND keys-4508.txt AND
  keys-4933.txt byte-exact against the same u62 children CSV (all three
  re-verified this session, sha256 cross-checked: 3984
  7659cf192d575a0f..., 4508 60a24d0ed2bef12b..., 4933
  fb44ba11f87e1c...) and keys-6126.txt is the 18th consecutive
  extraction — the fourth from the u62 children CSV (sha256
  b8d6c3ee5e6074819d0539f7c1e832e4b7a9855416ffc0c434eb4d0368ae0b52).
  legal mean 106.1290 (min 86, max 113), 0 dup s5_index, 0 dup key,
  0 winchild keys.
- Full-registry cross-check (the addendum-7 post-state union: the 8
  chain CSVs + the 16246 closure CSV + the addendum-7 delta 69 rows,
  machine-rebuilt from the published addendum-7 kit inputs and the
  saved chain bundle; plus in-flight done sets at 01:0xZ: 32892 23 /
  34138 10 / 34337 16 / 4508 8 / 4933 1): **0 registry hits.** The 62
  keys serve only classes 4933, 6126 and 13547 (serves_classes), so the
  only batteries that can have measured any of them are those three:
  **2 pre-measured keys, both LOSS(2), both published raws:**
  - 185847 (serves 4933 + 6126): measured by the 4933 battery (2350z
    lineage, ck2 bf718058), gate 4/4 node-exact 5,370,801 result=2
    @15M, third A/B pair-identical 6,299,088.
  - 218829 (serves 6126 + 13547): measured by the 13547 battery (1050z
    kit), gate 4/4 node-exact 14,001,874 result=2 @15M, third A/B at
    15M runlimit:cap -> A30/B30 @30M resolved result=2 pair-identical,
    expansion 16,736,318 (ttHits 8,405,431), the 660015-type
    third-escalation record).
  Both pre-measured raws are copied into this kit's output/raw
  byte-exact (done/gate/legal/third per key, identical per-key row
  format; the runner's skip-grep sees the done markers and the
  merge_raw concatenation includes them in published priority order).
  **60 keys are first cold-starts.**
- Dual-service 2 keys: 185847 (serves 4933 + 6126), 218829 (serves
  6126 + 13547). Both have published LOSS(2) rows and neither has a
  published WIN row, so 6126 is not citation-closable and a
  from-scratch battery is required. A WIN on any of the 60 first
  cold-starts would close 6126 alone; the two dual-service keys are
  already resolved LOSS(2) (adoption-pending), so no dual-closure WIN
  opportunity remains for 6126 via 185847/218829.
- Kit staged from the published 4933 kit (2350z) by machine sed
  (4933 -> 6126) with **0 non-sed tokens** (the done counter already
  reads /62); the inverse-transform roundtrip (6126 -> 4933) was
  verified byte-exact 6/6 on the staged scripts (staged from
  sha-verified local copies of the published 4933 scripts). Engines
  sha-pinned byte-exact (jsreplay 845856175d3c..., third_impl
  08ea958ff59c..., k18.csv ece228430fce...). Protocol unchanged: gate
  4 fresh-cold @15M, 4/4 INDET -> 30M battery, third A/B at resolving
  cap, A30/B30 escalation, STOP_AT_WIN.

## k18cal START bracket

PASS at 01:07:26Z (local, fail-closed engine sha pins): gate pp1/pp2
both node-exact `replay,0,5,88,0,15000000,2,2794769`; third nodes
3,206,199 ttHits 1,825,665 (host value; environment-sensitive field —
pin judgment is nodes 3,206,199 + ttOverwrites=66,792, per the 1450z
lesson) ttOverwrites=66792, clean, quads=95670, memoPower=22. Host: 2
cores, gate pass ~45 s @15M (with the 4933 runner's 2 workers sharing
the host).

## Kit

research/experiments/n11-6126-battery-0057z-20261223/
(MANIFEST-sha256 13 lines, self-line true-empty-hash convention;
MANIFEST pins the stake-time state, closure additions are
output-side only per the lane convention).

## Closure (0640z takeover #7 session, 2026-12-26): STOP_AT_WIN terminal 36/62

- Terminal event: **218867 WIN(1)** @15M standard clean (ck30 0f0219b3,
  07:07:40Z) - gate 4/4 fresh-cold node-exact WIN 10,865,745, third A/B
  pair-identical WIN 12,920,547 (ttHits 6,878,003) clean, legal 86,
  stop-first-win marker consistent. First WIN child of this battery.
  Adoption-pending projection input under ifadopted_r6 ONLY; verdict
  NOT consumed; WIN/LOSS adjudication is the chain owner's alone.
- In-flight completion (ck31 b3951d2e): 74775 LOSS(2) @30M battery
  (15M pp1-pp4 INDET cap-exact 15,000,000 -> b1-b4 4/4 node-exact
  21,369,858 -> third A/B pair-identical 27,463,107 clean) and
  212998 LOSS(2) third-escalation (gate 4/4 node-exact 13,869,530,
  third @15M runlimit:cap 15,000,001 pair -> A30/B30 @30M
  pair-identical 16,394,050 clean). Runner r19 SLICE_END 07:28:19Z
  done=36/62 elapsed=2190s.
- Final tally (36 measured): 34 LOSS(2) + 1 WIN(1) + 1 INDET-at-30M
  (207215 battery-exhausted, 60M lane candidate, NOT a resolution).
  26 keys unmeasured (moot under the STOP_AT_WIN terminal).
- k18cal END PASS 07:31:07Z: gate pp1/pp2 node-exact
  `replay,0,5,88,0,15000000,2,2794769`; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites=66,792 clean (START 06:51:35Z + END
  07:31:07Z brackets both pin-exact on this host).
- merge_raw_6126.sh: 172 gate rows / 90 third rows (full rebuild in
  published priority order). build_verdict_6126.py: 36 rows,
  gate==third verdict match 36/36, third_pair identical 36/36,
  0 BAD; 5 third-escalation notes (212998, 218451, 218526, 218620,
  218829). costchild-verdict-6126.csv published.
- Fixed audit (audit_6126.py): 35 PASS + 1 known-limit FAIL =
  218867 (WIN-gate-row; WIN-third-row). The audit script's 0-WIN
  invariant predates this battery's first WIN child; the WIN raws
  are independently verified above and the cross-battery addendum
  carries the WIN-aware record (56097/7626 precedent). Cosmetic
  observation: build_verdict_6126.py's 60M-supp note string carries
  a corrupted character ("thirj...") - unreachable for this battery
  (no 60M supp keys), output-side only.
- 11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
  adoption-pending scratch.
