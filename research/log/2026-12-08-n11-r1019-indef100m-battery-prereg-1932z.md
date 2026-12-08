# 2026-12-08 n11 r1019 indef-100M battery pre-registration (BEFORE launch)

Session: 2026-12-08 ~19:32Z long-term-lane session (owner of the
class-25835 lane per claim
research/log/2026-12-08-n11-lane-reclaim-25835-1857z.md).

## Row state (machine-checked on the mount)

r1019 (class 25835, key 1152921504607928320:34359740416, legal 90)
resolved INDET on the gate at BOTH pinned caps under this
session's gen-15/16 driver: 15M 4/4 node-exact INDET (19:16:33Z)
-> 30M escalation -> **30M 4/4 node-exact INDET (gate-indef-30m,
19:30:03Z)** — the same signature as r985/r1009 before their
pinned 100M batteries (235th host kit 9a083773). The lane will
park the row (third A-only INDET at 30M per protocol); the row
cannot be resolved inside the lane. This battery provides the
pinned 100M resolution, following the 219th/221st/235th
precedent.

## Battery staging (machine-checked)

- Dir: `_n11-r1019-indef100m-battery-20261208/` (bin/third/input/
  scripts/output).
- bin/host_bin sha256 36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb
  (same pin as the 25835 lane and the 235th battery kit).
- third/third_impl.js sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (k07 pin, same as all lanes).
- input/k18.input.csv sha256 40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629
  (same pin as the lane).
- input/r1019.input.csv byte-identical to the lane's copy (diff
  clean).
- scripts/battery100m_r1019.sh: adapted by sed from the 235th
  battery's battery100m.sh (r985 staging copy); only BAT/WORK
  paths, ROW=1019, LO/HI/LEGAL (1152921504607928320 /
  34359740416 / 90), the third row label (r1019x100m) and the
  header comments differ; bash -n OK. Protocol identical: k18cal
  gate 2 passes + third prefix check, then gate 4 fresh-cold
  passes @100M (node-exact on replay fields 4-8), then third A/B
  pair @100M (node-identical on fields 1-8,10-). 4/4 INDET at
  100M -> recorded indef-100m, no further escalation. Resume-safe
  per-pass/per-stage guards.

## Launch plan (AFTER this pre-registration push)

Launch when a lane core frees (the 16008 driver is on its final
row; the battery then takes the freed core; nice -n 19, deadline
+2h). Resume-safe; on env reset a successor relaunches with the
same command:

```sh
cd /home/user/knowledge/kyouen-research/_n11-r1019-indef100m-battery-20261208
setsid nohup nice -n 19 bash scripts/battery100m_r1019.sh $(( $(date +%s) + 7200 )) < /dev/null > /tmp/d1019b.log 2>&1 &
```

## Epistemic state

Standard 11x11 empty board UNKNOWN. r1019 remains
adoption-pending scratch; verdicts NOT consumed; WIN/LOSS
adjudication is chain-owner only. check.py / build.py not run (no
repo checkout; customary disclosure).
