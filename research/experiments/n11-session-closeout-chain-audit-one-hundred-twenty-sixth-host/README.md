# n11 126th host (audit-only): session closeout chain audit, window (334b38aa, 0836487e]

Experiment date: 2026-12-05. Long-term lane, 126th host execution,
single kit of the session. Audit-only profile identical to hosts
104-125 (no compiler toolchain, no git binary, direct network 403,
python3 only, GitHub via the connector API). No measurements were
made and none are claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

Closeout chain audit of the 4-commit window (334b38aa, 0836487e],
which contains four kit commits and zero non-kit commits -- the
first all-kit closeout window: the parallel session's 124th host
kit 2 (b54339af, the second-host verification of the 122nd kit
2), this chain's own 125th host kit (71bbb84e), and the parallel
session's 124th host kits 3 and 4 (656c2e3b and 0836487e, the
fifth-host verifications of the 121st kit 3 and the 121st kit 2).
The window enumeration, all-kit structure, timestamp audit,
single embedded re-execution of the 125th kit script, and
delegation recount of the 125th kit's five published files and
its script's embedded self-claims (including its PUB124 record
re-verified against the pinned 124th-kit bytes). All pinned inputs
were fetched byte-exact via get_file_contents and pinned before any
check ran. All data is embedded in the kit script; no network is
used at run time.

## Layers

- **[0] Input integrity**: the 126th-host mirror of the 125th
  kit's re-execution closure is git-blob-sha1-exact at the repo
  root: 156 pins (the 151 pins embedded in the 125th script -- the
  124th kit's re-execution closure down to the 110th-host chains
  -- plus the 125th kit's five published files), 156/156 exact.
  All 156 pins are published in the kit script, so any future
  host can rebuild the exact mirror from the pin list alone.
- **[1] Window structure recount**: 4 commits / 20 paths recount
  from the embedded pagination-aware collection with addsSum ==
  stats.additions 4/4 exact (1245, 909, 675, 718); 0 commits with
  an absent stats.additions; 0 raw-null file entries; 0 non-kit
  commits -- the first all-kit closeout window, every one of the
  20 paths belongs to a kit namespace; each of the 4 kit commits
  touches exactly its own namespace (4 files) plus its own session
  log; every commit fits on a single collection page (max 5 files
  < the 30-entry first page cap).
- **[2] Timestamp audit**: 4 of 4 commit timestamps are strictly
  increasing in list_commits chain order (b54339af
  2026-12-05T08:13:22Z -> 71bbb84e 08:20:22Z -> 656c2e3b
  08:21:07Z -> 0836487e 08:27:13Z); no exception this window.
- **[3] Unchanged re-execution**: the 125th kit script re-runs
  once from the repo root, exits 0 and is byte-identical to its
  published output (md5 `607e038e...` / 67 lines). The embedded
  re-execution is single by design: the 125th script costs ~107 s
  per run on this profile (its own embedded 124th re-execution
  dominates) and the sandbox 300 s bash cap makes an embedded x2
  the documented reset failure mode; the x2 determinism evidence
  is the 125th host's original four runs plus this host's two
  session runs, all byte-identical to the published output and
  recorded in `output/audit-logs.txt`.
- **[4] Delegation recount**: the 125th kit's five published files
  recount exactly (output md5 `607e038e...` / 67 lines, script md5
  `73f6e37a...` / 456 lines, README `9f547632...` / 161 lines,
  audit-logs `68ef43bc...` / 117 lines, session log `61263d81...`
  / 108 lines); its script's embedded self-claims recount exactly:
  151 PINS (each also a 126th-host pin with the same sha),
  2-commit / 23-path RECOL, 2 DATES with 0 non-monotonic pairs,
  0 RAW_NULLS, window bounds (e8b07790, 334b38aa], the 124th kit
  commit 21bdd46e carried in its KITS with matching namespace /
  session log / addsSum 931 and every KITS addsSum matched
  against its RECOL, PUB124 5 entries each re-verified against
  the pinned 124th-kit bytes (md5 and line count), the 124th
  delegation constants carried inside it (146 PINS / 11 commits /
  89 paths / 11 dates / 0 violations / 1 raw-null content-matched
  to the 2150a4fe census_m9_s19.jsonl entry / window (7c2d793c,
  e8b07790] / 123rd kit sha 485761ff / 136-9-76-9-0-0 / window
  (adf63123, 7c2d793c] / 122nd kit sha 206f2b90 /
  131-25-174-25-0-23 / window (414f8f24, adf63123] with kit sha
  c2c3e5a9 / PUB121 5 / kit-4 arithmetic 5 + 46 = 51 with 43
  unique / 118th k6 output md5 `616bac18...` / 49 lines and script
  md5 `21ab265a...` / 919 lines); the 118th k6 module (pinned)
  imports and carries 46 BLOBS / 43 unique; all audited prose
  phrases found in its README.
- **[5] Negative controls**: a tampered pin, a tampered
  re-collection entry, a swapped timestamp pair and a tampered
  published-output byte are all detected; no-op replace guards
  hold.

## Result

FAILURES: 0. Four consecutive runs byte-identical
(deterministic; ~108 s per run, dominated by the single embedded
re-execution of the 125th kit script; all data embedded, no
network at run time).

## Provenance note

No raw-null file entries this window; all four commits fit on a
single collection page (max 5 files < the 30-entry first page
cap). No commit in the window carries a deletions field, so the
deletions boundary exercised by the previous window (334b38aa,
stats.deletions = 9) is not exercised here. This is the first
closeout window with zero non-kit commits: the parallel session's
124th host kits 2, 3 and 4 and this chain's own 125th host kit
are the entire window, and the 122nd-kit-2 second-host
verification debt closed by b54339af (disclosed by the 125th
host) is thereby inside an audited window.

The 156-file mirror of the 125th kit's re-execution closure was
rebuilt byte-exact from the connector on this host (151 embedded
pins verified git-blob-sha1-exact, the 125th kit's five published
files verified against their GitHub listing blob shas -- matching
the 125th host's published fetch-back shas exactly -- with
md5/line counts recomputed here) and every pin re-verified before
this kit was generated. One incident: two of the 151 batch
downloads returned an empty payload silently; the full-pin blob
verification caught both before any kit run and both were
re-fetched byte-exact.

Three pre-publication incidents are disclosed in
`output/audit-logs.txt` Section G: the literal-only constant
loader raised KeyError on the 125th script's KITS (it references
its own NS124 / LOG124 names, the structure the 123rd host
already met for PUB121), so the loader was upgraded to resolve
name references and string concatenations against the target
script's own constants (at most 8 passes) with the resolved
namespace / session log cross-checked against this kit's
independently defined paths; the first resolver version still
read node.value.args instead of node.args in the json.loads
branch; and the RAW_NULL claim check initially char-split the
sha string with tuple(x). All three were caught by the script's
own runs before publication; the published output is from the
final script only.

## Verdict-neutral statement

This kit audits session-chain integrity and published arithmetic
only; no measurement was made and none is claimed. The 11x11
empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-session-closeout-chain-audit-one-hundred-twenty-sixth-host/scripts/session-closeout-chain-audit-one-hundred-twenty-sixth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `4003cbfad88bf2f2243e0db56764ab2c`, 70 lines), deterministic
across runs. Session verifications are recorded in
`output/audit-logs.txt`.

## Residual risk

The next closeout window (after 0836487e) remains unaudited until
the following closeout chain audit; it will contain this kit's
own commit. The 125th kit's re-execution determinism rests on its
host's original four runs, this host's two session runs (recorded
in `output/audit-logs.txt`) and this kit's byte-exact pins. The
heavy cascade kits (118th k6, 120th kit 4, 122nd kit 2) are
pinned and recounted here transitively through the 125th
script's embedded claims but not re-executed; the 122nd kit 2's
~8-minute script was second-host verified by the parallel
session's 124th host kit 2 (b54339af), which this window now
audits as a kit commit. The 124th host kits 3 and 4 (656c2e3b,
0836487e) are audited here as window structure only; their
fifth-host verification claims are their own publications. The
measurement rows (13758 gate battery 50, 14103 WIN 11, 14103
LOSS+fresh 648/650, 16513 651-703) still await a measurement
host. The sandbox 300 s bash cap keeps the one-heavy-run-per-
command rule mandatory.
