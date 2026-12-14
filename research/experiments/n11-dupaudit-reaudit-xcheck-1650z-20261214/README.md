# n11 dup-audit re-audit + esc4725 reconfirm xcheck (1650z, 2026-12-14)

Third-party xcheck session 1650z (claim: 7e7093e8, published before work began).
Two targets in one session:

1. **1515z dup-pair cross-lane audit kit (454bcc55) + addendum (49d56e5a) re-audit
   on the current state.** The published census was taken against a 15:13Z ledger
   snapshot (2,886 rows / 98 decided / 226 partial / 3,273 unmeasured / 0 conflicts).
   This kit re-audits the same invariants against the ~17:02Z state, after the
   forward-side batches published in between (1530z/1540z/1545z/1600z kits,
   1615z batch-4 orphan-reclaim 0b1639c8, 1620z batch-5 2e592f10) discharged
   additional pin obligations.
2. **esc4725 reconfirm kit (95139dee) xcheck.** Independent re-verification of the
   esc battery re-confirmation, 119 checks (exceeds the kit's own 29).

The pin-horizon 4-kit xcheck originally planned for this session was **not
published**: the parallel 1620z session published the same scope first (kit
cdf314d2, XCHECKPINHZ_OK 465 checks, plus FINDING: 1545z MANIFEST stale pins,
repaired in 392db783). The 1650z run of that scope (post-repin,
XCHECKPINHZ4_OK 1040 checks BAD=0, 2 runs byte-identical) agreed on all
overlapping checks; per the conflict protocol the duplicate kit was dropped and only
recorded in the session log.

## Method

- **Ledger snapshot**: the 1515z kit's own published `scripts/dump_ledger.py`
  (read-only FUSE walk, code-reviewed, unmodified copy included here) was re-run
  16:46Z-17:02Z to produce `ledger-1650z.json`
  (dirs_walked=2964, rows_with_measurements=2993). A second independent walk would
  double FUSE load, so the dump layer is xchecked by code review plus fresh-census
  totals. The 439KB ledger JSON is not republished; it is pinned by sha256 in
  `output/ledger-dump-facts.txt` and is reproducible from dump_ledger.py against
  the knowledge mount.
- **Analysis**: `scripts/reaudit_1650z.py` is an independent re-implementation
  (zero import from the kit's analyze_ledger.py). Every individual check is
  counted (checks=1340) and any failure emits a BAD line; repetitive per-item
  checks emit one compact OK summary line per group/obligation WITH the
  verified values, so the run output is complete evidence at summary
  granularity. Layers:
  - R0 worklist census re-derivation: 63,758 rows / 59,962 keys / 3,597 dup groups
    (worklist pin 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa)
  - R1 fresh-ledger census + within-row multi-context conflict sweep (all rows)
  - R2 dup-group census per analyze_ledger.py semantics: decided (>=2 decisive
    members) / partial / unmeasured; verdict + gate-node + third agreement
  - R3 superset property vs the published snapshot: all 98 published decided
    groups still fully matching (verdict, gate node, third); any newly decisive
    member of a published group must agree with the published values
  - R4 pin-horizon map verification: 18 host-era + 220 far entries / 154 classes /
    208 distinct far keys / 226 total obligation groups, host/far disjoint, all
    keys are worklist dup groups; every measured_row decisive with the mapped
    value; every partner row discharged since the snapshot must equal the
    obligation's expected gate value
  - R5 new decided groups since the snapshot: enumerated, agreement-checked
  - R6 zero-conflict sweep
- **esc4725 xcheck**: `scripts/xcheck_esc_reconfirm.py` independently re-derives
  the ESC transcription table from the esc bank raw files
  (`_n11-4725-4137-residue-esc-0845z-20261214-bank/esc4725/r{row}/r{row}.esc.done`),
  re-checks the esc gate 4-pass node-exactness, and the lane third A/B pair shape
  (wallS excluded), 119 checks.

## Results

- `REAUDIT1650Z_OK checks=1340 BAD=0`, 2 runs byte-identical
  (sha256 0d06b24439f957217ec039e30c36025c0202a7d5af9c0c1384b663622a310065).
- `XCHECKESCRECONFIRM_OK checks=119 BAD=0`, 2 runs byte-identical
  (sha256 8317c275a3ca673b2a4a7d534ba421d20ccd8e7b4a5fe5de98cff996f7476ced).
- Fresh census (17:02Z): rows 2,886 -> 2,993; decided 98 -> 123 (25 new decided
  groups, all agreeing); partial 226 -> 202; unmeasured 3,273 -> 3,272;
  conflicts 0 -> 0.
- Pin-horizon: 26 of 238 partner rows now measured (discharged), every one
  equal to its obligation's expected gate value; 0 newly decisive extra members
  inside the published 98 groups beyond their published decisive sets.
- No WIN/LOSS conflicts anywhere in the fresh ledger (within-row or cross-row).

## Epistemic state

- 11x11 empty board verdict: **UNKNOWN**. Nothing here is a board verdict;
  result=1/2 values are per-row df-pn gate results only. Verdicts are not
  consumed by this kit; WIN/LOSS adjudication remains with the chain owner.
- check.py / build.py not run this session (no repo checkout; per established
  disclosure convention).
- Determinism note: reaudit_1650z.py sorts all set iterations; runs are
  byte-identical across processes (PYTHONHASHSEED-independent).
