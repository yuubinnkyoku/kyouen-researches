# 2026-12-05 n11 121st host kit 1: second-host verification of the 120th kit 4 (RNG-algorithm robustness chain)

121st long-term-lane execution, first kit of the session.
Audit-only profile (no compiler toolchain, no git binary, direct
network 403, python3 only, GitHub via the connector API). No
measurements were made.

## What was done

Second-host verification of the 120th host's kit 4 (namespace
`n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host`,
commit 414f8f24), which gave the 117th kit 6 publication its
second-host treatment via the 118th kit 6.

- Input integrity: the 120th kit 4's five published files are
  git-blob-sha1-exact at the verification HEAD (5/5 pins), and its
  51 embedded pins (its own 5 PINS plus the 118th kit 6 script's
  46 BLOBS entries, 43 unique blobs) recount exact at the repo
  root (51/51); its published script md5 cb5ee23b... (338 lines)
  and output md5 9258e15d... (63 lines) recount exactly. The
  mirror fetch path (connector get_file_contents -> file_system
  write) was verified byte-exact against all 51 published pins
  plus the 114th kit's script/output md5 prefixes before the kit
  was written; no LLM-transcription path touched any pinned byte.
- Decomposed unchanged re-execution (disclosed design judgment):
  the 120th kit 4's own end-to-end script exceeds this host's
  hard 300 s shell cap -- its [1] layer alone runs two concurrent
  118th re-executions, and one 118th re-execution costs ~159 s
  wall on this host's 1-core CPU quota (measured directly: single
  118th run 2m39s wall / 2m31s user, rc=0, FAILURES: 0,
  byte-identical to the published 118th output). Two end-to-end
  attempts were killed at the 300 s cap and both reset the host
  workspace. This kit therefore re-executes the 120th kit 4's
  verification target DIRECTLY: the published 118th kit 6 script
  re-run once per kit invocation, byte-identical to the published
  118th output; each invocation transitively re-executes the
  117th kit-6 script 2 more times, the 116th 4 more, the 115th 8
  more, the 114th 16 more, the 113th 32 more and the 112th kit-1
  64 more, all byte-identical. Two consecutive kit invocations
  thereby give the 118th kit 6 script a third host, the 117th a
  fourth, the 116th a fifth, the 115th a sixth, the 114th a
  seventh, the 113th an eighth, the 112th kit-1 a ninth and the
  111th estimator a tenth host.
- Prose-vs-data: the 120th kit 4's embedded self-claims recount
  exactly from its published script bytes: 51 pins total, 46
  blob entries / 43 unique, CAP 15000000, all 13 chain md5
  claims (6 full 32-char constants for the 117th/116th/115th
  script+output, 7 8-char prefixes for the 114th/113th/111st
  script+output and the 112th output) match this host's
  recomputation, the 40-line claim on the 117th output is exact,
  and its audited prose phrases are found in the 118th kit 6's
  published bytes and in its own published bytes.
- Published-text cross-claims: every md5 prefix the 120th kit 4's
  published output asserts about the chain files (13 prefixes in
  its [0] section) matches this host's recomputation, its
  cross-claim that the full 117th-output md5 appears in the
  118th's published [1] line recounts, and the 51/51 pins / 46
  entries / 43 unique blobs / FAILURES: 0 / 63-line shape all
  recount from its published bytes.
- Negative controls A-E all fire (tampered pin blob, tampered
  published-output byte, tampered BLOBS entry, tampered chain
  md5 constant; no-op replace guards).

FAILURES: 0; two consecutive kit invocations byte-identical
(~161 s per invocation; output md5 3b0c9afd..., 72 lines; script
md5 published in the kit MANIFEST below). Kit artifacts:
`research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twenty-first-host/`

## Operational notes (environment facts, recorded for future hosts)

- Two full workspace resets occurred earlier in this session,
  both caused by 300 s shell-cap kills of the 120th kit 4's
  end-to-end script. On this host profile the hard shell cap is
  300 s for BOTH the top-level bash tool and the file_system
  connector bash (the connector's timeout_seconds parameter is
  clamped to 300), and a cap kill resets the whole workspace
  (mirror, templates and run outputs are lost; knowledge and
  artifacts mounts survive).
- Background processes do NOT survive shell-call boundaries on
  this host (setsid and nohup both reaped within the next call),
  so the detached-and-poll pattern used by the 120th host is not
  available here. Any single verification step must fit the
  300 s cap.
- The connector get_file_contents -> file_system write_file path
  is byte-exact (verified against 51 published git blob sha1 pins
  and 2 published md5s before the kit was written). This replaces
  the base64 hand-transcription path used by earlier hosts and
  removes its transcription-corruption risk; the byte-exactness
  claim is itself machine-verified by this kit's [0] layer.
- One 118th kit 6 re-execution costs ~159 s wall / ~151 s user on
  this host (1-core quota; nproc reports 2 but concurrent
  subprocesses do not parallelize). A kit whose re-execution
  layer would exceed ~300 s must decompose it with an explicit
  disclosure, as done here.

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping. This kit audits published arithmetic and
verification-chain integrity only; no measurement was made.
