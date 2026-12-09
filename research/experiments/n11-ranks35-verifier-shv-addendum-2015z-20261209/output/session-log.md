# Session log: ranks 3-5 closeout verifier second-host verification (SHV)

Session: 2026-12-09, ~19:45Z-20:05Z, long-lane scheduled session (mount
unreachable; repo-side work only, GitHub-connector fetch/push). Second host
= the Vibe upgraded sandbox (bash/coreutils/awk/sed; no git binary).

All times UTC, from the sandbox clock (`date -u`).

## 1. Recon (~19:46Z)

- Latest main: `6fd2caca` (19:44:49Z, the 1850z F2/F3 addendum log fixup) -- no
  commits after it; nothing to re-sync. AGENTS.md re-read (unchanged rules:
  direct-to-main, items/experiments/logs conventions, integration checks).
- Target selection: `n11-ranks35-closeout-verifier-1650z-20261209` (commits
  f42c2ae9 + 4986b377 + e3afc818) is the script-first closeout verifier for
  the NEXT three lanes (9001 / 11426 / 11779), published BEFORE launch but
  never independently re-executed. Every recent kit in the chain (1810z,
  1815z, 1850z) has received a second-host re-execution; this one had not,
  and the 9001 closeout step will consume it directly.

## 2. Staging the kit byte-exact (~19:50Z)

- Fetched all 19 kit files' listings + the 6 non-output kit files through
  the GitHub connector (single-file fetch returns inline content).
- Transcribed to the sandbox filesystem, then sha256-verified against the
  published `MANIFEST-sha256`:
  - README.md 43e5b5cc... MATCH
  - input/ranks3-5-backward-dup-pins.txt a61123b2... MATCH
  - input/ranks35-cross-pair-addendum.md 62a74279... MATCH
  - verify_closeout_ranks35.sh c083eeb6... MATCH
  - scripts/build_fixtures_r35.sh dab680e6... MATCH
  - scripts/run_all_r35.sh f18a58e0... MATCH
  - MANIFEST-sha256 itself: 1764 bytes (published size matches; it is the
    reference table, not self-pinned).
- Transcription defect caught by the pin check BEFORE any execution: the
  staged verify_closeout_ranks35.sh was 19935 bytes vs the published 19934
  (sha 4d99eac1... != c083eeb6...). Per-line length comparison against the
  connector-fetched original localized it to line 260
  (`m=split(mem[key[r]],a," ");` -- a spurious trailing space added in
  transcription). After `sed -i '260s/ $//'`: 19934 bytes, sha c083eeb6...
  PASS. Same lesson as the 1850z/1815z kits: transcription needs a byte-level
  pin check, and it caught the defect before anything ran.

## 3. Deterministic fixture rebuild (~19:53Z)

`bash scripts/build_fixtures_r35.sh` on the second host: exits 0; 721/744/710
files for E35/G35/H35. All six fixture pins match the published
`output/fixture-pins.txt` (which carries an authoring timestamp, so it is
compared by value, not regenerated):

- host_bin d802f958... third_impl 48e8ff03... k18.input fc1d8824... (fleet,
  shared by all three fixtures)
- E35 worklist 1d59d650... (rows=96 keys=90)
- G35 worklist 41dd82b1... (rows=96 keys=90)
- H35 worklist 2c5f147d... (rows=95 keys=90)

## 4. Re-execution x2 per fixture (~19:54Z)

`bash scripts/run_all_r35.sh` (which sed-substitutes ROOT + the four fleet
pins + P9/P10 worklist sizes into TEST COPIES of the published verifier and
runs each fixture class twice):

- First attempt at a different staging path produced identical summaries
  but different blob hashes; diff localized the difference to the two lines
  that embed the staging path (`== lane:` header, S6 `found in ... .log`).
  The kit was then staged at the authoring session's path
  (`/home/user/work/r35/kit`, as recorded in the published blobs) and the
  full run repeated. This is the same path-embedding situation as the 1810z
  queue-drain kit (which reproduced `/home/user/work/qde/output/...`).
- Final results, byte-identical to the published blobs (MANIFEST pins):
  - output/fixtureE35-run1.txt == run2 == e69ae574... SUMMARY CLOSEOUT9001V1_OK=584 BAD=0
  - output/fixtureG35-run1.txt == run2 == 39a31bf6... SUMMARY CLOSEOUT11426V1_OK=590 BAD=0
  - output/fixtureH35-run1.txt == run2 == c3dc056f... SUMMARY CLOSEOUT11779V1_OK=562 BAD=11
  - run1==run2 per fixture (cmp): yes, x3 full run cycles at the canonical
    path in this session, all identical.
- fixtureH35's 11 BAD lines enumerated (output/h35-fail-lines.txt): all
  five planted corruptions detected -- P7 x2 (k18cal 3206199->3206200),
  T8.7903 + S3.r7903 (third verdict flip 2->1), S1.r7906.partner-class +
  S4.backward-pairs + S4.map-exact (partner row r6416 deleted from the
  worklist), S7.r7931-vs-r7822 (cross-pair gate node +1), S6 x3 (r7959
  artifacts deleted under a DONE log).

## 5. Path-sensitivity control (~19:57Z)

A full third rebuild+run at an ALTERNATE path (`/home/user/work/alt/kit`)
differs from the canonical outputs in exactly 4 diff lines per file (the two
path-embedding lines, both sides) and in nothing else; summaries identical
(output/alt-path-diff.txt). The verification value (PASS/FAIL/STATE lines)
is path-independent.

## 6. Published blobs that cannot be re-executed here (~19:55Z)

The three `real-*-run1/2.txt` pre-launch baselines read the REAL staged lane
dirs on the authoring host's mount (not published in the repo), so they are
not re-executable on any second host. Instead, each published blob was
fetched from main and re-hashed in-sandbox with a pure-TypeScript SHA-256
(verify/sha256_purets.ts; FIPS self-check PASS; ASCII assertion; no content
transcription through the assistant for the hash):

- real-9001-run1/2: 098b8dc8... x2 PIN-MATCH (5665 bytes)
- real-11426-run1/2: 080bee69... x2 PIN-MATCH (5729 bytes)
- real-11779-run1/2: c3486438... x2 PIN-MATCH (5670 bytes)
- fixture-pins.txt: 8e8cdf62... PIN-MATCH (1445 bytes)

Cross-read of their content: P1-P4 PASS, P5/P6/P7/P11 pre-launch STATEs,
P8-P10 PASS, 59 PENDING rows per class, S1 12/12 PASS per class, S4 4/4,
S7 8/8 with obligation STATEs, S6 mid-lane STATE, OK=31 BAD=0 per class --
consistent with the kit README's claims. Full 19/19 MANIFEST entries
verified (6 staged + 6 re-executed + 7 re-hashed).

## 7. Re-runnable verifier (verify/shv_r35.sh)

Authored and logic-tested in-session: reproduces S1 (staged pins), S2
(fixture rebuild), S3 (re-run x2 + byte/pin comparison with an explicit
path-lines-only verdict for alternate workdirs). Tested against a synthetic
repo root at an alternate workdir: SHV_R35_BAD=0 with 6/6
MATCH(path-lines-only) (the canonical-path byte-identity is this session's
own run, step 4). bash -n clean; workdir-collision guard included.

## 8. Findings

- SHV_R35_OK: every MANIFEST pin in the ranks 3-5 kit is consistent with
  its published blobs; the fixture logic tests reproduce byte-identically
  on the second host; the corruption fixture still detects all five
  planted defects. No 1850z-style provenance defects found.
- FINDING A1 (comment-only, functionally inert): `run_all_r35.sh`'s header
  comment says the P9/P10 sed expectations are "94/90 rows/keys in the
  E35/G35 fixtures ... 93/89 in H35"; the actual values (and the runtime
  sed, which computes them from the fixture worklists) are 96/90 (E35,
  G35) and 95/90 (H35), as correctly recorded in fixture-pins.txt. The
  comment is stale/wrong but the script computes the values at run time,
  and the byte-identical reproduction proves inertness. No action needed
  beyond this record (chain owner may fix the comment at will).

## 9. Epistemic state

No verdict is consumed anywhere; WIN/LOSS adjudication is chain-owner only;
nodes are df-pn bookkeeping, not distance. The 9001/11426/11779 lanes were
unlaunched or in flight on the mount (unreachable this session); nothing
about their rows is asserted here beyond the kit's own pinned expectations.
**11x11 empty board: UNKNOWN.** check.py/build.py not run (no repo
checkout; standing convention disclosure).

## 10. Parallel-session discovery at publication time (~20:05Z)

Re-fetching main before the push showed TWO parallel commits published
after this session's recon at 6fd2caca:

- `e40c76df` (19:49:58Z): `n11-ranks35-fixture-second-host-reexec-1950z-20261209`
  -- the parallel hourly session independently re-executed the same fixture
  logic tests with a zero-transcription staging method (fetch -> saved
  tool-result JSON -> `jq -j`), staged at the same authoring path, and got
  the same 6/6 byte-identical results (584/590/562 OK, BAD 0/0/11, 5/5
  corruptions). Its log recommends the zero-transcription method for future
  kits.
- `bb302536` (19:55:32Z): `n11 1016 stage-1 census independent re-derivation
  kit (1955z)` -- a separate parallel work item on the 1016 census chain.

Per the standing parallel-run protocol (5746 double-driver precedent), this
session's publication was rescoped to the NEW items only: FINDING A1 (the
run_all_r35.sh comment misstatement -- not recorded in the 1950z kit), the
alternate-staging-path control (the 1950z kit reproduces the authoring path
but does not publish a path-sensitivity control), the re-runnable
`shv_r35.sh` with the path-normalized comparison, and this session's
independent-confirmation record (which includes a live transcription
defect caught by the pin gate -- the error class the 1950z method
eliminates; both approaches agree). The re-execution console outputs are
not republished. The two sessions reached identical conclusions from
different staging methods: a free cross-method reproduction of the
ranks 3-5 verifier's fixture logic tests.

