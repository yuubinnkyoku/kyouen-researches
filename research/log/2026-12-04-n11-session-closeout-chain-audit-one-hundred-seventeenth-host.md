# 2026-12-04 n11 117th host kit 7: session-closeout chain audit (audit-only)

117th long-term-lane execution, seventh and closing kit.
Audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements.

## What was done

Session-closeout chain audit of this session's six published
second-host-verification kits (dir:
`research/experiments/n11-session-closeout-chain-audit-one-hundred-seventeenth-host/`):

- Session-window commit graph machine-checked: 12 distinct commits
  in [start 1268917e (the 116th host's kit-7 closeout commit),
  closeout HEAD a6ecd56e (this session's kit-6 commit)], timestamps
  strictly increasing 19:10:16Z -> 20:10:05Z. The 6 kit commits each
  touched exactly their own namespace (4 files) plus their own log,
  30 distinct paths. The 5 interleaved non-n11 commits (57 paths)
  touch 0 paths containing 'n11'.
- NEW: ZERO other-lane n11 commits sit inside this window (the
  116th window had two) - the window is fully classified as
  start / own kits / non-n11, so no other lane touched any n11
  path between the start and the HEAD.
- NEW: the 116th closeout namespace (the start commit's own 5
  paths) is machine-checked untouched by every other window
  commit, and its 5 artifacts are blob-exact at this HEAD
  (connector-observed at HEAD, byte-identical to their
  publication at 1268917e), so the previous session's
  machine-checked closeout record remains byte-valid at the new
  HEAD - the first closeout kit that carries the previous
  closeout forward as a verified input.
- 18/18 published artifacts git-blob-sha1 exact at HEAD; 12/12
  audit-log md5 self-claims and 6/6 line counts (39/39/38/47/50/40)
  machine-checked.
- Unchanged re-execution of all six published kit scripts, once
  each: 6/6 exit 0 and byte-identical to the published outputs
  (the whole 116th verification chain re-fires once more, kit 6's
  recursive 115th/114th/113th/112th cascade included).
- Cross-kit consistency: the six outputs share the exact 4-line
  UNKNOWN footer, the shared instrument line '1.1229 -0.01657',
  and 'FAILURES: 0'; each kit's [1]-line 116th-target md5
  (75ab747f/efa21aba/5131485d/29da2139/6212f0e3/8dde541d) is
  re-verified against the 116th published bytes at HEAD.
- NEW layers: additions == line-sum per kit commit
  (937/935/926/762/814/1101, 6/6); zero-other-lane window
  classification; previous-closeout preservation (namespace
  untouched + blob-exact at HEAD).
- Negative controls A-E re-fired; new control F (a 116th-closeout
  namespace path injected into a non-n11 commit's list ->
  untouched-namespace check fires) and new control G (kit
  path-list tamper -> union check fires) work; A-G carry no-op
  replace guards.

FAILURES: 0; two consecutive runs byte-identical (determinism,
~6 m per run on this host). Script md5
ad6dfdcb27ca5fcac0785007a0b4f2d9, output md5
d3d587329ef25ceec875ad8e84a18952 (59 lines).

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed; all rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping. This kit audits publication integrity and cross-kit
consistency only; no measurement was made.
