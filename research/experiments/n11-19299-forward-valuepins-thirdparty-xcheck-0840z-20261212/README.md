# n11-19299-forward-valuepins-thirdparty-xcheck-0840z-20261212

Third-party independent verification of the 19299 forward value-pin kit
`research/experiments/n11-19299-forward-valuepins-0835z-20261212`
(commit b65252c5, published 2026-12-12 08:35:33Z by the 0835Z repo-side
session), which registers the OB-d value pins for the staged lanes
20417/20423/20418 (r6876/r6936/r8232 := r6838/r6837/r6832).

## Parallel-work disclosure (why this kit is an xcheck, not a second pin kit)

This session (the 0830z long-term-lane session, author of the r6687
twoimpl60m battery kit 6102ceb2) had independently staged the SAME OB-d
value-pin registration work: it copied the 24 primary raws from the lane
19299 mount output and authored its own verifier
(`scripts/verify_19299_forward_battery.py`, sha256
40480de6e99db07d...) BEFORE observing b65252c5. When this session
re-fetched latest main at 08:36:44Z (mandatory pre-push re-fetch), the
0835z kit was already published. Per the no-duplicate-publication rule,
this session publishes only the independent verification. The two
verifiers were authored independently; agreement between them is
stronger evidence than either alone.

## What was verified (all 0 BAD)

### 1. All 24 published input raws byte-identical to independent copies

This session copied the r6832/r6837/r6838 primary raws (4x pp .out,
.done, third.A, third.B, third.done per row) directly from
`_n11-181st-class19299-lane/output` independently of the 0835z
publication. All 24 git blob SHAs equal the 0835z kit input blobs
exactly (e.g. r6838.third.B.15000000 788c0603e2..., r6837.pp1.out
7a1784c098..., r6832.third.done eb4fd5f99e...). The kit `input/`
carries these same 24 files (sha256-pinned in MANIFEST-sha256.txt).

### 2. Independent verifier reproduces all three pins on every field

`scripts/verify_19299_forward_battery.py` (authored before the 0835z
kit was observed; different code from the published
verify_forward_pins.py, stdlib only) checks per row: gate 4/4
node-exact on all replay fields except wall_s; key/legal echo in both
gate and third raws; .done and third.done markers; third A/B
pair-identical on fields 1-8,10- (wall_s excluded); gate/third result
agreement, decisive (result != 0 at budget, not INDET).

- Live mount (lane output + pinned worklist): VERIFY_OK=31 VERIFY_BAD=0,
  run1 == run2 byte-identical. Pin values identical to the published
  ones on every field: r6832 gate `2 5752841 15000000` third
  `2 6767729 15000000 pair-identical`; r6837 gate `2 5494263 15000000`
  third `2 6297139 15000000 pair-identical`; r6838 gate `2 5873953
  15000000` third `2 6805505 15000000 pair-identical`.
- Kit self-contained (`--input-dir input`, no worklist): VERIFY_OK=24
  VERIFY_BAD=0, run1 == run2 byte-identical.

### 3. Worklist cross-checks (beyond the published verifier)

The live-mount run additionally checks (a) the probe-worklist sha256
equals the pinned 202992f5434aeeaa...; (b) the OB-d duplicate-row
identity on s5_index/lo/hi/legal: r6832==r8232 (s5_index 645311),
r6837==r6936 (645316), r6838==r6876 (645318), each with key and legal
identical on both sides; (c) worklist key/legal match the raws echo.
The 3.7MB worklist is kit-excluded (mount-only, same convention as the
0730z xcheck kit); the self-contained mode skips these checks with an
explicit NOTE line.

### 4. r6838 regenerated third.B independently confirmed

Per Addendum 2 of
`research/log/2026-12-12-n11-19299-lane-launch-claim-0715z.md`
(commit 4b78f118), the original r6838.third.B.15000000 was truncated
to 0 bytes by the ~08:25Z duplicate-driver incident and regenerated
~08:33Z with the pinned third_impl.js. This session's verifier
independently confirms the regenerated B raw (blob 788c0603e2..., the
same file the 0835z kit ships) is node-identical to the surviving A
raw on every field except wallS (A: 21.13, regen B: 19.62), and that
the pinned values reproduce from it. This supports the 0835z incident
disclosure from a second container.

### 5. analyze_block_dups_v2.py: OB-d PIN transition reproduced

`scripts/analyze_block_dups_v2.py` (sha256 c8fead3445e7cdad...) is the
0700z groundwork kit's analyze_block_dups.py (blob a40ae971) with only
the PARTNER_LANES map extended per its own "extended as lanes land"
design note: rows 6832/6837/6838 -> _n11-181st-class19299-lane. Run
twice against the mount: FINALBLOCKGROUNDWORK_OK=5 BAD=0, run1 ==
run2 byte-identical. The two OB-d backward obligations of the staged
20417/20423 lanes now read PIN exactly at the published values
(r6876==r6838: PIN gate [2 5873953 15000000] third [2 6805505 15000000
pair-identical]; r6936==r6837: PIN gate [2 5494263 15000000] third
[2 6297139 15000000 pair-identical]); the previously-registered pins
(r842/r1995/r6723/r912/r835/r1994/r6717/r914) are unchanged; the
mutual pair r6896==r6951 and the 20418 forward rows (r8248/r8252)
remain unmeasured, as expected (20418 not staged).

## Reproduce

```bash
python3 scripts/verify_19299_forward_battery.py --input-dir input
python3 scripts/verify_19299_forward_battery.py \
  --lane-output-dir <mount>/_n11-181st-class19299-lane/output \
  --worklist <mount>/_n11-181st-class19299-lane/input/probe-worklist.csv
python3 scripts/analyze_block_dups_v2.py   # mount-based (pinned worklist)
```

Deterministic: every mode run1 == run2 byte-identical (output/
transcripts).

## Epistemic status

Standard 11x11 empty board UNKNOWN. No verdicts consumed; the
result=2 values here are battery values (adoption-pending scratch
measurements under the stated 15000000 budget), NOT verdicts; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts, not
distances. The 19299 lane closeout/completion kit and the 11th census
remain the owner session's exclusive work; this kit does not touch
them. check.py/build.py not run (no repo checkout; n11-lane
convention).
