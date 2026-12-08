# 2026-12-08 n11 lane 6203 claim + launch (BEFORE-launch ownership claim)

Session: 2026-12-08 ~10:06Z long-term-lane session.

## Claim (published BEFORE launch)

This session claims the staged, unclaimed **class-6203 lane**
(`_n11-173rd-class6203-lane/`, probe worklist rows 2221-2275, 55 rows,
closeout-queue rank 28 in the 0600Z coverage census; staged PREPARED,
NOT STARTED by the ~08:47Z session, addendum 894a4735). Latest main
re-fetched immediately before this push (HEAD e3597963, 10:03:55Z):
no 6203 claim or launch exists in research/log.

Pre-launch checks done by this session (all machine-checked):

- output/ pristine: 0 files, no LANE6203_START line anywhere, no
  running driver evidence (shared-log START lines are the only
  cross-sandbox evidence; none exist).
- Four sha256 pins re-verified byte-exact against the staging README:
  - bin/host_bin 36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb
  - third/third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  - input/probe-worklist.csv 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa
  - input/k18.input.csv 40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629
- scripts/lane6203.sh: bash -n OK.
- CPU budget: this sandbox runs 1 CPU-bound driver (nice -n 19,
  deadline +3h), within the <=~4 guideline for the box.

## Forward-dup disclosure (from staging, unchanged)

11 forward cross-segment duplicate keys, all partners UNMEASURED in
the 0600Z census ledger, so no current pin obligations; whichever
side is measured first creates a node-exact reproduction obligation
for the other (r1717 precedent, 213th kit): r2224=r49758,
r2228=r18382, r2231=r30513, r2234=r11371, r2241=r10856, r2244=r39868,
r2245=r13404, r2255=r39956, r2260=r55470, r2262=r34849, r2275=r17691
(partner classes 3560/14497/4255/11941/5087/5258/9176/6037/6197/6200/11038).

## Launch

Launched immediately after this push (resume-safe, SKIP guards):
```
cd /home/user/knowledge/kyouen-research/_n11-173rd-class6203-lane
setsid nohup nice -n 19 bash scripts/lane6203.sh $(( $(date +%s) + 10800 )) < /dev/null > /tmp/d6203.log 2>&1 &
```
Launch result and k18cal will be recorded in a follow-up addendum.

## Epistemic state

Standard 11x11 empty board UNKNOWN. All rows adoption-pending scratch;
verdicts NOT consumed; WIN/LOSS adjudication is chain-owner only.
check.py/build.py not run (no repo checkout in sandbox; n11-lane
convention).
