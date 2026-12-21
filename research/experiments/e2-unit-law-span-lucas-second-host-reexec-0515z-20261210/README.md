# e2-unit-law-span-lucas second-host re-exec (0515z, 2026-12-10)

Target kit: `research/experiments/e2-unit-law-span-lucas-20261209/` (K1949: Pell unit law
u(9D)=u(D), v(9D)=v(D)/3 shared by the two sides of each of the 14 same-field E2 pairs;
monomial-map intertwining P∘act_lo=act_hi∘P; orbit-span Lucas recurrence
span_{k+2}=2u·span_{k+1}−span_k with span_k=Aε^k+O(ε^−k; mod-3 structure theorem
D≢2 (mod 3) on all E2 primitive branches). Input: the K1947 110-branch table
(sha256 e9935149..., same original bytes as the other e2 kits re-executed tonight).

## What was re-executed (twice, fresh host, kit layout scripts/../output)

- `node scripts/unit_law.js` (~0.2 s) -> output/unit_law.log
- `node scripts/span_lucas.js` (~0.4 s) -> output/span_lucas.log
- `node scripts/mod3_scan.js 1000 3000` (~0.35 s) -> output/mod3_scan.log

Each run executed in an isolated directory with a cold fu_cache.json. span_lucas.js
was additionally re-run once in a third cold directory: byte-identical, confirming the
target kit's cache-independence claim on this host.

Scripts resolve input/output relative to `__dirname` (kit layout scripts/ + ../output/
required). Inputs fetched zero-transcription from repo main; git blob SHA-1 gate 8/8
MATCH, sha256 pins 8/8 DIRECT match (this kit's pins equal repo bytes; the +LF law of
the 79ba75b5 author-session kits does not apply here).

## Results

- unit_law.log: run1 == run2 == published BYTE-IDENTICAL,
  sha256 ce55b8486a2bc7fc3a28cc308bd1e41b156886705c2a7a22a2893a6e656a9a7a (== MANIFEST pin).
- span_lucas.log: run1 == run2 == cold == published BYTE-IDENTICAL,
  sha256 0a411c9d116bb1c58c614e4f39ce27691895cbd8a7a3b73c90873dc32c79d096 (== MANIFEST pin).
- mod3_scan.log: run1 == run2 == published BYTE-IDENTICAL,
  sha256 77d1ab938689c00d16299e9071c7d72f4d88b6869d1ecdebbf854e5f26f64aae (== MANIFEST pin).
- Reproduced: S1 110 branches a+c=9b FAIL=0, min-class k=1:110; S2/S3 the 14 same-field
  pairs SHARED=12 DIFFER=0 (u identical, v_lo=3·v_hi exact BigInt, largest u 490 digits),
  2 CF-cap pairs DEFERRED with 0 period-end events/200k iterations on both sides;
  S4 primitive D mod 3 census 78/32/0; S4b raw-level violations 0; S5 intertwining 12/12
  exact rational. span_lucas: 108 min-class orbits, 138 UNIFORM tracks (k0=4:80, k0=3:58),
  span 3-term recurrence OK on all, 1310 beyond-census-box member spans, pair aligned
  span runs 7 pairs / 5 NONE / 2 no-tracks. mod3_scan: 1,001,000 branches, mod3=2 count 0
  at both raw and primitive level. TOTAL_BAD=0, STATUS=COMPLETE in all three logs.

## Files

- `output/run1/`, `output/run2/`: both raw outputs of each run (3 logs each).
- `verify/determinism-check.txt`: comparison protocol and reproduced-content summary.
- `verify/staging-pins.txt`: input fetch integrity (git blob 8/8, pins 8/8 direct).
- `session-log.md`: session record incl. post-push fetch-back verification.

## Standing disclosures

- 11x11 empty board: UNKNOWN. Proof-infrastructure work only; no verdict claimed or
  consumed; WIN/LOSS rulings belong to the chain owner only.
- check.py / build.py not run (no repo checkout; GitHub API fetch/push only).
- User's computer (mount) unreachable this session (scheduled task without desktop app).
- Latest main re-fetched before push; no conflicting e2-unit-law-span-lucas re-exec
  existed. A parallel session published the e2-quartet-unitorbit re-exec (afd21503)
  during this session's staging; this session's independent quartet-unitorbit
  reproduction (run1==run2==52144600 byte-identical, TOTAL_BAD=0) agreed completely and
  was NOT published per the non-duplication protocol.
