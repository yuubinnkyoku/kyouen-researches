# n11 long-term lane session 1505z (2026-12-14, start 15:00:27Z)

Session scope: fleet coordination + third-party xchecks. Three
publications this session: the class-5596 lane launch (claim
aea3bccf), the fwdpin+r2499mut third-party xcheck kit (ee8eed6f),
and the esc4725-harvest third-party xcheck kit (5a871859).

## 1. class-5596 lane (230th) launched as the 4th fleet driver

The 1455z reclaim session staged `_n11-230th-class5596-lane` (rows
2388-2443, 56 rows, FULL CLASS, dup-zero) as PREPARED NOT STARTED
("launch is the coordinator's call when a fleet slot frees"). This
session took that call: the fleet guideline is ~4 parallel
single-threaded drivers and only 3 were running (lane4725/6239/8247
under the 1455z session container, all verified alive and writing at
15:01-15:02Z), so the 4th slot is within the guideline now rather
than after lane4725 completion (hours away).

Pre-launch verification (all machine-checked, 15:03-15:05Z): the 4
fleet pins re-verified from the staged lane directory (host_bin
36542394eb3f7ab0... cmp-identical to the 6239 lane copy,
third_impl.js 08ea958f..., k18.input.csv 40a6aa78...,
probe-worklist.csv 202992f5...); driver lane5596.sh diff vs the
pinned lane6239.sh = lane id/paths/facts-filename/banners only;
queue 2388-2443; output dir empty. Claim published BEFORE launch
(research/log/2026-12-14-n11-class5596-lane-launch-claim-1505z.md,
commit aea3bccf).

Launch 15:04:09Z (setsid, nice 19, +14400s deadline safety stop,
resume-safe). k18cal gate OK (both passes `88,0,15000000,2,2794769`
node-exact, third prefix ok). Progress at 15:25Z: r2388-r2395
gate+third done (8 rows, all WIN(1)-form so far: r2389 1@10,183,339
/ third 1@10,183,339+... per lane log; r2390 1@8,438,043 / third
1@9,853,928; r2391 1@10,212,372; ... r2396 gate 1@8,421,909 in
third), ~2.5 min/row, on track for ~2h completion. All raws on the
knowledge mount (reset-safe); driver dies with this container and
is resume-safe on any mortality.

DOC-NOTE (minor, no action): the staging log/README date the
176th->230th rename to "~15:07Z" but the erratum commit 8a15fe60 is
timestamped 14:59:16Z; the rename evidently happened before ~14:59Z.
Doc-level only; no driver ever referenced the old name.

## 2. Third-party xcheck of the fwdpin + r2499-mutual side kits (XCHECK PASS)

Targets: `n11-forwardpin-side-1405z-20261214` (7557f1ba: r3550==r2504,
r7149==r2549 forward pins of lane7791) and
`n11-r2499-mutual-side-1425z-20261214` (2f5b50b8: r2499==r2560 mutual
pair, r2499 side). Kit:
`research/experiments/n11-fwdpin-r2499mut-xcheck-thirdparty-1510z-20261214/`
(commit ee8eed6f, fetch-back 5/5 MATCH).

**XCHECK1505Z_OK checks=319 BAD=0**, 2 runs byte-identical; negative
test (mutate r3550.done by one node) yields BAD=3. Published
verifiers re-run in this container: FWDPIN_OK 138 BAD=0 and
R2499MUT_OK 77 BAD=0, each 2x byte-identical and byte-equal to the
published verify-run1/2.txt.

Independently verified (zero import from the published verifiers):
transport 38/38 + 22/22 sha256 (empty .err via empty-hash pins);
dup groups re-enumerated from the pinned worklist (exactly 2 rows
each, s5_index/legal/serving_class match); worklist-lines files
verbatim; input.csv derivations exact; gate 4/4 node-exact re-parse
(budget + key lo/hi re-checked per pass); third A/B pair identity on
fields 1-8,10- with wallS actually differing; partner values
re-read independently from the lane7791/lane8247 mounts (all fields
except row id/wallS agree; witnesses byte-identical; partner gate
.done markers agree); bank copies byte-identical (27 + 14 files);
claim-before-measure ordering (f2b7bf15 14:08:04Z < 14:08:43Z;
7c68acfb 14:23:56Z < 14:24:35Z); log hygiene (both disclosed
two-invocation incident patterns exact); script hygiene (runtime
bin/third sha256 pins, nice 19, documented caps, no stale labels).

**Both dup groups re-confirmed FULLY-VERIFIED. No FINDING, no
DOC-NOTE.** The future lane batteries of classes 6372/9330 and
lane6239's r2499 remain the third context per the kits' own
obligations.

## 3. Third-party xcheck of the esc4725 harvest kit (XCHECK PASS) + lane4725 third-context cross-confirmation

Target: `n11-4725-residue-esc-harvest-1340z-20261214`
(4060b24a/328bf514/3cf05342 + provenance b7b69370; esc4725 battery
harvest, class-4725 residue rows r2348-r2354 @60M, orphan-reclaim
claim 876f21f9). Kit:
`research/experiments/n11-esc4725-harvest-xcheck-thirdparty-1510z-20261214/`
(commit 5a871859, fetch-back 5/5 MATCH).

**XCHECKESC4725_1510Z_OK checks=420 BAD=0**, 2 runs byte-identical;
negative test (mutate r2348.esc.done) yields BAD=2. Published
verifier re-run: ESC4725HARVEST_OK 754 BAD=0, 2x byte-identical,
byte-equal to published runs.

Independently verified: transport 95/95 (91 raws fetched from main;
bank cross-checked separately: all 91 bank files match the MANIFEST
pins); worklist re-derivation for rows 2348-2354; esc.log START
lines agree with worklist keys/legal; gate 4/4 @60M node-exact with
per-pass key re-checks; esc.gate/esc.done markers byte-exact
(incl. the "(gate r/n)" suffix); third A/B pair identity; verdict
agreement 7/7 (WIN/LOSS conflict 0); log hygiene incl. the r2350
resume evidence exactly as the README provenance describes
(12:22:09 cached-pass validation, third A 12:28:09 / B 12:34:06,
DONE 12:34:16).

**New: lane4725 third-context cross-confirmation** (encoded in the
xcheck as group X): the running lane4725 driver re-measures
r2348-r2354 in due order. At xcheck time (~15:20Z):
- r2349 / r2351 / r2352: lane .done AND .third.done **node-exact**
  with the harvest ledger (gate and third) — third independent
  context complete for these rows (r2312 precedent).
- r2353: lane gate node-exact (1 @13,439,694); lane third in
  progress.
- r2348 / r2350: lane gate+third INDEF @30M — consistent with the
  harvest's 60M resolutions (harvest gate nodes 34,048,432 /
  45,536,595, third nodes 40,628,988 / 53,482,469, all > 30M).
- r2354: not yet lane-measured.

No FINDING, no DOC-NOTE on the harvest kit.

## Fleet status at ~15:25Z

- lane4725 (1455z container): r2353 third @30M escalation in
  flight (15M INDET); r2348-r2352 done (see above).
- lane6239 (1455z container): r2454 gate done; r2451 resolved
  (gate 2 @14,476,296 @15M, third pair 2 @17,318,976 @30M
  pair-identical).
- lane8247 (1455z container): r2569 gate done.
- lane5596 (this session's container): r2388-r2395 done, r2396 in
  third. 4/4 fleet slots used.
- Parallel 1515z session (the 1455z session continuing) published a
  fleet-wide dup-pair cross-lane consistency audit
  (n11-dup-pair-crosslane-audit-1515z-20261214, 454bcc55/49d56e5a):
  98 fully-measured dup groups, verdict agree 98/98, gate node-exact
  98/98, third node-exact 84/84, CONFLICTS 0.

## Epistemic state

Standard 11x11 empty board remains UNKNOWN (unchanged). All results
this session are per-row df-pn gate/third results; nodes are ledger
counts, not distances; all rows adoption-pending scratch; verdicts
NOT consumed; WIN/LOSS adjudication is chain-owner only.
check.py/build.py not run (no repo checkout in sandbox; n11-lane
convention). User's computer unreachable (scheduled task run).

## Next resume

1. lane5596 (this session's driver) dies with this container;
   next session: reclaim-claim + relaunch (resume-safe, SKIP scan
   re-verifies guards; bank on knowledge mount is durable). At
   ~2.5 min/row the lane needs ~2h total; harvest on completion is
   the lane-owning session's right (start-time rule).
2. Monitor the 1455z-container fleet (lane4725/6239/8247): if that
   container dies, orphan-reclaim per the 1455z claim protocol.
3. Pin arming horizon: lane4725 r2380 arms r7038==r2380 (class-5842);
   lane6239 r2468 arms r2468==r3627 (9211); lane8247 r2580 arms
   r2580==r3646 (9211). None armed yet at 15:25Z.
4. The 1515z dup-pair audit kit is fresh (published 15:21-15:23Z);
   third-party xcheck candidate once its session is done.
5. 11x11 empty board stays UNKNOWN.
