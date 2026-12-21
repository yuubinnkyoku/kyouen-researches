# MANIFEST — ag2q-d4-e0-gap-audit-20261130 (K1478)

Part A (primary): d=4 e0-gap audit of the K1474 census. Part B
(secondary): independent full-grid d=6 (M_6) census cross-check at
q=32/128, confirming the parallel lane's K1475 (segre-d6) numbers and
closing its q=128 family-only limitation by full enumeration.

- probe_d4audit.py — primary kit (S0 hyperoval line census; S1 q=32 full
  classify + lambda freeness + Frobenius + tau-mirror; S2 q=128 census
  with full capture and classification; S3 d=4 audit of K1474).
- verify_d4audit.py — independent verifier (second moduli, log/exp mul,
  transposed grid, direct-row cross checks, fully direct q=32 sector
  enumeration, Gaussian-elimination quadric typing, probe-example
  re-verification in the probe's fields, d=4 audit reproduction).
  ALL_OK, 35/35 checks.
- fresh_run.sh — staged reproduction (probe1/probe2/verify1/verify2/
  compare; run stages as separate commands: a single full pass exceeds
  the 300 s sandbox command budget).
- PROOF.md — mathematical chain, results, relation to K1474/K1475,
  scope limits, disclosed development bugs (including the K1475
  double-assignment in main recorded there).
- out/probe_d4audit.json — probe output (two runs byte-identical,
  sha256 b49d5d01dbaf1d902f4b63d173c3467b34abe901a3c23133795d511a44fd7a4d).
- out/verify_d4audit.json — verifier output (two runs byte-identical,
  sha256 14204fc15bed72954c77be049969f3d6612c3b0f68a87f1292d6377c4de8cac5).

Headline (asserted in fresh_run.sh compare stage):
- Part A: no e=0 7-hit cells in any checked sector at q=32/64/128 ->
  K1474 totals confirmed complete; K1474 published 8-hit values
  reproduced exactly (q32 b0=620; q64 768/576/576, b0=11,160,
  b0_e0_8=72; q128 hist8=4,608, hist_e0_8=128, b0=188,976,
  b0_e0_8=2,032).
- Part B: (32,6): total 930 = A 775 + B 0 + C 155, k_hist {8:930}
  (K1469 calibration; matches K1475). (128,6): total 408,432 =
  A 359,156 + B 1,016 + C 48,260, k_hist {8:376047, 9:27940, 10:4445};
  all 51,904 normalized solutions conics; Frobenius orbits A 404x7,
  B 146 (1 fixed + 145x7), C 6,896 (2 fixed + 6,894x7).

Note on identifiers: K1475 is currently double-assigned in main
(Segre-type d=6 census at 2026-11-30T19:57Z and an m-ovoid moment sieve at
20:26Z); this kit takes K1478 and does not touch the other items.

Standard lane conventions: 11x11 empty board, 19 roots, two-stone roots
{60,27}, third move {100,108}, S2; all closure classes UNKNOWN throughout;
no verdict numbers consumed.
