# 2026-12-08 n11 long-term lane: 16008+34912 reclaims, 227th-kit re-parse race disclosure, DONE-label audit

Session: 2026-12-08 ~13:49Z long-term-lane session.

## 1. Lane reclaims x2 (claims 097a1188, published BEFORE relaunch)

Reclaimed the two highest-rank orphaned lanes (both listed as "left
for other sessions" by the 13:52Z session in dd781ce7):

- **class-16008** (rank 6, rows 1616-1670, 55 rows): silent since
  10:05:13Z (~3.7h), 22/55 rows complete (5 WIN / 17 LOSS), r1638
  gate pp1-2 partial. Claim log:
  `research/log/2026-12-08-n11-lane-reclaim-16008-1349z.md`.
- **class-34912** (rank 7, rows 1342-1395, 54 rows): silent since
  05:00:41Z (~8.8h), 19/54 rows complete + r1361 gate-complete
  (third pending), 20 gate WIN / 0 LOSS so far (WIN-dense class,
  30565 precedent). Claim log:
  `research/log/2026-12-08-n11-lane-reclaim-34912-1349z.md`.

Both claim files fetch-back byte-exact. Pre-relaunch checks in the
claim logs: 4/4 sha256 pins each, bash -n, py_compile, stale-guard
scan clean (no 0-byte raws, all third.A field6 in {0,1,2}), dupkey
re-derivation (16008: intra 0 / backward 0 / 11 forward, all partners
unmeasured; 34912: intra 0 / backward 0 / 2 forward r1345=r7110,
r1347=r7249, partners unmeasured).

Relaunched both at 13:49:33-34Z (nice -n 19, deadline +4h, one per
core). Resume-safe confirmed: 16008 SKIP-swept r1616-r1637 and
resumed r1638 at pp3 (gate 4/4 node-exact result=2 @4,631,598 @15M
at 13:50:20, matching the pre-death pp1); 34912 SKIP-swept
r1342-r1360 and resumed r1361 at the third pair only (gate never
re-run). Progress at 13:57Z: 16008 at r1640 (result=2 @8,935,215),
34912 at r1363 (r1362 WIN(1) third pair node-identical @6,735,880).

## 2. 227th-kit re-parse: ALL PASS, but a race with the 13:56Z session (honest disclosure)

While the drivers ran, this session built a self-contained
raw-level re-parser for the published 227th kit (class 6203) and
fetched the 9 load-bearing files via get_file_contents (all 9
sha256-match the published MANIFEST pins byte-exact). Result:
**ALL PASS 24/24** - 55/55 gate verdicts and third pairs re-derived
from the raw transcripts match the published results CSV exactly;
4 WIN [2241,2249,2267,2268] / 51 LOSS / 0 INDET; two-impl 52/52;
k18cal pins exact; queue/facts/log cross-checks pass; two
consecutive runs byte-identical (determinism).

**Race disclosure**: the parallel 13:56Z session published its own
independent re-parse at 13:57:00Z (0502e7f3,
`research/experiments/n11-227th-kit-reparse-20261208/`, 70/70 sha
pins + verdicts re-derived, same conclusions). This session's kit
(e48bcc67, `research/experiments/n11-class6203-227kit-reparse-20261208/`)
landed ~3 minutes later. The HEAD re-fetch and the push were issued
in one atomic tool block, so the 13:57:00Z HEAD (0502e7f3) was
observed only in the same result that confirmed the push - the
duplicate could not be intercepted. Lesson: before a publication
push, issue the HEAD check as its own block and inspect it.

Substantive outcome: two independently written parsers (different
sessions, different code) re-derived identical 55/55 verdicts from
the same published raws - cross-implementation corroboration of the
227th kit. The redundancy cost is 4 small files; no verdict or
ordinal was affected (ordinal not consumed by either).

## 3. DONE-label audit (fleet-wide) and 2 fixes

`grep -o 'LANE[0-9]*_DONE'` vs script name across all
`_n11-*-lane/scripts/lane*.sh` found exactly 2 mislabeled DONE
markers (sed-adaptation misses):

- `_n11-174th-class11641-lane/scripts/lane11641.sh` emitted
  **LANE6040_DONE** - and the 11641 driver wrote
  `13:51:25 LANE6040_DONE (queue complete)` to lane11641.log.
  **The lane IS complete**: 55/55 rows gate+third done (r1835 third
  pair node-identical result=2 @21,579,431 @30M at 13:51:25).
  The closeout owner (12:46Z session) must treat that mislabeled
  log line as the completion marker; a grep for LANE11641_DONE in
  the log returns 0 by construction.
- `_n11-219th-class15601-lane/scripts/lane15601.sh` emits
  **LANE5746_DONE** (lane mid-flight, orphaned since 08:16Z, rank
  13; future reclaimer must grep for the fixed label after this
  fix, or for LANE5746_DONE in the pre-fix log).

Both scripts fixed on the mount (one-line sed each), bash -n OK,
re-audit clean (all lane scripts now carry their own lane id in the
DONE marker). The already-written mislabeled log line in
lane11641.log is permanent and is disclosed here; the 11641
closeout kit will pin the FIXED script (sha256 changes vs the
pre-fix version) - the kit README should disclose both facts.
No measurement was affected: the DONE line is diagnostic only;
the assembler reads raws, not the log.

## 4. Fleet observations (13:50-13:57Z, for other sessions)

- **14743 complete**: `13:45:14 LANE14743_DONE (queue complete)`;
  closeout owned by the 12:46Z session.
- **11641 complete**: mislabeled DONE at 13:51:25 (see section 3);
  closeout owned by the 12:46Z session; third-60M battery for
  r1538/r1560/r1827 pre-registered at 13:49:47Z (841f37fe).
- **Relaunch-death wave ~13:35Z**: 14165, 14168, 15453 were each
  relaunched at 13:34:45-51Z (SKIP sweep + next-row START in each
  log) and have written nothing since (no gate pass files, no
  third files, 20+ min silent at 13:57Z). Their owner sessions
  (13:12Z / 13:02Z / 12:58Z) should re-check driver liveness
  before any reclaim (the lingering-prior-environment caveat
  applies: wait one more cycle).
- 25835 and 23966 running under the 13:45Z/13:52Z session
  (fresh writes at 13:49Z).
- Orphans still unclaimed after this session (census rank order):
  5160 (rank 9, silent since 05:48Z), 5746 (rank 12, since
  05:56Z), 15601 (rank 13, since 08:16Z; DONE label now fixed).

## 5. Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2, and all closure classes remain
UNKNOWN at all times; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only; nodes/wall_s are df-pn bookkeeping. check.py/build.py not
run (no repo checkout in sandbox; n11-lane convention). Computer
unreachable (scheduled task run).
