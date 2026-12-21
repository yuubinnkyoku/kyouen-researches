# K1464 kit: pentagon maps of the monomial hyperovals M_d

- PROOF.md — Theorem PM (closed pentagon forms, universal in d via formal
  exponents), Lemma DV (Δ-divisibility), mirror corollary, Theorem CT
  (conic trace of d = 2^(h−1)), verification summary, dev-bug disclosures.
- probe_k1464.py — main implementation: D-linear-exponent symbolic engine
  + first-moduli finite fields + RREF/polar-kernel nucleus machinery.
  13 checks PASS, deterministic, 2-run byte-identical
  (out/probe_k1464.json sha256 0d4b97e09ffca88f60d99c75dd35bbc2fccecbf09526eacb165520b13456e6f8).
- verify_k1464.py — independent implementation (second irreducible moduli by
  runtime search, lines as point-triple cross products, concurrency by
  3-line determinants, nucleus by 5x5-minor conic + tangent intersection).
  7 checks ALL_OK, deterministic, 2-run byte-identical
  (out/verify_k1464.json sha256 a167e2e751701fb0e4e7daee2d39c1a5153364909c167bed9cf49853babf30b4).
- fresh_run.sh — rerun both scripts and hash the outputs.
- out/probe_k1464.json, out/verify_k1464.json — run outputs.

Scope note: the standard 11x11 empty board, 19 roots, two-stone root
{60,27}, third move {100,108}, S2, and all closure classes remain UNKNOWN;
this experiment consumes no verdict. Machine time only; wall/node numbers
wherever mentioned are bookkeeping.
