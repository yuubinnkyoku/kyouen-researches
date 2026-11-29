# n11 k06 957713 WIN cppgate 2026-11-29

Kit of the C++ second-implementation scrutiny gate for the k06
WIN(1) row of the k06 957713 15M re-escalation (kit `62de7a88`),
declared single-owner publish-then-execute at `0ccb3ebc`
(declaration file
research/log/2026-11-29-n11-k06-957713-pillars-declaration.md,
HEAD pin `73db6662`; kit-local verbatim copy in DECLARATION.md).
11x11 verdict status: **UNKNOWN everywhere** (see gate-rows.json
status_guard).

## Result

- Gate source pins `9193f5b6` / `5976935d` / `2e36d694` fetched
  fresh from commit `154f3b7a` (the pin source), sha-verified on
  this host.  Toolchain: zig 0.13.0 tarball pin `d45312e6`
  sha-verified, `zig c++ -std=c++20 -O2`; the glibc 2.41 -> 2.39
  substitution warning is disclosed (known not to affect
  node-exact replay).  Built binary sha256 `a6ea68c4`
  (host-dependent bookkeeping; prior hosts produced `0131b0f7` /
  `636094e6` / `b04ecdb0` / `39c70d65` from the same pins), built
  pre-declaration; all gate runs executed fresh after
  publication.  Environment-failure disclosure: this host's
  first pre-declaration build (`0131b0f7`) was lost to an
  execution-environment reset together with the then-unpublished
  scratch state; everything was rebuilt from the published pins
  (same source shas, same zig pin) and the scratch was re-run
  BEFORE publication; nothing published was affected.
- Pre-declaration scratch (disclosed in the declaration): anchors
  3/3 node-exact BEFORE publication; fresh post-publication cold
  pairs re-run below (both the scratch and the fresh
  post-publication lines stay in output/gate-status.log).
- **GATE-PASS `88,15000000,1,2530544`** - k06 fresh cold pair,
  node-exact vs the published jsreplay escalation row (SSOT
  pinned in input/gate-rows.json).  The raw pair p1/p2 is
  byte-identical on this host (sha256 `47ee4415...` both passes,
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
  battery execution - the adapted battery.sh (sha `fcae3b37`)
  was stale-value grep-checked before use, applying the k05
  kit's T1 non-fire lesson.  The intentional tamper audit lines
  stay in output/gate-status.log as audit trail (disclosed).
- Runner gate_runner.sh sha256 `4059a64e...` (canonical,
  unchanged, byte-identical to the published k03/k04/k05 cppgate
  kits).
- Claim status: pillar bookkeeping only; NO verdict consumed.
  The k06 WIN(1) row is adopted into the canonical head only by
  a separate single-owner adoption Part.  The standard 11x11
  empty board, all 19 central-reply roots, the two-stone root
  {60,27}, the third-move pair {100,108} and every closure class
  (34269, 34207, 34912 included) stay UNKNOWN; nodes and wall_s
  are bookkeeping.
