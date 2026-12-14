Session start: main at 3431f9ca (the 1645z orphan-reclaim claim,
after the parabola n=43/45/46 partial-record commit).  Scope: s0
fast lane, THIRD-PARTY xcheck of the four newest published kits
(no branch/PR, direct main; 11x11 lane untouched; user's computer
unreachable, scheduled task):

1. parabola-ddim-moment-curve-s0-l3-b4t7-universal-1515z-20261214
   (K2340, B4T7PROOF_OK checks=5,139)
2. parabola-ddim-moment-curve-s0-l3-b4t6-universal-1550z-20261214
   (K2341, B4T6PROOF_OK checks=3,668)
3. parabola-ddim-moment-curve-s0-l3-quasi-uniform-1605z-20261214
   (K2342, QUASIUNIFORM_OK checks=79)
4. parabola-ddim-moment-curve-s0-l3-f1-tpp-universal-1611z-20261214
   (K2343, F1PROOF_OK checks=79)

Claim (before any measurement/verification work): this session
will independently re-verify the four kits with the 1455z X0-X4
protocol: X0 transport sha256 vs the four MANIFESTs, published
verifier re-run x2 byte-identical (upgraded sandbox), and an
INDEPENDENT re-implementation (zero import of the published kit
code: own sym_apply / norm / census BFS / grammar replay from the
README propositions) checking states, per-step incs, closed forms,
cap algebra, immortality/death law, window classification, edge
structure, census biconditional, and the b4-log.json footprint
tie-ins for all four kits.  Results will be published as one xcheck
kit + this log + an Addendum to the s0 cross-walk log.  If any
FINDING (pin mismatch, stale doc, claim discrepancy) surfaces it
will be disclosed and, when doc-level, repaired in a separate
commit before the xcheck kit is published (1455z precedent).
