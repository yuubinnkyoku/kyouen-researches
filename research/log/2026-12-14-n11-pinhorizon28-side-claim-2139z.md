# Claim (2139z): pin-horizon forward side batch 28 - r11502==r787, r18064==r2209, r8855==r1663, r40053==r1728, r31691==r1905, r45102==r994

Twenty-eighth batch of the 1530z pin-horizon series. Early discharge
of six more cheap future pin obligations, continuing the
primary-source re-derivation protocol (batch 12 claim 5b95f633
through batch 26 claim 80c9468793, batch 27 claim b4f69a39 by the
2115z session): all duplicate-key groups of the pinned probe
worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
exact string key comparison per the 1731z awk-precision erratum
83cf1608) crossed against a fresh whole-mount done-marker walk
(this session, 21:51:19-22:10:34Z, bounded depth 4 over all 287
`_n11*` dirs: 3,232 r*.done / 3,087 r*.third.done marker files,
3,144 distinct rows with a done marker, 3,036 rows with both
markers -- consistent with the batch-26 claim's 3,132/3,027/3,024
snapshot plus the 12 batch-25/26 completions; 3,597 dup groups
matching all prior snapshots). Cheapest six rows by partner gate
node count among groups whose only complete-lane-ledger member
(gate 4/4 node-exact AND third A/B pair-identical at a common cap,
re-verified from raw files this session per partner) is the
partner and which have far (non-host-era, row > 544) unmeasured
members, after excluding every claimed row through batch 27.
Host-era rows (<= 544) are excluded per the 1515z map convention.
This claim is published strictly BEFORE the batch-28 measurement
starts (claim-before-measure).

CONVERGENCE DISCLOSURE (two-context confirmation): this session's
independent re-derivation, run with only the batch-25/26 claim
exclusions (i.e. as of 21:58Z, before the batch-27 claim was
visible), selected exactly the six rows the 2115z session claimed
as batch 27 (r32003==r1865 @6,128,500 / r7552==r1839 @6,181,686 /
r16666==r726 @6,372,737 / r34027==r990 @6,416,397 /
r10856==r2241 @6,435,328 / r56434==r2131 @6,551,305), in the same
order. The six rows claimed here are the next six after those.

ACCOUNTING DISCLOSURE (strict same-cap partner criterion): this
session's snapshot counts 49 qualifying open groups / 53 open rows
after the batch-25/26/27 claim exclusions, counting only partners
whose gate 4/4 and third A/B exist at a common cap (the 1915z
"同cap" convention). Nine further groups have far members whose
would-be partner has gate resolved @15M but third only @30M
(cross-cap, e.g. r740 in the 150th-class31600 lane: gate
`1 13844050 15000000` + third `1 16695205 30000000
pair-identical`, no common-cap raw pair), plus one group whose
partner's third is INDEF @30M (r2026). These 9 groups / 13 far
rows are excluded from the obligation count per the same-cap
convention and disclosed here; their partner gate node counts
(13.4M-14.9M) are all well above this batch's rows, so they do
not affect the cheapest-six selection either way. Reconciling this
session's count with the batch-26 claim's "70 qualifying groups"
accounting (which appears to use the looser both-markers
criterion) is left as a disclosed open difference; the selection
orderings agree where they overlap.

All six groups are exactly-2-member (exact string key match on
the pinned worklist, integer keys beyond 2^53 compared as strings
only per the 1731z erratum). All six row classes are UNSTAGED (no
mount directory of any kind exists for any of classes
14462/12225/33072/3586/12723/25837, machine-checked this session),
so these rows are genuine far-future lane obligations. The six
unmeasured rows were re-confirmed absent from the 22:10:34Z
ledger index and from all mount banks/lanes at claim time.

Binaries (source lane `_n11-154th-class23482-lane`, pins
re-verified byte-exact this session):
- host_bin sha256 `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`
- third_impl.js sha256 `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`

## Rows and expected partner ledgers (verbatim, @15M/15M caps)

| row | partner | key (lo:hi) | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-------------|----------|-------|----------------------|----------------------|
| r11502 | r787 | 1224979098644791296:274877906946 | 386267 | 84 | 14462 | 10968 (153rd) |
| r18064 | r2209 | 1297071877054791680:9 | 49205 | 90 | 12225 | 1016 (172nd) |
| r8855 | r1663 | 1152925902653358081:274877907200 | 540317 | 80 | 33072 | 16008 (171st) |
| r40053 | r1728 | 1153484454560268290:544 | 125867 | 86 | 3586 | 6040 (173rd) |
| r31691 | r1905 | 1152921504606847024:544 | 435234 | 88 | 12723 | 14338 (205th) |
| r45102 | r994 | 1152921504607506432:8 | 801162 | 80 | 25837 | 25835 (156th) |

Expected gate (replay fields 4-8, 4/4 node-exact @15M) and third
(fields 3-8,10- @15M, A/B pair-identical), pinned verbatim from
the partner lane outputs (4-pass gate agreement and third A/B pair
identity re-verified per partner from raw files this session):

- r11502 (partner r787, 153rd-class10968 lane):
  gate `84,0,15000000,2,6609146`;
  third `5,84,84,2,7563561,4248402,1224979098644791296,274877906946,clean,quads=95670,ttOverwrites=3370134,memoPower=22`
- r18064 (partner r2209, 172nd-class1016 lane):
  gate `90,0,15000000,2,6635362`;
  third `5,90,90,2,7589102,4270522,1297071877054791680,9,clean,quads=95670,ttOverwrites=3395510,memoPower=22`
- r8855 (partner r1663, 171st-class16008 lane):
  gate `80,0,15000000,2,6689386`;
  third `5,80,80,2,7845782,4409155,1152925902653358081,274877907200,clean,quads=95670,ttOverwrites=3651863,memoPower=22`
- r40053 (partner r1728, 173rd-class6040 lane):
  gate `86,0,15000000,1,6846385`;
  third `5,86,86,1,7975398,4466172,1153484454560268290,544,clean,quads=95670,ttOverwrites=3781408,memoPower=22`
- r31691 (partner r1905, 205th-class14338 lane):
  gate `88,0,15000000,2,6917441`;
  third `5,88,88,2,8012866,4379278,1152921504606847024,544,clean,quads=95670,ttOverwrites=3818787,memoPower=22`
- r45102 (partner r994, 156th-class25835 lane):
  gate `80,0,15000000,1,7087749`;
  third `5,80,80,1,8325241,4446626,1152921504607506432,8,clean,quads=95670,ttOverwrites=4131037,memoPower=22`

r40053 and r45102 are expected WIN-form (result=1, matching their
WIN-form partners r1728 and r994); the other four are expected
LOSS-form (result=2). Caps match the partners' caps (15M/15M).
Measurement design identical to the series: gate = 4 independent
fresh-cold passes @15M node-exact on replay fields 4-8; third =
pinned third_impl.js A/B pair @15M node-identical on fields
1-8,10- (wallS excluded). HARDENED and RESUME-SAFE. Any mismatch
is logged as PINHZ28_CONFLICT (finding), any WIN/LOSS disagreement
is a finding, never silently accepted.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11
empty board remains UNKNOWN. check.py/build.py not run (no repo
checkout, standing disclosure).
