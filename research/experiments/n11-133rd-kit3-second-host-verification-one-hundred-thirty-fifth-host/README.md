# n11 135th host (audit-only), kit 3: second-host verification of the 133rd kit 3 (124th kits 2 and 4 second-host verification)

Experiment date: 2026-12-05. Long-term lane, 135th host execution,
third kit of the session. Audit-only profile identical to hosts
104-134 (no compiler toolchain, no git binary, direct network 403,
python3 + node, GitHub via the connector API; this host's cgroup
was measured at a 1-core CPU quota and a ~1 GB memory limit). No
measurements were made and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Independent second-host verification of the 133rd host's kit 3
(namespace
`n11-124th-kits-k2-k4-second-host-verification-one-hundred-thirty-third-host`,
commit `9414eee0`), whose verifier audited the 124th kit 2 (the
122nd kit 2 chain, commit `b54339af`) and the 124th kit 4 (the
121st kit 2 pagination-audit chain, commit `0836487e`). The 133rd
kit 3's own verifier and its 164+23-pin mirror re-check were
single-host carry-over items; this kit closes them.

## Layers

- **[0] Input integrity**: the 133rd kit 3's nine published files
  (README, MANIFEST-sha256, five output files, script, session
  log) are git-blob-sha1-exact at the repo root (9/9 pins,
  re-fetched at the current main HEAD immediately before
  publication); its MANIFEST-sha256 values recount (8/8); its
  embedded K2_PUB_SHA256 (5) and K4_PUB_SHA256 (5) recount against
  the fetched published files (loaded as a module, no
  transcription); the 164 pins embedded in the 124th kit 2 script
  and the 23 pins embedded in the 124th kit 4 script (extracted
  with the same regex the 133rd verifier uses) re-check
  blob-exact against this host's independently rebuilt mirror
  (164/164 and 23/23, the second-host mirror re-check); the
  published md5/line claims recount exactly (133rd kit 3 output
  md5 `607dcb6c...` 12 lines; 124th kit 2 output md5
  `3c5f146a...` 41 lines; 124th kit 4 output md5 `12939827...` 48
  lines).
- **[1] Unchanged re-execution recount**: this host re-executed
  the published 133rd kit 3 verifier UNCHANGED twice (~3.4 s per
  run on this host; both rc=0) against the independently rebuilt
  mirror, and both captures are byte-identical to the 133rd kit
  3's published output and to each other. The 133rd kit 3
  verifier thereby has four byte-identical executions across two
  hosts. Disclosed: the k2/k4 run captures the verifier audits
  are the 133rd host's published captures; the heavy 124th kit 2
  script (~6 min per run) was NOT re-executed on this host (it
  already has six byte-identical executions across three hosts
  via the 125th kit 2 and 126th kit 4 kits).
- **[2] Prose-vs-data**: the 133rd kit 3's published prose claims
  recount from its published bytes (the 164/164 and 23/23 pin
  re-check sentence; the FAILURES: 0 (all four runs) sentence; the
  four-byte-identical-executions sentence; the k2/k4 output md5
  claims; the MANIFEST self-description).
- **[3] Negative controls**: a tampered published-file pin, a
  tampered capture byte, a tampered MANIFEST sha256 constant and
  a tampered embedded pin are all detected; no-op replace guards.

## Result

FAILURES: 0. Two consecutive verifier runs byte-identical
(deterministic, offline; ~4 s per run). The two unchanged
re-execution captures are published as
`output/run1-133k3-unchanged-rerun.out` and
`output/run2-133k3-unchanged-rerun.out` (both byte-identical to
the published 133rd kit 3 output, md5 `607dcb6c...`, 12 lines).

## Mirror provenance

The mirror was rebuilt from pin lists alone on this host: the
133rd kit 3's nine published files, the 124th kit 2's and 124th
kit 4's published files, and the 164+23 embedded pins (extracted
from the pinned scripts); 106 of the 185 pinned paths were
fetched fresh via the connector (the remaining 79 were already
blob-verified in this session's kit 1-2 mirror work); every
pinned path re-verified git-blob-sha1-exact locally before any
check ran (185/185). The nine pinned 133rd-kit-3 files were
re-fetched and re-verified blob-exact at the pre-publication HEAD
immediately before publication.

## Verdict-neutral statement

This kit audits published arithmetic and verification-chain
integrity only; the chain audits verified here qualify published
observation-instrument facts and are not evidence about any
verdict. No measurement was made. The 11x11 empty board remains
UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-133rd-kit3-second-host-verification-one-hundred-thirty-fifth-host/scripts/verify-133k3-second-host-one-hundred-thirty-fifth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `e304f247e59f2405626a773bc7034227`, 55 lines), deterministic
across runs. Session verifications are recorded in
`output/audit-logs.txt`.

## Residual risk

The 120th kit 4's own end-to-end byte-identity remains
single-host (two 135th-host attempts failed for environment
reasons; see kit 1's disclosed non-result; needs a multi-core
quota or a longer cap). The next closeout window is (055eb25e,
next HEAD] (the 136th host kit 2 audited (b154f8d2, 055eb25e]
and the 136th host kit 1 second-host verified the 134th kit 3
while this kit was being assembled; both landed on main before
this kit's publication). The 16513 segment (53/53 third-impl
premeasure scratch) awaits a compiler host for gate
confirmation; chain insertion awaits the chain owner.
