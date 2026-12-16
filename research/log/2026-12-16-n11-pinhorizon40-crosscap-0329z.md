# n11 pin-horizon batch 40 (cross-cap) session log — 0329z session, 2026-12-16

Fifth and final cross-cap closure batch, claimed and measured by the
0329z long-lane session. Kit:
`research/experiments/n11-pinhorizon40-crosscap-0338z-20261216/`
(34 files + MANIFEST-sha256, MANIFEST own sha256
d63e3c81cb153ec41dcd42a32a4de843d60d580e8a5777d0f3c059e1075f7e69).

## Timeline (UTC)

- 03:29 session start; latest main, AGENTS.md conventions, and the
  knowledge entry reviewed. Parallel state: b37 (0253z cont., claim
  00593845) measuring r43784; b38 (0315z, claim 25501e7f) DONE;
  b39 (0315z cont., claim 9b29d39f) measuring the r1749 group.
- 03:36:41 whole-mount marker walk: 6,552 marker lines; zero markers
  for r27534 / r39955 anywhere on the mount (UNSTAGED confirmed).
  Partner r1768 lane raws re-read from
  `_n11-173rd-class6040-lane/output/r1768.*`; gate 4/4 agreement and
  third A/B pair identity re-verified; group membership [1768,
  27534, 39955] verified against the pinned probe worklist
  (202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa).
- 03:37:23 claim 07a523ff pushed (claim-before-measure).
- 03:37:52 driver START (setsid, single session, no kills).
- 03:41:40 r27534 done; 03:47:23 r39955 done; PINHZ40_DONE (2 rows).
- Kit staged from the bank immediately after completion; verifier
  PINHZ40_OK checks=77 BAD=0 x3 byte-identical, stderr empty.
- Published: output commit 1a1c72b9 (27 files), completion commit
  5740e291 (input 4 + scripts 2 + README + MANIFEST, 8 files).
  Fetch-back: 70 kit files (b40+b37 kits) verified against locally
  computed git blob SHAs, 0 mismatches, 16 empty .err files via the
  git empty blob SHA.

## Results (both rows partner-matched, PINHZ40_CONFLICT 0)

| far row | partner | gate @15M | third @30M |
|---|---|---|---|
| r27534 | r1768 | 83,0,15000000,1,14993767 result=1 GATE_PARTNER_MATCH | nodes 17,828,670 THIRD_PARTNER_MATCH |
| r39955 | r1768 | 83,0,15000000,1,14993767 result=1 GATE_PARTNER_MATCH | nodes 17,828,670 THIRD_PARTNER_MATCH |

Driver `measure_pinhz40.sh` sha256
38b8579d2eb9d89eff4475215fccadbf678b550cadf4fb2c94ba1a52b8aa6670,
reconstructed from the published b36 cross-cap driver with the
batch-40 row table (b34 reclaim precedent, deterministic
reconstruction). Fleet pins unchanged (host_bin 36542394eb3f7ab0...,
third_impl.js 08ea958ff59c3234...).

## Significance

With the parallel batch 39 (r1749 group, published by the 0315z
continuation at 3e1160ec/be412085/7f932f6d) and this batch, the
cross-cap exclusion set of the post-b33 pin-horizon open set
(8 groups / 13 far rows) is fully discharged: b36 (r1020/r2037/
r2055 groups), b37 (r1632/r1033 groups, completed by this session's
orphan reclaim, see the companion log), b38 (r740 group), b39 (r1749
group), b40 (r1768 group). The only remaining open pin-horizon
obligations are r634 (gate-only; class 14102 staged lane PREPARED,
NOT STARTED as of the last check) and r2026 (INDEF-third).

## Epistemic status

result=1/2 values are per-row df-pn gate results at the pinned cap,
NOT board verdicts. Verdicts are NOT consumed here; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner-only.
No win/loss claims are made. check.py/build.py not run (no repo
checkout, per convention). PC unreachable (scheduled task run).
The 11x11 empty board remains UNKNOWN.
