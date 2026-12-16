# X1 — rerun of the published pipeline (3x content-identical) + unittest + mutate + README regen

Environment: Python 3.12.14, sandbox memory cap ~1.04 GB (cgroup memory.max).
Node not needed (the kit is pure Python).

## Environment adaptation (disclosed deviation): memory shim for toolkit.points

The original `toolkit.points(F, n)` appends `normalise(F, v)` for EVERY nonzero
v in F^n and then does `sorted(set(out))`.  At q=64, n=4 that materialises
16,777,216 tuples (several GB) before dedup, which exceeds the sandbox cap:
the unmodified pipeline is OOM-killed (SIGKILL, rc=137) inside gate_geometry
at the min4-over-F_64 point count.  The group-theory gates (lattice, group,
trace, characters, classes, order3, coverage, spectrum) all run unmodified in
~2 s with ~40 MB RSS; only the q=64 point count dies.

The shim (evidence/shim-toolkit.py) overrides ONLY points(): it keeps vectors
that are already canonical (first nonzero coordinate == F.one) — exactly the
fixed points of normalise() — so the output list is identical while never
materialising more than the |PG(3,q)| canonical vectors.  Everything else is
re-exported from the original file unmodified.

Shim equivalence evidence (exact list equality with the original points(),
n=3 and n=4): q=4 (85 pts), q=5 (156), q=16 (4369), q=25 (16276) — identical.
q=64: 266,305 = (64^4-1)/63 canonical points, count as expected.

## Results (with the shim preloaded via sys.modules / PYTHONPATH sitecustomize)

1. `python run.py` x3: rc=0 x3, "41 gates, 0 failed", trace set
   [-2, -1, 0, 1, 2, 3, 4, 5, 7] x3.  output/model.json content-identical to
   the published blob 1a6b4999 (JSON-normalised comparison True x3, no
   differing keys).  Wall time ~11-12 s per run (published timing.json:
   total 94.73 s on the chain-owner's machine; the difference is the q=64
   point count, which the shim makes single-pass).
2. `python -m unittest test_trace`: Ran 26 tests, OK (11.9 s).
   NOTE: the published README says "テスト 25 個" — see erratum.
3. `python mutate.py`: control passed; 5 killed, 1 survived of 6;
   output/mutants.json content-identical to published blob d4530576.
   The survivor ("embedding evaluates the modulus polynomial backwards") is
   the documented equivalent mutant (GF(4) modulus x^2+x+1 is a palindrome).
4. `python make_readme.py`: README.md regenerated, byte-identical to the
   published blob 36761a32 (125 lines).

Gate CLASSES/sizes_match_committed_characters_json requires the sibling
cap-complex-equivariant-20261209/output/characters.json to be present next to
the kit (repo layout); with it fetched, the gate passes and model.json is
fully identical.  Without it the gate fails with ref=None (environment gap,
not a claim defect).
