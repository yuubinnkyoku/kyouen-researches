# 2026-12-08 n11 r3005 indef-100m battery staging (pre-registration, BEFORE launch)

Session: 15:07Z long-term-lane session (owner of the 34197 lane,
claim 21872379). This pre-registers and stages the pinned 100M
battery for **r3005** (class-34197 segment, probe worklist rows
3004-3059), the segment's first gate-indef-30m row.

## Row facts (machine-checked at staging, ~15:40Z)

- r3005: key 10376293542535364609:67108864, legal=99 (worklist
  awk derivation = lane facts = lane log START line = raw
  transcripts, all agree).
- Lane gate: 15M 4/4 INDET -> 30M 4/4 node-exact INDET
  (r3005.done "0 30000000 30000000 indef", budget-exhausted).
- Lane third: A INDET at 30M (runlimit:cap, 30,000,001 nodes;
  B not run per lane protocol; third.done "indef").
- No exploratory 100M resolution exists for r3005 (unlike 25835's
  r985): this battery is the FIRST 100M attempt.

## Battery protocol (r985/r1009 indef-100m precedent)

Gate 4 fresh-cold passes @100M (node-exact on replay fields 4-8),
then third A/B pair @100M (node-identical on fields 1-8,10-,
wallS excluded). 4/4 INDET at 100M -> recorded indef-100m, no
further escalation in this battery. Resume-safe (per-pass .out
with "# replay_done" skipped; .done skipped). Reset-safe: outputs
on the knowledge mount, binary restored from kit bin. Verdicts are
NOT consumed; the row remains adoption-pending scratch.

## Kit pins (all verified at staging)

- bin/host_bin 36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb
- third/third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
- input/r3005.input.csv 19db0beff7c7ce63... (byte-identical copy,
  cmp-verified, of the 34197 lane's r3005.input.csv)
- input/k18.input.csv 40a6aa78aa4eb769... (fleet k18 pin; k18cal
  expects gate fields 88,0,15000000,2,2794769 x2 passes and third
  prefix third,k18cal,5,88,88,2,3206199,1825665)
- scripts/battery100m_r3005.sh 552ab427f5f88425... (bash -n OK;
  sed-adapted from the r1009 battery script staged by the parallel
  15:2xZ session, same protocol body)

## Launch

Launched immediately after this push in the same sandbox as the
15601 + 34197 lane drivers (3 CPU-bound processes on ~1 core, all
nice -n 19, deadline +4h; within the modest-parallelism budget):
```
cd /home/user/knowledge/kyouen-research/_n11-r3005-indef100m-battery-20261208
setsid nohup nice -n 19 bash scripts/battery100m_r3005.sh $(( $(date +%s) + 14400 )) < /dev/null > /tmp/d3005b.log 2>&1 &
```
If this session's environment resets, the battery dies but its
outputs persist; the resume-safe relaunch command is identical.

## Epistemic state

Standard 11x11 empty board UNKNOWN. The row remains
adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication is chain-owner only. check.py / build.py not run (no
repo checkout in sandbox; n11-lane convention).
