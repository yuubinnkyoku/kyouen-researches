# K1469 kit: conic 6-subset census of the monomial hyperovals M_d

- PROOF.md — Lemma CN (conic+nucleus trichotomy), Theorem CN3 (the new
  d = q-2 family: M_{q-2} = conic XY+Z^2 plus nucleus P(0), hyperoval for
  all h), Proposition M (tau-mirror census invariance), the sporadic
  discovery (q=32: d=4/8 total 46128, d=6 total 49569 conic 6-subsets),
  census table, verification summary, dev-bug disclosures.
- probe_k1469.py — main implementation (diagonal-line pentagon route,
  first-moduli log/exp fields, full census). 6 checks PASS
  (C1/C2/C3 exhaustive census q=8 d{2,4,6} / q=16 d{2,8,14} /
  q=32 d{2,4,6,8,16,30}, C4 arc validity, C5 D6c collapse cross-check,
  C6 q=64 samples d{2,32}), deterministic, 2-run byte-identical
  (out/probe_k1469.json sha256 fb96528fba6d1b7e5b3367a2bd51057913ff2eebdf493f203a31e76d7e432e62). ~62 s.
- verify_k1469.py — independent implementation (second primitive
  irreducible moduli by runtime search, carryless shift-XOR arithmetic
  with Fermat inverses, bottom-up-pivot kernel, pentagon purely by the
  conic-nucleus route). 4 checks ALL_OK, reproduces the full census
  including the sporadic q=32 numbers, deterministic, 2-run
  byte-identical
  (out/verify_k1469.json sha256 fb335e6c2f60eb84e7d8656ab16130d29a009dac9fcc89b3ff3804384bf4504e). ~163 s.
- fresh_run.sh — rerun both scripts and hash the outputs (verify needs
  ~3 minutes).
- out/probe_k1469.json, out/verify_k1469.json — run outputs.

Scope note: the standard 11x11 empty board, 19 roots, two-stone root
{60,27}, third move {100,108}, S2, and all closure classes remain UNKNOWN;
this experiment consumes no verdict. Machine time only; wall numbers
wherever mentioned are bookkeeping.
