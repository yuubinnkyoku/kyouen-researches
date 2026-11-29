# Declaration: n11 k06 957713 WIN pillars (single-owner, publish-then-execute)

Single-owner declaration by the long-term 11x11 lane.  Published
BEFORE the fresh gate and third-implementation runs of this Part.
Any parallel lane must not run the k06 pillars until this Part's
completion log appears.

## Scope

Second- (C++ df-pn gate) and third-implementation corroboration of
the k06 WIN(1) row of the k06 957713 15M re-escalation (kit
`62de7a88`, declaration `aedc190a`, completion `73db6662`):
k06 `1152921504624676864:68719476736` (s5 957713, class 34269
serving, owner union [34207, 34269, 34912], legal 88, WIN(1)
nodes 2,530,544 @15M, cold pair node-identical).  Declaration
HEAD pin: stated in the push-time re-fetch below (the main tip is
re-fetched immediately before publication and recorded in the kit
README/completion log).

## Pre-registered expected values (SSOT = the published raws)

- C++ gate expected row `88,15000000,1,2530544` @15M (runner
  gate_runner.sh, canonical sha `4059a64e...`; fresh cold pair
  post-publication, p1 == p2 and both == expected).
- Anchors (fresh cold pairs, post-publication): at2m
  `98,2000000,0,2000000` / aj001 `84,30000000,2,5156075` / af039
  `89,30000000,2,19234232` - 3/3 GATE-PASS required, node-exact
  vs the published pins.
- Gate source pins `9193f5b6` / `5976935d` / `2e36d694` fetched
  fresh from commit `154f3b7a` (pin source), sha-verified on this
  host.  Toolchain: zig 0.13.0 tarball pin `d45312e6`
  sha-verified, `zig c++ -std=c++20 -O2`; glibc 2.41 -> 2.39
  substitution warning disclosed (known not to affect node-exact
  replay).  Built binary sha256 `a6ea68c4...` (host-dependent
  bookkeeping; prior hosts produced `0131b0f7` / `636094e6` /
  `b04ecdb0` / `39c70d65` from the same pins), built
  pre-declaration.
- Pre-declaration scratch (disclosed): anchors 3/3 GATE-PASS
  node-exact BEFORE publication (status log keeps the scratch
  lines); k06 gate scratch GATE-PASS `88,15000000,1,2530544`
  (cold pair); one third_impl scratch run: result 1, nodes
  2,921,465 / expansions 1,605,193 / ttOverwrites 28,547,
  legalDerived 88 == legalIn (WIN-consistent).
- third_impl `08ea958f...` (canonical third implementation,
  fetched fresh from the published k05 thirdimpl kit, sha-verified
  on this host), invocation `--row=k06 --stones=5 --legal=88
  --lo=1152921504624676864 --hi=68719476736 --cap=400000000
  --wallcap=260 --memo-power=22`, two independent fresh runs;
  CORROBORATION-PASS requires result 1 and pass-identical
  expansion/ttOverwrites values.
- Tamper battery 5/5 fail-closed planned (T1 expected tamper ->
  exit 43 + GATE-FAIL audit line; T2 raw node tamper ->
  determinism mismatch exit 42; T3 input legal-field tamper ->
  exit 43 via the runner expected-row pin; T4 status-log GATE-PASS
  line deletion detected; clean control re-PASS).  The battery is
  the published k05 battery machine-adapted (sha `fcae3b37...`),
  stale-value grep-clean per the k05 T1 lesson.

## Non-claims / status guard

Pillar bookkeeping only; NO verdict consumed. The k06 WIN(1) row
is adopted into the canonical head only by a separate
single-owner adoption Part.  The standard 11x11 empty board, all
19 central-reply roots, the two-stone root {60,27}, the
third-move pair {100,108} and every closure class (34269, 34207,
34912 included) stay UNKNOWN; nodes, expansions and wall_s are
bookkeeping.  This lane runs without access to the user's
computer (scheduled task); publication is via the GitHub API only.
