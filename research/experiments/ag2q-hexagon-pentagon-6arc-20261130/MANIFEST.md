# MANIFEST — ag2q-hexagon-pentagon-6arc-20261130

Kit for K1456: the pentagon-point hexagon 6-arc theorem, the C(S)∩H
cap, LemmaPair, and an independent alternative proof of the K1455
D6 converse (within the regular hyperoval), char 2.

## Files

| file | role |
|---|---|
| probe_k1456.py | main probe: symbolic GF(2) identity engine, direct delta-line machinery, full enumerations q=8/16/32, samples at q=32/64 (37 checks) |
| verify_k1456.py | independent verifier: log/exp GF under a second irreducible modulus, primitive search, nucleus via tangent intersection, classification from closed forms only (34 checks) |
| fresh_run.sh | rerun both, print sha256 |
| PROOF.md | hand proofs (LemmaPair, TheoremI, TheoremW), machine-proof explanation, alternative D6-converse proof (claim = K1455 TheoremD6c), status legend, honesty log |
| out/probe_k1456.json | probe output (all_ok true) |
| out/probe_k1456.sha256 | sha256 of the json |
| out/verify_k1456.json | verifier output (all_ok true) |
| out/verify_k1456.sha256 | sha256 of the json |

## Run

```bash
./fresh_run.sh
```

Environment: python3, standard library only. Deterministic (fixed-seed
LCG for all sampling; full enumeration elsewhere). Reruns are
byte-identical.

## Disclosure

* check.py / build.py (repo tooling) were NOT run in this session:
  the sandbox could not install the required PyYAML dependency. The
  published item follows the K1454/K1455 item schema manually.
* Development bugs hit and fixed before publication are listed in
  PROOF.md §7 (wrong C0 coefficient order; wrong first draft of M3;
  a misread coordinate producing false witnesses; verifier log-table
  refill bug and mistyped moduli; two environment resets).
* Scope: results are universal over GF(2^h) where proved; the
  conic-avoidance observation (§6) is exhaustive only and no
  universal claim is made for it.
