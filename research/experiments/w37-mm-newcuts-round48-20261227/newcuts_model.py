"""Round48 integrated model: round47 enh2 + validated r47new parity/degree-8 cuts.

Source inputs (read-only tracked / copied base):
  - base_model.py: verbatim copy of tracked
    research/experiments/w37-mm-cases-round47-20261227/model.py (enh2 model).
  - theory geometry definitions recomputed from base_model incidence and asserted
    equal to tracked theory w37-mm-theory-round47-20261227/newcuts_validation.json
    (copied here as r47_newcuts_validation_ref.json for cross-check only).

r47new cuts added on top of enh2:
  (P)  E0A even, E0B even (E0A=sum E over O6 pairs in block A, E0B likewise).
       Explicit EoA/EoB even lifts are also added; they follow from (N1)/(N2).
  (N1) 2*E0A + EoB + 2*zA = 48 + 2k
  (N2) 2*E0B + EoA + 2*zB = 48 + 2k
where EoA/EoB are the sums of E_pr over the six E\\O6 cross-colour pairs in
block A/B, zA is the sum of the 36 zero-meet neutrals with weight 4 on SA8 and
zB the complementary 36 on SB8.

Domain safety: EoA and EoB are each a sum of six E vars with domain 0..6, so
their exact natural domain is [0,36]; zA,zB in [0,36] (36 binary vars each),
e0A_half/e0B_half in [0,6].  (The theory-lane test script used 0..24 for
EoA/EoB, which is only a census-observed maximum; here the full natural [0,36]
domain is used so the integration cannot exclude a feasible non-census load.)
"""
import json, os, sys
from ortools.sat.python import cp_model

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import base_model as B

THEORY = os.path.join(B.ROOT, 'research/experiments/w37-mm-theory-round47-20261227')
REF = json.load(open(os.path.join(THEORY, 'newcuts_validation.json'), encoding='utf-8'))

O6A = sorted(pr for pr in B.O6 if pr[0] < 6)
O6B = sorted(pr for pr in B.O6 if pr[0] >= 6)
EoA_pairs = sorted(pr for pr in B.Ecross - B.O6 if pr[0] < 6)
EoB_pairs = sorted(pr for pr in B.Ecross - B.O6 if pr[0] >= 6)

# Recompute SA8 / SB8 / Z_SA / Z_SB from tracked geometry.
inc = {p: [j for j in range(372) if p in B.h1[j] or p in B.h2[j]] for p in range(400)}
onpair = set(p for q in range(12) for p in B.pairs[q]['d2_points'])
deg8 = set(p for p in B.D2 if p not in onpair and len(inc[p]) == 8)
SA8 = set(p for pr in O6A for j in B.E_var[pr] for p in B.h2[j]) & deg8
SB8 = set(p for pr in O6B for j in B.E_var[pr] for p in B.h2[j]) & deg8
assert len(SA8) == 72 and len(SB8) == 72 and not (SA8 & SB8) and SA8 | SB8 == deg8
Z_SA = [j for j in B.ZVars if sum(1 for p in B.h2[j] if p in SA8) == 4]
Z_SB = [j for j in B.ZVars if j not in set(Z_SA)]
assert len(Z_SA) == 36 and len(Z_SB) == 36
assert all(sum(1 for p in B.h2[j] if p in SA8) == 0 for j in Z_SB)
assert all(sum(1 for p in B.h2[j] if p in SB8) == 4 for j in Z_SB)
assert all(sum(1 for p in B.h2[j] if p in SB8) == 0 for j in Z_SA)

# Cross-check recomputed sets vs tracked r47 theory validation artifact.
assert EoA_pairs == sorted(tuple(x) for x in REF['EoA_pairs'])
assert EoB_pairs == sorted(tuple(x) for x in REF['EoB_pairs'])
assert Z_SA == sorted(REF['Z_SA_lines'])
assert len(EoA_pairs) == 6 and len(EoB_pairs) == 6 and REF['Z_SB_count'] == 36
# Incidence weights underlying (N1)/(N2).
for pr in O6A:
    assert all(sum(1 for p in B.h2[j] if p in SA8) == 4 for j in B.E_var[pr])
for pr in O6B:
    assert all(sum(1 for p in B.h2[j] if p in SA8) == 0 for j in B.E_var[pr])
for pr in EoA_pairs:
    assert all(sum(1 for p in B.h2[j] if p in SA8) == 0 for j in B.E_var[pr])
for pr in EoB_pairs:
    assert all(sum(1 for p in B.h2[j] if p in SA8) == 2 for j in B.E_var[pr])
for j in B.svars:
    assert sum(1 for p in B.h2[j] if p in SA8) == 2
for j in B.MM_var.values():
    assert sum(1 for p in B.h2[j] if p in SA8) == 0
for pr in O6B:
    assert all(sum(1 for p in B.h2[j] if p in SB8) == 4 for j in B.E_var[pr])
for pr in O6A:
    assert all(sum(1 for p in B.h2[j] if p in SB8) == 0 for j in B.E_var[pr])
for pr in EoB_pairs:
    assert all(sum(1 for p in B.h2[j] if p in SB8) == 0 for j in B.E_var[pr])
for pr in EoA_pairs:
    assert all(sum(1 for p in B.h2[j] if p in SB8) == 2 for j in B.E_var[pr])


def build(P, fix_mm=None, cuts='enh2+r47new'):
    """Build enh2 (+ r47new when requested) fixed-P/fixed-MM CP-SAT model."""
    P = list(P); k = len(set(P))
    model, x, info = B.build(P, cuts='enh2', fix_mm=fix_mm)
    if cuts == 'enh2':
        return model, x, info
    assert cuts == 'enh2+r47new'
    E = info['E']; E0A = info['e0A']; E0B = info['e0B']
    # (P) E0A,E0B even; a+b==6 is implied by e0A+e0B==12 but keeps halves explicit.
    a = model.NewIntVar(0, 6, 'e0A_half')
    b = model.NewIntVar(0, 6, 'e0B_half')
    model.Add(E0A == 2 * a)
    model.Add(E0B == 2 * b)
    model.Add(a + b == 6)
    # EoA/EoB over E\O6 cross pairs; natural domain 0..36 (six E vars each 0..6).
    EoA = model.NewIntVar(0, 36, 'EoA')
    EoB = model.NewIntVar(0, 36, 'EoB')
    model.Add(EoA == sum(E[pr] for pr in EoA_pairs))
    model.Add(EoB == sum(E[pr] for pr in EoB_pairs))
    # explicit parity lifts for EoA/EoB (implied by N1/N2; sound extra propagation)
    eoA2 = model.NewIntVar(0, 18, 'EoA_half')
    eoB2 = model.NewIntVar(0, 18, 'EoB_half')
    model.Add(EoA == 2 * eoA2)
    model.Add(EoB == 2 * eoB2)
    # degree-8 block identities (N1),(N2)
    zA = model.NewIntVar(0, 36, 'zA')
    zB = model.NewIntVar(0, 36, 'zB')
    model.Add(zA == sum(x[j] for j in Z_SA))
    model.Add(zB == sum(x[j] for j in Z_SB))
    model.Add(2 * E0A + EoB + 2 * zA == 48 + 2 * k)
    model.Add(2 * E0B + EoA + 2 * zB == 48 + 2 * k)
    info.update(a=a, b=b, EoA=EoA, EoB=EoB, eoA2=eoA2, eoB2=eoB2, zA=zA, zB=zB,
                O6A=O6A, O6B=O6B, EoA_pairs=EoA_pairs, EoB_pairs=EoB_pairs,
                Z_SA=Z_SA, Z_SB=Z_SB, SA8=SA8, SB8=SB8)
    return model, x, info


TARGETS = B.TARGETS
make_solver = B.make_solver


if __name__ == '__main__':
    print('geometry assertions PASS')
    print('O6A', O6A, 'O6B', O6B)
    print('EoA_pairs', EoA_pairs)
    print('EoB_pairs', EoB_pairs)
    print('Z_SA', Z_SA)
    print('Z_SB', Z_SB)
