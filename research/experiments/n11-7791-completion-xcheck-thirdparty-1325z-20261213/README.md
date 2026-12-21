# n11 7791 completion kit third-party xcheck (2026-12-13 1325z long-term lane session): gather byte-exact reconstruction PASS, independent CSV assembler byte-identity PASS, MANIFEST 16/16 PASS

Full-face third-party verification of
`research/experiments/n11-7791-lane-completion-1200z-20261213/`
(the class-7791 lane completion kit, LANE7791_DONE 13:16:36Z),
performed entirely from repo-published data with an independent
implementation. The lane container was NOT reachable in this session
(scheduled task without the desktop app), which is precisely the
strongest setting for this check: every number below is re-derived
from the repo copy alone.

## What was verified (all machine-checked; transcript in output/)

1. **Gather full byte-exact reconstruction (684 sections, 212,060
   bytes).** scripts/rebuild_gather_7791_thirdparty.py re-assembles
   the entire published gather from the kit's own consolidated raws
   (raw-gate-passes.txt, raw-third.txt, raw-k18cal.txt), the CSV, and
   the kit output files, in `ls -1 | sort` order. Result: sha256
   d205ff407396b65e5e0c589d7da13d62520289ac146316e054a40b35ce21373a
   and git blob sha1 30afc3b23d0e2e3b9ac84837ffa2f75ed5f22966 both
   match the published gather. This proves simultaneously: the
   gather is internally consistent (every per-pass pp.out, third A/B,
   .done, .third.done and k18cal section concatenates exactly into
   the published consolidated raws), the CSV verdict/nodes/cap
   columns agree with the .done/.third.done markers, and the six kit
   output files embedded in the gather are byte-identical to the
   published ones.
2. **Independent CSV assembler byte-identity.**
   scripts/xcheck_7791_thirdparty.py re-derives results-gate-7791.csv
   from the raws with a from-scratch implementation (no kit script
   reused): byte-identical to the published CSV (sha256
   e7788b30668e8bfc67e9bdf4bcd266167cac0699efb731ac86eec2b8d31309b1).
3. **26 structural invariants PASS** (see transcript): 896 gate lines
   = 224 passes x 4 lines; 4-pass node-exactness on
   order/id/stones/legal/is_or/budget/result/nodes/key for all 56
   rows; 112 third lines with A/B pair identity except wallS; log
   lineage (4 LANE7791_START with pinned bin 36542394eb3f7ab0 /
   third 08ea958ff59c3234, 56 START rows, 111 SKIP lines, DONE
   13:16:36Z); key/legal/verdict cross-consistency gate vs third vs
   START; 56 unique keys; verdicts in {1,2}; two-impl agreement
   56/56; win=1 (r2502) loss=55; k18cal gate pin 88,0,15000000,2,
   2794769 and third pin third,k18cal,5,88,88,2,3206199,1825665;
   r2502 WIN-form ratio 9229597/7829581 = 1.1788 (fleet band ~1.185);
   forward-dup pins r2504 (r3550, class 6372) gate 2 @2,589,016 +
   third 2 @2,964,101 and r2549 (r7149, class 9330) gate 2 @3,322,371
   + third 2 @3,804,910; the 7 pp1 done-wall +1s overrides
   (r2505/r2507/r2508/r2513/r2523/r2529/r2530) as a data feature.
4. **MANIFEST-sha256 16/16 PASS.** scripts/
   manifest_verify_7791_thirdparty.py recomputes sha256 for all 16
   files listed in the completion kit's MANIFEST-sha256 (README,
   gather, 7 output files, 7 scripts) from local copies fetched via
   the GitHub API and byte-verified against git blob sha1s: all
   match.

## Erratum notes (documentation only; no kit file altered)

- The completion kit README's step-2 line "896 gate lines (56 rows x
  16 passes incl. 30M escalations)" has an inaccurate parenthetical:
  896 = 224 passes (56 rows x 4) x 4 lines each, and no row escalated
  to a 30M gate (all 224 passes resolved at 15M; 30M appears only as
  the third-implementation cap). The counts 896/112/9 and every
  downstream number are correct.
- scripts/gen_manifest.py's docstring still says "150th-host
  class-31600 kit" (copy-paste remnant); the implementation is
  generic and its output MANIFEST verified 16/16.

Neither erratum affects any measured value, pin, or the gather. The
original kit is left untouched so its MANIFEST stays self-consistent.

## Scope limits (unchanged epistemics)

Standard 11x11 empty board UNKNOWN. Verdicts NOT consumed; all 56
rows remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes are df-pn ledger counts, not distances.
This xcheck validates internal consistency and reproducibility of
the kit from repo data; it does not (and cannot, without the pinned
binaries and worklist) re-execute the search. probe-worklist.csv
(r2504/r2549 partner-key identity) remains repo-external and is
carried on the staging machine-check record. check.py/build.py not
run (no repo checkout; n11-lane convention). Scheduled task; user's
computer not reachable.
