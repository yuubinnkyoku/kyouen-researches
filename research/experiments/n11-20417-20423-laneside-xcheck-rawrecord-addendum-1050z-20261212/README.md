# n11 20417/20423 laneside xcheck raw-record addendum (1050z, 2026-12-12) — third-party live discharge of 20417 OB-e r6884==r912 + livecheck of the 18 rows landed after the 1015z/1045z kits

## What this is

Third-party (independent 1050z session) continuation of the raw-record
identity verification line for the two in-flight block lanes
(`_n11-182nd-class20417-lane` rows 6840-6897, `_n11-183rd-class20423-lane`
rows 6898-6955). This kit is the direct successor of the 1015z raw-record
addendum kit
(`n11-20417-20423-laneside-xcheck-rawrecord-addendum-1015z-20261212`,
commits 1cf21b6e + 68ec33de) and reuses its verifier byte-identically
(git blob 11153340b0a334a1bf7574aedd97cc694ed4d3e3, sha256
2d94819e7c262a217d4085b574ab855c91cd295c7e52643af26425d24ede6483).

New in this kit, not covered by any earlier publication:

1. **20417 OB-e r6884==r912 discharged live.** r6884 landed at
   10:37:50-10:39:09Z (gate START 10:37:50Z, 4/4 node-exact 10:38:30Z,
   third pair 10:39:09Z), minutes after the 1045z kit's publication
   (10:40:47Z first commit). Its 8 primary raws are copied byte-identical
   from the live mount into `input/lane20417/` (the 1015z kit's
   `input/lane20417/` had only the 4 previously discharged rows).
2. **Livecheck of the 18 rows landed after the 1015z Kit B livecheck**
   (which covered r6870-r6875 and r6910-r6912): 20417
   r6877-r6886 (10 rows) and 20423 r6913-r6920 (8 rows). The 1045z kit
   reran published bytes only and explicitly did NOT rerun the live
   checks, so this is the first live verification of these rows by any
   third party.

## Checks

- **Verifier (byte-identical to the 1015z kit's)**, run in BOTH modes,
  twice each, byte-identical pairs, exit 0:
  - live mount mode (read-only lane output dirs):
    `output/verify-run-1050z-mount-{1,2}.txt`
  - self-contained mode (`LANE20417_OUTPUT_DIR=input/lane20417`,
    `LANE20423_OUTPUT_DIR=input/lane20423`, `PARTNERS_DIR=input/partners`):
    `output/verify-run-1050z-selfcontained-{1,2}.txt`
  - mount == self-contained modulo the path-echo header comments.
  - FINAL (both modes): **`FINAL2041723LANESIDE_OK=35 BAD=0 PENDING=4`**
    (the 1015z publish-time state was 30 OK / 0 BAD / 5 PENDING; the
    delta is exactly the r6884 OB-e discharge: 5 new OK lines).
- **r6884 OB-e discharge detail** (all 5 checks OK, zero conflicts):
  - gate `.done` == pin `2 2448637 15000000`;
  - gate battery 4/4 node-exact vs pin, key `1152922741557428224:66048`,
    legal 84 (worklist legal);
  - gate pp1 replay record field-identical to partner r912's pp1
    (wall_s excluded) — cross-lane, cross-container raw-record identity;
  - third A/B pair-identical `2 2748333 15000000`, == third.done == pin;
  - third.A record field-identical to partner r912's third.A
    (id, wall_s excluded), including checksum/quads/ttOverwrites/memoPower.
- **Livecheck** (`scripts/livecheck.py`, byte-identical to the 1015z
  Kit B script, sha256
  83516855c4006a825faa4302f0547c5f6ea6b447c482f492ac25cfd2bece2b1b),
  run twice, byte-identical, exit 0:
  `output/livecheck-1050z-{1,2}.txt` —
  **`LIVEXCHECK_OK=54 BAD=0`** over 20417 r6877-r6886 and 20423
  r6913-r6920 (gate 4/4 node-exact at the resolving cap, key echo
  identical, third A/B pair-identical clean, done files consistent).
- **Transport provenance**: the 80 `input/partners/` files and the 32+16
  previously published `input/lane{20417,20423}/` files are sha256-identical
  to the 1015z kit's `MANIFEST-sha256` pins (verified at build time by
  direct hash comparison); the 8 new r6884 files are byte-copies of the
  live mount files (sha256 in this kit's MANIFEST).

## PENDING (not yet landed at kit-build time, 10:52Z)

20423 OB-c r6927, OB-d r6936, OB-e r6942 (lane at r6921, ~2 min/row);
mutual forward pair r6896(20417)==r6951(20423) (20417 at r6886; r6894 is
record-only for the unmeasured class-20418 partner r8248). The verifier
transitions these PENDING -> OK as they land; re-run it to re-check.
Whoever observes r6896 or r6951 land first should record the emerging
pin (r1717 mechanism).

## Lane context

Both lanes healthy under relaunch 4 (10:18:19Z, claim addenda 3 commit
f4efa265): 20417 at r6886 (10:42Z), 20423 at r6920 (10:42Z). r6913 had
a duplicate START (10:13:13Z pre-reset + 10:18:22Z post-relaunch), same
reset class as r6876's; the relaunch guard SKIPped the stale work and
re-measured fresh — data unaffected, 4/4 node-exact.

## Relationship to the other kits

- **1015z Kit B addendum (d5dbca04, 10:45:40Z — PRIORITY for the r6884
  pin-level discharge)**: while this kit was being assembled, the 1045z
  session extended the 1015z Kit B with `output/livecheck-r6884.txt`
  (r6884 gate 4/4 node-exact `2 2448637`, key echo, third pair-identical
  `2 2748333`, LIVEXCHECK_OK=3 BAD=0) plus mount reruns of the 0900z
  verifier transcripts. That addendum observed the r6884 pin-level
  discharge FIRST (10:45:40Z vs this kit's 10:54:40Z). The two
  publications are complementary independent confirmations of the same
  landing: this kit adds the axes the d5dbca04 addendum does not cover —
  (a) full raw-record identity of the r6884 gate pp1 replay and third.A
  records against the PARTNER r912's primary raws (cross-lane,
  cross-container), (b) the 18-row livecheck (r6877-r6886, r6913-r6920;
  the d5dbca04 addendum covers r6870-r6876, r6910-r6912, r6884), and
  (c) self-contained inputs (r6884 raws byte-copied into input/) with
  mount==self-contained agreement. Zero conflicts between the two.
- 1015z raw-record addendum (Kit A): this kit is its direct successor on
  the same axis (raw-record identity vs partner primary raws), with the
  same verifier, extended inputs (r6884), and the fresh live state.
- 1015z thirdparty xcheck (Kit B) / 1045z kit: those re-verified the
  0900z/1015z published bytes (transport, parser X4, registry
  cross-check, verifier reruns in self-contained mode at the 1015z
  publish-time state). This kit adds the live-mount rerun at the CURRENT
  lane state (r6884 discharge + 18 new rows), which none of them covers.
- 19299 closeout/completion, 18683 completion, 11th census: owner-only,
  not touched. 11x11 empty board UNKNOWN.

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; result=2 rows are
adoption-pending scratch battery values; WIN/LOSS adjudication is
chain-owner only; nodes are df-pn ledger counts, not distances.
check.py/build.py not run (no repo checkout; n11-lane convention). The
user's computer was not reachable (scheduled task run). The live lanes
were read only; no driver was launched or touched by this session.

## Reproduce

```
# live mount mode (read-only):
python3 scripts/verify_20417_20423_laneside.py

# self-contained mode:
LANE20417_OUTPUT_DIR=input/lane20417 LANE20423_OUTPUT_DIR=input/lane20423 \
PARTNERS_DIR=input/partners python3 scripts/verify_20417_20423_laneside.py

# livecheck (needs the live mounts):
python3 scripts/livecheck.py 6877,6878,6879,6880,6881,6882,6883,6884,6885,6886 \
  6913,6914,6915,6916,6917,6918,6919,6920
```

All three are deterministic: two consecutive runs are byte-identical.
