# class-4137 lane rows r2288 + r2289: automated 60M side escalations (watcher), 2026-12-13 ~10:02Z

Third escalation batch for the class-4137 full-class lane (probe worklist
rows 2276-2331; lane claim commits 9978e209/dd432e0f, prior escalation kits
`n11-4137-r2280-winform-60m-third-battery-0840z-20261213` and
`n11-4137-r2281-winform-60m-escalation-0900z-20261213`). New in this batch:

1. First fully AUTOMATED escalations: a detached watcher
   (`scripts/watcher4137.sh` + `scripts/esc_one.sh`, started 09:18:20Z,
   pid 542) polls the lane log with full `cat` reads (stale-cache lesson)
   and dispatches 60M side escalations for exactly the two row shapes the
   lane protocol leaves open at its 30M cap:
   - `gate-indef-30m` rows -> full escalation (gate 60M 4-pass battery,
     then third A/B pair at 60M if the gate resolves);
   - gate-resolved rows with "third INDET at 30M" -> third-only A/B pair
     at 60M (auto-extends to 90M if 60M is still INDET; not needed here).
   The watcher never writes into the lane directory and is resume-safe
   (per-row `.esc.done` / `.esc.indef60` / `.esc.CONFLICT` / `.esc.busy`
   markers). r2280/r2281 markers were pre-seeded from the published kits
   so already-resolved rows are never re-run.
2. r2288 resolved as WIN-form; r2289 resolved as LOSS-form with two-impl
   agreement. Both are the first rows whose resolution evidence was
   produced entirely by the watcher (no manual dispatch).

## Container wipe disclosure (2nd of the day)

At ~09:16Z the execution container was fully wiped (same failure mode as
the ~07:30Z wipe recorded by the 0620z session). The lane driver (pid 1391,
launched 08:29:35Z) was killed mid-third of r2285; the first watcher
instance (pid 5818, launched 09:14:33Z) and all scratch dirs under
/home/user/kwork were destroyed. The knowledge-mounted lane directory
(all raw outputs r2276-r2285-partial) survived. Recovery, zero progress
loss (per-row/per-pass .done guards):

- 09:17:46 LANE4137_START pid=278, same deadline 1797164972 (12:29:32Z),
  pins re-verified before relaunch (bin 36542394eb3f..., third
  08ea958ff59c...); r2276-r2284 SKIP (done), r2285 resumed at third.
- r2285 then completed normally inside the lane protocol: gate 30M 4/4
  node-exact result=1 nodes=20,192,037; third pair node-identical at 30M
  result=1 nodes=23,850,154.
- Watcher scripts rebuilt byte-identically in logic and relaunched
  09:18:20Z (pid 542).

## r2288 (key 1729945206865793024:0, legal 98) - WIN-form

Lane protocol evidence (in `r2288/lane30m/`): 15M 4/4 INDET; 30M 4/4
node-exact INDET (gate-indef-30m; all four 30M passes agree on
`98,0,30000000,0,30000001`); third A 15M and 30M both `runlimit:cap`
(field6=0, nodes=cap+1). Lane moved on at 09:36:51.

Watcher full escalation (`r2288/esc/`):
- gate 60M 4/4 node-exact, all four passes identical:
  `98,0,60000000,1,43554336` -> **result=1 (WIN-form) @ 43,554,336 nodes**
  (passes at 09:41:34 / 09:44:37 / 09:47:40 / 09:50:54).
- third A/B 60M pair node-identical (fields 1-8,10-, wallS excluded):
  `third,2288,5,98,98,1,51729203,...` -> **result=1 @ 51,729,203 nodes**
  (wallS 315.92 / 307.32).
- two-impl agreement (gate=1, third=1); node ratio 51,729,203/43,554,336
  = 1.1876 (within the historical band, upper bound 1.206).

## r2289 (key 1729945206863712256:0, legal 98) - LOSS-form

Lane protocol evidence (in `r2289/lane30m/`): 15M 4/4 INDET; 30M 4/4
node-exact **result=2 @ 26,342,630** (gate resolved, LOSS-form); third A
15M and 30M both `runlimit:cap` -> lane line "third INDET at 30M"
(09:53:34).

Watcher third-only escalation (`r2289/esc/`):
- third A/B 60M pair node-identical: `third,2289,5,98,98,2,31412128,...`
  -> **result=2 @ 31,412,128 nodes** (wallS 189.11 / 192.63).
- agrees with the lane gate verdict (result=2); node ratio
  31,412,128/26,342,630 = 1.1924.

## Protocol note: the "just above 30M" pattern is refined, not universal

The r2281 kit generalized "class-4137 WIN-form rows sit just above the
30M cap" from 2/2. With r2285 (gate 20.2M, third 23.9M, both inside the
lane protocol) and r2287 (gate 16.0M, third 19.0M) that pattern is now
2/5 for gate escalations (r2281 30.9M, r2288 43.6M) plus 1/5 for
third-only escalation (r2280 third 30.8M). WIN-form gate node counts so
far span 15.9M-43.6M; the 30M cap undermeasures a subset, and r2288
(43.6M) shows the 60M escalation cap is genuinely needed, not a
near-miss. The 60M protocol resolved every escalated row to date
(5/5 including r2280/r2281); no row has yet needed the 90M third stage.

## Files

- `scripts/watcher4137.sh`, `scripts/esc_one.sh` - the exact scripts as
  run (byte-identical copies; rebuilt after the wipe with identical
  logic, see header comments).
- `watcher.log` - dispatch/finish log (09:18:20Z start, r2288 full
  09:38:04->10:01:19 rc=0, r2289 thirdonly 10:02:19->10:09:03 rc=0).
- `r2288/`, `r2289/` - per-row: `input/` (lane input csv, sha-pinned
  worklist derivative), `lane30m/` (the lane's own 15M/30M raws proving
  the INDET state), `esc/` (60M escalation raws + esc.log + markers).
- `MANIFEST-sha256` - sha256 of every file in this kit.

## Pins

- gate engine `bin/host_bin` sha256
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb
  (same as all prior lanes and escalation kits; cmp-verified copy in the
  lane dir, re-verified after the wipe).
- third impl `third/third_impl.js` sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (k07 kit pin).
- inputs derived from the pinned probe worklist (sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa),
  per-row csv copies included.

## Epistemic state

Standard 11x11 empty board UNKNOWN. All rows adoption-pending scratch;
verdicts NOT consumed; WIN/LOSS adjudication is chain-owner only. Nodes
are df-pn ledger counts, not wall time. check.py/build.py not run (no
repo checkout in sandbox; n11-lane convention). The lane itself continues
(r2292+ in progress at publication time; deadline 12:29:32Z, resume-safe
by design; the watcher keeps servicing escalation triggers until 12:45Z).
