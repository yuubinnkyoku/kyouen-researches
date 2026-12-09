# n11 r5796 third-60M battery CLOSED kit: second-session re-parse (2026-12-09)

Independent third-party re-parse of the r5796 third-60M battery CLOSED kit
(main commit `210a6b6d`, pushed 2026-12-09T09:10:28Z by the owner session).
This re-parse was executed by a different session (started ~09:13Z) and does
not reuse the kit's own verifier logic: `reparse_r5796.py` (Q1-Q14) re-derives
every fact from primary sources only.

## Result

**REPARSE_OK=15 / REPARSE_BAD=0, two runs byte-identical**
(`output/reparse-output.txt`, `output/reparse-output-run2.txt`).

r5796 two-impl closure confirmed from primary raws by a second session:
gate WIN(1) @25,477,263 @30M (4/4 pp node-exact, re-derived from the 14165
lane mount) + third WIN(1) @30,404,725 @60M (A/B pair node-identical, clean,
second 16,228,333). Third/gate node ratio 1.1934 (family-consistent).
r5796 is the first WIN(1)-gate third-60M battery in the recorded family;
the prereg's WIN(1) prediction held.

## What was checked (Q1-Q14, all from primary files)

- Q1 transport: all 14 kit files fetched from main a second time and
  git-blob-SHA1-verified byte-exact (2nd transport).
- Q2 provenance (new machine fact): all 8 kit copies (battery.log, A, B,
  A.err, B.err, third_impl.js, third60m_r5796.sh, input csv) byte-identical
  to the knowledge-mount originals (`_r5796-third60m-battery/`, 14165 lane
  input).
- Q3 engine pin: sha256(third_impl.js) == 08ea958f... for BOTH the kit copy
  and the 14165 lane copy (fleet pin).
- Q4 pinned-verifier rerun: the kit's own verify-third60m-r5796.py executed
  twice in this session, exit 0 both times, byte-identical to each other AND
  to the kit's published verify-output.txt.
- Q5 pair + verdict semantics re-derived from mount originals (not kit
  copies): A/B node-identical on fields 1-8,10- (walls 286.38/345.13
  excluded); result=1, nodes 30,404,725 < cap 60M, clean, key
  1297036692682702880:65538, legal 87, quads=95670, ttOverwrites=26,210,421,
  memoPower=22.
- Q6 worklist: pinned probe-worklist.csv sha 202992f5... verified; r5796 row
  facts (key/legal/serving class 14165) verified; key unique across all
  63,759 rows (no dupkey partner, full scan).
- Q7 gate two-impl: r5796.done "1 25477263 30000000"; 4/4 pp replay lines
  re-parsed at 30M, node-exact 25,477,263, keys match; .err files empty;
  gate verdict 1 == third verdict 1 (no conflict).
- Q8 escalation raws: in-lane third 15M (@15,000,001) and 30M (@30,000,001)
  both runlimit:cap INDET + r5796.third.done "0 30000001 30000000 indef"
  (the battery's 60M attempt was the first decisive one).
- Q9 battery.log: exactly 1 BATTERY_START (08:56:22Z, deadline 1796816700
  armed) and 1 BATTERY_END; A done 09:01:09Z, B done 09:06:58Z; summary
  lines byte-equal the raw A/B lines; pair line present.
- Q10 prereg-before-launch: prereg e373b101 GitHub committer date
  2026-12-09T08:56:11Z (fetched via the GitHub API this session) strictly
  precedes BATTERY_START 08:56:22Z (11 s).
- Q11 MANIFEST-sha256: all 9 pins recomputed from the staged kit copies,
  byte-exact.
- Q12 driver script: run_row 5796 1297036692682702880 65538 87 matches the
  worklist row; CAP=60000000, --wallcap=10800, NO nice on the node
  invocation line, resume-safe SKIP guard, engine-pin check, clean END.
- Q13 ratio: third/gate = 30,404,725 / 25,477,263 = 1.1934.
- Q14 kit self-pair: published verify-output.txt == verify-output-run2.txt
  byte-identical (same git blob 68253432...), VERIFY_R5796_BAD=0.

## Checker-bug disclosure (honest reporting)

The first run of this re-parse had 2 FAILs, both checker-side bugs (no kit
defect): Q10 compared "2026-12-09T08:56:11Z" vs "2026-12-09 08:56:22" as raw
strings (the literal 'T' sorts after ' '), and Q12 flagged the word "nice"
inside the driver script's own comment ("NO nice (nice 19 starves under
load)"). Both were fixed in the checker; the kit was never modified.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third-move
{100,108}, S2, and all closure classes (14165 included) remain UNKNOWN at
all times; verdicts not consumed; this row remains adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only; nodes/wall_s are df-pn
bookkeeping, not game outcomes or distances; check.py / build.py not run
(no repo checkout, customary disclosure); computer unreachable
(scheduled-task run).
