# 2026-12-13 n11 session-log clobber repair + cohort C restart addendum 1 (2145Z, long-term lane)

## Session goal

Standard long-term lane resume. Checked latest main first (d7f1ae33 at
21:39Z, s0 fast lane mid-publication of theorem-q24), AGENTS.md, and
today's logs. Parallel-lane state at session start: the 2135z run had
published the 4725/4137 frozen-state raw-level audit kits
(FROZEN4725_OK=706, FROZEN4137_OK=1544, both BAD=0, run1==run2
byte-identical).

## FINDING C4 (publication integrity): the 2035z session log was clobbered by commit 36074759

While resuming, the 2035z session log
(`research/log/2026-12-13-n11-external-pins-inrepo-resolution-2035z.md`)
was found at 3,516 bytes containing ONLY addenda 6-7, with no session
body. Git history shows the cause:

- At 860aecbb (21:05Z, addendum 5) the file was 12,330 bytes: body +
  addenda 1-5 (223 lines).
- Commit 36074759 (21:11Z, the 2135z run's "addendum 6") modified the
  file **+34/-223**: the whole published record was replaced by the
  addendum-6 text alone. 8ac57937 (21:19Z) then appended addendum 7
  (+31) onto the clobbered file.
- The commit messages say "session log addendum", i.e. append was the
  intent. push_files replaces whole files: an addendum push must be
  built from the CURRENT remote content, not from the addendum text
  alone. This is the same wrong-at-publish failure class as the 1920z
  self-mispin and FINDING C1, but caused by a parallel lane.

Scope check: all other files in 36074759 / 8ac57937 / ec549607 /
ff6d0db0 are pure adds; the s0 q20 session log (12,144B) and the cohort
C addendum logs 1-3 are intact. Damage confined to this one file.
No verdict, measurement, or kit data file was affected; the lost
content was session narrative, fully recoverable from history.

## Repair (commit 50a4834b)

Reconstructed the file as content-at-860aecbb (12,330B, body + addenda
1-5) + the current addenda 6-7 (3,516B) = 15,846B, pushed to main
directly (repo policy: main, no branch/PR). Fetch-back verified
byte-identical (15,846B, title + body + addenda 2-7 headers present,
addendum-6/7 text preserved unchanged). Future lanes appending to this
or any session log MUST fetch the current remote file first.

## Third-party verification of the 2135z run's two audit kits

- Pin audit (pure-JS SHA-256, FIPS-vector validated): n11-4725-
  frozen-state-rawlevel-audit-2135z and n11-4137-frozen-state-
  rawlevel-audit-2120z, **10/10 pins OK, 0 MISMATCH**; run1==run2
  byte-identical within each kit (twin pins as published).
- Independent recount of the published audit logs: 4725 audit-run1 =
  706 OK lines + FROZEN4725_OK=706 FROZEN4725_BAD=0 summary; 4137
  audit-run1 = 1544 OK lines + FROZEN4137_OK=1544 BAD=0. Both match the
  kits' claims; the two "BAD"-mentioning lines in the 4725 log are OK
  rows reconciling the stale 13:29Z snapshot artifacts, not failures.

## FINDING C1 recheck (1016 kit): still unrepaired on main

n11-1016-closeout-kit-1850z-20261209 manifest rows for
output/assemble-run1.txt, output/assemble-run2.txt,
output/raw-k18cal.txt still carry the wrong-at-publish pins
(506cc4c6.../506cc4c6.../68eb3259...). Recomputed correct sha256 from
a third environment (342B / 342B / 866B, run1==run2 byte-identical):

- output/assemble-run1.txt 6cc30cda1cc0453bfbd12ff0467d4972c1117ea64bab40431b1133d0cb12dcfb
- output/assemble-run2.txt 6cc30cda1cc0453bfbd12ff0467d4972c1117ea64bab40431b1133d0cb12dcfb
- output/raw-k18cal.txt   1f58fd0a16cba29ad1fe13502c75119414790c1be4df776b72e15becf4645f86

Owner action unchanged (re-pin or annotate); left to the chain owner
per fleet convention.

## Cohort C v2 audit: restart addendum 1 (commit 90f14acf)

Continued the 2024z restart worklist (309 scopes) from idx 4. The
2005z session's idx 4-5 results existed only in a wiped sandbox, so
they were re-derived with published per-row data; idx 6 was completed;
idx 7-13 advanced. Kit:
`research/experiments/n11-manifest-repo-audit-cohortc-restart-addendum1-2145z-20261213/`
(README + MANIFEST + scripts/runner4.js + output/audit-rows-idx4-13.jsonl
+ output/state-cohortc.txt; fetch-back 4/4 sha256 OK).

- idx 4 n11-14168-closure-kit-reparse: 4 OK + 16 MISSING (FINDING C2
  instance re-derived, matches the 2005z summary exactly)
- idx 5 n11-14170-8583-owner-preverify: 8/8 OK
- idx 6 n11-34197-closeout-kit-reparse: 4 OK + 7 MISSING (FINDING C2
  instance, first full per-row audit)
- idx 7 / 12 adoption kits: DEFERRED-HEAVY (.cache rows)
- idx 8, 9, 10, 11, 13: 8/4/20/10/4 rows all OK
- **Session totals: 8 scopes finalized, 85 rows, 62 OK + 23 MISSING +
  0 MISMATCH.** Cumulative v2: 12 scopes DONE, 2 heavy deferred, idx 14
  partial 1/19 (per-row state persisted).

Runner v4 (published in the kit): per-row persistence + manifest
cache + single sequential worker with per-call budgets, so gateway
rate-limit aborts (the ~5-calls/60s window shared with the active s0
lane) lose zero rows and finalize needs zero fetches. The 2005z
session's per-row v3 runner was lost in a sandbox wipe twice; v4 is
now in-repo and survives resets.

## Epistemic state

11x11 empty board UNKNOWN (unchanged). This session performed
transport-integrity verification and narrative repair only: no search
re-run, no verdict consumed, no WIN/LOSS adjudication (chain-owner
only), no lane writes, no generated-region contact. nodes are df-pn
ledger counts, not win/loss distance. check.py/build.py not run (no
repo checkout, scheduled-task convention). Computer unreachable
(scheduled task).

## Next resume

1. Continue cohort C v2 with runner4 from idx 14 (partial 1/19,
   state in the addendum kit + sandbox /home/user/n11audit2/);
   heavy idx 7/12 after light entries.
2. Watch for a possible addendum-8 clobber of the 2035z session log by
   the next hourly run (it may resume from a pre-repair copy); re-check
   the log path integrity before appending anything.
3. Owner actions still open: FINDING-1 (20423 x2), FINDING-3 (16513
   addendum), FINDING C1 (1016 3 mispins, correct hashes above),
   FINDING C2 api-* publication-or-annotation, probe-worklist.csv
   one-time publication proposal.
4. The s0 lane published K2293/K2294 (hl-threshold label-universal,
   22:00Z) mid-session; not audited here (fresh kits, audit
   cohort covers through 20261211).

## Addendum (same session, ~2228Z): audit continued to idx 25

After the first push, the cohort C v2 audit continued with runner v4:
idx 14-25 finalized (9 scopes, 103 rows, all OK, 0 MISMATCH; adoption
kits idx 16/19/24 deferred heavy). Session audit totals: 17 scopes,
188 rows, 165 OK + 23 MISSING + 0 MISMATCH. Kit updated in place
(commit f90c11a9): output/audit-rows-idx14-25.jsonl +
output/state-cohortc-v2.txt added, README addendum, manifest re-pinned
(fetch-back verified). Next: idx 26 (0/19, manifest not yet cached).

11x11 empty board UNKNOWN (unchanged). No verdict consumed, no
WIN/LOSS adjudication, no lane writes.
