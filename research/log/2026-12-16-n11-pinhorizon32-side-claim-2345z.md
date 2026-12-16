# pin-horizon forward side batch 32 claim (2345z session, 2026-12-16)

Claim-before-measure: this claim is published before PINHZ32_START.
Batch 32 of the 1530z pin-horizon forward-side series, next cheapest
after batch 31 (2345z orphan-reclaim: claim 9885d92b, kit commits
89da9e24 + 5e43c027, session log d2befdd0). Session disclosure: this
is the same 2345z long-lane run that completed batch 31 earlier in
the session; batch 32 selection and claim follow in the same run
(day-crossing into 2026-12-16 disclosed).

## Selected rows (6 far unmeasured rows, 6 dup groups)

- r44417 == r2135  (key 1157425106381705216:268435456, legal 105, s5 719064)
- r7110  == r1345  (key 1152921779485806592:68719476736, legal 97, s5 257094)
- r13013 == r1512  (key 1441151880766947328:33554434, legal 88, s5 261123)
- r54424 == r952   (key 1152930369687781376:16, legal 94, s5 748920)
- r10896 == r1785  (key 1153484454560333824:4100, legal 90, s5 167996)
- r15792 == r1000  (key 1152921504623759360:8, legal 90, s5 809519)

## Selection basis (disclosed)

The obligation set was re-derived this session from primary sources
(whole-mount marker walk 00:05-00:20Z 2026-12-16 over all 293 _n11*
dirs: 3,262 r<N>.done + 3,117 r<N>.third.done + 13 r<N>.esc.done
marker files, 3,174 distinct rows with a standard marker, 3,066 rows
with both done+third -- exactly the batch-29 claim 593d2bd6 walk
(3,244/3,099/13 files) plus the 18 batch-29/30/31 completions, so
no new markers exist since the batch-31 completion: freshness),
crossed against all duplicate-key groups of the pinned probe
worklist (sha256
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
63,759 lines, exact string key comparison per the 1731z
awk-precision erratum 83cf1608): 3,597 dup groups (matching every
prior snapshot); 38 groups with a measured member and far
unmeasured members / 42 open far rows; strict same-cap partner
criterion (a partner's gate and third measured at the same cap,
third not INDEF) -> 28 qualifying groups / 29 open far rows --
exactly the batch-31 session-log snapshot (28/29), now re-derived
from primary sources. The 10 exclusions are the same ten as the
batch-29 claim, re-counted this session and unchanged: eight
cross-cap 15M/30M groups (measured members r740, r1020, r1033,
r1632, r1749, r1768, r2037, r2055: gate@15M with third@30M), one
gate-only group (r634: done without third), and the r2026
INDEF-third group (third result=0 at cap). Seven further groups
qualify at partner cap 30M (measured members r732, r824, r992,
r1008, r1654, r2025, r2067; 8 far rows) and are all more expensive
than every 15M candidate (their partner gate ledgers are 13.5M-29M
nodes). Cheapest six rows by partner gate node count: 9,159,106 /
9,755,835 / 9,830,968 / 10,292,080 / 10,347,665 / 10,439,018,
continuing directly above batch 31's maximum (8,879,574). This
confirms the 0105z X5-lite projection (r44417==r2135 @9,159,106,
r7110==r1345, r13013==r1512, r54424==r952, r10896==r1785,
r15792==r1000) from primary sources.

## Group disclosures (claim)

- All six groups are EXACTLY-2-MEMBER (partner + one far
  unmeasured member each; re-derived by exact string key match).
- Keys compared as strings only (1731z erratum 83cf1608).
- All six far row classes (22239, 7212, 7305, 23283, 5897, 26226)
  are UNSTAGED: no mount directory of any kind exists for any of
  them (machine-checked this session). Host-era rows (<= 544)
  excluded per the 1515z map convention (all six far rows are
  > 544).
- Far definition: a row is far unmeasured iff it has zero standard
  markers (no r<N>.done, r<N>.third.done or r<N>.esc.done anywhere
  under _n11*) and probe_order > 544.

## Expected partner ledgers (pinned verbatim, re-read this session)

Partners re-read from the lane outputs on the knowledge mount this
session; 4-pass gate agreement and third A/B pair identity
re-verified per partner from the raw files (fields 4-8 gate,
fields 3-8,10- third, wallS excluded):

- r2135 (215th-class23966 lane):
  gate "105,0,15000000,2,9159106" (4/4 node-exact @15M),
  third "5,105,105,2,10963445,5444801,1157425106381705216,268435456,clean,quads=95670,ttOverwrites=6769141,memoPower=22"
  (A/B pair-identical @15M) -- LOSS-form expected for r44417.
- r1345 (166th-class34912 lane):
  gate "97,0,15000000,1,9755835",
  third "5,97,97,1,11758615,5974477,1152921779485806592,68719476736,clean,quads=95670,ttOverwrites=7564311,memoPower=22"
  -- WIN-form expected for r7110 (partner result=1).
- r1512 (169th-class14743 lane):
  gate "88,0,15000000,1,9830968",
  third "5,88,88,1,11631366,6236914,1441151880766947328,33554434,clean,quads=95670,ttOverwrites=7437062,memoPower=22"
  -- WIN-form expected for r13013.
- r952 (154th-class23482 lane):
  gate "94,0,15000000,2,10292080",
  third "5,94,94,2,11554865,6206719,1152930369687781376,16,clean,quads=95670,ttOverwrites=7360561,memoPower=22"
  -- LOSS-form expected for r54424.
- r1785 (174th-class11641 lane):
  gate "90,0,15000000,1,10347665",
  third "5,90,90,1,12257344,6630334,1153484454560333824,4100,clean,quads=95670,ttOverwrites=8063040,memoPower=22"
  -- WIN-form expected for r10896.
- r1000 (156th-class25835 lane):
  gate "90,0,15000000,2,10439018",
  third "5,90,90,2,12247437,6522751,1152921504623759360,8,clean,quads=95670,ttOverwrites=8053133,memoPower=22"
  -- LOSS-form expected for r15792.

Fleet pins re-verified this session against the 230th lane copies:
host_bin sha256
36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
third_impl.js sha256
08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.

## Protocol

Gate: 4 independent fresh-cold host_bin passes @15M node-exact on
replay fields 4-8. Third: pinned third_impl.js A/B pair @15M
node-identical on fields 1-8,10- (wallS excluded). Caps match the
partners' caps (15M/15M). Empty/short/corrupt output is a HARD
ERROR (1215z lesson). Resume-safe. Verdicts are NOT consumed; all
rows remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner-only. Standard 11x11 empty board remains UNKNOWN.
