# n11 u63 citation-xcheck (1515z, 2026-12-28): complete consume-the-registry cross-reference of the u63 band scan -- 7 of the 70 new u63-band classes are citation-closable from published WIN-child evidence (adoption-pending)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** This is a read-only planning computation.
  No verdict is asserted or consumed; WIN/LOSS adjudication and class-closure
  decisions are the chain owner's exclusive right. Every WIN row cited here
  is adoption-pending scratch.
- No measurements were run (no engine execution this session). check.py /
  build.py not run (no repo checkout; n11-lane convention). PC unreachable
  (scheduled task).
- All files in this kit use LF line endings.

## Why this kit exists

The 1450z u63 band-scan kit flagged the follow-up consume-the-registry step:
"the post-addendum-8 battery WIN children were not cross-referenced this
session (next step)", and its registry spot check covered only the 6
win-kid-evidence keys (816226/547154/901588/923944/529373/556418), concluding
"no new class is citation-closable from the baseline registry" for those 6.
This kit performs the COMPLETE cross-reference: every published WIN-verdict
S5 key against the frozen u63 children worklist, which widens the check from
6 keys to 132 and finds 7 citation-closable new classes the spot check could
not see.

## Method: the WIN-key universe (132 keys)

Every published WIN-verdict S5 key known at fetch (main tip d05a59fe,
2026-12-28 15:22:44Z):

- **80 kids**: the 0900z published-winchild-registry baseline
  (published-verdict-rows.csv, 1,928 verdict rows / 86 WIN rows / 80
  kid-unique), fetched byte-exact as the addendum-8 kit input copy
  (git blob cecdbfa35b7e30ea72140b68c42fe7f9896c89f0, 256,228 bytes).
- **12 kids**: registry addenda 1-7 deltas (8 CSVs in the addendum-8 kit
  input/, git blobs 98041f4370b5838080f6cb0ffe42d81d31f17ef8 /
  a5709f965c4ed95a98bca05952b4689617272689 / 04781d96ad3f42ff645820a92b73b65bbc9b16fd /
  6f2d3806574821781876f3952ef544d44589cb39 / f19112a817408d52de327c9aa1ec2ddef96d82d9 /
  02f8109c5d4be70738e82cc50ea67e6e707b3396 / f8b4d9a3b7d0bb112e497e72ebf221e6902dd0dc /
  c1aa3d31dbe242d4a3911b6d5a2512777e93eaa9; 15 WIN rows, 12 new kids).
  The addendum-8 delta itself added 0 WIN (62 rows, all LOSS(2)).
- **29 kids**: the addendum-9 DRAFT complete post-addendum-8 WIN sweep
  (addendum-9-winrows-draft.csv, git blob 8398d298b191822db5e7a941d275042802afb79f);
  its 29 kids match the post-addendum-8 closure inventory's 24 STOP_AT_WIN
  win_children lists exactly.
- **11 kids**: post-draft STOP_AT_WIN closures, each verified in its closure
  commit message: 24707/773819 (0215z 12-27), 26226/561426 (0305z 12-27),
  26881/556254 (0305z 12-27), 29204/495269 (0305z 12-27), 29951/892850
  (0600z 12-27), 30316/900125+896783 (0600z 12-27), 30541/902952 (1947z
  12-27, d84675aa), 34812/958297 (2351z 12-27, 39ebfb59), 34839/962146
  (0041z 12-28, 98b887a2), 33779/954144 (0959z 12-28, closure 3246dd0b +
  third-party raw audit 1bef9f5a, 566 checks 0 FAIL + corrigendum 8545f6e1).
  The 32518 terminal closure 4fce75ee is full-LOSS 62/62 (WIN 0), so it
  contributes no key; 14791 remains pending-ruling with no WIN row.
- **1 key**: the 1500z 8816 winchild 313364 (winchild-verdict-8816.csv pin,
  the is_1500z_winchild_key=1 row of the children CSV).

Cross-reference: for each of the 132 keys, look up its row in the frozen u63
children CSV (git blob 607a2b14e5a08b2588e45bf79c5e09f9621a6fde, 906,468
bytes, 16,029 keys) and test whether any served class has
serves_unknown_counts==63, i.e. is one of the 70 new u63-band classes
(viable_rank 212-281 per the per-class summary, git blob
95707ba764fb5b74b388d9bf9e057b127ef15a3d). Full 132-row record in
output/winkey-sweep-u63.csv.

## Result: 7 citation-closable new u63 classes (adoption-pending)

All 132 WIN keys appear in the children CSV (132/132); 8 key-class rows hit
a 63-unknown class; 7 distinct new classes are covered (see
output/citation-closable-u63.csv):

| viable_rank | class  | WIN witness(es)          | witness source            |
|-------------|--------|--------------------------|---------------------------|
| 215         | 9486   | 324012                   | registry baseline (12359 battery, 12-19) |
| 230         | 16211  | 528015 + 546106          | registry baseline (34917 + 34934 batteries) - double witness |
| 231         | 16865  | 560171                   | registry baseline (33511 battery, 12-20) |
| 235         | 20114  | 655216                   | registry baseline (19659 battery, 12-19) |
| 237         | 23768  | 753379                   | registry baseline (23426 battery, 12-19) |
| 257         | 33006  | 943170                   | registry baseline (32858 battery, 12-19) |
| 263         | 33879  | 954144                   | 33779 closure 3246dd0b (12-28), third-party audited |

Each of these classes, IF the chain owner adopts the cited WIN verdict(s),
needs no battery: the class already has a published WIN child in its key
set, exactly the citation-closable mechanism already used for the u62-band
skips (ranks 193/195/199/202/203 via 816226/547154/529373/556418/
901588+923944, left for chain-owner citation adjudication per the 2045z
consume-the-registry recommendation). 16211 is double-witnessed by two
independent closed batteries.

Six of the seven witnesses (324012/528015/546106/560171/655216/753379/943170
minus 954144) are registry-baseline keys measured in 12-19..12-21 batteries;
they were invisible to the 1450z spot check, which tested only the 6
win-kid-evidence keys. The 1450z statement "no new class is
citation-closable from the baseline registry" is thereby corrected: it held
only for the 6 keys it tested.

Battery savings if the chain owner adopts: 7 classes x ~63-key batteries
avoided (the u63 new classes carry exactly 63 unknown keys each), before
any u63 battery is staked. The remaining 63 new classes stay
battery-backed; the next unclaimed fail-closed queue item remains
viable_rank 212 = 6526@63.

## What this kit does NOT do

- It does not close any class and does not adjudicate any WIN/LOSS row.
- It does not change any r6 projection: battery measurements are NOT r6
  sources, so all 281 bracket classes keep their published unknown counts.
- It does not touch the in-flight u62 batteries (26781/29762/33069/34070/
  34848/34849): none of the 8 hit rows involves a class owned by an active
  battery.

## Integrity checks (output/audit-log.txt, 11/11 PASS)

A0 input pins (git blobs, fetched through the GitHub API): children CSV,
per-class CSV, published-verdict-rows.csv, 8 addendum delta CSVs, draft-9
winrows CSV. A1 children CSV parse (16,029 rows). A2 per-class summary
(281 classes, 70 at unknown 63). A3 132/132 WIN keys in children CSV.
A4 8 hits -> 7 distinct classes, all rank 212-281, status unknown,
contains_1500z_winchild_key=0, groups_served 3. A5 baseline WIN extraction
(86 rows / 80 kids, verdict==1, row_raw res1=1 res2=1 identical for every
cited witness). A6 delta WIN extraction (15 rows / 12 kids). A7 draft-29 vs
closure-inventory exact match. A8 post-draft closure enumeration (full
commit window 2026-12-27T05:50Z..15:24Z, 498 commits, list_commits pages
1-6). A9 8816 winchild row (serves 8816 only, no new-class hit). A10 no
collision: the 7 classes first appear in the 1450z band scan and carry no
prior claim; the post-bandscan commit window (15:10Z..15:24Z) contains no
u63 stake. A11 main tip at fetch d05a59fe (15:22:44Z), re-checked
immediately before push.

## Reproduction

scripts/xcheck_u63.py rebuilds the WIN-key universe from the pinned repo
inputs (plus the explicit post-draft closure list with commit cites) and
reproduces the cross-reference and the audit counts from a repo checkout.

## Layout

- claim.md - stake claim.
- output/citation-closable-u63.csv - the 7 classes with witness evidence.
- output/winkey-sweep-u63.csv - the complete 132-key cross-reference record.
- output/audit-log.txt - the 11 checks.
- scripts/xcheck_u63.py - reproduction script.
- MANIFEST-sha256 - file hashes at publish time.

Valid only under the SAME frozen r6 sources as the 1450z band scan; if the
chain owner adopts new sources, all bands must be re-derived before use.
11x11 empty board UNKNOWN.
