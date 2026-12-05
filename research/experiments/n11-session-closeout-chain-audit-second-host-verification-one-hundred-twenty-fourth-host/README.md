# n11 124th host kit 2 (audit-only): second-host verification of the 122nd kit 2

Experiment date: 2026-12-05. Long-term lane, 124th host execution,
second kit of the session. Audit-only profile identical to hosts
104-123 (no compiler toolchain, no git binary, direct network 403,
python3 only, GitHub via the connector API). No measurements were
made and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Second-host verification of the 122nd kit 2 (commit 441bbe0f, the
122nd host's second-host verification of the 117th kit 7, commit
6ea5319d, window [1268917e, a6ecd56e]). The 122nd kit 2 was pinned
and namespace-verified inside the 124th host kit 1's closeout
window (7c2d793c, e8b07790] but its ~6 min re-execution had never
been repeated on a second host. This kit closes that gap: the full
164-file mirror closure is published as a pin list, the 122nd
kit 2's self-claims are recounted from pinned bytes with no
transcription, and the re-execution is performed detached.

## Layers

- **[0] Input integrity**: 164 git blob sha1 pins verified at the
  repo root: the 122nd kit 2's five published files and the 159
  pins its script embeds directly (the 117th kit 7's five
  published files, the 23 pins that script embeds, the recursive
  pin closure down through the 116th..112th verification chains
  to the 102nd-host input kits, and the 12 unpinned kit files its
  line-sum layer reads). All 164 pins are published in the kit
  script, so any future host can rebuild the exact mirror from
  the pin list alone.
- **[1] Self-claim recount**: the 122nd kit 2's five published
  files recount exactly (script md5 `19e33b2e...` / 868 lines,
  output md5 `95c182e1...` / 34 lines); its embedded claims
  recount exactly (the 117th kit 7 script md5 `ad6dfdcb...` /
  563 lines, output md5 `d3d58732...` / 59 lines; the six 117th
  kits' tables SCR_MD5, OUT_MD5, OUT_LINES 39/39/38/47/50/40,
  additions 937/935/926/762/814/1101 as the line sums of the six
  kits' five published files each), parsed out of the pinned
  script bytes and recounted, no transcription.
- **[2] Unchanged re-execution**: the 122nd kit 2 script re-runs
  once from the repo root, exits 0 and is byte-identical to its
  published output (md5 `95c182e1...` / 34 lines). The embedded
  re-execution is single by design (~6 min per run on this
  profile, its own layer [2] re-executes the 117th kit 7 script,
  cascading through the 116th..112th chains); the x2 determinism
  evidence is the 122nd host's original two runs plus this host's
  two standalone detached runs plus this kit's own two
  publication runs, all byte-identical to the published output
  and recorded in `output/audit-logs.txt`.
- **[3] Negative controls**: a tampered pin, a tampered
  published-output byte and a tampered self-claim md5 are all
  detected; no-op replace guards hold.

## Result

FAILURES: 0. Two consecutive kit runs byte-identical
(deterministic; ~7 min per run, dominated by the single embedded
re-execution of the 122nd kit 2 script; all data embedded, no
network at run time; on this profile the kit must be run detached
-- the 300 s bash cap cannot hold one run).

## Provenance note

A workspace reset hit this session mid-kit (fourth documented
occurrence of this failure mode): a remote infrastructure error
during a detached-run poll wiped the sandbox filesystem, losing the
in-flight run logs and the first mirror. Nothing published was
lost -- the 124th host kit 1 was already pushed (commit 21bdd46e)
and its Knowledge entry saved. The mirror was rebuilt from the
published pin list alone (159 pins re-extracted from the 122nd kit
2 script fetched via the connector API, all 164 files re-fetched
byte-exact and re-verified), the kit script regenerated
deterministically (byte-identical to the pre-reset generation,
md5 `3461ed5f...`), and every run redone from scratch post-reset.
An earlier pre-reset session had already observed two standalone
122nd kit 2 runs byte-identical with FAILURES: 0; those evidence
files were lost in the reset, so all runs reported here were
redone and only post-reset evidence is claimed. One cosmetic fix
was applied before publication: the first generated script
version printed one over-long output line (82 chars); the wrap
was fixed, and the preliminary run of the pre-fix version had
also passed FAILURES: 0 (observed pre-reset, evidence lost,
disclosed).

## Verdict-neutral statement

This kit audits session-chain integrity and published arithmetic
only; no measurement was made and none is claimed. The 11x11
empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fourth-host/scripts/session-closeout-chain-audit-second-host-verification-one-hundred-twenty-fourth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `3c5f146a245a417ed1df3fc343b4f201`, 41 lines), deterministic
across runs (~7 min per run; run detached on 300 s-capped
profiles). Session verifications are recorded in
`output/audit-logs.txt`.

## Residual risk

The 122nd kit 2 chain (and through it the 117th kit 7 chain and
the 116th..112th verification chains) is now second-host-verified
with its full mirror closure published; a third-host rerun needs
only the pin list and one detached run. The measurement rows
(13758 gate battery 50, 14103 WIN 11, 14103 LOSS+fresh 648/650,
16513 651-703) still await a measurement host. The next closeout
window (after e8b07790) remains unaudited until the following
closeout chain audit.
