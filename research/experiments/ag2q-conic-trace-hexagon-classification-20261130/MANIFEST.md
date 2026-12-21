# K1468 kit: conic-trace hexagon classification for M_d (d = 2^(h-1) and the d = 2 mirror)

- PROOF.md — Lemma BS (big sections), Theorem CT6 (collapse trichotomy,
  INF always a pentagon point, counts C(q+1,6)/C(q+1,5)), q = 4 edge,
  verification summary, dev-bug disclosures.
- probe_k1468.py — main implementation: geometric pentagon route
  (diagonal points -> delta lines -> common point), first-moduli fields
  with log/exp tables. 8 checks PASS, deterministic, 2-run
  byte-identical
  (out/probe_k1468.json sha256 7cb2c612e8e1a4327721b9f08c82d475f065791524ab18ca29ff878d913d56dc).
- verify_k1468.py — independent implementation (carryless shift-XOR
  arithmetic, Fermat inverses, second primitive irreducible moduli by
  runtime search, pentagon purely by conic-nucleus route
  Veronese-RREF + polar kernel, bottom-up-pivot determinants).
  4 checks ALL_OK, deterministic, 2-run byte-identical
  (out/verify_k1468.json sha256 7c160e29e629c22dfa338953b26afa2981c756280580d0316148b9b84a7d1d4a).
- fresh_run.sh — rerun both scripts and hash the outputs.
- out/probe_k1468.json, out/verify_k1468.json — run outputs.

Scope note: the standard 11x11 empty board, 19 roots, two-stone root
{60,27}, third move {100,108}, S2, and all closure classes remain UNKNOWN;
this experiment consumes no verdict. Machine time only; wall numbers
wherever mentioned are bookkeeping.
