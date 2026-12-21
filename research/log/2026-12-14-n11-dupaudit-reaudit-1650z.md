# n11 dup-audit re-audit + esc4725 reconfirm xcheck (1650z, 2026-12-14)

## Session scope

Third-party xcheck session (1650z). Claim published as 7e7093e8 before work began.
Two targets, one session:

1. **1515z dup-pair cross-lane audit kit (454bcc55) + addendum (49d56e5a)**:
   independent re-audit of the dup-pair cross-lane consistency census against the
   current (~17:02Z) knowledge-mount state, including the pin-horizon map and the
   obligations discharged by the forward-side batches published after the 15:13Z
   snapshot (1530z/1540z/1545z/1600z kits, 1615z batch-4 orphan-reclaim 0b1639c8,
   1620z batch-5 2e592f10).
2. **esc4725 reconfirm kit (95139dee)**: third-party xcheck of the esc battery
   re-confirmation (119 checks, exceeds the kit's own 29).

The pin-horizon 4-kit xcheck originally in this session's plan was NOT published:
the parallel 1620z session published the same scope first (kit cdf314d2,
XCHECKPINHZ_OK 465 checks, plus the 1545z MANIFEST stale-pin FINDING repaired in
392db783). My run (post-repin, XCHECKPINHZ4_OK 1040 checks BAD=0, 2 runs
byte-identical) agreed with the published xcheck on all overlapping checks; per
the conflict protocol the duplicate kit was dropped and only recorded here.

## Method

- **Ledger snapshot**: the kit's own published `dump_ledger.py` (read-only FUSE
  walk, code-reviewed) was re-run 16:46Z-17:02Z to produce `ledger-1650z.json`
  (dirs_walked=2964, rows_with_measurements=2993). Re-walking the mount twice
  would double FUSE load, so the dump layer is xchecked by code review plus
  fresh-census totals. The 439KB ledger JSON is not republished; it is pinned
  by sha256 (adc295dce14844469a082d78451a8156742ebdf15c1e361b0846f9258d3eaac9)
  and reproducible from the published dump script.
- **Analysis**: `reaudit_1650z.py`, an independent re-implementation (zero import
  from analyze_ledger.py), layers R0-R6: worklist census re-derivation; fresh
  within-row conflict sweep; dup-group census (decided/partial/unmeasured);
  superset property for the 98 published groups (published decisive members
  still matching, newly decisive members must agree); pin-horizon map
  verification (18 host + 220 far entries / 154 classes / 208 far keys / 226
  groups, disjoint, measured-side values, discharged partners must equal the
  mapped value); new decided groups; zero-conflict sweep. All set iterations
  sorted; runs byte-identical across processes. Run output is compact per-item summary (all 1340 checks counted, values shown per group/obligation).
- **esc4725 xcheck**: `xcheck_esc_reconfirm.py` independently re-derives the ESC
  transcription table from the esc bank raw files, re-checks the esc gate 4-pass
  node-exactness and the lane third A/B pair shape (wallS excluded), 119 checks.

## Results

- `REAUDIT1650Z_OK checks=1340 BAD=0`, 2 runs byte-identical
  (0d06b24439f957217ec039e30c36025c0202a7d5af9c0c1384b663622a310065).
- `XCHECKESCRECONFIRM_OK checks=119 BAD=0`, 2 runs byte-identical
  (8317c275a3ca673b2a4a7d534ba421d20ccd8e7b4a5fe5de98cff996f7476ced).
- Fresh census (17:02Z) vs 15:13Z snapshot: rows 2,886 -> 2,993; decided
  98 -> 123 (25 new decided groups, all agreeing); partial 226 -> 202;
  unmeasured 3,273 -> 3,272; conflicts 0 -> 0.
- Pin-horizon: 26 of 238 partner rows discharged (now measured), every one
  equal to its obligation's expected gate value. Consistent with the published
  forward-side batches: 15 (1530z/1540z/1545z/1600z) + 5 (1615z batch-4) +
  6 (1620z batch-5) = 26.
- Zero within-row conflicts, zero cross-row verdict/node/third conflicts
  anywhere in the fresh ledger.

Kit: `research/experiments/n11-dupaudit-reaudit-xcheck-1650z-20261214/`.

## Epistemic state

- 11x11 empty board verdict: **UNKNOWN**. Nothing in this session is a board
  verdict; result=1/2 values are per-row df-pn gate results only. Verdicts are
  not consumed by this kit; WIN/LOSS adjudication remains with the chain owner.
- check.py / build.py not run this session (no repo checkout; per established
  disclosure convention).
- Fleet observed healthy at 16:49Z: lane4725 r2361+, lane6239 r2464+,
  lane8247 r2583+, lane5596 r2434+.

## Publication provenance (self-FINDINGs, repaired in-session)

- The part-1 commit (549563c9) accidentally dropped `scripts/reaudit_1650z.py`
  and `scripts/xcheck_esc_reconfirm.py` (push-side omission); added byte-identical
  in 9ebddcdd, same class as the 1620z batch-5 dd6f50d1 omission.
- The part-1 commit embedded the pre-edit staging MANIFEST: README.md pin
  972f6c74 (stale, published bytes are the post-edit f9bf707b... text with the
  output-format note) and ledger-dump-facts.txt pin 2e3fe78f (stale, published
  bytes carry the "not republished; pinned" annotation). Repinned in 987e0a73.
- Fetch-back diff then found a 4-byte push-side transcription drift in README.md
  ("the duplicate kit was dropped" vs local "the duplicate was dropped"); the
  published bytes are canonical, the local copy was synced to them and the
  README row repinned f9bf707b->2b814d8a in 9bc49fd8.
- Final fetch-back: 11/11 blob shas match the local verified copies
  (FETCHBACK1650Z_FINAL kit=11/11 BAD=0). All MANIFEST rows now pin the
  published bytes. Doc-level findings only; verifiers read raws, not pins.
