# n11 twenty-third remainder k03 WIN cppgate 2026-11-28

Kit of the C++ second-implementation scrutiny gate for the k03
WIN(1) row of the twenty-third remainder re-escalation (kit
`84006a12`), declared single-owner publish-then-execute at
`2ed19169` (declaration file
research/log/2026-11-28-n11-twentythird-remainder-k03-pillars-declaration.md).
11x11 verdict status: **UNKNOWN everywhere**.

## Result

- **GATE-PASS `80,15000000,1,2593751`** - the C++ gate (source
  `kyouen_dfpn_root.cpp` sha256 `9193f5b6...` + headers, the
  canonical published pins; zig 0.13.0 tarball pin `d45312e6...`
  sha-verified before build) reproduces the published jsreplay
  k03 WIN(1) row node-exact, fresh cold pair byte-identical
  (raw pair sha256 `c7cfb56f...`).
- Anchors 3/3 GATE-PASS (fresh cold pairs after publication):
  at2m `98,2000000,0,2000000` / aj001 `84,30000000,2,5156075` /
  af039 `89,30000000,2,19234232` - node-exact vs the published
  twenty-third k02 cppgate kit pins.  Anchor raw files differ from
  the published kit raws only in wall_s (fresh runs on this host;
  node-exactness is on legal,budget,result,nodes).
- Tamper battery `scripts/battery.sh` 5/5 fail-closed: T1 expected
  tamper (exit 43 + GATE-FAIL audit line), T2 raw node tamper
  (determinism mismatch exit 42), T3 input legal-field tamper
  (exit 43), T4 status-log GATE-PASS line deletion (battery
  integrity check), clean control re-PASS.  All restores
  byte-verified.
- Honest disclosures:
  1. The gate binary was built before the declaration was
     published (deterministic build from the pinned sources; binary
     sha256 `b04ecdb0...` disclosed in the declaration); all gate
     RUNS (anchors + k03 pair) executed fresh after publication.
  2. The C++ driver does NOT cross-check the input csv legal field
     against its own derivation (unlike the jsreplay replica, which
     throws legal-count mismatch); a tampered legal field is caught
     only by the runner's expected-row pin (exit 43 fail-closed).
     This was discovered by the first battery run (T3 acceptance
     expected exit 46, actual fail-closed path exit 43); the
     battery acceptance was corrected and the full battery rerun
     5/5.  A `t3probe` diagnostic run (tampered legal field on a
     probe key) is retained in gate-status.log as audit trail.
  3. gate-status.log retains the GATE-FAIL / MISMATCH lines from
     both battery runs and the diagnostic probe as intentional
     audit trail; the fresh k03 GATE-PASS lines bracket them.
  4. The zig glibc 2.41 -> 2.39 substitution warning appeared at
     build (known from the prior pillars kits to not affect
     node-exact replay).
- Claim status: pillar bookkeeping only; NO verdict consumed.
  Even with the 3-implementation agreement, the k03 WIN(1) row is
  adopted into the canonical head only by a separate single-owner
  adoption Part.  The standard 11x11 empty board and every closure
  class (34269 included) stay UNKNOWN; nodes and wall_s are
  bookkeeping.
