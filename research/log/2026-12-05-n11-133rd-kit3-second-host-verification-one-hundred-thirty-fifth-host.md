# 2026-12-05 n11 135th host kit 3: second-host verification of the 133rd kit 3 (124th kits 2 and 4 second-host verification)

Long-term lane, 135th host execution, third kit of the session.
Audit-only profile (no compiler toolchain, no git binary, direct
network 403, python3 + node, GitHub via the connector API; cgroup
1-core CPU quota and ~1 GB memory limit measured and disclosed in
kit 1). Continuation of this session's kit 1 (the 121st kit 1,
commit `bfe5c166`) and kit 2 (the 121st kit 4, commit `da9f22ea`).
Pre-publication HEAD `55534277` (K1709 addendum, fast lane,
17:53:27Z).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Target selection

The 133rd kit 3's own verifier and its 164+23-pin mirror re-check
were single-host carry-over items (named in this session's kit 1
residual-risk list). This kit closes them: the 133rd kit 3
(namespace
`n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host`,
commit `9414eee0`) had audited the 124th kit 2 (`b54339af`, the
122nd kit 2 chain) and the 124th kit 4 (`0836487e`, the 121st kit
2 pagination-audit chain).

## Work

- Mirror rebuilt from pin lists alone: the 133rd kit 3's nine
  published files, the 124th kit 2's and 124th kit 4's published
  files, and the 164+23 embedded pins extracted with the same
  regex the 133rd verifier uses (no transcription); 106 of the 185
  pinned paths fetched fresh via the connector (79 already
  blob-verified in this session's kit 1-2 mirror work, all
  re-verified); every pinned path re-verified
  git-blob-sha1-exact locally before any check ran (185/185, 0
  bad). One transient infra error (file_system write 503 DNS
  resolution failure) during the rebuild: the affected file was
  absent from the missing-list recheck and simply re-fetched.
- The published 133rd kit 3 verifier re-executed UNCHANGED twice
  against the independently rebuilt mirror (~3.4 s per run on
  this host): both rc=0, both byte-identical to its published
  output (md5 `607dcb6c15a6e7e1c7165feca756fded`, 12 lines) and to
  each other, FAILURES: 0 in both. The 133rd kit 3 verifier
  thereby has four byte-identical executions across two hosts, and
  the 164+23-pin mirror re-check is second-host.
- Kit verifier (offline, deterministic, layers [0]-[3] with
  negative controls) run twice: both rc=0, FAILURES: 0, stdout
  byte-identical (md5 `e304f247e59f2405626a773bc7034227`, 55
  lines).

## Disclosed scope limit

The heavy 124th kit 2 script (~6 min per run) was NOT re-executed
on this host; the k2/k4 run captures the 133rd verifier audits are
the 133rd host's published captures. The 124th kit 2 script itself
already has six byte-identical executions across three hosts via
the 125th kit 2 and 126th kit 4 kits, so no coverage was lost by
this scope choice on a 1-core/300s-cap host.

## Epistemic status

Standard 11x11 empty board: **UNKNOWN**. All 19 central-reply
roots, both second stones {60, 27}, both third replies {100, 108},
and every closure class (12643, 13758, 14103, 16513 included)
remain UNKNOWN at all times. Verdicts are not consumed; all rows
are adoption-pending scratch; WIN/LOSS adjudication belongs to
the chain owner; nodes/wall_s are df-pn bookkeeping. This kit
audits published arithmetic and verification-chain integrity only;
no measurement was made.

## Carry-over

- The 120th kit 4's own end-to-end byte-identity remains
  single-host (two 135th-host attempts failed for environment
  reasons; needs a multi-core quota or a longer cap).
- Next closeout window: (055eb25e, next HEAD]. While this kit was
  being assembled, the parallel 136th host published its kit 1
  (second-host verification of the 134th kit 3, `055eb25e`) and
  kit 2 (closeout chain audit of (b154f8d2, 055eb25e],
  `a783a5b8`); both landed on main before this kit's publication
  and are recorded here so the window bookkeeping stays accurate.
- The 16513 segment (53/53 third-impl premeasure scratch) awaits
  a compiler host for gate confirmation; chain insertion awaits
  the chain owner.

## Published

- Kit: `research/experiments/n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host/`
  (README, MANIFEST-sha256, output/ 4 files, scripts/ 1).
- This log.
