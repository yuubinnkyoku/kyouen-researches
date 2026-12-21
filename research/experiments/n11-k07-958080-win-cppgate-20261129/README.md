# n11 k07 958080 WIN cppgate 2026-11-29

Kit of the C++ second-implementation scrutiny gate for the k07
WIN(1) row of the k07 958080 15M re-escalation (kit `fe663686`),
declared single-owner publish-then-execute at `331daebb`
(declaration file
research/log/2026-11-29-n11-k07-958080-pillars-declaration.md,
HEAD pin `d61754cd`; kit-local verbatim copy in DECLARATION.md).
11x11 verdict status: **UNKNOWN everywhere** (see gate-rows.json
status_guard).

## Result

- Gate source pins `9193f5b6` / `5976935d` / `2e36d694`,
  sha-verified on this host (retained from the k06 pillars Part
  on the same host, byte-identical to the pins fetched fresh from
  commit `154f3b7a` there).  Toolchain: zig 0.13.0 tarball pin
  `d45312e6` sha-verified, `zig c++ -std=c++20 -O2`; the glibc
  2.41 -> 2.39 substitution warning is disclosed (known not to
  affect node-exact replay).  Built binary sha256 `6a4971e0`
  (host-dependent bookkeeping; byte-identical to the k06 adoption
  G1 live-gate build on this same host - the binary was rebuilt
  pre-declaration from the same pinned sources after the earlier
  local file was accidentally deleted, and reproduced the same
  sha; the k06 pillars host produced `a6ea68c4` from the same
  pins), built pre-declaration; all gate runs executed fresh
  after publication.
- Pre-declaration scratch (disclosed in the declaration):
  anchor-at2m GATE-PASS node-exact and k07 gate scratch GATE-PASS
  `76,15000000,1,4701704` (cold pair) BEFORE publication; fresh
  post-publication cold pairs re-run below (both the scratch and
  the fresh post-publication lines stay in output/gate-status.log).
- **GATE-PASS `76,15000000,1,4701704`** - k07 fresh cold pair,
  node-exact vs the published jsreplay escalation row (SSOT
  pinned in input/gate-rows.json).  The raw pair p1/p2 is
  byte-identical on this host (sha256 `3d3e240b...` both passes,
  wall_s equal); the runner compares node fields, not wall_s.
- Anchors (fresh cold pairs, post-publication): at2m
  `98,2000000,0,2000000` / aj001 `84,30000000,2,5156075` / af039
  `89,30000000,2,19234232` - 3/3 GATE-PASS, node-exact vs the
  published pins.
- **Tamper battery 5/5 fail-closed** (T1 expected tamper -> exit
  43 + GATE-FAIL audit line; T2 raw node tamper -> determinism
  mismatch exit 42; T3 input legal-field tamper -> exit 43 via
  the runner expected-row pin, the C++ driver echoes the tampered
  legal field without cross-checking; T4 status-log GATE-PASS
  line deletion detected; clean control re-PASS).  All restores
  byte-verified; all five PASS on the FIRST post-publication
  battery execution - the adapted battery.sh was stale-value
  grep-checked before use, applying the k05 kit's T1 non-fire
  lesson.

## Claim status

Pillar bookkeeping only; NO verdict consumed. The k07 WIN(1) row
is adopted into the canonical head only by a separate
single-owner adoption Part (which must first re-measure the
non-serving owner statuses 34255/34266 fresh at the then-current
head).  The standard 11x11 empty board: UNKNOWN.  All 19
central-reply roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.
Third-move pair {100,108}: UNKNOWN.  Every closure class (34269,
34255, 34266 included): UNKNOWN.  Nodes, expansions and wall_s
are bookkeeping, never verdicts.
