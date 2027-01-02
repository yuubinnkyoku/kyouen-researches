# 2027-01-02 0200z fast lane: caps m4 depth-3 wave census (v = 3 layer, k = 5..90)

Third deliverable of the 0200z fast-lane session (first: the
T30-EXACT third-party xcheck kit, commit 182d6077; second:
the simultaneous-publish race reconcile, commit b5459aa4).
Finite observations ONLY - no universal claim.  The published
census peeks (k = 33..50, commits 39f5f3b2 / cf5df584 /
85e29835) record only v in {1,2}; this log census-es the
v = 3 layer of the same object for the first time, pins its
count law, and records the first-ever depth-3 exact values.

## Findings (finite observations)

- THE v = 3 LAYER EXISTS: d_k(k+1,3) < 0 first occurs at
  k = 31 (d_31(32,3) < 0 - the first-ever depth-3 value,
  recorded below).  Row counts: depth3(k) = 1 for
  k in [31,47], 2 for [48,63], 3 for [64,80], 4 for [81,90].
- COUNT LAW (empirical candidate, 86/86 hits in k = 5..90):
  depth3(k) = max(0, floor((2k-29)/33)).  Onsets at
  k = 31, 48, 64, 81; the law predicts the FIFTH depth-3 row
  first appears at k = 97 (testable by the next census
  extension).
- LAW-BUILDING LOOP RECORDED: the first candidate
  floor((k-14)/17) fit every scanned point up to k = 63 and
  predicted onset 3 at k = 65; the scan found onset 3 at
  k = 64 instead - REFUTED.  floor((2k-29)/33) is the unique
  member of its family fitting onsets 31 and 48, and its
  forward prediction "onset 4 at k = 81" was then verified
  in-session (k = 81: depth3 = 4; k = 80: 3).
- STAIRCASE STRUCTURE (k = 5..90, a in [k+1, k+26], every
  band row): (i) PREFIX PROPERTY - every row's negative set
  is exactly {1, ..., delta} (no gaps); (ii) MONOTONE
  STAIRCASE - delta(k,a) is non-increasing in a, so the band
  profile is [3 x depth3][2 x (depth2-depth3)][1 x
  (w-depth2)] then clean.  The depth-3 rows are always the
  LEADING rows a = k+1..k+depth3.
- NO DEEPER LAYER UP TO k = 90: no v = 4 or v = 5 negative
  anywhere in k = 5..90 (a <= k+26; plus a wide a <= k+60
  window for k = 51..60).  If a depth-4 layer exists, its
  onset is above k = 90.
- LAW VALIDITY RANGES PINNED (within this k = 1..90 scan):
  bandwidth law floor(3(k-1)/13) + [k in {9,18}] holds for
  k = 6..90 and fails at k = 5 (actual 1 vs law 0); wave law
  floor((7k-25)/47) holds for k = 14..90 and fails for
  k = 5..13 (actual 1 vs law 0); the depth3 law above holds
  for ALL of k = 5..90.  k = 1..4 are outside the T-kit
  domain: there the negative sets reach v = 5 and the prefix
  property breaks (degenerate regime, recorded as-is).
- DOUBLE ONSETS: k = 31 is simultaneously the depth-2 m = 4
  onset and the first depth-3 row; k = 64 is simultaneously
  the first NINE-row depth-2 block (wave law: ceil((47*9+25)/7)
  = 64) and the first THREE-row depth-3 block.
- SLOPES (rows per k): w ~ 3/13 = 0.2308, depth2 ~ 7/47 =
  0.1489, depth3 ~ 2/33 = 0.0606.  No clean relation between
  the three slopes is identified; recorded as-is.
- Kit implications: T31+ kits' leading exception row a = k+1
  carries a THIRD negative value; T48+ kits have two
  three-negative rows, T64+ three, T81+ four.  G5 pin sets
  for T31+ kits should include d_k(k+1,3).

## Engine cross-check

Same first-principles engine as the census peek series (NumL
closed form + alternating binomial difference, identical
semantics to the published verifiers); it reproduced all 392
published census values and all 64 published K8481 G5 peek
pins exactly, and served as the independent rebuild engine of
the published T30-EXACT xcheck (commit 182d6077, 28,401
checks ALL PASS).  Because no published v >= 3 values exist,
the v = 3/4 paths were additionally spot-checked against a
deliberately different reimplementation (explicit-loop
products, math.comb binomials): 23/23 points MATCH,
including the onset boundaries k = 30/31, 47/48, 63/64,
80/81 at v = 3 (k = 30 positive, k = 31 negative) and three
v = 4 positives.

## First-ever depth-3 exact values (onset rows)

    d_31(32,3) = -7097906435645478145134348130006027499102609080320000000
    d_48(49,3) = -21189500831923318581886621964110045639489261454825246819663132392364102905176533237760000000000
    d_48(50,3) = -1409306474877283910409460643978309908693245548540465015701999995711392446803029828567040000000000
    d_64(65,3) = -4205439778048847274628145396924414723909901747753418671037207887767066696272237426993460816669837398137092598041621299200000000000000
    d_64(66,3) = -4557478746200709818745008271415419919386648436457487759857216453163909639593318368627804292544462803580535983170129598873600000000000000
    d_64(67,3) = -176588862812384950904241766793768238907624100159131137901821593319198804003038116959195229425125846988174232569013243320729600000000000000
    d_81(82,3) = -10066615948438534626777072554506494741876575079488832030498260638175341596673260826522912842637225100233262405033564089237431232186577156459060324734536253440000000000000000000
    d_81(83,3) = -23005208720740428812198175811871709258073308836844148028012769731850961593274480771814410955690440073986398700086203718490541722176361254598648728477380357652480000000000000000000
    d_81(84,3) = -30384940632513587623464986291647363547136030468672307012732602557625267863263705835703402842604308937264610363817026704362188629791833108977513398293392759654973440000000000000000000
    d_81(85,3) = -3152691468925172444240047696831718840081784482617995595559875215509434373936650952549468393793638451287587526229829292048330886280218149897917658241904859944688025600000000000000000000

## Notes

Finite observations, NOT universal claims; the count law is
an empirical candidate (86/86 within k = 5..90), not a
theorem.  11x11 empty board UNKNOWN. Verdicts NOT consumed.
WIN/LOSS adjudication is the chain owner's prerogative.
check.py/build.py not run (PC unreachable, scheduled task).
