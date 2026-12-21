# n11 in-flight preverify 34912 (BAD=0, read-only) + reclaim-claim row-range erratum

Session: 2026-12-08 16:41Z long-term-lane session (34912 lane
owner since the 17:05Z reclaim 62bed4cb). Published ~17:25Z.

## 1. ERRATUM to the reclaim claim 62bed4cb

The claim log states "class-34912 (rows 1331-1385, 55)". The
lane's queue.txt is **rows 1342-1395, 54 rows** (machine-checked
at this preverify; head 1342/1343, tail 1394/1395). The 1331-1385
range in the claim was this session's transcription error
(copied from a stale secondary source instead of the lane's
queue.txt); every other fact in the claim (death evidence 16:41Z
third.A timestamp, resume point r1380 third-B, pins, stale
guards, DONE label) is unaffected and was machine-checked
directly against the lane. The driver relaunched at 17:03Z reads
queue.txt itself and is measuring the correct rows (r1380 third
pair completed 17:04:31Z, r1381 next), so no measurement was
affected.

## 2. In-flight preverify of class-34912 (read-only, BAD=0)

`preverify_lane.py` (the fixed parser, byte-identical to the
published n11-lane-preverify-25835-16008-20261208 copy, commit
bc65310c) re-derives every row with raw transcripts from the
lane's output/ raws, without using the lane's assemble/consolidate
scripts. Report: `output/report-34912-1722z.txt`.

Results at 17:22Z (54-row queue 1342-1395):

- **40 rows measured, 40 WIN / 0 LOSS / 0 gate-indef-30m, BAD=0.**
  14 rows pending (r1382-r1395), r1381 gate-done/third-in-flight.
- Gate verdicts re-derived from the 4-pass transcripts: 4/4
  node-exact on replay fields for all 40 rows (one 30M
  escalation, r1369, reproduced node-exact); agreement with
  .done markers 40/40.
- Third pairs re-derived: A/B node-identical (wall_s excluded)
  on all 39 completed rows; two-implementation agreement
  (gate == third) on all 39.
- Key consistency vs the pinned probe worklist: 39/39 rows
  checked key_ok=True (r1381 gate key also ok, third pending).

34912 is so far a WIN-dominant segment (40/40). No verdict is
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (34912
included) UNKNOWN at all times.** check.py/build.py not run (no
repo checkout in sandbox; n11-lane convention).
