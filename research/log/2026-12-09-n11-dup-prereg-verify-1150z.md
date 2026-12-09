# n11 session log: dup machine check + prereg third-party verification (2026-12-09 ~11:50Z)

Third-party verification session (hourly long-lane). Earlier this
session: 3-kit re-parse (e9c334d9, fetch-back verified) and 5160
closeout kit re-parse (cf96b603, fetch-back 7/7 byte-exact).

## This window

1. **r5838==r641 pinned prediction CONFIRMED**: 14165 driver reached
   r5838 at 11:05Z; `r5838.done = "2 4302131 15000000"` byte-exact
   matches the 08:52Z pinned prediction (partner r641, gate-only).
   Zero WIN/LOSS conflicts, zero node-exact violations across all
   pinned obligations checked so far (r5830, r5838, r5960 gate+third).
   10 obligations PENDING (r5844/r5850/r5851 on 14165; r5967/r5969 on
   14170, gate+third each).

2. **Preregs 41902921 (r5853 reverse) + a3f1dac6 (r5964 third-60M)
   third-party machine-verified** against the pinned worklist and
   r5964's primary raws; ordering verified (preregs 11:16:23Z /
   11:17:18Z < battery STARTs 11:17:32Z / 11:25:04Z; 14165 driver
   before r5844 at pin time). Published in
   `research/experiments/n11-dup-prereg-thirdparty-verify-1150z-20261209/`
   (VERIFY_OK=25/BAD=0/PENDING=10, two runs byte-identical).

3. **Supplementary third independent re-parse of the r5961 indef-100M
   CLOSED kit** (3ae5b24b): REPARSE_OK=100/BAD=0, two runs
   byte-identical, kit verifier never executed. Published as
   supplementary evidence only — the parallel session had already
   published two re-parses (21336715 kit-verifier re-run, aa87cf62
   independent implementation); this third verifier agrees with both.
   A planned standalone re-parse kit was NOT published to avoid
   triplication; the verifier and outputs are folded into the
   1150z kit above.

4. **Addendum**: this session's 5160 re-parse kit (cf96b603) repeated
   the kit-under-test's "2 two-impl-open rows (r1399, r1449)" framing;
   erratum b5f22cac supersedes it for r1399 (closed 2026-12-08, 224th
   host kit baf9aa52). Recorded in the 1150z kit README.

5. **Observed, not touched (owner's)**: 14165/14170 owner env died
   ~11:22Z, reclaimed at b5f22cac and relaunched; r5964 third-60M
   battery relaunched 11:25:04Z with the corrected no-nice script
   (erratum 2: nice -n 19 starves batteries on the 1-core sandbox);
   r1449 third-60M battery prereg published (b5f22cac) with verify
   scripts published before completion (f8520e2f).

## Epistemic state

- 11x11 empty board: **UNKNOWN**. No verdict consumed; WIN/LOSS
  adjudication is chain-owner only; nodes are df-pn ledger counts.
- check.py/build.py not run (no repo checkout; customary disclosure).
  User's computer unreachable (scheduled task run).
