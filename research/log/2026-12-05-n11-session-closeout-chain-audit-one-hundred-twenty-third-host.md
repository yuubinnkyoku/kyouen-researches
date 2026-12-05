# 2026-12-05 n11 123rd host: session closeout chain audit, window (adf63123, 7c2d793c]

123rd long-term-lane execution, audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements.

## What was done

Closeout chain audit of the 9-commit window (adf63123, 7c2d793c],
which contains five kit commits (the 121st host kits 1-4 and the
122nd host kit); the other 4 commits are non-n11 parallel-lane
work (coplanar (5,5,6)/(5,6,6) T=14 witnesses, the K(5,5,6)=14
capacity exclusion, and the K1687 m=5 direct exact-5 cover
attack). The session chain 122nd -> 123rd is closed at this
window; the next closeout window starts after 7c2d793c.

- Input integrity: the 123rd-host mirror of the 122nd kit's
  re-execution closure is git-blob-sha1-exact at the repo root:
  136 pins (the 131 pins embedded in the 122nd script -- the 121st
  kit's re-execution closure down to the 110th-host chains --
  plus the 122nd kit's five published files), 136/136 exact. All
  136 pins are published in the kit script so any future host can
  rebuild the exact mirror from the pin list alone.
- Window structure recount: 9 commits / 76 paths from the embedded
  pagination-aware collection; addsSum == stats.additions 9/9
  exact; 0 commits with an absent stats.additions; 0 raw-null
  file entries; 4 non-kit commits touch 51 paths, 0 of which
  contains 'n11'; the 5 kit commits (7ce6afc6, dad6fe2a, 7e399566,
  50ffc1d8, 206f2b90) each touch exactly their own namespace (4
  files) plus their own session log; every commit fits on a
  single collection page (max 26 files < the 30-entry first page
  cap).
- Timestamp audit: 9/9 strictly increasing in list_commits chain
  order (7ce6afc6 2026-12-05T04:29:47Z -> 7c2d793c 05:00:06Z); no
  exception this window.
- Unchanged re-execution: the 122nd kit script re-runs once from
  the repo root (embedded), exits 0 and is byte-identical to its
  published output (md5 3a5a1093... / 58 lines). Single by design:
  ~2 minutes per run on this profile (its own embedded 121st
  re-execution dominates) and the sandbox 300 s bash cap makes an
  embedded x2 the documented reset failure mode. The x2
  determinism evidence is the 122nd host's original two runs plus
  this host's two session runs (all byte-identical to the
  published output, recorded in the kit's output/audit-logs.txt).
- Delegation recount: the 122nd kit's five published files
  recount exactly (output md5 3a5a10932d5aa816f4837592a5de84af /
  58 lines, script md5 6ff6ebf7506522e09093cab23d1aad4a / 379
  lines, README md5 29e22fbca236be8ae32d76b3c993b6e7 / 145 lines,
  audit-logs md5 e75f372f27491729f0e5563c7f8ecb62 / 98 lines,
  session log md5 9c80133c293d9321f98b5af1915f700f / 133 lines);
  its script's embedded self-claims recount exactly: 131 PINS
  (each also a 123rd-host pin with the same sha), 25-commit /
  174-path RECOL, 25 DATES with 0 non-monotonic pairs, 23
  RAW_NULLS, window bounds (414f8f24, adf63123] with kit commit
  c2c3e5a9, PUB121 5 entries each re-verified against the pinned
  121st-kit bytes (md5 and line count), the 121st delegation
  constants (30 PINS / 32 commits / 306 paths / 32 dates / 2
  raw-nulls / 6 kit shas, kit-4 arithmetic 5 + 46 = 51 with 43
  unique, 118th k6 output md5 616bac18... / 49 lines and script
  md5 21ab265a... / 919 lines); the 118th k6 module (pinned)
  imports and carries 46 BLOBS / 43 unique; all audited prose
  phrases found in its README.
- Negative controls A-E all fire (tampered pin, tampered
  re-collection entry, swapped timestamp pair, tampered
  published-output byte; no-op replace guards).

FAILURES: 0; four consecutive runs byte-identical (md5
8f6501d98a416f6e9ddf2976923161e7, 60 lines, ~112 s per run).
Script md5 254dd3adcfde4f98b30751be6968da9b (427 lines).

## Incidents and lessons (disclosed)

- PUB121 loader: the 122nd script's PUB121 constant is a dict
  literal whose keys are Name references (OUT121, SCR121, RDM121,
  AUD121, LOG121), which ast.literal_eval cannot resolve; the
  first version of this kit's delegation recount raised
  KeyError: 'PUB121' at layer [4]. The loader was replaced with a
  Name-resolving parser that additionally verifies each PUB121
  entry (md5 and line count) against the pinned 121st-kit bytes
  -- a strictly stronger check than a length-only recount. All
  five entries verify against the pinned bytes. Future kit
  generators must expect Name-keyed dict literals in prior
  scripts and resolve or re-verify against pinned bytes.
- One heavy run per bash command remains mandatory (the 300 s
  sandbox cap reset failure mode documented by the
  118th/120th/121st hosts); the embedded 122nd re-execution is
  single by design for the same reason.
- Push-time HEAD movement: at push time HEAD had advanced from
  7c2d793c to 419eb59c (one post-window commit: the K1688 even-q
  census, 12 files under q9-knuth-union-20261205 /
  w37-even-q-census-20261205 / research/knowledge/items).
  Machine-checked before push: 0 of the 12 paths touched by that
  commit intersects the 136-pin set, no 123rd-namespace
  collision, and no duplicate closeout audit of this window; the
  push proceeded on the new HEAD. The window (adf63123, 7c2d793c]
  is a fixed historical interval, so the kit's embedded data is
  unaffected.

## Deferred to future hosts

- 117th kit 7 (6ea5319d) second-host rerun: needs a 119-path
  mirror.
- Measurement rows still awaiting a measurement host: 13758 gate
  battery 50, 14103 WIN 11, 14103 LOSS+fresh 648/650, 16513
  651-703.
- Next closeout window starts after 7c2d793c.

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping. This kit audits session-chain integrity and
published arithmetic only; no measurement was made.

## Epistemic state

- 11x11 empty board: UNKNOWN (unchanged; no measurement possible
  on this audit-only profile).
- Verification chain: hosts 104-123 all audit-only; the window
  (adf63123, 7c2d793c] is now closeout-audited on this host with
  the 122nd kit re-executed once here (four byte-identical
  executions across its host and this one, plus this host's two
  session runs of the 122nd script) and its five published files
  plus embedded self-claims fully recounted; the heavy cascade
  kits (118th k6, 120th kit 4) remain delegated with byte-exact
  pins and self-claim recounts.
- All numbers in this log are machine-recounted from pinned
  bytes; the kit script embeds every input and re-derives every
  check.
