# 2026-12-05 n11 135th host kit 1: second-host verification of the 121st kit 1 (RNG-algorithm robustness chain)

Long-term lane, 135th host execution, first kit of the session.
Audit-only profile (no compiler toolchain, no git binary, direct
network 403, python3 + node, GitHub via the connector API; cgroup
1-core CPU quota and ~1 GB memory limit measured and disclosed).
Continuation from the 134th host (third-host re-execution of the
124th kit 4, sixth live re-collection, first independent recount
of the 133rd kit 3, commit `8c539521`) and the 133rd host kits
2-4 (commits `52412a92`, `9414eee0`, `2e1cf9da`). Session-start
HEAD `7a0c8689` (K1709, fast lane, 17:07:39Z).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Target selection

The 134th host kit 1's carry-over list named the 121st kits 1 and
4 (`7ce6afc6`, `50ffc1d8`) as the remaining unre-executed kit
scripts of the audit lane (the 133rd host kit 4 had closed the
125th kit 1 in the meantime). This kit takes the 121st kit 1: the
RNG-algorithm robustness second-host verification chain, whose
[1] layer re-executes the 118th kit 6 cascade (127 script
executions down to the 111th estimator).

## Work

- Mirror rebuilt from pin lists alone: the 121st kit 1's five
  published files, its embedded pins loaded as modules (no
  transcription), the 120th kit 4's and 118th kit 6's published
  files, the 46 BLOBS entries (43 unique blobs), and the
  transitive closure of the cascade scripts' referenced paths
  (58 files, 0 missing); every fetch git-blob-sha1-verified
  locally before any check ran.
- The published 121st kit 1 script re-executed UNCHANGED twice
  standalone (detached, unbuffered, ~165 s per run on this
  host): both rc=0, both byte-identical to the published output
  (md5 `3b0c9afdb5707853e8b504fc837dff11`, 72 lines) and to each
  other, FAILURES: 0 in both. The 121st kit 1 script thereby has
  four byte-identical executions across two hosts; the cascade
  inside it is re-verified byte-for-byte on a second host.
- Kit verifier (offline, deterministic, layers [0]-[3] with
  negative controls) run twice: both rc=0, FAILURES: 0, stdout
  byte-identical (md5 `a6ab11cf3b6fbd11e7a170717d7f9703`, 53
  lines).

## End-to-end attempts on the 120th kit 4 (disclosed non-result)

The 121st kit 1's README records as residual risk that the 120th
kit 4's own end-to-end byte-identity "remains single-host until a
host with a longer shell cap or surviving background processes
re-executes it". This host has surviving background processes
(unlike the 121st), so the end-to-end script was attempted twice:

1. Attempt 1 (detached): completed [0] (386 bytes of output) and
   was killed silently ~8 min into the [1] layer (output frozen
   mid-layer, no traceback, no FAILURES line).
2. Attempt 2 (detached, 17:34:59Z): rolled back by an environment
   reset within ~30 s of launch (the capture file reverted to
   attempt 1's bytes and mtime).

Assessment: this host's cgroup CPU quota is 1 core and its memory
limit ~1 GB; the 120th kit 4's [1] layer runs two concurrent 118th
cascades (up to 64 concurrent 112th scripts each, 254 process
launches), which does not fit the 300 s shell cap on the 1-core
quota and does not reliably survive environment resets in the
background. No claim is made about either attempt; the item remains
OPEN and carried over, now with the datum that two audit-only
hosts (121st, 135th) could not complete it on this profile.

## Environment observations (recorded for future hosts)

- Background processes CAN outlive a single bash call on this
  host (verified with a detached sleep), unlike the 121st host's
  profile; but environment resets occur at unpredictable
  intervals and kill background processes, rolling back file
  changes made by the killed processes (documented twice this
  session).
- cgroup facts: cpu.max 100000 100000 (1 core), memory.max
  1090519040 (~1 GB). The two 121st-kit-1 re-executions (~165 s
  each, single cascade) fit comfortably; anything running two
  concurrent cascades does not.
- The connector get_file_contents -> local write path remains
  byte-exact (46/46 BLOBS + 15 published-file pins verified).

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
- The 121st kit 4 (`50ffc1d8`) remains unre-executed.
- The 133rd kit 3's k2 164-pin mirror re-check and its k2
  re-executions remain single-host.
- Next closeout window: (82cd61b6, next HEAD].
- The 16513 segment (53/53 third-impl premeasure scratch) awaits
  a compiler host for gate confirmation; chain insertion awaits
  the chain owner.

## Published

- Kit: `research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/`
  (README, MANIFEST-sha256, output/ 4 files, scripts/ 1).
- This log.
