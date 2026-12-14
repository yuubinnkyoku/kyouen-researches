# 2026-12-14 n11 cohort C audit addendum 3 (0035Z, long-term lane)

Kit: `research/experiments/n11-manifest-repo-audit-cohortc-restart-addendum3-0035z-20261214`
(commit a1fded02, fetch-back 7/7 git blob SHA-1 byte-exact).

## What was done

Resumed the cohort C v2 manifest-repo audit from the published 2253z
state on a fresh sandbox (previous sandbox wiped; state rebuilt from
`state-cohortc-v2-2253z.txt` + the published idx 76 partial entry, 6
resolved rows reused with zero refetches).

- **23 scopes closed** (idx 76-102 with heavy holes): runner-observed
  246 rows = 151 OK + 63 UNPARSED + 32 MISSING; all UNPARSED/MISSING
  rows are FINDING C6 format variants, re-verified to **94 OK + 1
  MISMATCH** by the new variant verifier.
- **4 new heavy deferrals** (idx 78, 84, 88, 96 adoption kits);
  cc-heavy now 29 entries. done 74/309.
- idx 76 closed 10/10 OK (k20-415108 reaudit, resumed 6/10).

## FINDING C6 (new): thirteenth-family manifest format variants

9 scopes (idx 92, 93, 94, 95, 97, 98, 99, 100, 102, all
`n11-thirteenth-*` kits of 2026-11-28) use non-standard manifest
formats: **path-first columns** (`path  sha256`), **repo-rooted
paths**, or both. The standard runner reports UNPARSED (path-first)
or false MISSING (repo-rooted; the kit-relative join doubles the
path). Variant-aware re-verification (`scripts/variant-verify.js`,
published): all 95 variant rows resolve — 94 OK + 1 MISMATCH. No
thirteenth-family file is absent; every non-self pin matches. The
runner's counts for these scopes are parser artifacts, not defects.
Rule for future sessions: a scope closing at 100% UNPARSED or 100%
MISSING must be variant-re-verified before being recorded as a
defect.

## FINDING C7 (new): idx 100 manifest self-pin wrong-at-publish

`n11-thirteenth-ladder-top-k02-win-cppgate-20261128/MANIFEST-sha256.txt`
pins itself with `b5644492...`; the published file hashes to
`35e81bc9...`. Exactly one commit (7ebf903e, 2026-11-28T00:46:50Z)
ever touched the manifest, so the self-pin was wrong at publish.
Other 19 rows OK. Owner action: repin the self-row or drop it.
Systemic note: a manifest cannot contain its own correct sha256, so
any self-row is structurally unverifiable.

## Operational notes

- Sandbox reset again (3rd+ time): per-row persisted state + published
  state files made the resume lossless; the idx 76 partial was rebuilt
  from the published JSONL partial entry.
- New pure-JS SHA-1 written this session had a length-header bug
  (`ml>>>13` where `ml>>>5` belongs; inputs >= 256 bytes hashed wrong,
  caught by the "quick brown fox" vector after 7/7 false MISMATCH on
  fetch-back). After the fix, 7/7 blob SHA-1 byte-exact. Lesson:
  always run a >64-byte FIPS vector, not just "abc"/"".
- Parallel lane pushed s0 odd-split-ladder (K2299, Theorem H) at
  00:07-00:08Z mid-session; no overlap with audit paths. Next free K
  number is K2300 (verify by commit scan at push time).

## Epistemic state

**11x11 empty board UNKNOWN (unchanged).** This audit verifies kit
transport integrity only; no search re-run, no verdict consumed, all
rows adoption-pending scratch, WIN/LOSS adjudication chain-owner
only, nodes are df-pn ledger counts. check.py/build.py not run (no
repo checkout, scheduled-task convention).

## Resume

1. Rebuild from `output/state-cohortc-v2-0035z.txt` (74 done, 29
   heavy, no partial) or live sandbox `/home/user/n11audit4/`.
2. idx 103 (twentieth-ladder-top-k01-adoption, likely heavy) onward;
   run the variant verifier on any 100%-UNPARSED/MISSING scope.
3. FINDING C7 owner action (self-pin repin); FINDING C2 (23 api-*
   MISSING), FINDING C1/C5, FINDING-1/3 owner actions all still open.
4. Heavy 29 adoption kits after the light pass completes.

## Addendum 1 (same session, ~0050Z): idx 103 -> 113 (addendum-4 kit)

Continued after the addendum-3 push. **9 more scopes closed** (idx
104, 105, 107, 108, 109, 110, 111, 112, 113): 143 rows = 141 OK + 2
PIN-ANNOTATED-NOT-REPUBLISHED (idx 109/110 twentyfifth-remainder
k09/k10 reescalation kits) + 0 MISMATCH + 0 MISSING. 2 new heavy
deferrals (idx 103, 106 adoption kits; cc-heavy 31). done 83/309, idx
114 partial 5/17 (per-row state persisted).

Kit: `research/experiments/n11-manifest-repo-audit-cohortc-restart-addendum4-0048z-20261214`
(commit 13025736, fetch-back 4/4 git blob SHA-1 byte-exact). Runner
unchanged from addendum 3. Resume: `output/state-cohortc-v2-0105z.txt`, idx 114 row 6/17.
