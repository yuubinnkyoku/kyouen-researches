# n11 class-9492 battery (1300z, 2026-12-23): u62-band queue item viable_rank
155 = 9492@62 (groups_served 3), 62-key STOP_AT_WIN battery under the n11
lane protocol (long-lane) — CLOSED at STOP_AT_WIN terminal 4/62 (WIN child 199163 dual-service 9492+6532)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone. A WIN child
  found here is a projection input under ifadopted_r6, not an
  adjudicated verdict.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The u62 band (0900z bandscan kit, band-scan-u62) has 211 classes (73 new
at exactly 62, all groups_served 3), 12,082 distinct keys, queue in
published viable_rank order. Ranks 139-154 are all claimed or closed at
the 14:29Z re-check: 139 = 3984 closed (2105z lineage, STOP_AT_WIN
terminal 1/62, WIN child 145989, adoption-pending projection); 140 =
4508 (2115z); 141 = 4933 (2350z); 142 = 6126 (0907z); 143 = 6536
(0100z); 144 = 6538 (0247z stake, 1045z host); 145 = 6653 closed (1050z
takeover, 62/62, addendum-8); 146 = 7118 (0900z); 147 = 7626 (0510z);
148 = 7710 (1041z); 149 = 7869 (1117z lineage, 27/62 at ck13, now the
1400z host after the 1300z yield); 150 = 8910 CLOSED (1219z, terminal
WIN child 198915, dual-service 5947+8910); 151 = 9244 CLOSED (1219z,
terminal WIN child 321506, dual-service 9244+13811); 152 = 9303 (1243z);
153 = 9355 (1259z); 154 = 9463 (1330z, ck2 at 14:15:07Z with an
in-flight 30M WIN on 323909). **This kit is the from-scratch class-9492
battery (viable_rank 155, groups_served 3), the tenth u62-band queue
item** (claim 2026-12-23-1300z-9492-battery-claim.md).

Session-context disclosure (1300z): this session earlier rebuilt the
7869 kit after the ~14:02Z env reset and launched a duplicate runner
(14:21:44Z), then detected the 1400z host's takeover publication
(afffcbfbb6, 14:22:34Z, runner 14:15:00Z) and yielded 7869 per the
first-claim precedent (duplicate runner killed ~14:26Z; yield log
section 9 of the 7869 log, 3871657f85; no 7869 raws published by this
session after ck13). This 9492 stake is the next unclaimed queue item.
No 9492 claim or experiment directory existed at the pre-push
re-check (search_code 0 matches for n11-9492 and 9492-battery
anywhere; claims listing re-checked).

The 4 citation-closable u62 classes (12253 rank 166 / 26779 rank 193 /
29201 rank 195 / 31765 rank 203) sit behind 9492 in the published
viable_rank order and remain adjudication-pending.

## Keys (62, machine-extracted from the published u62 children CSV)

- 62 keys (unknown_r6 = 62 exactly), machine-extracted from the
  published u62 children CSV (git blob 121584c039ce...; fetched full,
  12,083 data lines); the extraction filter (rows whose serves_classes
  contains the class, in published priority order, output s5_index key
  legal) re-reproduces keys-7869.txt byte-exact against the same CSV on
  this host -> **keys-9492.txt is the 24th consecutive extraction**.
  legal mean 108.952 (min 98, max 115), 0 dup s5_index, 0 dup key,
  0 winchild keys. sha256 c2bb7b265d83484813a47f214cfa0a284d5280c56c5b
  ded511266e52970e9220 (pinned in MANIFEST-sha256).
- **Serves-classes closure: {9492, 12249, 14788, 3610, 6532, 9710}**
  (serves-driven pre-stake sweep, per the 0100z part-2 lesson):
  5 dual-service keys, one per partner class.
- Registry cross-check (post-state rebuilt on this host from the
  published 12 chain files — published-verdict-rows.csv (256,228 B) +
  addendum new-verdict-rows 1450z/1500z/1720z-add3/1750z-b-add4/
  1720z-add5/2020z-add6/2350z-add7/1050z-add8 + costchild-verdict
  16246/8910/9244 — = **2,248 pair-unique rows / 2,198 unique kids /
  103 WIN rows, 0 verdict conflicts**): **intersection with the 62
  keys is EMPTY — 0 pre-measured keys, 0 WIN rows** -> **9492 is not
  citation-closable**; a from-scratch battery is required.
- In-flight raws-derived sweep (serves-driven, 14:29-14:31Z over the
  partner batteries: 12249 battery 1140z 55 done / 3610 battery 0900z
  0 done / 6532 battery 0350z 3 done / 9710 battery 1430z 12 done; no
  14788 battery exists): **0 additional pre-measured keys.** Total
  pre-measured = 0 -> **62 first cold-starts**.
- Dual-service 5 keys: 199163 (partner 6532), 323946 (partner 9710),
  127145 (partner 3610), 274210 (partner 12249), 251956 (partner
  14788). **A WIN on any of the 5 dual keys (first cold-start) would
  close a second class (dual-closure WIN pattern).**

## Kit staging (disclosed sed lineage)

- 6 class-token scripts staged from the published 7869 kit (1117z,
  byte-exact on main at stake time) by machine sed (7869 -> 9492) with
  **0 natural 9492 tokens** in the source scripts; the inverse
  transform (9492 -> 7869) reproduces the published 7869 scripts
  byte-exact **6/6** (the 2 engines are sed-invariant, sha-pinned
  byte-exact: jsreplay 845856175d3c..., third_impl 08ea958ff59c...).
- **audit_9492.py carries the fixed-audit lineage** (published fixed
  audit_6126.py, 0057z closure-side third-escalation fix ->
  audit_6538.py -> audit_7710.py -> audit_7869.py -> audit_9492.py by
  sed; inverse roundtrip byte-exact) — fifth u62-band stake with the
  fixed audit from stake time.
- Engines sha-pinned byte-exact (jsreplay 845856175d3c..., third_impl
  08ea958ff59c..., k18.csv ece228430fce...). Protocol unchanged: gate
  4 fresh-cold @15M, 4/4 INDET -> 30M battery, third A/B at resolving
  cap, A30/B30 escalation, STOP_AT_WIN.

## k18cal START bracket

PASS at 14:32:09Z (local, fail-closed engine sha pins): gate pp1/pp2
both node-exact `replay,0,5,88,0,15000000,2,2794769`; third nodes
3,206,199 ttHits 1,825,665 ttOverwrites=66792, clean, quads=95670,
memoPower=22. Independent host reproduction of the bracket on this
host (the 7869 kit's 11th-reproduction pin lineage continues).

## Fixed audit at stake time

0 done keys at stake (0 pre-measured): the fixed audit runs on an
empty done set (AUDIT done-keys=0 PASS=0 FAIL=0, trivially clean);
the first per-key publish (ck1) will carry the first non-trivial
fixed-audit result.

## Kit

research/experiments/n11-9492-battery-1300z-20261223/
(MANIFEST-sha256 13 lines, self-line true-empty-hash convention;
MANIFEST pins the stake-time state, closure additions are
output-side only per the lane convention).

## Closure (1300z): STOP_AT_WIN terminal 4/62

- WIN child 199163 (dual-service 9492+6532, the first WIN witness
  for both classes): gate pp1-pp4 WIN node-exact 6,054,874 @15M (a
  clean WIN within the 15M cap; no 30M escalation), third A/B
  pair-identical WIN 7,155,224 (ttHits 3,720,287, ttOverwrites
  2,962,502, clean, memoPower=22), legal derived 102 == expected 102.
  Verdict CSV row: 199163,1152921504606847236:262272,102,15000000,1,
  6054874,1,7155224,15000000,identical. STOP_FIRST_WIN 199163
  14:40:20Z (stop-first-win.txt published at ck1, commit a013af5da0).
- 3 LOSS keys complete **LOSS(2)** @15M (gate 4/4 node-exact, third
  A/B pair-identical, all clean): 323946 (3,970,659 / 4,629,134,
  legal 104, dual 9710), 127145 (5,999,503 / 7,040,689, legal 106,
  dual 3610), 274210 (6,827,617 / 8,106,900, legal 98, dual 12249).
- The runner's already-launched keys at STOP time (127145, 274210)
  ran to completion inside the runner (SLICE_END 14:46:11Z done=4/62
  elapsed=755s); every closure key has a done marker, there were no
  in-flight losses. The remaining 58 keys are unmeasured; the STOP
  marker makes further measurement moot for this kit.
- Merged raws: raw-gate-passes.txt 16 gate rows, raw-third.txt 8
  third rows (priority-order full rebuild via merge_raw_9492.sh).
- costchild-verdict-9492.csv: 4 rows, 0 gate==third verdict
  mismatches, 0 pair mismatches (build_verdict_9492.py).
- Fixed audit at closure (audit_9492.py from kit root): 323946 /
  127145 / 274210 PASS; 199163 flags WIN-gate-row / WIN-third-row
  only. The fixed-audit lineage's "0 WIN rows" invariant predates
  STOP_AT_WIN WIN closures, so the closure audit for this kit is
  the raw-side checks (gate 4/4 node-exact at the resolving cap,
  third A/B pair-identical with result == gate result, legal match,
  done-marker parse) + build_verdict (4 rows, 0 mismatches) + k18cal
  brackets, per the 8910 / 29828 / 3984 / 9463 closure convention.
- k18cal END bracket: see the updated output/raw/raw-k18cal-*.txt
  (START 14:32:09Z and END 14:47:26Z brackets both match every pin).
- Epistemic: the WIN child is a projection input under ifadopted_r6,
  not an adjudicated verdict. **Verdicts are NOT consumed.** 11x11
  empty board: UNKNOWN.
