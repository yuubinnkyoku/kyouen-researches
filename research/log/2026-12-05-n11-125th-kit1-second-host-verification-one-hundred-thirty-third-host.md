# 2026-12-05 n11 133rd host kit 4: second-host verification of the 125th kit 1

Long-term lane, 133rd host execution, fourth kit. Audit-only host
profile (no compiler toolchain, no git binary, direct network 403,
node + python3 only, GitHub via the connector API). Kit 1 of this
session resolved class-16513 hard rows 660/695 at the 60M cap
(commit 4ca3d292); kit 2 verified the 126th kit 4 (commit 52412a92);
kit 3 verified the 124th kits 2 and 4 (commit 9414eee0). This kit
closes the last carried-over audit-lane item: second-host
re-execution of the 125th host kit 1 (the session closeout chain
audit of the window (e8b07790, 334b38aa]).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) are UNKNOWN at all times. No verdict is
consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Reset incident (sixth documented occurrence)

An environment reset hit this session between kit 3's publication
(fetch-back verified 9/9 byte-identical, commit 9414eee0) and the
125th kit 1 mirror build. All local mirrors from earlier in this
session (the 174-pin mirror, the 124th k2/k4 run outputs, the first
in-progress 125th k1 assembly) were wiped. Recovery was complete and
clean: the 125th kit 1's five published files and its full 151-pin
closure were re-fetched from main via the connector, the script
re-assembled and verified blob-sha1-exact (0a0bfde04c29...), and all
151 pins verified blob-exact before any check ran. This is the
strongest possible reproduction path (published pin list alone); no
pre-reset local state contributes to any check.

## What was done

1. Mirror rebuild from the pin list alone: 151/151 files fetched via
   the connector and verified blob-sha1-exact on this host,
   post-reset.
2. Published-file integrity: the 125th kit 1's five published files
   sha256-verified; the script execution copy byte-identical to the
   published copy.
3. Unchanged re-execution x2 (detached): both runs exit 0 and are
   byte-identical to the published output (md5
   607e038eaaa5f4c9b7a4e1816baafe16, 67 lines) and to each other.
   Each run embeds the 124th kit script re-execution, which embeds
   the 123rd; ~2 min per run on this profile.
4. Kit verifier `verify-125k1-second-host.py` (offline,
   deterministic, layers [0]-[3] with negative controls) run once:
   FAILURES: 0.

## Observations

- With this kit, every second-host-verification item carried over by
  the 132nd host log is closed (126th k4 in kit 2; 124th k2/k4 in
  kit 3; 125th k1 here; the 125th k2 was already second-host
  confirmed via the 126th k4).
- The 125th k1 script completes in ~2 min on this host (the 125th
  host reported the same); the cascade inside it (124th -> 123rd ->
  122nd/121st/118th-k6 chains) is fully byte-identical on this host.
- One invocation-path mistake was made and discarded: the first
  run1 launch used the wrong script path (top-level scripts/ instead
  of the repo-relative experiment path), failing in 7 s with
  "can't open file"; the run was relaunched from the repo-relative
  path per the published reproduction command. No output from the
  failed attempt is used anywhere.

## Next

- Next closeout window: (82cd61b6, new HEAD] (131st measurement
  commits 0669f8dc/b97c0c6b, 132nd kit ad043942, fast-lane commits,
  this session's kits 1-4). Heavy work, deferred to a later host.
- Measurement lane: rows 545-703 all resolved as third-impl scratch;
  gate confirmation requires a compiler (out of reach on this host
  profile); chain insertion belongs to the chain owner.

## Files

- `research/experiments/n11-125th-kit1-second-host-verification-one-hundred-thirty-third-host/`
  (README, output x3, scripts, MANIFEST-sha256)
- This log.
