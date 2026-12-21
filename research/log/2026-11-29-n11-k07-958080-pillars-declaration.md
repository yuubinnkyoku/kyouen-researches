# Declaration: n11 k07 958080 WIN pillars (single-owner, publish-then-execute)

Single-owner declaration by the long-term 11x11 lane.  Published
BEFORE the fresh gate and third-implementation runs of this Part.
Any parallel lane must not run the k07 pillars until this Part's
completion log appears.

## Scope

Second- (C++ df-pn gate) and third-implementation corroboration of
the k07 WIN(1) row of the k07 958080 15M re-escalation (kit
`fe663686`, declaration `15fe8eee`, completion `d61754cd`):
k07 `1152921508919640064:68719476736` (s5 958080, class 34269
serving, owner union [34255, 34266, 34269], legal 76, WIN(1)
nodes 4,701,704 @15M, cold pair node-identical).  Declaration
HEAD pin: `d61754cda530e8f8b15a830869bb1f8d1523e15e` (current
main HEAD at declaration time, re-fetched immediately before
publication).

## Pre-registered expected values (SSOT = the published raws)

- C++ gate expected row `76,15000000,1,4701704` @15M (runner
  gate_runner.sh, canonical sha `4059a64e...`, unchanged from the
  k06 pillars kit; fresh cold pair post-publication, p1 == p2
  and both == expected).
- Anchors (fresh cold pairs, post-publication): at2m
  `98,2000000,0,2000000` / aj001 `84,30000000,2,5156075` / af039
  `89,30000000,2,19234232` - 3/3 GATE-PASS required, node-exact
  vs the published pins.
- Gate source pins `9193f5b6` / `5976935d` / `2e36d694`,
  sha-verified on this host (retained from the k06 pillars Part
  on the same host, byte-identical to the pins fetched fresh from
  commit `154f3b7a` there).  Toolchain: zig 0.13.0 tarball pin
  `d45312e6` sha-verified, `zig c++ -std=c++20 -O2`; glibc 2.41
  -> 2.39 substitution warning disclosed (known not to affect
  node-exact replay).  Built binary sha256 `6a4971e0...`
  (host-dependent bookkeeping; byte-identical to the k06 adoption
  G1 live-gate build on this same host - the binary was rebuilt
  pre-declaration from the same pinned sources after the earlier
  file was accidentally deleted locally, and reproduced the same
  sha), built pre-declaration.
- Pre-declaration scratch (disclosed): anchor-at2m GATE-PASS
  node-exact BEFORE publication and k07 gate scratch GATE-PASS
  `76,15000000,1,4701704` (cold pair; status log keeps the
  scratch lines); third_impl scratch pair: result 1, nodes
  5,427,297 / expansions 3,063,352 / ttOverwrites 1,287,210,
  legalDerived 76 == legalIn, passes identical (WIN-consistent).
- third_impl `08ea958f...` (canonical third implementation,
  sha-verified on this host, unchanged from the published k06
  thirdimpl kit), invocation `--row=k07 --stones=5 --legal=76
  --lo=1152921508919640064 --hi=68719476736 --cap=400000000
  --wallcap=260 --memo-power=22`, two independent fresh runs;
  CORROBORATION-PASS requires result 1 and pass-identical
  expansion/ttOverwrites values.
- Tamper battery 5/5 fail-closed planned (T1 expected tamper ->
  exit 43 + GATE-FAIL audit line; T2 raw node tamper ->
  determinism mismatch exit 42; T3 input legal-field tamper ->
  exit 43 via the runner expected-row pin; T4 status-log GATE-PASS
  line deletion detected; clean control re-PASS).  The battery is
  the published k06 battery machine-adapted, stale-value
  grep-inspected (zero stale k06/k06-node references).

## Non-claims / status guard

Pillar bookkeeping only; NO verdict consumed. The k07 WIN(1) row
is adopted into the canonical head only by a separate
single-owner adoption Part (which must first re-measure the
non-serving owner statuses 34255/34266 fresh at the then-current
head; the k06 reaudit moved the ladder: 34912 entered at rank 46,
721 exited).  The standard 11x11 empty board, all 19
central-reply roots, the two-stone root {60,27}, the third-move
pair {100,108} and every closure class (34269, 34255, 34266
included) stay UNKNOWN; nodes, expansions and wall_s are
bookkeeping.  This lane runs without access to the user's
computer (scheduled task); publication is via the GitHub API
only.
