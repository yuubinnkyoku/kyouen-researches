# n11 156th host kit 2 (audit-only): second-host verification of the 149th host kit 5 (second-host verification of the 148th host kit 5, structural closeout chain audit of the second merge-bearing window (23801146, fe859c39] - 15 commits = 10-commit first-parent spine + 5 side arms, 4 merges, 106 path-instances, addsSum 14,744 / delsSum 15, 11 blob pins at the window head)

Experiment date: 2026-12-06. Long-term lane, 156th host execution, second
kit of the session. Audit-only profile identical to the recent hosts
(pure-python drivers, offline, no compiler toolchain assumptions).

## What this kit verifies

The 149th host kit 5 (the kit whose publishing commit 22fd58ed is the
dataset head record / continuity bound of the 149th kit 6 window audit
already re-verified by the 150th host kit 7 and, transitively, by this
host's kit 1). It re-verified, on an independent host, the 148th host
kit 5 - the structural closeout chain audit of the second
merge-bearing window (23801146, fe859c39]: 15 distinct commits =
10-commit first-parent spine + 5 side arms, 4 merges, 106
path-instances, window aggregates 106 / 14,744 / 15, strictly
decreasing spine committer dates with author == committer 15/15, 4
merge characterizations (07d6cacf == 80e5564e+674a23c2,
50493fa5 == 42e62ba0, c2ffea74 == 4055f2a9, 43e45348 == 0f4e1c30),
ancestry with the bound walk as an exact prefix of the head walk
(deepest continuation bf3e4eeb), and 11 blob pins at the window head.
This kit re-runs that verification on a third host, closing the next
gap of the "149th kits 5 and below" backlog left open by the 155th
host kit 3 resume.

## Method

1. Mirrors fetched fresh from main (connector get_file_contents,
   recursive): the 149th kit 5 payload 5 files (README, MANIFEST-sha256
   5 entries incl. the session log, driver, live-recol JSON, capture)
   and the 148th kit 5 window-audit payload 5 files (README,
   3-entry MANIFEST, driver, dataset JSON, capture - the capture is
   NOT a manifest entry, pinned separately and disclosed, same
   convention as the other window audits). All sha256 and git blob
   sha1 pins recomputed locally.
2. Continuity: the kit 5 driver source pins its own live-recol JSON
   sha256 (63dd0e4f...), the walk anchor ba680fa3 with the window head
   at current-HEAD offset 5, and the 148th dataset sha256
   (fe5bb774...); all equal to the mirror file hashes.
3. Live unchanged re-execution of the kit 5 driver, three runs:
   rc=0 all, byte-identical with each other and with the 149th host's
   published capture (sha256 3393cce8...), FAILURES: 0, output-sha256
   b6e07b4a... line. Each run re-runs the 148th kit 5 structural-audit
   driver twice from the mirror, so the 148th window-audit capture
   (358a6c87...) is reproduced on a third host transitively.
4. Negative controls, measured on this host before pinning: T1 (the
   kit 5 mirror's live-recol JSON tampered on disk with the same
   rewrite as the driver's internal N8: window head offset 5 -> 4)
   rejected rc=1 on exactly the two measured FAIL messages; T2 (one
   byte appended to the 148th mirror README) rejected rc=1 on exactly
   the four measured FAIL messages; T2b (one per-file addition of the
   148th dataset head record bumped) rejected rc=1 on exactly the
   seven measured FAIL messages; T3 fail-closed wrong-pin self-checks.

## Structural observations (disclosed)

- The 149th kit 5 driver has no own-README or own-manifest intake
  gate: a README tamper of the kit 5 mirror does not change its
  output. The own-payload integrity is carried instead by the pinned
  live-recol JSON (gate [3] of the driver, T1 here) and by the
  manifest/log pins checked by this verification driver.
- The kit 5 driver loads the 148th driver as a module (importlib), so
  running it writes a __pycache__ directory into the 148th mirror;
  the file-count gate of this driver excludes __pycache__.

## Result

All gates PASS on the fixed-point capture (3 runs byte-identical,
capture sha256 in MANIFEST-sha256). Chain facts re-derived inside the
live run: the window (23801146, fe859c39], spine(10)+side(5), the four
merge characterizations, the deepest continuation bf3e4eeb, the
aggregates 106 / 14,744 / 15, the 11 blob pins, and the walk anchor
ba680fa3 with the window head at offset 5.

Host counting after this kit: the 149th kit 5 capture (3393cce8...)
is reproduced by 2 hosts; the 148th kit 5 window-audit capture
(358a6c87...) by 3 hosts (two driver runs per kit 5 run).

## Epistemic state

Audit-only. Standard 11x11 empty board, 19 central-reply roots,
two-stone root {60,27}, third move {100,108}, S2 and all closure
classes (12643/13758/14103/16513 included) remain UNKNOWN at every
point of this kit. No verdict is consumed; all rows are
adoption-pending scratch; nodes/wall_s are df-pn bookkeeping. This
kit audits reproducibility of a repository closeout chain structural
audit and its continuity pins; it performs no game-theoretic
measurement and makes no claim about any verdict. check.py/build.py
not executed (sandbox without a repo checkout, disclosed per
convention).
