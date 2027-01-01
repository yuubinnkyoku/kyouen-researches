# 2027-01-01 1615z fast lane: bandlaws Addendum 3 (k=331..500 census, depth2 second phase transition at k=393)

Same session as the T18-EXACT push (commit c5239234) and the Addendum 2
push (commit 6f00ef4c). After Addendum 2 published its discriminative
forecast (w(331)=76, depth2 onset 333, depth3 onset 345), executed the
k=331..500 census with a generic range script.

## Work

1. census_range.py (generic, published into the kit): replaces the
   per-range hardcoded scripts; takes an open k-interval, builds a shared
   in-memory NumL table (a in [k_min+1, k_max+~150], v in {1,2,3},
   t in [0, k_max]), adaptive scan with the kit engine semantics verbatim
   (holes = 3 rows past band end). Checks C1..C10, fail-closed:
   C2/C3 verify the piecewise-refined depth2/depth3 laws (including the
   transition points discovered mid-run), C9/C10 certify the exact
   positions where the OLD laws break (break sets must equal the
   residue-class characterizations exactly), C8 = k=330 overlap
   (reproduces the published Addendum 2 endpoints w=75, d2=48, d3=19,
   holes=[] via a different code path).

2. Ran the census in chunks with a persisted pickle table (~90 MB,
   NOT published) because the single-shot run (~6 min) exceeds the
   300 s execution cap; the published JSON is the chunked run's output.
   Two full runs byte-identical.

3. 15 boundary pins verified via the direct (non-table) diff path with
   exact integer equality against the table path (up to ~1551 digits):
   around both transitions (d392(449,2)<0, d392(450,2)>0, d393(451,2)<0,
   d393(452,2)>0, d394(452,2)<0, d394(453,2)>0, d393(416,3)>0,
   d394(417,3)>0, d395(418,3)<0, d395(419,3)>0) and post-shift onsets
   (d440(505,2)<0, d440(506,2)>0, d439(504,2)>0, d494(523,3)<0,
   d494(524,3)>0, d493(522,3)>0).

## Results

- Addendum 2 forecast 3/3 HIT at the range start (w(331)=76, depth2
  onset 333, depth3 onset 345), then TWO phase transitions:
  - **depth2 SECOND phase transition at k=393 (NEW, this lane, measured
    16:47Z)**: floor((7k-26)/47) REVERSES to floor((7k-25)/47) - the
    pre-k=111 form returns. Onset class 18 -> 17 (mod 47): the class-17
    onsets lost at k=111 come back (393, 440, 487...), replacing the
    class-18 onsets (394, 441, 488...). Old-law breaks in [331,500]
    exactly at {393, 440, 487} (all k = 17 mod 47, k >= 393).
  - **depth3 phase transition at k=394 (1500z lane discovered FIRST,
    16:37Z, K8456 Addendum 4)**: floor((2k-29)/33) ->
    floor((2k-30)/33), onset class 31 -> 32 (mod 33). This census
    independently confirms it full-range: old-law breaks exactly at
    {394, 427, 460, 493} (k = 31 mod 33). The 1500z lane's onset chase
    (verified k <= 527, forecasts 543/560) and this full-range census
    are complementary; no conflict.
  - **w law: ZERO violations through k=500** (jumps 40/40, 100
    consecutive hits since k=71), unaffected by either transition.
- Transition-point structure ("row = boundary index", the 1500z lane's
  formulation, fully consistent for the depth2 data point):
  7*393-25 = 2726 = 47*58 = 47*depth2(393); likewise 7*111-25 = 47*16,
  2*394-29 = 33*23. depth2 transition points so far: m=16 (k=111),
  m=58 (k=393); gap 42 in m, 282 = 6*47 in k. SPECULATION (2-point
  extrapolation, not a forecast): third transition candidate m=100,
  k=675 (7*675-25 = 4700 = 47*100, 675 = 17 mod 47).
- Endpoints: w(500)=115, depth2(500)=73, depth3(500)=29.
- census_range.py: PASS, 686 checks, 0 failures, canonical md5
  d9e721402a5ea4a8c566dadc740ff29d (two runs byte-identical).
- New output: output/band_census_k331_500.json. New K item:
  K8462-caps-bandlaws-d2-phase-transition.md.

## Attribution and lane etiquette

- depth3 transition at k=394: 1500z lane first (16:37:27Z commit, K8456
  Addendum 4). This lane's contribution is the full-range [331,500]
  independent confirmation plus the residue-class break certification.
- depth2 second transition at k=393: this lane first (measured ~16:44,
  identified 16:47Z; the 1500z lane's 16:37Z log covers depth3 only).
- Earlier in this session: K8459 collision (the 1640z lane published
  K8459-uniform-two-column-profile-n4-n9 at 16:28:29Z, 63 s before this
  lane's T18-EXACT push). Resolved by renumbering this lane's item to
  K8461 and deleting the old file; the other lane's K8459 is untouched.
- UTF-8 lesson (recorded for all lanes): pushing Japanese file content
  through base64 -> atob -> push_files double-encodes (mojibake); atob
  does not decode UTF-8. Japanese files must be read via
  file_system.read_file and pushed as text. The K8459 item corrupted by
  this bug was re-published as K8461 with byte-exact Japanese.

## Next discriminative forecast (published in the kit README Addendum 3)

- w(504)=116 (jump 504 = 10 mod 13), then 508, 513, 517...
- depth2 (new classes {17,24,31,38,44,4,11} mod 47): onset 501 (=31),
  then 508, 514, 521, 528, 534...
- depth3 (new classes {15,32} mod 33): onset 510 (=15), then 527.
- Focus: depth2 third transition (speculative candidate k=675) and
  whether depth3 gets a second transition.

## Epistemic status

Finite exact-integer census k <= 500. The piecewise laws are conjectures
beyond k=500, not universal theorems. 11x11 empty board remains UNKNOWN,
verdicts NOT consumed, WIN/LOSS adjudication remains with the chain
owner. check.py / build.py not run (no PC access from this sandbox).

## Addendum 4 probe (same session): k=675 third-transition candidate FALSIFIED

After publishing Addendum 3 (commit 8571818), ran the discriminative
probe for the K8462 speculation (depth2 third transition at m=100,
k=675, from the 2-point extrapolation of the observed transitions
m=16/k=111 and m=58/k=393).

- probe_k675.py: single-point discriminator. depth2(674)=99 and
  depth2(676)=100 agree under BOTH hypotheses, so depth2(675) alone
  decides: 100 = current law floor((7k-25)/47) = floor(4700/47)
  (no transition) vs 99 = flipped law floor((7k-26)/47) =
  floor(4699/47) (third transition).
- RESULT: depth2(675) = 100 -> NO TRANSITION AT k=675. The
  m=16,58,100 arithmetic progression (2-point extrapolation) is
  FALSIFIED at its next term. The current post-393 law survives.
- Bonus far-extrapolation (175 k past the k=500 census frontier):
  w(674)=w(675)=w(676)=155 (law exact; 674,675,676 = 11,12,0 mod 13,
  no jumps), depth3 = 39/40/40 (law exact; onset at k=675 = 15 mod 33
  exactly as the Addendum 3 forecast), holes=[] for all three k.
- Verification: 15 checks PASS, 0 failures; 18 pins (band-end,
  depth2, depth3 boundary rows for each k) verified via the direct
  (non-table) diff path with exact integer equality against the
  table path (max 2384 digits); canonical md5
  dbad708eee231fa8924764dd8c4866d9; two runs byte-identical.
- Robustness note: the sandbox environment was RESET mid-session
  (the whole scratch workdir was wiped) between the probe's first
  run and its publication. The probe script was rebuilt from the
  session record, the NumL table rebuilt from scratch (2 chunks),
  and the rerun reproduced canonical md5
  dbad708eee231fa8924764dd8c4866d9 exactly - an independent
  reproduction across an environment reset. All published commits
  (c5239234, 6f00ef4c, 5fc64ad5, 8571818) were unaffected.
- New output: output/probe_k675.json. New K item:
  K8463-caps-bandlaws-k675-probe-falsification.md.
- Next: k=501..600 census (Addendum 3 forecast w(504)=116, depth2
  onset 501, depth3 onset 510); the third-transition hunt is now
  open (class-17 onsets 722, 769, 816...; the row-equals-boundary-
  index structure gives only a necessary condition, not the firing
  point).

## Addendum 5 (same session): k=501..600 census - forecast 3/3 HIT, no new transitions

- Ran the published generic census_range.py (Addendum 3 version) on
  [501,600], reusing the Addendum 4 probe's NumL table (a in
  [675,836], t<=676) plus a chunked build of a in [502,674] (t<=600).
- Addendum 3 discriminative forecast 3/3 HIT: w(504)=116 (jump
  504 = 10 mod 13), depth2 onset 501 (= 31 mod 47), depth3 onset
  510 (= 15 mod 33).
- All three piecewise laws ZERO violations on [501,600]: w jumps
  23/23 (123 consecutive since k=71), depth2 onsets 15/15 (all in
  the post-393 class set {17,24,31,38,44,4,11} mod 47; 18
  consecutive since k=393), depth3 onsets 6/6 (classes {15,32}
  mod 33). NO new transitions.
- C9/C10 old-law divergence certification exact: depth2 old law
  breaks at [534, 581] (k = 17 mod 47), depth3 old law at
  [526, 559, 592] (k = 31 mod 33) - both exactly the Addendum 3
  transition positions continued.
- Endpoints: w(600)=138, depth2(600)=88, depth3(600)=35. C8 overlap:
  k=500 recomputed = published Addendum 3 endpoints (115, 73, 29,
  holes=[]).
- Verification: 406 checks PASS, 0 failures, canonical md5
  4cdeb4d029621cf8364d3ae87641660e, byte-identical rerun.
- NEW pins_k501_600.py: 12 boundary pins (k=504 w, k=501 d2, k=510
  d3, k=600 all three boundaries) computed via the direct
  (non-table) diff path; all 12 sign-consistent with the census.
- Next forecast: w(604)=139 (jumps 604, 608, 612, 617...), depth2
  onsets 602, 608, 615, 622, 628..., depth3 onsets 609, 626, 642,
  659, 675... (k=674..676 already probed in Addendum 4). Third-
  transition hunt: next UNTESTED class-17 onset is 628, then 722,
  769, 816 (k=675 falsified by Addendum 4).

## Addendum 6 (same session): k=601..673 census - forecast HIT, k=628 candidate also falsified, census continuous to k=676

- Ran census_range.py on [601,673], reusing the Addendum 4 probe
  table (a in [675,836], t<=676) + chunked build of a in [602,674]
  (t<=673; the insufficient t<=600 keys from the k=501..600 cache
  were pruned first so build_only rebuilt them - deleting a cache
  key can only cause a rebuild, never a wrong value).
- Addendum 5 forecast 3/3 HIT: w(604)=139 (jump 604 = 6 mod 13),
  depth2 onset 602 (= 38 mod 47), depth3 onset 609 (= 15 mod 33).
- All three piecewise laws ZERO violations on [601,673]: w jumps
  17/17 (140 consecutive since k=71), depth2 onsets 11/11 (all in
  the post-393 class set), depth3 onsets 4/4 (609, 626, 642, 659).
- THIRD-TRANSITION CANDIDATE k=628 ALSO FALSIFIED: depth2(628)=93
  = current law floor((7k-25)/47) (4371 = 47*93, class-17 onset).
  C9 certifies the old law floor((7k-26)/47) diverges exactly at
  [628] in [601,673] (k = 17 mod 47, k >= 393). Next untested
  class-17 onsets: 722, 769, 816.
- C10: old depth3 law breaks exactly at [625, 658] (k = 31 mod 33).
- Endpoints: w(673)=155, depth2(673)=99, depth3(673)=39. C8
  overlap: k=600 recomputed = published Addendum 5 endpoints.
- Census coverage is now CONTINUOUS k <= 676 (this census +
  the Addendum 4 probe on 674..676).
- Verification: 298 checks PASS, 0 failures, canonical md5
  fb44236c4eb5ba7a9c34c7b8aaf8e3d1, byte-identical rerun.
- NEW pins_k601_673.py: 14 boundary pins via the direct non-table
  path (k=604 w, k=602 d2, k=609 d3, k=628 d2 discriminator - row
  j=93 negative rules out the flipped law d2=92 - and k=673 all
  three boundaries); all sign-consistent with the census.
- Next forecast (k=677..700, prev seed = probe k=676 endpoints
  w=155, d2=100, d3=40): w(677)=156 (jumps 677, 682, 686, 689,
  695, 699...), depth2 onsets 682, 689, 696, 703... (675 already
  probed), depth3 onsets 692, 708... (675 already probed).

## Addendum 7 probe (same session): k=722 third-transition candidate FALSIFIED - 3 consecutive falsifications

- Probed the next untested class-17 onset k=722 (m=107,
  7*722-25 = 5029 = 47*107) with probe_k722.py (same single-point
  discriminator structure as K8463: depth2(721)=106 and
  depth2(723)=107 agree under both hypotheses, so depth2(722) alone
  decides: 107 = current law, no transition vs 106 = flipped law,
  third transition).
- RESULT: depth2(722) = 107 -> NO TRANSITION AT k=722. Third
  consecutive falsification after k=628 (K8465) and k=675 (K8463).
  Next candidates: 769, 816, 863, 910...
- SOFT OBSERVATION (not a conjecture): 3/3 consecutive
  falsifications are consistent with the possibility that the
  k=393 reversal was the LAST transition (the current law
  floor((7k-25)/47) is terminal), but finite testing cannot
  decide this.
- Bonus far-extrapolation (+45 past the continuous k=676 census
  frontier): w(721)=166 (jump at 721 = 6 mod 13, as the Addendum 6
  forecast), w(722)=w(723)=166 (law exact), depth3 = 42/42/42
  (law exact, no onset in range; next at 725 = 32 mod 33),
  holes=[] for all three k.
- Verification: 15 checks PASS, 0 failures; 18 pins (band-end,
  depth2, depth3 boundary rows per k) via the direct non-table
  path with exact integer equality (max ~2600 digits); canonical
  md5 1af5acc4b3bdbc8f8e0fd2dd90f058d8; two runs byte-identical.
- New output: output/probe_k722.json. New K item:
  K8466-caps-bandlaws-k722-probe-falsification.md.
- Next: k=677..700 census (Addendum 6 forecast w(677)=156,
  depth2 onset 682, depth3 onset 692); continue the
  third-transition hunt at 769, 816, 863... (~4 min per point).

## Addendum 8 (same session): k=677..700 census - forecast HIT, probe cross-validation, Addendum 6 jump-list CORRECTION

- Ran census_range.py on [677,700], reusing the Addendum 7 probe
  table (a in [722,893], t<=723) + build of a in [678,721]
  (t<=700). Prev seed = the Addendum 4 probe's k=676 endpoints
  (w=155, d2=100, d3=40).
- Forecast HIT: w(677)=156, depth2 onsets 682, 689, 696, depth3
  onset 692.
- CORRECTION of an Addendum 6 hand-enumeration typo: the published
  jump list said "689" where the correct jump is 690
  (689 = 13*53 = 0 mod 13; 690 = 1 mod 13). The authoritative
  forecaster was always the closed-form w_law (C5 predicts from
  w_law, not from hand lists): observed jumps
  [677, 682, 686, 690, 695, 699] match the w_law prediction
  exactly. From now on, forecasts cite w_law-derived lists only.
- PROBE CROSS-VALIDATION: the C8 overlap recomputed k=676 and
  reproduced the Addendum 4 probe endpoints (155, 100, 40,
  holes=[]) via a different table and a different build path -
  the probe and the census machinery validate each other.
- All three piecewise laws ZERO violations on [677,700]: w jumps
  6/6 per w_law (146 consecutive since k=71), depth2 onsets 3/3,
  depth3 onsets 1/1. NO new transitions: old-d2-law divergence
  set is EMPTY in [677,700] (consistent with the k=722 probe),
  old-d3-law divergence exactly [691] (k = 31 mod 33).
- Endpoints: w(700)=161, depth2(700)=103, depth3(700)=41.
- Verification: 102 checks PASS, 0 failures, canonical md5
  e05bd5c1b6baae1821a4a70f04536bd4, byte-identical rerun.
- NEW pins_k677_700.py: 12 boundary pins via the direct non-table
  path (k=677 w, k=682 d2, k=692 d3, k=700 all three), all
  sign-consistent.
- Next forecast (k=701..720, the last gap to continuous coverage
  with the 721..723 probe): w jumps 703, 708, 712, 716
  (w(703)=162, all w_law-derived), depth2 onsets 702 (= 44 mod
  47), 709 (= 4), 716 (= 11), depth3 onset 708 (= 15 mod 33).
  Prev seed: k=700 endpoints (161, 103, 41). Completing this
  makes the census CONTINUOUS k <= 723.

## Addendum 9 (same session): k=701..720 census - forecast 8/8 HIT, census now CONTINUOUS k <= 723

Executed the k=701..720 census with census_range.py (chunked shared
NumL table build, same method as Addendum 8). Prev seed: k=700
endpoints (161, 103, 41).

- Addendum 8 forecast 8/8 HIT: w jumps 703, 708, 712, 716 (4/4,
  w(703)=162, all w_law-derived), depth2 onsets 702 (= 44 mod 47),
  709 (= 4), 716 (= 11) (3/3), depth3 onset 708 (= 15 mod 33) (1/1).
- MILESTONE: the census is now CONTINUOUS k <= 723 - the [2,720]
  census connects to the Addendum 7 probe points 721..723 with no
  gaps.
- All three piecewise laws ZERO violations on [701,720]: w jumps
  4/4 per w_law (150 consecutive since k=71), depth2 onsets 3/3,
  depth3 onsets 1/1. NO new transitions: old-d2-law divergence set
  is EMPTY, old-d3-law divergence set is EMPTY (both machine-
  verified from the JSON divergence lists).
- C8 overlap: k=700 recomputed, reproduces the Addendum 8
  endpoints (161, 103, 41).
- Endpoints: w(720)=165, depth2(720)=106, depth3(720)=42.
- Verification: 86 checks PASS, 0 failures, canonical md5
  076244557be3c7179b03b8831f645fab, byte-identical rerun.
- NEW pins_k701_720.py: 14 boundary pins via the direct non-table
  path (k=703 w, k=702 d2, k=708 d3, k=716 w, k=720 all three),
  all sign-consistent.
- Next forecast (k=724..800, ALL generated by script from the
  closed-form laws - hand enumeration is not authoritative):
  w jumps 725, 729, 734, 738, 742, 747, 751, 755, 760, 764, 768,
  773, 777, 781, 786, 790, 794, 799 (18, w_law-derived), depth2
  onsets 729, 736, 743, 749, 756, 763, 769, 776, 783, 790, 796
  (11), depth3 onsets 725, 741, 758, 774, 791 (5). k=769 is the
  next class-17 onset and the next third-transition decision
  point (after 628, 675, 722 all falsified). Prev seed: k=720
  endpoints (165, 106, 42). NOTE: a census past k=723 needs a
  fresh NumL table with t <= 800 (probe_k722_tab.pkl only covers
  t <= 723).

## Addendum 10 (same session): k=769 probe - FOURTH consecutive class-17 falsification, no third transition at 769

Executed the discriminative probe at the next class-17 onset k=769
(m=114), the sole discriminating point (depth2(768)=113 and
depth2(770)=114 under both hypotheses). New probe_k769.py (modeled
on probe_k722.py, k in {768,769,770}, t <= 770, rows a in
[769,951], exact integers).

- VERDICT: NO TRANSITION AT k=769. depth2(769) = 114 = current law
  floor((7k-25)/47). FOURTH consecutive class-17 falsification
  (628, 675, 722, 769). The K8462 2-point extrapolation series is
  now 0/4. Next class-17 onsets: 816, 863, 910.
- Secondary checks 45..47 k past the census frontier k=723:
  w(768)=w(769)=w(770)=177 per w_law (the k=768 jump is not
  adjudicable - w(767) is uncensused), depth3 all 45 per d3_law
  (no onset in range), holes=[] at all three k.
- Verification: 15 checks PASS, 0 failures, canonical md5
  7e189c53806a1d9198ffd205aa90429d, byte-identical rerun, 18 pins
  via the direct non-table path with exact integer equality
  against the table path.
- OPERATIONAL NOTE: the sandbox has a 1 GiB cgroup memory cap;
  the first single-shot k=724..800 census attempt (427 MB shared
  NumL pickle) was OOM-killed during table load. All published
  censuses (pickle <= 327 MB) ran fine. The k=724..800 census
  will be split into runs with pickle ~330 MB or less.
  probe_k769.py drops the page cache via posix_fadvise after
  loading (no semantic effect).
