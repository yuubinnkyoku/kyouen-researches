# Session log: 18683 prereg kit third-party rerun (0500z long-term lane, 2026-12-12)

Fresh long-term-lane session (~04:45Z start). Worked items, in order:

1. **Repo state re-read** (latest main 86cccf90 at session start;
   AGENTS.md re-checked via connector; knowledge README consulted via
   the knowledge-root entry). Confirmed at start: 11779 done + verified
   (182e16e4 + repo-only rerun 4629de1d + third-party final census
   c5788472), official post-drain census 10th edition (069cc6a8,
   04:33Z) naming class 18683 the closeout-queue head, and the 0450z
   session's 18683 prereg obligations kit + lane launch claim pushed
   04:44:38Z (BEFORE launch). The 18683 lane driver started 04:46Z
   (owner session; k18cal PASS 04:46Z, r6666/r6667 gate+third done by
   04:48Z, r6668 30M escalation at 04:50Z) — lane NOT touched by this
   session beyond read-only observation.
2. **18683 prereg verifier third-party rerun** (the main item of this
   session): fetched all 13 published kit files from main into a
   fresh container; all sha256 == the kit's own MANIFEST pins
   (12/12); reran `verify_18683_obligations.py` twice without the
   mount (OK=21 BAD=0 NOTES=1, exit 0, stderr empty, run1==run2
   byte-identical; the 21 OK lines byte-identical to the published
   run1.log lines, difference = the 4 mount-dependent S6 lines only)
   and once with the live staged lane mounted read-only (the three
   staged-lane S6 content checks PASS independently; the fourth S6
   check, the output-EMPTY pre-launch guard, correctly reports BAD
   post-launch — 45 entries at 04:52:32Z — which is the guard working
   as designed, not a kit defect). Published as
   `research/experiments/n11-18683-prereg-thirdparty-rerun-0500z-20261212`.
3. **Lane-side obligation watch (read-only, ongoing)**: OB rows
   r6675 / r6677 / r6706 had not landed at publication time
   (r6668 in flight at ~04:53Z); lane-side node-exact checks of
   OB1/OB2/OB3 against the prereg pins are the next session's item
   once those rows' gate+third land (owner session checks them at
   assembly; an independent third-party lane-side check in the
   11779 laneside-xcheck pattern remains available).

Epistemic status: 11x11 empty board UNKNOWN; no verdict consumed;
WIN/LOSS adjudication chain-owner only; nodes are df-pn ledger
counts, not distances; check.py/build.py not run (no repo checkout;
customary disclosure); computer unreachable (scheduled task run).
