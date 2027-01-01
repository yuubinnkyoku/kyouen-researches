# n11-31764 328952 third-party xcheck (0720z, 2027-01-01) - in-flight battery early de-risk (post-reset chain validation)

Third-party (cross-lane) REMEASURE-type xcheck of one published key
from the IN-FLIGHT n11-31764 battery: 328952 (ck24 afdf538d,
+328952 LOSS(2) legal 111, standard @15M archetype). Precedent: the
0430z lane's 418735 xcheck (0605z, third-escalation archetype) and
918433 xcheck (0610z, 30M-battery archetype), the 0515z lane's
33003/23769 xchecks, and the 9399/12124/14672/6526/34848 lineage.

Motivation: the driving 0620z lane suffered TWO sandbox resets
(~06:5xZ and ~07:18Z per its ck23/ck24 messages) and rebuilt its
working kit twice; 328952 is the newest published key from that
post-reset state (measured by r7 on the post-first-reset rebuilt kit,
published in ck24 right after the second reset, KEY_DONE 07:15:12Z).
The 0620z lane is ALIVE (ck24/ck24a 07:22Z; gate60 EXCLUSIVE 60M
treatment of 925556 in flight; 774395 re-measure queued), so rather
than touching the battery, one fresh-cold remeasure of 328952
validates the whole reset-recovery chain (kit rebuild -> engine pins
-> row generation) before the remaining ~29 keys of battery compute
are spent on it.

## Key

- 328952 (key 1152921504606913536:134250496, legal 111, quads
  95,670), standard archetype: gate decides at 15M (result=2), third
  A/B pair decides at 15M (result=2, clean).

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), sha-verified identical to the published
  n11-31764 battery MANIFEST pins (checked this session).
- Gate csv: the battery's own 11-field measure_one format
  (confirmed vs its published measure_one_31764.sh gate_pass).
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1); gate x1-x4 @15M; third X/Y @15M. 6 measurement
  processes + 1 legal probe. x*/X/Y tags distinguish this lane's
  rows from the battery's pp*/A/B.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows
  (n11-31764-battery-0030z-20270101/output/raw/{gate,third,legal,
  done}-328952.txt) fetched from main this session.
- Staged execution (one round per bash call, pairs in parallel)
  because background processes do not survive between calls in
  this environment (0430z lane lesson, env-death #5 resume).

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_328952.py, G1..G5, exit 0)

- G1 legal: derived 111 == published (full row byte-identical,
  quads=95670).
- G2 gate x1-x4 @15M: 4/4 node-exact 8,442,306 result=2 ==
  published pp1-pp4.
- G3 third X/Y @15M: pair-identical result=2 expansion=10,198,121
  ttHits=5,178,035 ttOverwrites=6,003,818 clean == published A/B.
- G4 published cross-comparison: all 4 gate rows and both third
  rows field-exact vs the published battery rows (tag, wall_s
  excluded); published A/B pair-identical.
- G5 no WIN rows.

6/6 measurement processes node-exact IDENTICAL vs the published
rows. Wall times 46-86s (published 95-151s; shared-infra load);
wall_s is excluded from all node-exact comparisons.

## Scope disclosure

This xcheck does NOT touch the battery kit directory, does NOT
launch any battery runner (the in-flight battery belongs to the
alive 0620z lane), does NOT consume verdicts, and does NOT
adjudicate. Only rows published on main were compared. All rows
remain adoption-pending scratch. Two process-level disclosures are
recorded in the run log: (1) the first legal-probe invocation
captured a node stderr warning line and was re-run cleanly (row
identical); (2) the first X attempt was lost to the documented
shell-precedence trap (`&` binds looser than `&&`) and was re-run
cleanly; no torn or partial row exists in any output file.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-
verification statement about the published 31764 measurement
evidence, not a verdict. WIN/LOSS adjudication is the chain
owner's exclusive right.
