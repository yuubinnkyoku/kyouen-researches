# n11 pin-horizon b29/b30 third-party xcheck (0105z, 2026-12-15)

Independent third-party xcheck of the two pin-horizon forward-side kits
published by the 2245z session:

- batch 29: `research/experiments/n11-pinhorizon29-side-2245z-20261214/`
  (kit commits 1cf0565d + faea89a6, claim 593d2bd6 22:58:10Z)
- batch 30: `research/experiments/n11-pinhorizon30-side-2245z-20261214/`
  (kit commits b9590326 + 16b446e9, claim f55c1b72 23:14:43Z)

This is the continuation of the b23-b28 xchecks (0001z kit e961e1a539,
0021z replication kit aa0bbe0b + 4cdd5ac9). xcheck-only: no claim, no
measurement, no mount write. FINDINGS: 0 on b29/b30.

## Layers and results (all machine-checked this session, 2x byte-identical)

- X0 transport + repo integrity: all 200 kit files (99 + 101) fetched
  from main HEAD 4aa7ee0c and verified against the pinned directory
  listings (git blob SHA-1 + byte size, evidence/listings-b29-b30.json):
  200/200 exact. The 48 empty `.ppN.err` files cannot transit the
  connector (MCP schema error on empty content); each is verified
  size-0 with the git empty-blob SHA-1 constant
  e69de29bb2d1d6434b8b29ae775ad8c2e48c5391 in the listing, so the
  locally generated empty files are byte-exact by definition (0001z
  precedent). 138 transport-oracle records (the "SHA: <40hex>" first
  text block of each fetch, which equals the git blob SHA-1 of the
  fetched content) all agree with the listing SHAs.
  `X0BLOB2930_OK files=200 BAD=0`.
- X1 published verifiers re-run: `PINHZ29_OK checks=446 BAD=0` and
  `PINHZ30_OK checks=444 BAD=0`, each twice, byte-identical, rc=0,
  stderr empty; matches the published disclosure values exactly.
- X2LITE independent re-derivation (zero kit-code import,
  scripts/x2lite_pinhz2930.py, 1132 checks BAD=0, 2x byte-identical):
  MANIFEST-sha256 recompute (198 files, LC_ALL=C sort), worklist group
  structure by exact string key (b29 group sizes 3/3/3/3/2/2 with both
  exactly-3-member groups r2224/r739 fully closed in one batch; b30 all
  six exactly-2-member), gate 4/4 node-exact @15M vs gate.fields4-8 vs
  done markers vs log vs claim pins, third A/B pair identity (wallS
  excluded) vs third.done vs log vs claim pins, partner witness core
  match modulo row id, WIN/LOSS form vs claim expectation (r20928 and
  r20802 WIN-form, partners WIN-form; all other rows LOSS-form), log
  hygiene with the disclosed resume shapes (b30: rows r20802/r35229/
  r40592 have two START lines; r40592 has two gate lines with identical
  values - kill mid-third, resume re-log; mid-run SKIPs only for rows
  already THIRD-matched; final tail = exactly 6 SKIP lines between the
  two DONEs; no bad tokens), cross-kit uniqueness (12 far rows disjoint,
  group keys disjoint, 4+6 distinct partners), claim-before-measure
  (b29 32 s, b30 25 s), and recount selection consistency (L9).
- X3 claim-uniqueness audit (F1 follow-up, scripts/x3_audit_0105z.py,
  73 checks BAD=0, 2x byte-identical): claim index rebuilt from the
  pinned claim-commit-message evidence (0001z kit claimmsgs.json, 33
  claims / 181 far rows - identical index to the 0001z X3LITE,
  independent implementation converges) plus the b29/b30/b31 claim log
  texts. A1: commit-message rows == claim-log rows for all three
  batches (cross-source). A2: the only duplicate far-row claims are the
  ten already-disclosed ones (1620z x8, FINDING F1 x2); no new F1-class
  accounting miss anywhere in the series. A3: b29/b30/b31 far rows are
  mutually disjoint and each is claimed exactly once. A4 (pair-level):
  the only duplicate (far,partner) pairs are the ten disclosed ones;
  A4b: split-group discharge exists only as b13 r32205==r1850 + b14
  r44101==r1850 (different far rows, legitimate).
  `CLAIMAUDIT_OK checks=73 BAD=0 claims=33 far-rows=181 dup-rows=10`.
- X4 claim-before-measure: b29 claim 22:58:10Z < PINHZ29_START
  22:58:42Z (32 s); b30 claim 23:14:43Z < PINHZ30_START 23:15:08Z
  (25 s); all three claim files (b29/b30/b31) byte-identical between
  the claim commit and current main (git blob SHA oracle).
- X5-lite extension (output/x5lite-next6.txt): the 2225z recount
  ranking's rows 1-6 == b29, 7-12 == b30, 13-18 == b31 (converges with
  the 0021z X5-lite), and the next six (rows 19-24) are machine-derived
  as the post-b31 candidate set: r44417==r2135 @9,159,106,
  r7110==r1345 @9,755,835, r13013==r1512 @9,830,968, r54424==r952
  @10,292,080, r10896==r1785 @10,347,665, r15792==r1000 @10,439,018.
  All six unclaimed, all exactly-2-member, none in the strict
  same-cap exclusion list. ANALYSIS NOTE, NOT A CLAIM: the open set is
  dynamic and the claiming session must re-derive from primary sources
  and re-check the claim fence per protocol. r13013==r1512 matches the
  candidate the 2245z batch-29 session log projected (independent
  convergence).

## Batch 31 status (recorded, not adjudicated here)

The b31 claim (ce36327d02, 23:43:24Z, blob unchanged on main) has no
published kit as of 01:07Z. This session cannot see the knowledge mount
(scheduled task), so PINHZ31_DONE is unverifiable from here; if DONE
exists and the kit stays unpublished past DONE+45min, the next
mount-valid session should consider orphan-reclaim per b13/b17/b25/b26
precedent.

## Environment disclosure (material)

Scheduled task: the knowledge mount (banks, ledgers, done markers) is
unreachable, so X2-full (partner ledger re-read from lane raws) and X3
bank conflict scan are not possible; X2LITE works from the kit-shipped
witnesses and claim pins instead (the same scope as the 0001z/0021z
xchecks). check.py/build.py not run (no repo checkout; standing
disclosure). The 48 empty .err files were generated locally as empty
files after the listing oracle verified they are empty blobs (disclosed
above). All scripts are stdlib-only, deterministic, and were run twice
with byte-identical output.

## Epistemic state (disclosed)

Verdicts are NOT consumed here; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. result=1/2 are
per-row df-pn gate results, not board verdicts. Standard 11x11 empty
board remains UNKNOWN.
