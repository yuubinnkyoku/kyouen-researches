# 2027-01-01 0326z n11-33003 battery env-death recovery (long-term lane)

Sandbox env reset ~03:22-03:23Z (observed 03:22:46Z, kit dir gone)
killed runner r1 (pid 1157, launched 02:38:59Z) and wiped the local
kit. Zero published-evidence loss: 4/63 keys published through ck3
(60d5110b, 03:17Z); main is clean (no partial raws were pushed after
ck3).

## Dead local-only observations (disclosed, raws lost before publish)

- 939227: FULLY measured locally, KEY_DONE 03:21:57Z capres=15000000
  res15=2 (LOSS(2) @15M standard clean per the done marker and runner
  log tail; gate/third node counts lost with the container, never
  published). The r2 re-measure is the canonical measurement.
- 944703: partial - gate pp1-pp4 @15M all INDET (res15=0), 30M
  battery b1 done 03:09:52Z, b2 03:16:06Z, b3 03:22:22Z, b4 in flight
  at reset. No done marker, no published raws.
- 943172: launched 03:21:57Z, in flight at reset. No observations.
- runner-r1-0245z.log beyond the stake-time 3-line snapshot
  (published) is lost; its LAUNCH lines through 943172 are gone with
  the container. Published evidence unaffected.

## Recovery (this session, completed 03:26Z)

1. Full kit re-bridge from main: 15 kit files + 30 published raw
   files fetched byte-exact (base64 bridge, sha-verified); MANIFEST
   20/20 entries sha-match after restore.
2. k18cal REPRO bracket PASS 03:26:22Z: gate pp1/pp2 node-exact
   2,794,769 result=2 @15M, third 3,206,199 / 1,825,665 ttOv 66,792
   clean - lane pins reproduced exactly after the reset
   (cross-reset determinism witness, same engine pins
   jsreplay 845856175d / third_impl 08ea958ff5).
3. Runner r2 relaunched 03:26:24Z (pid 1561, setsid detached,
   maxpar 2, budget 100000s, STOP_AT_WIN, done-marker skip).
   Done-marker skip verified: first wave re-launches exactly the
   two lost keys 944703 + 939227 (the 4 published done keys are
   skipped). 943172 follows.

## Epistemic state

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
