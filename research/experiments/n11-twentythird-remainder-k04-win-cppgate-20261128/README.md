# n11 twenty-third remainder k04 WIN cppgate 2026-11-28

Kit of the C++ second-implementation scrutiny gate for the k04
WIN(1) row of the twenty-third remainder k04 15M re-escalation
(kit `83af80a8`), declared single-owner publish-then-execute at
`d0d33105` (declaration file
research/log/2026-11-28-n11-twentythird-remainder-k04-pillars-declaration.md,
HEAD pin `91875488`).  11x11 verdict status: **UNKNOWN
everywhere** (see gate-rows.json status_guard).

## Result

- Gate source pins `9193f5b6` / `5976935d` / `2e36d694` fetched
  fresh from commit `154f3b7a` (the pin source; main's cpp/solvers/
  copies have advanced), sha-verified on this host.  Toolchain:
  zig 0.13.0 tarball pin `d45312e6` sha-verified, `zig c++
  -std=c++20 -O2`; the glibc 2.41 -> 2.39 substitution warning is
  disclosed (known not to affect node-exact replay).  Built binary
  sha256 `636094e6` (host-dependent bookkeeping; prior hosts
  produced `b04ecdb0` / `39c70d65` from the same pins), built
  pre-declaration; all gate runs executed fresh after publication.
- Pre-declaration scratch (disclosed in the declaration): anchors
  3/3 node-exact BEFORE publication; fresh post-publication cold
  pairs re-run below.
- **GATE-PASS `83,15000000,1,14853857`** - k04 fresh cold pair
  (p1 == p2 byte-identical, sha256 `0d71ec69...`), node-exact vs
  the published jsreplay escalation row (SSOT pinned in
  input/gate-rows.json).
- Anchors (fresh cold pairs, post-publication): at2m
  `98,2000000,0,2000000` / aj001 `84,30000000,2,5156075` / af039
  `89,30000000,2,19234232` - 3/3 GATE-PASS, node-exact vs the
  published pins.
- **Tamper battery 5/5 fail-closed** (T1 expected tamper -> exit 43
  + GATE-FAIL audit line; T2 raw node tamper -> determinism
  mismatch exit 42; T3 input legal-field tamper -> exit 43 via the
  runner expected-row pin, the C++ driver echoes the tampered legal
  field without cross-checking; T4 status-log GATE-PASS line
  deletion detected; clean control re-PASS).  All restores
  byte-verified.  The intentional tamper audit lines stay in
  output/gate-status.log as audit trail (disclosed).
- Runner gate_runner.sh sha256 `4059a64e...` (canonical, unchanged,
  byte-identical to the published k03 cppgate kit).
- Claim status: pillar bookkeeping only; NO verdict consumed.  The
  k04 WIN(1) row is adopted into the canonical head only by a
  separate single-owner adoption Part.  The standard 11x11 empty
  board, all 19 central-reply roots, the two-stone root {60,27},
  the third-move pair {100,108} and every closure class (including
  34269) stay UNKNOWN; nodes and wall_s are bookkeeping.
