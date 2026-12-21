# n11 135th host (audit-only), kit 1: second-host verification of the 121st kit 1 (RNG-algorithm robustness chain)

Experiment date: 2026-12-05. Long-term lane, 135th host execution,
first kit of the session. Audit-only profile identical to hosts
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

Independent second-host verification of the 121st host's kit 1
(namespace
`n11-rng-algorithm-robustness-second-host-verification-one-hundred-twenty-first-host`,
commit 7ce6afc6), which second-host verified the 120th kit 4 with a
DECOMPOSED [1] layer. The 121st kit 1 was the oldest remaining
unre-executed kit script carried over by the 134th host kit 1
(after the 133rd host kit 4 closed the 125th kit 1).

## Layers

- **[0] Input integrity**: the 121st kit 1's five published files
  (script, output, audit-logs, README, session log) are
  git-blob-sha1-exact at the repo root (5/5 pins); its embedded
  PINS on the 120th kit 4's five published files recount (5/5,
  loaded as a module, no transcription); the 120th kit 4's own 51
  embedded pins (5 PINS on the 118th kit 6's published files plus
  the 46 BLOBS entries of the 118th kit 6's script, 43 unique
  blobs) recount exact (51/51); the published script/output md5
  and line-count claims recount exactly (121st kit 1 script md5
  `af525c07...` 373 lines, output md5 `3b0c9afd...` 72 lines;
  120th kit 4 script md5 `cb5ee23b...` 338 lines, output md5
  `9258e15d...` 63 lines).
- **[1] Unchanged re-execution recount**: this host re-executed
  the published 121st kit 1 script UNCHANGED twice standalone
  (detached, ~165 s per run on this host; both rc=0), and both
  captures are byte-identical to the 121st kit 1's published
  output and to each other. The 121st kit 1 script thereby has
  four byte-identical executions across two hosts, and the cascade
  inside it (118th -> 117th -> 116th -> 115th -> 114th -> 113th ->
  112th kit-1 -> 111th estimator) is re-verified byte-for-byte on
  a second host.
- **[2] Prose-vs-data**: the 121st kit 1's published prose claims
  recount from its published bytes (output md5 `3b0c9afd...` /
  72 lines in README and log; the residual-risk sentence about
  the 120th kit 4's end-to-end byte-identity; the FAILURES: 0 /
  deterministic-claims shape), and the phrases its script audits
  (K120_PHRASES) are found in the 120th kit 4's published bytes.
- **[3] Negative controls**: a tampered published-file pin, a
  tampered re-execution capture byte and a tampered md5 constant
  are all detected; no-op replace guards.

## Disclosed non-result: the 120th kit 4 end-to-end attempts

The 121st kit 1's README records as residual risk that "its own
end-to-end byte-identity remains single-host until a host with a
longer shell cap or surviving background processes re-executes
it". This host attempted exactly that, twice, and BOTH attempts
failed for environment reasons. No claim is made about them:

1. Attempt 1 (detached, nohup + unbuffered): the run completed
   its [0] layer (386 bytes of output) and was killed silently
   ~8 min into the [1] layer (output frozen mid-layer, no
   traceback, no FAILURES line; the same failure mode the 121st
   host recorded for its own two cap-killed attempts).
2. Attempt 2 (detached, launched 17:34:59Z): rolled back by an
   environment reset within ~30 s of launch (the capture file
   reverted to attempt 1's bytes and mtime; the process vanished).

Root cause assessment (environment facts, measured on this host):
the cgroup CPU quota is 1 core (`cpu.max 100000 100000`) and the
memory limit is ~1 GB (`memory.max 1090519040`); the 120th kit 4's
[1] layer runs two concurrent 118th cascades, each of which spawns
up to 64 concurrent 112th scripts (254 process launches per
invocation), which does not fit the 300 s shell cap on the 1-core
quota and does not reliably survive environment resets in the
background. The item therefore remains OPEN and is carried over,
now with the additional datum that two audit-only hosts (121st,
135th) could not complete it on this profile; a host with a
multi-core quota or a longer cap is needed.

## Result

FAILURES: 0. Two consecutive verifier runs byte-identical
(deterministic, offline; ~4 s per run). The two standalone
re-execution captures are published as
`output/run1-121k1-unchanged-rerun.out` and
`output/run2-121k1-unchanged-rerun.out` (both byte-identical to
the published 121st kit 1 output, md5 `3b0c9afd...`, 72 lines).

## Mirror provenance

The mirror was rebuilt from pin lists alone: the 121st kit 1's
five published files, its embedded pins (loaded as modules, no
transcription), the 120th kit 4's five published files, the 118th
kit 6's five published files, and the transitive closure of the
cascade scripts' referenced paths (58 files total, 0 missing);
every path fetched at main via the connector API and
git-blob-sha1-verified locally (46/46 BLOBS entries, 5/5 + 5/5
published-file pins) before any check ran.

## Verdict-neutral statement

This kit audits published arithmetic and verification-chain
integrity only; the RNG-robustness results verified here qualify
published planning predictions and are not evidence about any
verdict. No measurement was made. The 11x11 empty board remains
UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-121st-kit1-second-host-verification-one-hundred-thirty-fifth-host/scripts/verify-121k1-second-host-one-hundred-thirty-fifth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `a6ab11cf3b6fbd11e7a170717d7f9703`, 53 lines), deterministic
across runs. Session verifications are recorded in
`output/audit-logs.txt`.

## Residual risk

The 120th kit 4's own end-to-end byte-identity remains
single-host (see the disclosed non-result above; carried over).
The 121st kit 4 (`50ffc1d8`, the closeout chain audit fourth-host
verification) remains the other unre-executed 121st-host kit
script. The 133rd kit 3's k2 164-pin mirror re-check and its k2
re-executions remain single-host. The next closeout window
(82cd61b6, next HEAD] remains unaudited.
