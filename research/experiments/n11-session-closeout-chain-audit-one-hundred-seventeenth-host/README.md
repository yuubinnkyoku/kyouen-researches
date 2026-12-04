# n11 117th host (audit-only), kit 7: session-closeout chain audit of the 117th host's six published second-host-verification kits

Experiment date: 2026-12-04. Long-term lane, 117th host execution,
seventh and closing kit of the session. Profile identical to hosts
104-116: audit-only (no compiler toolchain, no git binary, direct
network 403, python3 only, GitHub via the connector API). No
measurements were made and none are claimed. **Standard 11x11 empty
board: UNKNOWN. 19 roots, two-stone root {60,27}, third move
{100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows
are adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The closeout layer of the 117th session chain, mirroring the 116th
host's kit 7:

1. machine-checks the session-window commit graph (embedded from
   the connector API at closeout): 12 commits between the session
   start 1268917e (the 116th host's own kit-7 closeout commit) and
   the closeout HEAD a6ecd56e (this session's kit-6 commit),
   timestamps strictly increasing; the 6 kit commits each touched
   exactly their own namespace (4 files) plus their own log; the 5
   interleaved non-n11 commits (57 paths) touch 0 paths containing
   "n11"; NEW: ZERO other-lane n11 commits sit in this window (the
   116th window had two) - the window is fully classified as
   start / own kits / non-n11; NEW: the 116th closeout namespace
   (the start commit's own 5 paths) is untouched by every other
   window commit;
2. re-verifies the 18 published artifacts (6 kits x script /
   output / audit-log) as git blob sha1s at the closeout HEAD,
   plus the 12 md5 self-claims and 6 line counts; NEW: the 5
   artifacts of the 116th closeout kit are blob-exact at this HEAD
   too (connector-observed), so the previous session's closeout
   record remains byte-valid;
3. re-executes each of the six published kit scripts UNCHANGED,
   once: all six byte-identical to their published outputs (the
   whole 116th verification chain, kit 6's recursive
   115th/114th/113th/112th cascade included, re-fires once more);
4. cross-kit consistency: the six outputs share the exact 4-line
   UNKNOWN footer, the shared instrument line "1.1229 -0.01657",
   "FAILURES: 0", and each kit's [1]-line 116th-target md5 is
   re-verified against the 116th published bytes at HEAD;
5. negative controls A-G, including the new control F (a
   116th-closeout-namespace path injected into a non-n11 commit's
   list must be caught by the untouched-namespace check) and the
   new control G (a kit path-list tamper must be caught by the
   union check).

## New layers (not in the 116th closeout kit)

- **Zero-other-lane classification**: this session's window, unlike
  the 116th's, contains NO other-lane n11 commit. The window is
  fully classified as start (the 116th closeout commit) / own
  kits / non-n11, with 0/57 non-n11 paths containing "n11", so no
  other lane touched any n11 path between the start and the HEAD.
- **Previous-closeout preservation**: the 116th closeout namespace
  (the start commit's own 5 paths) is machine-checked untouched by
  every other window commit, and its 5 artifacts are blob-exact at
  this HEAD (connector-observed at HEAD, byte-identical to their
  publication at 1268917e), so the previous session's
  machine-checked closeout record remains byte-valid at the new
  HEAD. This is the first closeout kit that carries the previous
  closeout forward as a verified input.
- **Additions == line-sum layer** (carried from the 116th): each
  kit commit's connector-reported additions equals the line sum
  of its five published files (937/935/926/762/814/1101), 6/6.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic; ~6 m per run on this host, dominated by the six
kit re-executions).

## Verdict-neutral statement

This kit audits publication integrity and cross-kit consistency
only; it is not evidence about any verdict. No verdict is consumed
here and the WIN/LOSS adjudication belongs to the chain owner. No
measurement was made. The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-session-closeout-chain-audit-one-hundred-seventeenth-host/scripts/session-closeout-chain-audit-one-hundred-seventeenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `d3d587329ef25ceec875ad8e84a18952`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
