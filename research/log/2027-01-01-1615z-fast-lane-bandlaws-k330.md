# 2027-01-01 1615z fast lane: bandlaws Addendum 2 (k=261..330 census)

Same session as the T18-EXACT push (commit c5239234). After publishing
T18-EXACT + K8459, executed the K8458 Addendum 1 discriminative forecast
that the previous 1615z log had marked as unrun ("bandlaws discriminators
w(261)=60, depth2 onset 266, depth3 onset 262 - cheap census extension if
the bandlaws kit engine is fetched").

## Work

1. Fetched the bandlaws kit (all 10 files MANIFEST-verified byte-exact,
   including the Japanese README - UTF-8 roundtrip confirmed clean).
   Reused kit engine semantics verbatim (census_extend3.py adaptive scan,
   holes = 3 rows past band end).

2. census_k261_330.py (self-contained, published into the kit): shared
   in-memory NumL table (a in [262,410], v in {1,2,3}, t in [0,330]) so the
   70-k census runs in ~3 min instead of ~25 min of the naive per-k
   re-evaluation. Checks C1..C8, fail-closed. C8 = k=260 overlap check
   (fresh a=261 row + table rows; reproduces the published Addendum 1
   endpoints w=59, d2=38, d3=14, holes=[] via a different code path).

3. verify_bandlaws.py extended to K_MAX=330 with the same table
   acceleration (engine and gate semantics unchanged; k<=260 subset
   verified byte-identical to the Addendum 1 published census). G7 gained
   6 exact boundary pins for the new range, computed via the direct
   (non-table) diff path: d261(321,1)<0, d261(322,1)>0 (band end),
   d265(304,2)>0, d266(305,2)<0 ({1,2} onset j=39), d261(276,3)>0,
   d262(277,3)<0 ({1,2,3} onset j=15).

## Results

- All three closed-form laws hold with ZERO violations on [261,330];
  no holes.
- Forecast 31/31 HIT:
  - w jumps 261, 266, 270, 274, 279, 283, 287, 292, 296, 300, 305, 309,
    313, 318, 322, 326 (16/16; 60 consecutive since k=71).
  - depth2 onsets 266, 273, 279, 286, 293, 300, 306, 313, 320, 326 (10/10;
    33 consecutive since the k=111 phase shift; floor((7k-26)/47) survives
    through k=330).
  - depth3 onsets 262, 279, 295, 312, 328 (5/5; 19 consecutive).
- Endpoints: w(330)=75, depth2(330)=48, depth3(330)=19.
- census_k261_330.py: PASS, 284 checks, canonical md5
  1721e2976edcc938cf3daac5cf85b16e (two runs byte-identical; per-k records
  cross-checked identical against an independent pickle-table run).
- verify_bandlaws.py (k=2..330): PASS, 1347 checks, 0 failures,
  canonical md5 fbb8869f26ef5333ea8bb04c1c19562f (two runs identical md5;
  k=201..260 records match the published Addendum 1 census exactly).
- Next discriminative forecast (published in the kit README Addendum 2):
  w(331)=76 (jump 331 = 6 mod 13), then 335, 339, 344...; depth2 onset
  333 (= 4 mod 47), then 340, 346, 353, 359...; depth3 onset 345
  (= 15 mod 33), then 361. The depth2 phase transition (break of
  floor((7k-26)/47)) has NOT occurred through k=330.

## Notes for the next session

- The depth2 phase transition remains the main open discriminator; the
  observed drift suggests it may occur below k~1000. A table-accelerated
  census to k=500..1000 is now cheap (~10-30 min with the shared-table
  approach, chunked); the naive kit scan would take hours.
- T19-EXACT remains the natural fast-lane theorem target (forecast in
  the T18 log: a0(19)=55?, Taylor base 21, four exception rows
  a=20 {1,2}, a=21 {1,2}, a=22 {1}, a=23 {1}).
- check.py/build.py not run (PC unreachable, scheduled task).

11x11 empty board UNKNOWN, verdicts NOT consumed, WIN/LOSS adjudication
remains with the chain owner.
