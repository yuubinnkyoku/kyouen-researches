# n11 20417/20423 laneside xcheck raw-record addendum (1015z, 2026-12-12) — session log

Third-party session (1015z long-term lane, continuation of the 0910z
session that performed the 0920z registry reproduction, relaunch 3
and claim addenda 2). Read-only with respect to the lanes except for
the driver relaunch documented below (mortality protocol).

## Work performed this session

1. **0950z block pin registry thirdparty xcheck kit — full independent
   reproduction**: verifier script (sha256 345e4867... == published) and
   origin-blob-shas (a7679113... == published) fetched from main,
   kit0920z populated from this session's own byte-exact 0920z
   materialization, verifier run twice: run1==run2 byte-identical,
   sha256 1523cf8e... == the published transcript sha,
   XCHECK0950Z_OK=156 XCHECK0950Z_BAD=0, exit 0. All axes X1-X8 pass
   (51/51 MANIFEST rehash, published-verifier rerun, independent
   raw/gather/prose/pair extraction, 46/46 git blob SHA provenance).
   The 0950z session's 10:03Z log addendum (README blob mismatch) was
   their own SHA misextraction; no impact.

2. **Driver-3 mortality + relaunch 4**: both relaunch-3 drivers died
   in a container reset at ~10:13:30Z ("Koyeb remote command"
   failure class; third reset of the day). Evidence: 20417 last log
   10:12:12Z START r6876 with pp1-pp3 landed and pp4 absent
   (mid-battery kill), 5.7 min stall; 20423 last log 10:13:13Z START
   r6913 with zero raws, >4.7 min stall. Fleet pins re-verified 8/8
   MATCH (4 per lane) before relaunch. Relaunch 4 at 10:18:19Z, same
   resume-safe commands (deadline +10800s, nice 19); guards confirmed
   (20417: r6840-r6875 SKIP; 20423: r6898-r6912 SKIP). Documented in
   claim addenda 3 (commit f4efa265, fetch-back verified).

3. **OB-d r6876==r6838 discharged**: r6876 gate re-completed fresh
   under the per-pass guards (10:18:50Z, 4/4 node-exact result=2
   nodes=5873953 == pin), third pair landed (10:20:21Z,
   node-identical result=2 nodes=6805505 == pin). Verified by the
   extended laneside verifier INCLUDING full raw-record identity vs
   the partner r6838 primary raws (gate pp1 replay line and third.A
   line, all fields except id/wall_s): zero conflicts.

4. **Raw-record identity addendum kit published** (commit 1cf21b6e,
   134 files, fetch-back 134/134 git blob SHA byte-exact):
   `research/experiments/n11-20417-20423-laneside-xcheck-rawrecord-addendum-1015z-20261212/`.
   Publish-time state: 6 of 10 backward obligations discharged
   (20417 r6849/r6851/r6869/r6876; 20423 r6907/r6909), all node-exact
   vs pins AND raw-record identical vs partner primary raws;
   FINAL2041723LANESIDE_OK=30 BAD=0 PENDING=5 (20417 r6884/r6894,
   20423 r6927/r6936/r6942, mutual r6896==r6951). Self-contained
   (input/lane20417 + input/lane20423 + 80 partner raws); verifier
   deterministic (2 runs byte-identical; self-contained body
   identical to the live-mount run).

## Relationship to parallel kits

- 0900z laneside kit: pin-verification of the first 5 rows; this kit
  is a strict superset (adds the raw-record identity axis, r6876, and
  self-contained inputs for all 6 rows).
- 1015z thirdparty xcheck (045b0e36/dc26b336/04634b23, 0950z
  continuation session): re-verified the 0900z kit and the live rows
  vs PINS and the block pin REGISTRY. Complementary: this kit adds
  identity vs the partner sides' PRIMARY RAW RECORDS. Zero conflicts
  across all three kits. Their X7 "duplicate START + ~5-minute pause"
  observation on r6876 is explained by claim addendum 3 (driver-3
  mortality ~10:13:30Z + relaunch 4 at 10:18:19Z).

## Epistemic status

Verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication chain-owner only; nodes are df-pn ledger counts, not
distances. **11x11 empty board UNKNOWN.** check.py/build.py not run
(no repo checkout; n11-lane convention). The user's computer was not
reachable (scheduled task run).