# Session log: ranks35 verifier live second-host re-execution, class 11426 (2250z, 2026-12-09)

Session: 2026-12-09 ~21:43Z long-term-lane scheduled task (no mount
access). Third deliverable of this session, after the r7784
third-60M battery third-party verification (`98d0e19b`) and the
frozen-scope census second-host re-execution (`d7a45d8c`).

## Chronology

1. Batched zero-transcription fetch of 9 files of the 1650z
   verifier kit (script + README + MANIFEST + inputs + fixture-pins
   + 3 fixture run1 outputs as padding to force the >100KB
   tool-result save). Byte-exact extraction; 8/8 pins of the
   fetched files verified against the kit MANIFEST (11 unfetched
   files are fixture/real-baseline outputs not needed for a live
   run). `verify_closeout_ranks35.sh` sha256 ==
   `c083eeb6...` (the pinned pre-registration blob), `bash -n` OK.
   Bring-up note: the first extraction attempt had a pin-dict
   key/value swap (checker-side, caught immediately by the
   KeyError, no wrong result produced); fixed before any
   verification output existed.
2. Run 1: `bash verify_closeout_ranks35.sh 11426` ->
   `CLOSEOUT11426V1_OK=270 BAD=0`, exit 0, stderr empty (13,895 B).
3. Run 2: byte-identical to run 1.
4. Cross-comparison: run 1 byte-identical to the 2150z session's
   published `verifier-live-run1.txt`/`run2.txt` (sha256
   `8ac79588...`), which this session had already staged and
   pinned during the census re-execution work.
5. P-block reading of the transcript: P5 preanalysis kit pin found
   in the synced knowledge root and matched (`a61123b2...`);
   P11 predictions 4/4; S6 mid-lane STATE identical.

## Finding

The first live mid-lane run of the pinned verifier is reproduced
byte-identically on a second host. Together with the census
re-execution (`d7a45d8c`), both instruments of the 2150z kit are
now second-host confirmed. The verifier remains ready for the
post-LANE11426_DONE closeout (2 runs, 300 s window each), which
stays with the session that observes the DONE line.

## Epistemic state

11x11 empty board **UNKNOWN**. Verdicts NOT consumed; WIN/LOSS
adjudication chain-owner only. check.py/build.py not run (no repo
checkout, per convention); computer unreachable (scheduled task).
