# n11 cohort C manifest-repo audit — session log (0153Z, 2026-12-14, long-term lane)

## Session summary

Sandbox was reset again before this session (n11audit4 and kwork
gone; 4th+ occurrence). Rebuilt the runner environment from
published state only, per the addendum-3/4 design:

- runner4.js + variant-verify.js: addendum-3 kit, byte-exact
  (git blob SHA-1 c8124fbb / b79617e6 verified on fetch).
- sha256.js + cohortc-v2-worklist.tsv: 2024z restart kit, byte-exact;
  sha256 self-test against FIPS vectors ("abc" / empty / quick brown
  fox) PASS before use.
- cc-done.txt (83) + cc-heavy.txt (31): derived from
  state-cohortc-v2-0105z.txt (addendum 4).
- Only change: BASE path constant /home/user/n11audit4 ->
  /home/user/n11audit5 in the local runner copy. Zero logic changes.
- idx 114's 5 persisted rows were lost with the sandbox; re-fetched
  idempotently (17/17 OK on closure, deterministic engine).

## Results (idx 114 -> 136)

21 scopes closed: **316 rows = 315 OK + 1
PIN-ANNOTATED-NOT-REPUBLISHED + 0 MISMATCH + 0 MISSING**.

- idx 114-120: twentyfifth-remainder k14-k20 reescalation, 17/17 OK
  each (119 rows).
- idx 121: twentyfourth-remainder-k05-15m-reescalation, 11 OK + 1
  PIN-ANNOTATED (annotation says pinned-not-republished;
  machine-reclassified, not a defect; same class as idx 109/110).
- idx 122/123/124: 5/20/18 OK. idx 126/127/128: 6/21/19 OK.
  idx 129/130/131: 17/17/14 OK. idx 133/134/135/136: 5/20/18/5 OK.
- 2 new heavy deferrals (adoption .cache manifests): idx 125
  (twentysecond-ladder-top-k02-adoption), idx 132
  (twentythird-ladder-top-k02-adoption). cc-heavy: 31 -> 33.
- idx 137 (twentythird-remainder-k03-win-cppgate) partial 6/20,
  per-row state persisted; resumable at 0 wasted fetches.

Cumulative cohort C v2: done 104/309, heavy 33, idx 137 partial.
Cumulative MISMATCH still 1 (FINDING C7, idx 100 self-pin, owner
action). Cumulative MISSING still 23 (FINDING C2, owner action).
No new findings this stretch: all 21 scopes transport-clean.

## 2035z log clobber monitoring

CLEAN: research/log/2026-12-13-n11-external-pins-inrepo-resolution-2035z.md
intact at 15,846 bytes, git blob 1cb84540681b554111bded4db7f6a961976b8da2
(matches the recorded post-repair pin; addenda present).

## Publication

Kit: research/experiments/n11-manifest-repo-audit-cohortc-restart-
addendum5-0153z-20261214/ (README + MANIFEST-sha256 + output/
audit-rows-idx114-136.jsonl + output/state-cohortc-v2-0153z.txt),
commit 18be5a0f. Fetch-back: 4/4 git blob SHA-1 match (byte-exact;
includes the 55,161-byte JSONL). MANIFEST pins recomputed from the
exact pushed bytes (sha256, FIPS-vector-verified implementation).

## Lessons

- The published-state rebuild design held again: 0 rows lost to the
  sandbox reset; the only refetch cost was idx 114's 5 unbanked rows
  (deterministic, idempotent).
- Pure-JS SHA-1 for fetch-back: first draft had the round-function
  register update in the wrong order (c=b, b=rotl(b,30) instead of
  c=rotl(b,30), b=a) — caught immediately by the "abc" FIPS vector
  before any comparison was trusted. Always run the FIPS vectors
  (abc / empty / fox) before first use; the >256B length-header bug
  class from addendum 3 was not present after the fix (55KB JSONL
  blob matches GitHub's reported blob SHA end-to-end).

## Epistemic state

**11x11 empty board: UNKNOWN (unchanged).** This audit is
kit-transport integrity verification only; it re-runs no search,
consumes no verdicts; all rows remain adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only. nodes are df-pn ledger
counts, not win/loss distance. check.py/build.py not run (no repo
checkout, scheduled-task convention). Computer unreachable
(scheduled task run).

## Resume

1. cohort C v2: rebuild from output/state-cohortc-v2-0153z.txt (or
   live sandbox /home/user/n11audit5/ if it survived), resume at
   idx 137 row 7/20, then idx 138+. Variant-re-verify any scope
   closing at 100% UNPARSED/MISSING (variant-verify.js, addendum 3).
2. Heavy 33 kits after the light pass.
3. Owner actions open: FINDING C7 (idx 100 manifest self-pin
   re-pin), FINDING C2 (api-* 23 MISSING: publish staging files or
   annotate), FINDING C1/C5 (stale pins), FINDING-1/3.
4. 4137 remaining r2313..r2331 and 4725 remaining r2348..r2387 lane
   restarts remain owner decisions.
5. 2035z log clobber monitoring: continue.

## Addendum 1 (same session, ~0230Z): idx 137 -> 151 + FINDING C8

After the first publication the runner continued: **15 more scopes
closed (idx 137-151), 225 rows = 216 OK + 13 UNPARSED (all unpinned
informational header lines) + 1 MISMATCH (manifest self-pin) + 0
MISSING**. Kit: research/experiments/n11-manifest-repo-audit-
cohortc-restart-addendum6-0230z-20261214/ (commit 55b1251a,
fetch-back 5/5 git blob SHA-1 match).

- **FINDING C8 (new; detected, repaired, re-audited clean)**:
  24m-forbidden-quad-classification-20261209 (K1943, single commit
  871c402f) — all 13 files mismatched their MANIFEST pins because
  every file was pushed with the final trailing newline stripped
  (bash stdout round-trip defect class, cf. 68c0f739). Pre-repair
  proof: sha256(fetched + "\n") == pin for 13/13 rows. Repair
  commit 96359ac1 restored the newlines (pre-push sha256(fixed) ==
  pin for 13/13); post-repair re-audit of idx 142: 13/13 OK.
  CLOSED. No data/verdict content affected.
- **FINDING C7-class instance #2 (idx 150)**:
  ag2q-complete-cap-minima-20261129 manifest pins itself (pin
  adfc60a5... vs actual 1ef440b7...; commits c998ea33/ed0a4ee5 both
  2026-11-29T03:19Z, wrong-at-publish). Self-referential
  impossibility, same structural class as FINDING C7 (idx 100).
  Other 27 rows OK. Owner action: remove/annotate the self-row.
- **VARIANT-C (new manifest format variant, idx 149)**:
  ag23-hesse-independent-verification-20261128 uses literal-prefix
  rows `sha256  <pin>  <path>` — 3/3 UNPARSED by the standard parser,
  re-verified by literal-prefix parse: **3/3 OK**. Extends the
  FINDING C6 family (A path-first, B repo-rooted, C literal-prefix).
- idx 144-147 UNPARSED rows: unpinned header lines (title / paths
  note / generated note), no pins to verify, benign.
- State: done 119/309, heavy 33, idx 152 partial 2/22
  (ag2q-evenchar-direction-coverage). Resume at idx 152 row 3/22.

Cumulative MISMATCH now: FINDING C7 (idx 100) + idx 150 self-pin
(both owner-action) — FINDING C8 repaired in-session. Cumulative
MISSING unchanged (23, FINDING C2). 11x11 empty board UNKNOWN
(unchanged); no verdict consumed.

## Addendum 2 (same session, ~0255Z): idx 152 -> 154 + RUNNER-EDGE-1

Third stretch: **3 scopes closed (idx 152-154), 55 rows = 52 OK + 1
OK-EMPTY + 2 MISMATCH (both manifest self-pins) + 0 MISSING**. Kit:
research/experiments/n11-manifest-repo-audit-cohortc-restart-
addendum7-0255z-20261214/ (commit 003d9f84, fetch-back 4/4 git blob
SHA-1 match).

- **FINDING C7-class #3 (idx 152)**: ag2q-evenchar-direction-
  coverage-20261129 manifest self-pin (51fa64fc vs 5c8e37e1;
  commits 412c81a1/a6289e25, wrong-at-publish). 21 other rows OK.
- **FINDING C7-class #4 (idx 153)**: ag2q-evenchar-hyperoval-
  section-20261129 lists MANIFEST-sha256.txt **twice** — row 1 with
  the empty-string sha256 (OK-EMPTY), row 19 with a real self-pin
  8119d988 (MISMATCH by self-referential impossibility). 17 content
  rows OK.
- **RUNNER-EDGE-1 (documented for runner v5)**: the runner keys
  per-row state by path; duplicate manifest rows with the same path
  and distinct pins (idx 153) collide on the key, making the scope
  impossible to finalize automatically. idx 153 was closed manually
  (row 19 verified by direct fetch + sha256; closure marked manual
  in the rows JSON). Future v5 should key by (path, pin).
- idx 154: 14 OK.

Final session state: **done 122/309, heavy 33, idx 155 partial 2/21**
(ag2q-evenchar-u3-complete-caps-q64-20261129). Cumulative MISMATCH:
C7 (idx 100) + idx 150 + idx 152 + idx 153 self-pins (all
owner-action); FINDING C8 repaired. Cumulative MISSING unchanged
(23, FINDING C2). Session totals across all three stretches: **39
scopes closed (idx 114-136, 137-151, 152-154), 596 rows = 3 + 0
MISSING-content defects (all MISMATCH rows are self-pins) — every
content row of every audited kit transport-clean except the
repaired FINDING C8 kit.**

11x11 empty board UNKNOWN (unchanged); no verdict consumed.

## Addendum 3 (0345Z long-lane session, 2026-12-14): idx 155-181 closed — VARIANT-D, FINDING C9, FINDING C10

New session (sandbox reset #5+: /home/user/n11audit5 gone). Environment
rebuilt from published state only (addendum-7 state, addendum-3 runner4 +
variant-verify BASE-only, 2024z restart kit sha256.js + worklist, FIPS
abc/empty/fox PASS). idx 155's 2 persisted rows were refetched
deterministically (idempotent; 0 net loss). Kit:
`n11-manifest-repo-audit-cohortc-restart-addendum8-0345z-20261214/`
(commits 4e9d61bf / e80eb5f1 / 1d268c42).

**27 scopes closed (idx 155-181), runner-level 530 rows = 414 OK +
94 MISSING + 6 OK-EMPTY + 2 MISMATCH + 14 UNPARSED.** Content-level
after variant re-audits: **502 OK + 1 genuine MISSING + 6 MISMATCH +
13 benign header-UNPARSED + 1 SELF row + 6 OK-EMPTY.** done 149/309,
heavy 33, idx 182 partial 2/33.

- **VARIANT-D (new manifest format variant)**: idx 157
  (ag2q-methodology-20261129) pins paths with a literal `*./`
  prefix; runner join makes all 23 non-empty rows false-MISSING.
  New `scripts/variant-verify-d.js` strips the prefix: **21 OK +
  2 MISMATCH**. Variant family now A (path-first) / B (repo-root) /
  C (literal sha-prefix) / D (`*./` path prefix).
- **FINDING C9 (new): wrong-at-publish content pins** — idx 157:
  output/board_census_ag2q8.json + output/checks_summary.json
  (single commit 2635cd93); idx 168: README.md + STATUS.md (single
  commit 6be12838). Not self-pins, not transport damage
  (sha256(file+"\n") also checked, no match), so a distinct class
  from C7/C8. Owner action: repin or annotate.
- **FINDING C10 (new class): stale pin from post-publish edit** —
  idx 166 (ag2q13-childprofile) COMPLETION.md: pin matches the file
  exactly at the manifest's own commit (a7e1598d, hashed the file at
  that commit to confirm), then the file was edited (eb4bcb36,
  23:54:21Z, 2619 -> 4105 B) without a manifest repin. The pin was
  CORRECT at publish — drift, not corruption. Owner action: repin.
- **C7-class self-pins #5/#6/#7**: idx 161 (80486ea0 vs 1bfda124,
  commit 4ac73cc0), idx 162 ("(self)"-annotated row, 448f9991 vs
  5204ddf2, commit 82bc62bc), idx 168 ("SELF <pin>" unparsed row,
  c19f36d9 vs 94281dd9, commit 6be12838). All wrong-at-publish.
- **idx 170: README2.md missing-at-publish** (pinned but never
  published; not at root/out/scripts; single commit a0cede2f).
  Genuine MISSING. Note: runner relocation list covers scripts/ +
  output/ but this kit uses out/.
- idx 158 variant-B re-audit **45/45 OK**; idx 168 variant-B
  **22 OK + 2 MISMATCH** (C9). idx 171/175/177/178 UNPARSED rows
  are benign headers (no pins).
- Process: idx 159 out/dfs7_caps.txt (1MB) — in-runner fetch blew
  the sandbox 16MiB program limit (per-row state survived); verified
  externally (tmp-large/ + native sha256sum == pin) and injected
  into per-row state with a verifiedVia note.

**Lessons**: (1) sandbox read_file silently truncates ~64KB
(63,945 of 91,872 bytes returned) — compute pins for large files
natively (bash sha256sum shares the filesystem) or from in-memory
reconstruction cross-checked against the native hash; the addendum-8
MANIFEST JSONL pin was caught and fixed this way before push.
(2) A ~1MB file fetch inside a runner program is a program-level
memory abort, not a row failure — verify externally, inject the
row. (3) The 100%-MISSING/UNPARSED variant rule now has four
families; re-audit before recording defects.

2035z external-pin log clobber watch: CLEAN at 03:45Z (no commits
touched it since 926ba101). Epistemic state: **11x11 empty board
UNKNOWN (unchanged)**; no verdict consumed; audit is kit-transport
integrity only; WIN/LOSS adjudication chain-owner only; nodes are
df-pn ledger counts; check.py/build.py not run (no repo checkout,
scheduled-task convention).

Resume: idx 182 row 3/33 from
`n11-manifest-repo-audit-cohortc-restart-addendum8-0345z-20261214/output/state-cohortc-v2-0345z.txt`
(or live sandbox /home/user/n11audit6/), then idx 183+; heavy 33
after the light pass; owner actions: C7-class self-pins
(idx 100/150/152/153/161/162/168), C9 (idx 157/168), C10 (idx 166),
idx 170 README2.md, C2 (23 MISSING), C1/C5, FINDING-1/3.

## Addendum 4 (0405Z long-lane session, 2026-12-14): idx 182 closed (VARIANT-D2, C9 #5/#6), idx 183 opened

Same session as Addendum 3, continued after the addendum-8
publication. Kit:
`n11-manifest-repo-audit-cohortc-restart-addendum9-0405z-20261214/`
(commits 9ad72722 / 73d51aa7).

- **idx 182 (design-parity-census-20261129) closed**: runner 33
  rows = 26 MISSING + 7 OK-EMPTY; all MISSING false — the manifest
  uses a literal `*` path prefix (**VARIANT-D2**, sibling of
  addendum-8's `*./`). D2 re-audit: **24 OK + 2 MISMATCH** =
  **FINDING C9 #5/#6** (output/census_w24_s6_raw.json,
  output/verify_structures.json; single commit a782ba4e,
  wrong-at-publish, not the C8 newline class).
- **idx 183 (dimensional-circle-kyouen-20261206) opened**: 305
  rows, all `*./`-prefixed (VARIANT-D), ~14MB payload, 12 files
  >300KB. Runner parked at 2/305 (a full runner closure would cost
  ~1,525 fetches for zero verification content; manual bulk-closure
  decision deferred to when the variant re-audit completes).
  Variant-D re-audit: **48/305 rows verified, all OK** (per-row
  persisted, resumable).
- **New tool**: `scripts/variant-verify-d2.js` — generalized
  `*` / `*./` prefix stripper (addendum-8's `*./`-only file
  left untouched).
- **Lessons**: (4) write_file normalizes CRLF->LF on new files —
  disk copies of CRLF files are NOT byte-exact (k1381_maxcaps:
  650,771 B fetched vs 589,105 B on disk); verify large CRLF rows
  by hashing the in-memory fetched text. (5) The pure-JS sha256
  builds a full byte array, so in-sandbox hashing of >~600KB
  strings risks the 16MiB program limit — dedicated minimal
  programs or external native hashing for big rows.

done 150/309, heavy 33, idx 183 partial. Epistemic state:
**11x11 empty board UNKNOWN (unchanged)**; no verdict consumed;
audit is kit-transport integrity only; check.py/build.py not run
(scheduled-task convention).

Resume: idx 183 variant-D re-audit at row 49/305
(variant-rows/0183-vd.json), then manual bulk-closure decision,
then idx 184+.

## Addendum 5 (third lane session, 2026-12-14): idx 183 closed (manual
bulk variant-D), idx 184 opened

Continued from addendum 9 (commits 9ad72722 / 73d51aa7 / b0a08dbd)
after another sandbox reset (n11audit5 gone; rebuilt as n11audit6
from published state only). Kit:
`n11-manifest-repo-audit-cohortc-restart-addendum10-0435z-20261214/`
(commit bdca6936, fetch-back verified: all 5 files sha-match their
MANIFEST pins).

- **idx 183 (dimensional-circle-kyouen-20261206) closed** as a
  manual bulk variant-D closure. Variant-D re-audit complete
  305/305: **296 OK + 5 MISMATCH + 4 TOOLARGE-UNVERIFIED**.
- **FINDING C9 #7-#11 (wrong-at-publish, one-step rotation)**: the
  five output/sidon/sidon_dN_witness.json rows (N=6..10) each carry
  the real sha256 of another family member (d6's content hashes to
  d10's listed pin, d7's to d6's, d8's to d7's, d9's to d8's, d10's
  to d9's). The pins already had these values at the first manifest
  commit that included them (a2e0c325, 2026-12-06T19:45:40Z, one
  minute after the files' single commit 7ed1c262 at 19:44:26Z).
  Owner action: repin the 5 sidon rows.
- **4 TOOLARGE-UNVERIFIED** (cat_2_6_9 1.19MB / cat_2_7_10 2.59MB /
  cat_2_7_8 1.39MB / cat_2_7_9 1.93MB): no fetch route in this
  environment can retrieve >1MB blobs (get_file_contents refuses,
  open_url truncates ~32KB); provenance recorded per-row, owner can
  verify locally against the pins.
- **idx 184 opened**: nested-manifest scope
  (dimensional-circle-kyouen-20261206/output/MANIFEST-sha256.txt),
  276 rows, parked at 2/276 (per-row state in cc-rows/0184.json,
  local only, not yet published).
- **Lesson (6)**: sandbox read_file silently truncates ~64KB (JSON
  parse error at position 63,998 on the 86KB final jsonl) — rebuild
  large outputs in memory from small sources, and gate every push
  with sha256 (the in-sandbox pure-JS sha256str was validated
  against native sha256sum on disk before pushing).

done 151/309, heavy 33, idx 184 partial 2/276. Epistemic state:
**11x11 empty board UNKNOWN (unchanged)**; no verdict consumed;
audit is kit-transport integrity only; check.py/build.py not run
(scheduled-task convention).

Resume: idx 184 runner continuation from cc-rows/0184.json /
state-cohortc-v2-0435z.txt, then idx 185+; heavy 33 after light
scopes complete.

## Addendum 6 (third lane session, continued): idx 184 closed (manual
bulk variant-D + verification transfer)

Kit:
`n11-manifest-repo-audit-cohortc-restart-addendum11-0445z-20261214/`
(commit 44929b60, fetch-back verified: all 5 files sha-match their
MANIFEST pins).

- **idx 184 (dimensional-circle-kyouen-20261206/output — nested
  manifest) closed** without a full re-fetch: 270/275 line rows make
  path+pin claims identical to rows already verified against
  current main in the idx 183 re-audit (addendum 10); no commit has
  touched the kit since round13 (61cd7464, 2026-12-08T03:01:25Z),
  which predates that re-audit, so the verification transfers. The
  5 remaining rows (output/hunt/calib_T/*) were fetched directly:
  5/5 OK. Result: **269 OK + 6 MISMATCH + 1 TOOLARGE-UNVERIFIED**
  (276 rows; ~13 gateway fetches instead of ~1,380).
- **FINDING C9 #7-#11 propagated**: the nested manifest repeats the
  same one-step-rotated sidon pins as the root manifest. Owner
  action: repin the 5 sidon rows in BOTH manifests.
- **FINDING C9-class #12 (new; wrong-at-publish, origin
  unidentified)**: the README.md row pins 7e9f6572..., matching no
  known referent (current README 49321126..., README@8ed2c429 =
  61455864..., README@f8b891cb = c8abf72d..., output/README.md
  nonexistent, neither manifest self-hash). Owner action: repin or
  delete.
- **RUNNER-EDGE-2 (new)**: the connector wrapper text was
  concatenated onto manifest line 1 during the manifest fetch,
  making the README row UNPARSED and polluting manifestSha256.
  Recovered manually; future runners should strip a leading wrapper
  prefix.
- TOOLARGE-UNVERIFIED: cat_2_6_9.json (1,186,304 B), inherited
  from idx 183; cat_2_7_8/9/10 are not listed in this nested
  manifest.

done 152/309, heavy 33, no partial. Epistemic state: **11x11 empty
board UNKNOWN (unchanged)**; no verdict consumed; audit is
kit-transport integrity only; check.py/build.py not run
(scheduled-task convention).

Resume: idx 185 fresh from state-cohortc-v2-0445z.txt; heavy 33
after light scopes complete.

## Addendum 7 (third lane session, continued): idx 185-189 closed
(five scopes; e10/e11/e12 kit family)

Kit:
`n11-manifest-repo-audit-cohortc-restart-addendum12-0505z-20261214/`
(commit de3a59c2, fetch-back verified: 8/8 files sha-match their
MANIFEST pins).

- **idx 185 (e10-census-closedform) closed**: runner 6/6 OK.
- **idx 186 (e10 second-host reexec) closed**: runner 6/6 OK
  (includes verify/input-pins-verified.txt).
- **idx 187 (e11-corelock-realization) closed, manual variant-A +
  inputs**: manifest is path-first (VARIANT-A) with a title header
  (runner: 13/13 UNPARSED). Variant-A re-audit: 3 kit rows OK.
  The 8 "inputs (pinned in script S0)" rows are external-referent
  pins: e10.log transfers from idx 185 (identical pin), and the 7
  e3 inputs (branches_110.txt, e3_analysis.log, e3_search-1..5.log)
  were located via the second-host kit's published
  verify/input-pins-verified.txt in the e3-neither-patterns kit
  and fetched directly: 7/7 OK. Result: **11 OK + 2
  BENIGN-UNPARSED**. No defects.
- **idx 188 (e11 second-host reexec) closed**: runner 6/6 OK.
- **idx 189 (e12-lmm-realization) closed, manual variant-A +
  transfer**: same manifest family as idx 187; 5 kit rows fetched
  directly (5/5 OK), scripts/e11_corelock.js and the 8 input rows
  transfer from idx 187/185 (identical pins). Result: **14 OK + 3
  BENIGN-UNPARSED**. No defects.
- New manifest sub-form recorded: VARIANT-A with an external
  "inputs (pinned in script S0)" section (reproducibility pins
  referring to files in other kits), verified against their
  referents.

done 157/309, heavy 33, no partial. Epistemic state: **11x11 empty
board UNKNOWN (unchanged)**; no verdict consumed; audit is
kit-transport integrity only; check.py/build.py not run
(scheduled-task convention).

Resume: idx 190 fresh (e12-lmm second-host reexec) from
state-cohortc-v2-0505z.txt.

## Addendum 8 (third lane session, continued): idx 190-193 closed
(e12/e13/e14 kit family)

Kit:
`n11-manifest-repo-audit-cohortc-restart-addendum13-0505z-20261214/`
(commit 84078478, fetch-back verified: 7/7 files sha-match their
MANIFEST pins).

- **idx 190 (e12-lmm second-host reexec) closed**: runner 6/6 OK.
- **idx 191 (e13-constructive-points) closed, manual variant-A +
  transfer**: same manifest family as idx 187/189. 6 kit rows
  fetched directly (6/6 OK); scripts/e11_corelock.js transfers
  from idx 187; the 9 input rows transfer (8 from the idx 187
  inputs audit, e12.log from idx 189). Result: **16 OK + 3
  BENIGN-UNPARSED**. No defects.
- **idx 192 (e13 second-host reexec) closed**: runner 6/6 OK.
- **idx 193 (e14-primitive-criterion) closed, mixed standard +
  inputs section**: 8 kit rows standard-format, runner 8/8 OK; the
  9 external input rows recorded MISSING-by-referent at runner
  level and resolved by transfer (identical pins, all previously
  verified). Result: **17 OK + 4 BENIGN-UNPARSED**. No defects.
- Gateway rate-limit episodes absorbed with zero row loss
  (per-row persistence, 6th+ consecutive session).

done 161/309, heavy 33, no partial. Epistemic state: **11x11 empty
board UNKNOWN (unchanged)**; no verdict consumed; audit is
kit-transport integrity only; check.py/build.py not run
(scheduled-task convention).

Resume: idx 194 fresh (e14 cross-session reexec) from
state-cohortc-v2-0520z.txt.

## Addendum 9 (third lane session, continued): idx 194-195 closed
(e14 reexec kits)

Kit:
`n11-manifest-repo-audit-cohortc-restart-addendum14-0510z-20261214/`
(commit f2fb9abd, fetch-back verified: 5/5 files sha-match their
MANIFEST pins).

- **idx 194 (e14 cross-session reexec) closed, full verification
  transfer**: 26 rows = 6 standard kit rows (runner, 6/6 OK) + 7
  "Re-executed kit" rows pinning the original e14 kit files with
  pins identical to idx 193's verified rows (transfer) + 9 external
  input rows (transfer, same pins as idx 187/185/189) + 4
  header/annotation rows (benign). Result: **22 OK + 4
  BENIGN-UNPARSED**. No defects; zero additional fetches.
- **idx 195 (e14 second-host reexec) closed, clean**: runner 9
  rows = 6 OK + 3 UNPARSED (title + two annotation lines, no
  pins, benign).

done 163/309, heavy 33, no partial. Epistemic state: **11x11 empty
board UNKNOWN (unchanged)**; no verdict consumed; audit is
kit-transport integrity only; check.py/build.py not run
(scheduled-task convention).

Resume: idx 196 fresh from state-cohortc-v2-0510z.txt.

## Addendum 10 (0520Z) — idx 196 closed (addendum-15 kit, commit 634d3e2c)

- **idx 196 (e15-bigint-oos-branches-20261210) closed, clean**:
  variant-A (path-first) manifest, 21 rows = title header + 10 kit
  rows + "inputs (pinned in script S0)" header + 9 external input
  rows. Kit rows fetched directly with pins read programmatically
  from the mcache: **10/10 OK**. Input rows are the same pins
  verified in the idx 187 inputs audit / idx 185 / idx 189
  (transfer). Result: **19 OK + 2 BENIGN-UNPARSED**. No defects.
- **Process note**: a first pass produced false MISMATCHes by
  comparing fetches against pins hand-copied from a 100-char display
  slice (truncated 60-63-char pins). Redone programmatically from
  the mcache; all OK. Lesson: never hand-copy pins from truncated
  displays. Recorded in the kit README and the direct-fetch record.
- Kit: `research/experiments/n11-manifest-repo-audit-cohortc-restart-addendum15-0520z-20261214/`
  (README, MANIFEST-sha256.txt, audit-rows-idx196.jsonl,
  variant-rows-idx196-va.json, variant-rows-idx196-direct.json,
  state-cohortc-v2-0520z.txt). Push 6 files, fetch-back 6/6 sha
  match.

done 164/309, heavy 33, no partial. Epistemic state: **11x11 empty
board UNKNOWN (unchanged)**; no verdict consumed; audit is
kit-transport integrity only; check.py/build.py not run
(scheduled-task convention).

Resume: idx 197 fresh from state-cohortc-v2-0520z.txt.
