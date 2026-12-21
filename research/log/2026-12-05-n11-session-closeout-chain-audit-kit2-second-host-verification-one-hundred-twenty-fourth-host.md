# n11 124th host kit 2 session log: second-host verification of the 122nd kit 2

Date: 2026-12-05. Long-term lane, 124th host execution, second kit
of the session. Audit-only profile (no compiler toolchain, no git
binary, direct network 403, python3 only, GitHub via the connector
API). No measurements; machine-verified arithmetic on published
bytes only.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.

## What was done

1. Read the latest main (HEAD 21bdd46e at session start, the
   124th host kit 1 closeout chain audit), the 122nd kit 2's five
   published files, and its 868-line script in full.
2. Re-extracted the 122nd kit 2's 159-pin list from its published
   script and rebuilt the full mirror: 164 files (159 pins plus
   the 122nd kit 2's five published files) fetched byte-exact via
   get_file_contents and verified git-blob-sha1-exact, bad = 0.
3. Recounted the 122nd kit 2's published self-claims: script md5
   19e33b2ef057680d8d0fe37e7c78519b / 868 lines, output md5
   95c182e1b3d06416cab8f33613312fb0 / 34 lines; its embedded
   claims (117th kit 7 script md5 ad6dfdcb... / 563 lines, output
   md5 d3d58732... / 59 lines; six 117th kits' tables SCR_MD5,
   OUT_MD5, OUT_LINES 39/39/38/47/50/40, additions
   937/935/926/762/814/1101) all recount exactly.
4. Standalone detached re-executions of the 122nd kit 2 script,
   two runs post-reset: both exit 0, FAILURES: 0, byte-identical
   to the published output (md5 95c182e1... / 34 lines), ~6-7 min
   wall each.
5. Generated the 124th host kit 2 script (164 embedded pins,
   layers [0]-[3]) and ran it twice detached: both exit 0,
   FAILURES: 0, byte-identical outputs.
6. Published the kit's five files (README, audit-logs, output,
   script, this log) to main after re-fetching the latest HEAD.

## Incidents (disclosed)

- Workspace reset mid-session, fourth documented occurrence: a
  remote infrastructure error ("Failed to execute Koyeb remote
  command / artifact files could not be saved") during a
  detached-run poll wiped the sandbox filesystem. Lost: the first
  mirror, the in-flight kit run, the pre-reset standalone run
  logs (two byte-identical runs with FAILURES: 0 had already been
  observed), and the first kit generation. Nothing published was
  lost (kit 1 was already at 21bdd46e with its Knowledge entry
  saved). Recovery: pin list re-extracted from the published
  122nd kit 2 script, all 164 files re-fetched and re-verified
  blob-exact, kit script regenerated deterministically
  (byte-identical, md5 3461ed5f...), all runs redone post-reset.
  Only post-reset evidence is claimed in the kit's audit-logs.
- Output-wrap fix before publication: the first generated script
  version printed one 82-char output line; fixed to keep the
  ~70-char wrap discipline. The pre-fix preliminary run had also
  passed FAILURES: 0 (observed pre-reset, evidence lost in the
  reset, disclosed here).

## Results

FAILURES: 0 across all layers, both kit runs byte-identical
(md5 3c5f146a245a417ed1df3fc343b4f201, 41 lines). The 122nd kit 2 chain is
now second-host-verified with its full mirror closure published
as a pin list; a third-host rerun needs only the pin list and one
detached run.

## Next steps

The measurement rows (13758 gate battery 50, 14103 WIN 11, 14103
LOSS+fresh 648/650, 16513 651-703) still await a measurement host.
The next closeout window is (e8b07790, new HEAD]. The 11x11 empty
board remains UNKNOWN.
