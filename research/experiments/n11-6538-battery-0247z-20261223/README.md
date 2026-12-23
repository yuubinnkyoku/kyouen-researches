# n11 class-6538 battery (0247z, 2026-12-23): u62-band queue item viable_rank
144 = 6538@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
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
published viable_rank order. Rank 139 = 3984 closed (2105z lineage,
STOP_AT_WIN terminal 1/62, WIN child 145989, adoption-pending); rank
140 = 4508 in flight (2115z, 8 done at the 03:0xZ re-check); rank
141 = 4933 in flight (2350z, 8 done at the 03:0xZ re-check, this lane's
runner restarted 02:53:03Z after the 02:33Z reset); rank 142 = 6126
staked (0057z, measurement not started, queued behind 4933); rank
143 = 6536 in flight (0100z, 11 done at the 03:0xZ re-check).
**This kit is the from-scratch class-6538 battery (viable_rank 144,
groups_served 3), the sixth u62-band queue item** (claim
2026-12-23-0247z-6538-battery-claim.md).

The 4 citation-closable u62 classes (12253 rank 166 / 26779 rank 193 /
29201 rank 195 / 31765 rank 203) sit behind 6538 in the published
viable_rank order and remain adjudication-pending.

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (git blob 121584c039ce..., byte-exact
  verified on this host after CRLF restoration); the extraction filter
  (priority-ordered serves-classes selection) reproduces keys-3984 /
  keys-4508 / keys-4933 / keys-6126 / keys-6536 byte-exact against the
  same CSV — keys-6538.txt is the **20th consecutive extraction** (the
  fourth NEW keys file from the u62 children CSV). legal mean 108.0645
  (min 99, max 114), 0 dup s5_index, 0 dup key, 0 winchild keys.
  sha256 52a4f9b4a11e259862238bfb772194f19fd61922ec2853bc07cfb22e908d9c47 (pinned in MANIFEST-sha256).
- **Serves-classes closure: {6538, 12255, 9906, 6961, 3822, 9498}**
  (serves-driven pre-stake sweep, per the 0100z part-2 lesson).
- Registry cross-check (addendum-7 post-state rebuilt on this host
  from the published 9 chain CSVs + addendum-7 delta: 2,132 unique
  kids, matching the published post-state pin): **1 registry
  pre-measured key — 223877 (dual 6538+9906, LOSS(2), published
  verdict row, source kit n11-9906-battery-0410z-20261221: gate 4/4
  node-exact 3,437,555 @15M result=2, third A/B pair-identical
  3,994,391).** 0 WIN rows among the 62 -> **6538 is not
  citation-closable**; a from-scratch battery is required.
- In-flight raws-derived pre-measured keys (serves-driven sweep:
  9906 battery 59 done incl. 223877 / 3822 battery 22 done / 6961
  battery 19 done; no batteries for 12255 / 9498; active-band done
  sets re-listed at 03:0xZ — 4508 8 / 34337 16 / 32892 23 / 34138 10 /
  4933 8 / 6126 2 / 6536 11): **0 additional keys.** Total
  pre-measured = 1 (223877). Its per-key raws (done / gate / legal /
  third, extracted from the 9906 kit's merged raw-gate-passes.txt /
  raw-third.txt) are copied into this kit byte-exact.
  Cache-reuse convention: 223877 is NOT re-measured; **61 first
  cold-starts.**
- Dual-service 5 keys: 168564 (partner 12255), 223877 (partner 9906),
  221618 (partner 6961), 137756 (partner 3822), 199266 (partner 9498).
  The pre-measured dual key 223877 is LOSS(2) (adoption-pending), so
  no dual-closure WIN opportunity remains via it; a WIN on 168564 /
  221618 / 137756 / 199266 would close a second class (dual-closure
  WIN pattern).

## Kit staging (disclosed two-source sed lineage)

- 7 scripts + engines staged from the published 4933 kit (2350z) by
  machine sed (4933 -> 6538) with **0 non-sed tokens** (the done counter
  already reads /62); the inverse transform (6538 -> 4933) reproduces
  the published 4933 scripts byte-exact 7/7.
- **audit_6538.py is staged from the published FIXED audit_6126.py**
  (the 0057z closure-side third-escalation fix, sha256
  8b0c9d856274f9e1a5f68147a1284e6a1e1ae2100bd4fb5148fbce3c7c0deb80)
  by machine sed (6126 -> 6538); the inverse transform reproduces
  audit_6126.py byte-exact. This is the first u62-band stake to carry
  the fixed audit from stake time (the 4933/6126/6536 kits carry the
  gapped audit_4933.py lineage; their closures use the fixed pattern
  as a closure-side addition per the 0057z/0133z lessons). The fixed
  audit was verified on this host against the 8 published 4933 done
  keys (8/8 PASS, including the 30M-battery and third-escalation
  types) before staging.
- Engines sha-pinned byte-exact (jsreplay 845856175d3c...,
  third_impl 08ea958ff59c..., k18.csv ece228430fce...). Protocol
  unchanged: gate 4 fresh-cold @15M, 4/4 INDET -> 30M battery, third
  A/B at resolving cap, A30/B30 escalation, STOP_AT_WIN.

## k18cal START bracket

PASS at 03:02:58Z (local, fail-closed engine sha pins): gate pp1/pp2
both node-exact `replay,0,5,88,0,15000000,2,2794769`; third nodes
3,206,199 ttHits 1,825,665 ttOverwrites=66792, clean, quads=95670,
memoPower=22. Host: 2 cores (shared with the in-flight 4933 runner;
node counts are deterministic, wall_s only is affected).

## Kit

research/experiments/n11-6538-battery-0247z-20261223/
(MANIFEST-sha256 13 lines, self-line true-empty-hash convention;
MANIFEST pins the stake-time state, closure additions are
output-side only per the lane convention).
