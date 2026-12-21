# n11 k264..k279 class-16957 scratches (13 WIN + 3 LOSS) + k275-end refresh (census unknown_now 34,115 -> 34,081 conditional) - FORTY-SIXTH HOST, SECOND LOG (2026-12-01)

Continuation of the forty-sixth-host lane (first log commit 0afa9cd9),
reusing the same rebuilt environment without re-verification drift:
zig 0.13.0 d45312e6, gate trio 154f3b7a, gate_runner 9e483210, host_bin
7eee316e, third_impl.js 08ea958f, k18 calibration raw 04975a19 (nodes
2,794,769) still on disk. All measurements in this log follow the
published protocol: third_impl.js --legal=-1 pre-check, gate 4
fresh-cold passes (one process per pass, budget 15M, --memo=22
--only=5 --exact-replay), third_impl pair --cap=15000000
--memo-power=22. Every row below has all gate passes node-exact
(differences, where present, are wall-clock fields only), third pair
node-exact with reason=clean, and gate/third agreement on the verdict.
No verdict is consumed; every row is an adoption-pending scratch.

## Part 1: measured rows k264..k279 (all class 16957 unless noted)

Row keys are from the k259-end refresh worklist probe_order 5..18
(k264..k275) and the fresh k275-end refresh worklist probe_order 1..4
(k276..k279); legal counts were independently re-derived by third_impl
before every gate run and matched the worklist in all 16 cases.

- k264 = s5 549792 `1152921504606978048:1288` legal 77 **LOSS(2)
  190,642** (input 318c6d30, gate raws 7cf11e81 x4, third
  221,588 / tt 114,007, overwrites 0, clean). Cheapest row of the
  session.
- k265 = s5 550743 `1157425104234348544:264` legal 87 **WIN(1)
  9,285,482** (input 858ae5b3, gate raws ad246d49 x4, third
  10,942,778, clean).
- k266 = s5 552036 `1152923703630233600:264` legal 86 **WIN(1)
  9,301,737** (input 100bcc58, gate raws d6f7fda0 x4, third
  10,990,242, clean).
- k267 = s5 553257 `1152921505680719872:264` legal 85 **WIN(1)
  5,967,159** (input 54ca2a1b, gate raws 1fa6eaa6 x3 + 4f6ba669
  wall-clock-only diff, third 6,958,866, clean).
- k268 = s5 554350 `1152921504607502336:264` legal 93 **WIN(1)
  9,879,153** (input afbb9985, gate raws a1b8e467 x4, third
  11,687,507, clean). Highest legal count of the session.
- k269 = s5 555422 `1152921504606978304:264` legal 90 **WIN(1)
  8,041,733** (input 0620b72f, gate raws a8d64e82 x2 + wall-only
  diffs, third 9,464,135, clean).
- k270 = s5 556254 `1152921504606879744:67648` legal 88 **WIN(1)
  3,696,197** (input b92006b6, third 4,294,757, clean).
- k271 = s5 556821 `1152921504606978048:776` legal 75 **LOSS(2)
  255,620** (input 6e048233, third 295,697 / tt 155,033, overwrites 0,
  clean). Second cheap LOSS on the same lo-bit parent as k264.
- k272 = s5 558776 `1152921505143848960:264` legal 85 **WIN(1)
  6,957,069** (input 35a68001, third 8,285,338, clean).
- k273 = s5 559391 `1152921504607240192:264` legal 88 **WIN(1)
  7,480,111** (input d7de12cf, third 8,816,234, clean).
- k274 = s5 559914 `1152921504606978176:264` legal 89 **WIN(1)
  8,899,510** (input 759cf9cf, third 10,436,740, clean).
- k275 = s5 560428 `1152922054362791936:264` legal 81 **LOSS(2)
  1,208,322** (input ba22ec2e, third 1,355,030 / overwrites 50,
  clean).
- k276 = s5 560848 `1152921504875413504:264` legal 82 **WIN(1)
  7,419,800** (input 587818b0, third 8,656,009, clean). First row
  taken from the new k275-end refresh worklist head.
- k277 = s5 561195 `1152921504606978112:264` legal 84 **WIN(1)
  7,163,089** (input fee61c67, third 8,424,498, clean).
- k278 = s5 561250 `1152921504607010816:264` legal 89 **WIN(1)
  7,144,701** (input f9b2b3f1, third 8,407,575, clean).
- k279 = s5 561273 `1152921504674086912:264` legal 91 **WIN(1)
  7,476,818** (input 80b07c06, third 8,747,606, clean).

Session tally: 13 WIN (k265..k270, k272..k274, k276..k279) and 3 LOSS
(k264, k271, k275). Class-16957 cumulative scratch tally is now 33 WIN
vs 6 LOSS; this remains a measurement-order artifact and no class
verdict is claimed.

## Part 2: virtual chain-end pins k264-end..k279-end

Rows appended to the k259-end chain (k259-end 25c46001, 7,167 rows)
at their (lo,hi)-sorted positions; pin = sha256(header + sorted rows
+ trailing newline). The k260..k263-end pins were re-derived this
session and are byte-identical to the first log's published values
(f0864326, b68db644, e11a2f35, 449a6ef1), re-confirming the
serialization.

- k264-end 4af4bbc2af2c0622ffd35068b82169651ffad31a79aa3348cd0e24a3
  784cc7b (7,172 rows, virtual WIN 317 / LOSS 6,855)
- k265-end 0d6cfd6fae276e4df91a346edc0668daa998a152ea6641836522be1e
  76fe5429 (7,173 rows, virtual WIN 318 / LOSS 6,855)
- k266-end 44159723a39d7a4d0aeb39ed124e37a3e1c536ad891add22e88affe1
  a3137fa2 (7,174 rows, virtual WIN 319 / LOSS 6,855)
- k267-end d07ce15fc2c4b0396551c041187715a729e5ff4ad1bae22efb2095c8
  0a60cd03 (7,175 rows, virtual WIN 320 / LOSS 6,855)
- k268-end 1a51ebc3e0cf5889d7a89da8662cba0b82e917a3471af75ef00dcc4d
  390ae3de (7,176 rows, virtual WIN 321 / LOSS 6,855)
- k269-end 3ec858f59ad55c62300db1a885bf82e57742b86ff806c80a7f38a797a
  acfd15d (7,177 rows, virtual WIN 322 / LOSS 6,855)
- k270-end 24ef950390a48013552794ef0fb3321bbcec15835b4c7e536f93d3485
  b7cf609 (7,178 rows, virtual WIN 323 / LOSS 6,855)
- k271-end af6d208db9b4f930e50fc512944005f737915f83a68c5fe4e14a2a25
  23175cc2 (7,179 rows, virtual WIN 323 / LOSS 6,856)
- k272-end 6cff90a3acf0d76666237f67fcfdf192e7eb8ab52298620be16c97722
  75b36c9 (7,180 rows, virtual WIN 324 / LOSS 6,856)
- k273-end 12ecd2900428933ff1a5c4fb86abd7b7ad74b452ab15fc22f34e06c5c
  ec4dc1f (7,181 rows, virtual WIN 325 / LOSS 6,856)
- k274-end 025d1a01516e8684a1485d40859c5c4f80ef1db851c8f437c66de7555
  3f62636 (7,182 rows, virtual WIN 326 / LOSS 6,856)
- k275-end 118d3c8fe230143ff96daec6fc3a835b55e35a9f0f3c451ec3844d878
  d059b8c (7,183 rows, virtual WIN 326 / LOSS 6,857)
- k276-end 2ecfd71db852a940f6d1c2404662804b8a1c9450e43c3da22705a8a10
  192b0f7 (7,184 rows, virtual WIN 327 / LOSS 6,857)
- k277-end b7c5fff53f001ca6456db67eb537e60ddbfff6dbefb3b3e1e681bf03
  c71726af (7,185 rows, virtual WIN 328 / LOSS 6,857)
- k278-end a789a3c8ba77b5b020f5819ac2c2d536bdcb7b85ac3c4b6eafb325cf
  d808229f (7,186 rows, virtual WIN 329 / LOSS 6,857)
- k279-end cd2d16d513d48221a694fa20b0b1d40f5de7d763995264e311332c91
  bfbd005a (7,187 rows, virtual WIN 330 / LOSS 6,857)

Near-miss recorded for the lane protocol: the per-k end caches were
first written without the header line (rows-only), producing a stale
sha (4b881908... for k275-end) that the refresh clone's
CACHE_SHA_EXPECTED gate rejected before anything was published. The
pin formula hashes header+rows, so the physical end-cache file must
carry the header; all published pins above were recomputed from
header-carrying files (k275-end file sha256 = 118d3c8f... = pin).

## Part 3: k275-end hypothetical refresh (two-run byte-identical)

Byte-clone of the k259-end refresh clone (which is itself a
two-line-plus-docstring clone of the published k22 premeasure refresh
f306885e); only the CACHE path, CACHE_SHA_EXPECTED (118d3c8f...) and
the docstring label differ from the k259-end clone, clone script
sha256 ad82eb4b4411035f8ad25275a8f24679ed4b7f644f08ef0b6b555ed3e
5323ebe. All five frozen inputs sha-verified. Run twice, both runs
byte-identical: closure-classes 1e97c5b3, per-root-coverage 5683e1f4,
probe-worklist 5506cd7a (63,917 rows), refresh-summary 14cffe93.

Conditional census (all k-series WIN rows are unadjudicated; deltas
are conditional on the owner upholding the WIN labels): unknown
34,115 (k259-end refresh) -> 34,081 (-34), excluded_now 405 -> 439
(+34); the refresh consumed the k275-end cache, so all thirty-four
flips are win-hit flips of the twelve k260..k275 WIN rows (the four
k276..k279 WIN rows of this session are not yet in any refresh; they
are next-session flip candidates). free_now 39 / excluded 390
unchanged. closure_classes_first empty. **class 16957 unknown_now
30 -> 14** (the new worklist's head rows show class_unknown_now=14;
sixteen of the thirty-four flips land in class 16957). joint greedy
41,211 -> 41,209 (unique_groups 2,115). worklist 63,942 -> 63,917.

Next worklist heads (k275-end refresh worklist, probe_order 5 and 6,
after this session consumed probe_order 1..4 = k276..k279): k280 = s5
561286 `1152921642045931520:264` legal 82, k281 = s5 561317
`1152921504606978052:264` legal 92 (all class 16957). A k279-end
refresh has not been run yet (next-session candidate; the k264..k275
portion added 12 WIN-flip-eligible rows vs 3 LOSS to the refresh
chain, all conditional on the owner's adjudication).

## Reminder

All scratch rows are pre-adoption measurements on the what-if chain.
WIN and LOSS here are experimental df-pn results pending the owner's
adjudication; nothing consumes a verdict and no board outcome is
claimed. The 11x11 empty board remains UNKNOWN; the thirty-three-vs-
six class-16957 WIN/LOSS scratch tally is not a class verdict and not
a board verdict.
