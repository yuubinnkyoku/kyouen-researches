# MUT — 5 external mutants (loci disjoint from the kit's own mutate.py set)

Method: scratch copy of the fetched kit placed INSIDE the experiments/ layout
(so the sibling import resolves — a copy in a system temp dir fails to import
and every mutant "dies" vacuously, the trap the kit's own copy_tree docstring
warns about; verified: the first attempt in /tmp produced 5/5 uniform loader
errors including the control).  One textual substitution per copy, suite run
with `python -m unittest discover -p 'test_*.py'`, output/ kept so the
artifact tests can read model.json.  The published kit was never touched.

Control (no mutation): PASSED (Ran 26 tests).

name                                    locus       substitution                                verdict
M1 e6.reflect sign flip                 e6.py       v[i] + c*alpha[i] -> v[i] - c*alpha[i]       killed (ERROR in test_25_classes_...)
M2 run.spectrum double count            run.py      spectrum[t] += 1 -> spectrum[t] += 2         SURVIVED
M3 run.trace_from_count off-by-one      run.py      rest // q -> rest // q + 1                   killed (FAIL test_trace_from_count_is_integral)
M4 lines3 skip normalisation            lines3.py   out.add(tuple(F.mul(y, inv) ...)) -> out.add(v)   SURVIVED
M5 run.pairs wrong key                  run.py      pairs[(m, t)] -> pairs[(m, t + 1)]           SURVIVED

2/5 killed, 3/5 survived.

Why the survivors are coverage notes, not claim defects: the 26-test suite
recomputes the group/trace/geometry quantities through its own calls and
checks the committed artifact (output/model.json) for the rest.  M2, M4 and M5
sit in code paths that the suite reaches only through the committed artifact
(model.json) or not at all, so a mutation there does not change any test's
inputs.  The artifact itself is separately pinned by three independent
evidence layers: X1 (model.json content-identical across 3 reruns from the
published code), X2 (all 67 claims re-derived from model.json), and XR
(all 61 claims re-derived from a from-scratch implementation that shares no
code with the kit).  A mutation of the counting code would corrupt a
regenerated model.json, which X1/XR would catch immediately; the unittest
suite alone does not.

The kit's own mutate.py (6 mutants, 5 killed, 1 documented equivalent
survivor) targets loci the suite does exercise (e6 root search, generating
set, extend.py embedding, run.element_order); the external set above was
chosen blind and deliberately includes bookkeeping loci to map the suite's
coverage boundary.
