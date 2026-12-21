# n11 twenty-fourth remainder k05 WIN cppgate 2026-11-28

Kit of the C++ second-implementation scrutiny gate for the k05
WIN(1) row of the twenty-fourth remainder k05 15M re-escalation
(kit `065bc595`), declared single-owner publish-then-execute at
`a4ac3b2d` (declaration file
research/log/2026-11-28-n11-twentyfourth-remainder-k05-pillars-declaration.md,
HEAD pin `7e8e1e9d`; kit-local verbatim copy in DECLARATION.md).
11x11 verdict status: **UNKNOWN everywhere** (see gate-rows.json
status_guard).

## Result

- Gate source pins `9193f5b6` / `5976935d` / `2e36d694` fetched
  fresh from commit `154f3b7a` (the pin source; main's cpp/solvers/
  copies have advanced), sha-verified on this host.  Toolchain:
  zig 0.13.0 tarball pin `d45312e6` sha-verified, `zig c++
  -std=c++20 -O2`; the glibc 2.41 -> 2.39 substitution warning is
  disclosed (known not to affect node-exact replay).  Built binary
  sha256 `0131b0f7` (host-dependent bookkeeping; prior hosts
  produced `636094e6` / `b04ecdb0` / `39c70d65` from the same
  pins), built pre-declaration; all gate runs executed fresh after
  publication.
- Pre-declaration scratch (disclosed in the declaration): anchors
  3/3 node-exact BEFORE publication; fresh post-publication cold
  pairs re-run below (both the scratch and the fresh post-
  publication lines stay in output/gate-status.log).
- **GATE-PASS `84,15000000,1,10959413`** - k05 fresh cold pair,
  node-exact vs the published jsreplay escalation row (SSOT
  pinned in input/gate-rows.json).  The raw pair p1/p2 is
  node-exact: all replay-row fields byte-equal, the two raws
  differ ONLY in the host-dependent wall_s fields (22 vs 23;
  sha256 `b3443288...` / `5f7ada90...`), disclosed here.  In the
  prior k04 pillars kit the raw pair happened to be byte-identical
  because the two passes produced the same wall_s integer; the
  runner compares node fields, not wall_s.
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
- Disclosure (process audit): the first battery execution's T1 did
  NOT fire because the adapted battery.sh transcribed the expected
  row constant with a stale grep pattern (`expected=83,...` from
  the k04 kit instead of k05's `expected=84,...`); the pattern was
  corrected before any clean-control claim, and the corrected
  battery re-ran 5/5 fail-closed end-to-end.  The battery.sh
  published here is the corrected one (sha `fb4fb9d7`); the T1
  non-fire of the pre-fix attempt is disclosed in this README and
  is not represented as a PASS.
- Runner gate_runner.sh sha256 `4059a64e...` (canonical, unchanged,
  byte-identical to the published k03/k04 cppgate kits).
- Claim status: pillar bookkeeping only; NO verdict consumed.  The
  k05 WIN(1) row is adopted into the canonical head only by a
  separate single-owner adoption Part.  The standard 11x11 empty
  board, all 19 central-reply roots, the two-stone root {60,27},
  the third-move pair {100,108} and every closure class (including
  34269) stay UNKNOWN; nodes and wall_s are bookkeeping.
