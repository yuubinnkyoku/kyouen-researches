# 2026-11-28 n11 twenty-third remainder k03 WIN pillars declaration

Single-owner declaration (publish-then-execute) for the 3-pillars
scrutiny of the k03 WIN(1) row produced by the twenty-third
remainder re-escalation (kit `84006a12`, completion log `cfc32e8b`):

- k03 `1152921504624672768:68720525312` (class 34269, s5 900687,
  legal 80, WIN(1), nodes 2,593,751 @15M, cold pair node-identical
  in the jsreplay replica `84585617`).

Pillar 1 - C++ second-implementation scrutiny gate:

- Gate source: `kyouen_dfpn_root.cpp` sha256 `9193f5b6...` with
  headers `kyouen_residual_micro.hpp` `5976935d...` and
  `n11_s5_quarantine.hpp` `2e36d694...` (the canonical pins of the
  published twenty-third k02 cppgate kit gate-rows.json), fetched
  fresh from main and sha-verified on this host.
- Toolchain: zig 0.13.0 tarball pin sha256 `d45312e6...`
  (ziglang.org zig-linux-x86_64-0.13.0.tar.xz), sha-verified on
  this host before build; `zig c++ -std=c++20 -O2`; the zig glibc
  2.41 -> 2.39 substitution warning is disclosed (known to not
  affect node-exact replay from the prior pillars kits).
- Disclosure: the gate binary was BUILT on this host before this
  declaration was published (deterministic build from the pinned
  sources; built binary sha256 `b04ecdb0...` disclosed here); all
  gate RUNS (anchors + k03 cold pair) execute fresh AFTER this
  declaration is on main.
- Runner: gate_runner.sh sha256 `4059a64e...` (unchanged
  twenty-third kit runner, sha-verified).  Expected row pinned from
  the published escalation raws (SSOT): `80,15000000,1,2593751`.
- Anchors (fresh cold pairs after publication, expected pinned from
  the published twenty-third k02 cppgate kit): at2m
  `98,2000000,0,2000000` / aj001 `84,30000000,2,5156075` / af039
  `89,30000000,2,19234232` (input pins `ecc0299b` / `2f6daea5` /
  `e51a3c9d`).
- Acceptance: k03 fresh cold pair p1 == p2 == expected
  (node-exact vs the published jsreplay row), 3/3 anchors PASS.
- Tamper battery: T1 (expected tamper -> runner exit 43 +
  GATE-FAIL line in status log), T2 (raw node tamper between the
  passes), T3 (input pin tamper), T4 (status-log line deletion)
  all fail-closed, plus a clean control re-PASS.  Status-log lines
  appended by intentional tamper runs stay in the log as audit
  trail (disclosed).

Pillar 2 - third-implementation corroboration:

- third_impl.js sha256 `08ea958f...` (the canonical third
  implementation, fetched fresh from the published twenty-third
  k02 thirdimpl kit and sha-verified on this host).
- Invocation: `--row=k03 --stones=5 --legal=80
  --lo=1152921504624672768 --hi=68720525312 --cap=400000000
  --wallcap=260 --memo-power=22`, two independent runs; acceptance:
  both runs identical on (result, nodes, expansions,
  ttOverwrites), result consistent with the published WIN(1) row.

Outputs: cppgate kit (experiment dir
research/experiments/n11-twentythird-remainder-k03-win-cppgate-20261128/)
+ thirdimpl kit (research/experiments/n11-twentythird-remainder-k03-thirdimpl-20261128/)
with MANIFEST + fetch-back, then a completion log.  Declaration
published at the then-current main HEAD before the declared
execution; this lane is the declared owner of this Part.  Head
basis of the escalation Part: `56586289...` (6,909 rows WIN 227 /
LOSS 6,682); path-independent of the concurrently-owned k01 355050
adoption / twenty-third k02 reaudit / twenty-fourth selection
lanes.

## Claim status

Pillar bookkeeping only: NO verdict claimed or consumed.  Even with
3-implementation agreement, the k03 WIN(1) row is adopted into the
canonical head only by a separate single-owner adoption Part.
The standard 11x11 empty board, all 19 central-reply roots, the
two-stone root {60,27}, the third-move pair {100,108} and every
closure class (including 34269) stay UNKNOWN.  Nodes, expansions
and wall_s are bookkeeping, never verdicts.
