# n11 19299 lane completion kit — third-party xcheck (0806Z): ALL AXES PASS

Independent third-party verification of
`research/experiments/n11-19299-lane-completion-0758z-20261213/`
(commit c013749e, published 2026-12-13 07:59:30Z by the 07:55Z
long-term-lane session), performed by a different session (this
08:06Z long-term-lane session) in a fresh container. The verifier
(`scripts/indep_verify_19299.py`) was written from the kit README
and the raw-file formats only; it shares no code with the published
assembler. All checks run against the LIVE knowledge-mount lane raws
(`_n11-181st-class19299-lane/output/`), not against kit copies.

## Axes and results (output/)

1. **Kit transport integrity** (`kit-manifest-check.txt`): all 12
   kit files fetched from main and sha256-hashed — **12/12 MATCH**
   against the kit's own MANIFEST-sha256 (fetch transport is
   byte-exact).
2. **Pinned assembler fresh re-run** (`assembler-rerun.txt`):
   `assemble_lane19299.py` (lane-staged pin, sha256
   df298ce4... == kit pin) re-run on the live lane output:
   **BAD=0, rows_total=58 measured=58 pending=0, win=0 loss=58
   indef=0, two_impl 58/58 agree** — content-identical to the
   published verify-report-19299.txt (only a trailing blank line
   differs; diff discloses it).
3. **Independent re-derivation** (`xcheck-run.txt`,
   `scripts/indep_verify_19299.py`): every row re-derived from the
   raws by independent code — 4/4 gate passes node-exact at 15M
   (replay fields 4-8), zero 30M escalations, .done markers
   consistent, third A/B pair-identical (wallS excluded), key/legal
   agreement with the pinned facts file, stones=5, two-implementation
   verdict agreement 58/58. The published results CSV matches the
   derived table **field-by-field, 58/58 rows, 0 mismatches**.
   Verdict census: **win=0 loss=58**.
4. **Obligation pins vs PARTNER lane raws** (in `xcheck-run.txt`):
   OB1 r6791==r1973, OB2 r6793==r862, OB3 r6810==r6701, OB4
   r6822==r894, MUTUAL r6838==r6876 — each checked node-exact
   (gate result+nodes, third result+nodes) against the PARTNER
   lane's own raws (208th/153rd/180th/153rd/20417 lanes), not
   against the kit prose: **5/5 MATCH**.
5. **k18 calibration pins** (checked in-session, from the live lane
   raws): gate `88,0,15000000,2,2794769` both passes, third prefix
   `third,k18cal,5,88,88,2,3206199,1825665` — MATCH the kit README.
6. **Gather fidelity** (`gather-fidelity.txt`): the kit's
   `input/lane-output-gather-19299.txt` (708 embedded files) parsed
   and compared byte-for-byte against the live lane output:
   **708/708 identical, 0 mismatch**.

**XCHECK19299_0800Z OK** (problems=0, csv_mismatch=0, ob_fail=0).

## Interpretation

The class-19299 lane completion record (58/58 rows measured, all
LOSS-side battery values, two-implementation agreement 58/58, all
five pin obligations discharged node-exact) is **independently
reproduced from primary raws**. The completion kit has no defects
found by this verification. Verdicts remain NOT consumed
(adoption-pending scratch); WIN/LOSS adjudication is chain-owner
only; nodes are df-pn ledger counts, not distances. The standard
11x11 empty board remains UNKNOWN.

## Reproduce

```
python3 scripts/indep_verify_19299.py <published results-gate-19299.csv>
python3 <lane-staged assemble_lane19299.py>   # BAD must be 0
```

Both were run once each in this session (deterministic parsers over
immutable raws); the transcripts in output/ are the session records.

## Epistemic status

Standard 11x11 empty board: UNKNOWN. This kit verifies a
two-implementation battery measurement record; it consumes no
verdict and adjudicates nothing. check.py / build.py not run (no
repo checkout; n11-lane convention). The user's computer is not
reachable (scheduled task); publication is via the GitHub API only.
