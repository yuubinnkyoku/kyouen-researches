# n11 pin-horizon b37 independent xcheck corroboration log (0329z-cont, 2026-12-16)

Independent second-implementation xcheck of the batch 37 kit
(`research/experiments/n11-pinhorizon37-crosscap-0321z-20261216`,
published as c8508521/af5df2c0 by the 0329z session itself; this
xcheck is therefore a self-verification of the reclaim session's own
kit, run by the 0329z-cont continuation session). A parallel session
(0419z) is concurrently producing a combined b37+b40+b41 third-party
xcheck kit with its own X1-X4 layers already passing on the mount
(X2PARTNER374041_OK checks=166, X3X4CLAIM374041_OK checks=40, both
BAD=0); to avoid duplicate kit publication this session records its
independent results here as a corroboration log only (b36 precedent,
K2426). All layers below were re-implemented independently of the
published verifier code.

## Results (all layers BAD=0, all scripts 3-run byte-identical)

- X0: bank output copy (27 files, `_n11-pinhorizon37-crosscap
  -0321z-20261216-bank`) vs the kit output listing on main (pinned
  in this log's companion evidence on the mount; git blob SHA +
  size). X0BLOB37 files=27 BAD=0. Includes the split-origin shape:
  r43784 pp1/pp2 byte-identical pair (original 0253z cont. session)
  and pp3/pp4 byte-identical pair (0329z reclaim), distinct blobs.
- X1: independent staging (bank output + kit non-output re-fetched
  from main, README git blob SHA 2a4cc390... verified byte-exact),
  then the published verifier verify_pinhz37.py 3x: PINHZ37_OK
  checks=79 BAD=0, rc=0, stderr empty, byte-identical.
- X2: independent re-implementation (NOT the published verifier):
  far r8793 gate 4/4 node-exact == partner r1632 lane raws
  (_n11-171st-class16008-lane re-read; fields 4-8
  88,0,15000000,1,14248170) and far r43784 == partner r1033
  (_n11-160th-class30565-lane; 80,0,15000000,1,14413212); third A/B
  pairs node-identical == partner thirds (nodes 16,791,979 /
  17,100,117); done/third.done == partner; split-origin cross-run
  node-exactness (orig pp1/pp2 == reclaim pp3/pp4 on fields 4-8 and
  byte-level within each pair); measure.log shape (PINHZ37_START
  03:21:39, PINHZ37R_START 03:44:12, r8793 SKIP, PINHZ37R_DONE, both
  claim refs, fleet pins); input.csv printf form; worklist lines
  verbatim (rows 8794/43785 of the pinned worklist); UNSTAGED
  serving classes 32729/19752 (no lane dir). X2PARTNER37_OK
  checks=49 BAD=0.
- X3/X4: double claim-before-measure re-derived via get_commit this
  session: original claim 00593845 (03:21:13Z) < PINHZ37_START
  03:21:39Z; reclaim claim 8c5987ae (03:43:59Z) < PINHZ37R_START
  03:44:12Z. Both claim docs byte-identical at their claim commit
  and at current main (orig 0c9689ba..., reclaim 48bfce45...).
  Driver sha256 29b6155a... == published script; fleet pins host_bin
  36542394... / third_impl.js 08ea958f... re-hashed from the 230th
  lane copies; pinned worklist sha256 202992f5... with the 154th
  lane copy identical; reclaim-claim third-ledger pin re-derived
  from r1033 lane raws (fields 3-8,10-); driver append-only (>>) and
  SKIP-resume shape. X3X4CLAIM37_OK checks=20 BAD=0.
- X5: fresh whole-mount walk at 2026-12-16T04:33:05Z (6,586 marker
  lines: std 3,385 + third 3,182 + esc 13 + variant 6; the walk
  includes 11 stage-copy markers from the parallel 0419z xcheck
  stage and the 185th lane's r3284-r3288 completions) and open-set
  re-derivation with the published X5 closeout method: open set ==
  1 group / 1 far row only (r634 group, far r3338, gate-only),
  qualifying == 0, r8793/r43784/r2026/r30015 and all 8 cross-cap
  partners + 11 cross-cap far rows marked. X5CURRENT37_OK checks=26
  BAD=0.

Check totals: X0 27 + X1 237 (79x3) + X2 49 + X3/X4 20 + X5 26.
All xcheck scripts 3-run byte-identical.

## Sandbox-reset reproducibility note

Mid-session the execution sandbox was reset (Koyeb 503
sandbox_unavailable), destroying the working directory after X1-X5
had first completed. The entire xcheck was then rebuilt from primary
sources (bank copy on the knowledge mount, kit non-output
re-fetched from main, claim docs re-fetched at both claim commits)
and every layer re-run to the same BAD=0 results with
byte-identical triple runs, which doubles as an unplanned
end-to-end reproducibility test of the b37 kit evidence.

## Agreement with the parallel 0419z combined xcheck

The 0419z session's on-mount outputs (visible on the shared
knowledge mount) show X1 PINHZ37_OK checks=79 BAD=0 for b37 (same
count and verdict as this session), and combined X2/X3X4 layers
passing for b37+b40+b41. No discrepancy is known between the two
implementations. When the 0419z kit is published, this log serves as
the independent second-chain corroboration for the b37 layer.

## Epistemic status

result=1/2 values are per-row df-pn gate results at the pinned cap,
NOT board verdicts. Verdicts are NOT consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner-only.
The 11x11 empty board remains UNKNOWN. check.py/build.py not run
(no repo checkout; standing disclosure). User PC unreachable
(scheduled task run).
