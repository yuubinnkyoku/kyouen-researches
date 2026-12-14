# n11 long-term-lane session 1450z (2026-12-14): orphan reclaim + relaunch, class-5596 staging, cross-lane dup audit, esc4725 reconfirm

Session: the 1450z long-term-lane run (this session). Started from
the knowledge entry for the 1320z third-party xcheck session;
diagnosed the 14:37Z hosting-container reset that killed all three
fleet drivers mid-row, then worked the reclaim-to-publication chain.
All work on main directly, no branches/PRs, per repo policy.

## 1. Three-lane orphan reclaim + relaunch (claims first, then action)

- Reclaim claim published first: ac86c254
  (research/log/2026-12-14-n11-3lane-orphan-reclaim-claim-1455z.md):
  simultaneous triple stop of lane4725/6239/8247 at 14:36-14:37Z =
  hosting-container reset (known mortality pattern); zero
  completed-work loss (per-pass replay_done + per-row .done /
  .third.done guards intact); pins re-verified byte-exact before
  push (worklist 202992f5, host_bin 36542394, third_impl 08ea958f,
  k18.input 40a6aa78).
- Relaunch 14:54Z: same pinned scripts, setsid nohup nice -n 19,
  deadline +7200s (16:54Z safety stop). Zero-loss resume confirmed:
  SKIP scans re-verified done rows, drivers restarted from the
  boundary row (lane4725 r2352 pp4, lane6239 r2451 third, lane8247
  r2564 pp4).
- Fleet healthy at 15:35Z: lane4725 r2355+, lane6239 r2455+,
  lane8247 r2571+ (all gate+third node-exact or escalated-INDET per
  protocol, no anomalies).

## 2. class-5596 lane staged (230th), launched by the 1505z session

- Staging kit: 03cfb2a8 (rows 2388-2443, full class, dup-zero
  independently re-derived: intra 0 / cross 0) + erratum 8a15fe60:
  initially named 176th, renamed to 230th before any launch because
  the 176th ordinal was already taken by the class-14165 lane
  (pre-launch, harmless; recorded for the audit trail).
- The 1505z parallel session picked it up: launch claim aea3bccf,
  session log f95ffedb (k18cal OK, pins re-verified). Driver
  confirmed progressing this session: r2388-r2400 gate+third done
  15:04-15:33Z, ~1 row / 2 min, no anomalies. The staging-to-launch
  handoff across sessions worked as designed.

## 3. dup-pair cross-lane consistency audit kit (454bcc55 + 49d56e5a)

- research/experiments/n11-dup-pair-crosslane-audit-1515z-20261214:
  full knowledge-mount sweep (2,953 dirs, 2,886 measured rows in
  the ledger). Result: all 52 multi-context rows agree; 98 dup
  groups (>=2 decided rows) verdict 98/98, gate-node 98/98, third
  84/84; CONFLICTS 0. ledger.json pinned sha256
  90d9de90a3b154afe5671fa4f9323336b78248ef5a8b2fa80712c7b33015196b
  (not republished). Fetch-back all-identical.
- Addendum 49d56e5a (pin-horizon): the 226 partial groups decompose
  into 18 host-era rows (rows 1-544, ledgers already on main) +
  208 far rows (154 classes / 220 partner rows) = the future
  pin-obligation map. NEW FINDING: class-9211 has a third backward
  pin r3625==r1416 (key 6341068344057135104:65536, legal 84; r1416
  measured in the 167th-class5160 lane: WIN gate 1@4,005,442 +
  third 1@4,619,627). Together with r3627==r2468 and r2580==r3646
  that is 3 backward pins; any future class-9211 lane staging must
  add r3625 to its pincheck. The 1530z session has already claimed
  the forward-side batch including r3625==r1416 (b4e0172d).

## 4. esc4725 battery lane re-confirmation kit (95139dee + 764239bd)

- research/experiments/n11-esc4725-lane-reconfirm-1530z-20261214:
  the relaunched lane4725 re-measured all seven esc4725 battery
  rows (r2348-r2354) in a fresh context as it progressed
  (14:54-15:29Z). Machine comparison (scripts/esc_reconfirm.py,
  deterministic, REPRO_OK byte-identical): ESCRECONFIRM_OK,
  checks=29 BAD=0.
  - 5/7 rows node-exact two-context confirmed on BOTH gate and
    third (r2349, r2351, r2352, r2353, r2354), verdict agreeing
    across lane gate / lane third / esc gate / esc third.
  - 2/7 rows consistent-pending, no conflict: r2348 and r2350 are
    lane INDET@30M while esc resolved only @60M (34.0M/40.6M and
    45.5M/53.5M nodes), i.e. beyond the lane 30M protocol cap.
  - This completes the independent re-confirmation of the esc4725
    harvest kit (claim 876f21f9) that the 1320z session listed as
    pending (r2312 precedent).
- Erratum (fixed in 764239bd): the pushed script's report output
  path was made relative for portability after the initial push;
  the MANIFEST sha256 pin for scripts/esc_reconfirm.py was updated
  (c362a9f6...). Fetch-back verification of all three kit files by
  git blob SHA: README 44c41186, script f4e20641, report 76386f6d,
  all byte-identical to local.

## Epistemic state (unchanged)

Standard 11x11 empty board: UNKNOWN. No verdict consumed this
session; result=1/2 values above are per-row df-pn gate results for
specific probe positions, NOT board verdicts; WIN/LOSS adjudication
remains chain-owner-only; all measured rows stay adoption-pending
scratch. check.py/build.py not run (no repo checkout; standing
disclosure). User's computer unreachable this run (scheduled task);
all repo work via github_app.

## Next

- Monitor the 4 drivers (deadline 16:54Z for the three reclaimed
  lanes); harvest on completion is the owning session's right
  (start-time rule).
- r2499==r2560 mutual-pair 3-context closure forms when lane6239
  reaches r2499 (lane8247 already has r2560).
- class-9211 staging (whenever chosen): include r3625 in pincheck.
