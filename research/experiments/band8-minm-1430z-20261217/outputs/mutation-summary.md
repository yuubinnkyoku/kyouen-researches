# Mutation battery (q0=71, cap 27,000,000)

Published scan4_band8.py vs two deliberate mutations. Each variant was executed
twice (pre-reset 2026-12-17 and post-reset re-run); both executions gave identical
values.

| variant | change | first admissible M | verdict |
|---|---|---|---|
| baseline | published script | 26,884,225 | reference (K2579 anchor) |
| MUT-A | primitivity gate removed (`gcd(gcd(rx,ry),q0)==1` -> `true`) | 1,638,325 | KILL |
| MUT-B | class-size threshold `v >= 5` -> `v >= 4` | 1,456,985 | KILL |

Interpretation:
- MUT-A shows the primitivity filter is load-bearing: without it, non-primitive
  residue classes are admitted ~16x earlier.
- MUT-B shows the size-5 threshold is load-bearing; the value 1,456,985 equals
  the value obtained under the same mutation in the K2579 battery, a
  cross-session agreement on the mutation path.
- Both mutations produce early false admissible M, i.e. the filters are not
  merely decorative; the battery passes only the unmutated pipeline.
