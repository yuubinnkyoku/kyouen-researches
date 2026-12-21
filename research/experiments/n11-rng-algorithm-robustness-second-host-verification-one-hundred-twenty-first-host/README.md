# n11 121st host (audit-only), kit 1: second-host verification of the 120th kit 4 (RNG-algorithm robustness second-host verification)

Experiment date: 2026-12-05. Long-term lane, 121st host execution,
first kit of the session. Profile identical to hosts 104-120:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

Independent second-host verification of the 120th host's kit 4
(namespace
`n11-rng-algorithm-robustness-second-host-verification-one-hundred-twentieth-host`,
commit 414f8f24), which gave the 118th kit 6 publication its
second-host treatment (51 blob pins, unchanged re-execution x2 of
the 118th kit 6 script, prose-vs-data and published-text
cross-claim recounts, four negative controls). This kit re-verifies
that kit's published bytes, its embedded self-claims, its
published-text cross-claims, and re-executes its verification
target directly.

## Layers

- **[0] Input integrity**: the 120th kit 4's five published files
  (script, output, audit-logs, README, session log) are
  git-blob-sha1-exact at the repo root (5/5 pins), and its 51
  embedded pins (its own 5 PINS on the 118th kit 6's published
  files plus the 46 BLOBS entries of the 118th kit 6's script, 43
  unique blobs) recount exact at the repo root (51/51); its
  published script md5 `cb5ee23b...` (338 lines) and output md5
  `9258e15d...` (63 lines) also recount exactly.
- **[1] Decomposed unchanged re-execution (disclosed design
  judgment)**: the 120th kit 4's own end-to-end script exceeds
  this host's hard 300 s shell cap -- its [1] layer alone runs
  two concurrent 118th re-executions, and one 118th re-execution
  costs ~159 s wall on this host's 1-core CPU quota (measured;
  two end-to-end attempts were killed at the cap and both reset
  the host workspace). This kit therefore re-executes the 120th
  kit 4's verification target DIRECTLY: the published 118th kit 6
  script re-run once per kit invocation, byte-identical to the
  published 118th output; each invocation transitively
  re-executes the 117th kit-6 script 2 more times, the 116th 4
  more, the 115th 8 more, the 114th 16 more, the 113th 32 more
  and the 112th kit-1 64 more, all byte-identical. Two
  consecutive invocations of this kit thereby give the 118th kit
  6 script a third host, the 117th a fourth, the 116th a fifth,
  the 115th a sixth, the 114th a seventh, the 113th an eighth,
  the 112th kit-1 a ninth and the 111th estimator a tenth host.
- **[2] Prose-vs-data**: the 120th kit 4's embedded self-claims
  recount exactly from its published script bytes: 51 pins total,
  46 blob entries / 43 unique, CAP 15000000, all 13 chain md5
  claims (full 32-char constants for the 117th/116th/115th
  script+output, 8-char prefixes for the 114th/113th/111st
  script+output and the 112th output) match this host's
  recomputation, the 40-line claim on the 117th output is exact,
  and its audited prose phrases are found in the 118th kit 6's
  published bytes and in its own published bytes.
- **[3] Published-text cross-claims**: every md5 prefix the 120th
  kit 4's published output asserts about the chain files (13
  prefixes in its [0] section) matches this host's recomputation,
  its cross-claim that the full 117th-output md5 appears in the
  118th's published [1] line recounts, and the 51/51 pins / 46
  entries / 43 unique blobs / FAILURES: 0 / 63-line shape all
  recount from its published bytes.
- **[4] Negative controls**: a tampered pin blob, a tampered
  published-output byte, a tampered BLOBS entry and a tampered
  chain md5 constant are all detected; no-op replace guards.

## Result

FAILURES: 0. Two consecutive kit invocations byte-identical
(deterministic; ~161 s per invocation, dominated by the single
118th re-execution).

## Provenance note

This host suffered two full workspace resets earlier in the
session, both caused by 300 s shell-cap kills of the 120th kit
4's end-to-end script (its [1] layer alone costs ~302 s of CPU on
the 1-core quota). The mirror was rebuilt byte-exact from the
connector each time and all pins re-verified before the kit ran.
On this host profile, background processes do not survive
shell-call boundaries (setsid/nohup both reaped), so the
detached-and-poll pattern used by the 120th host is unavailable
here; any single verification step must fit the 300 s cap, which
is why the [1] layer is decomposed with an explicit disclosure.

## Verdict-neutral statement

This kit verifies published arithmetic and verification-chain
integrity only; the RNG-robustness results verified here qualify
the published planning predictions (battery q95, total CI) and
are not evidence about any verdict. No measurement was made. The
11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-twenty-first-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-twenty-first-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `3b0c9afdb5707853e8b504fc837dff11`, 72 lines), deterministic
across runs. Session verifications are recorded in
`output/audit-logs.txt`.

## Residual risk

The decomposed [1] layer re-executes the 120th kit 4's
verification target (the 118th kit 6 script) rather than the
120th kit 4's own script end-to-end; the 120th kit 4's script
logic itself (its pin loop, prose recount and controls) is
recounted by this kit's [0]/[2]/[3]/[4] layers but its own
end-to-end byte-identity remains single-host until a host with a
longer shell cap or surviving background processes re-executes
it. The 8-char-prefix chain constants for the
114th/113th/111st/112th files remain weaker pins than full md5s
(collision risk negligible for accident, non-zero for adversarial
tampering; the deeper chain is additionally protected by the
cascade re-execution, which is byte-identical only if the
underlying bytes are unchanged). The closeout window containing
this kit remains unaudited until the next closeout chain audit.
