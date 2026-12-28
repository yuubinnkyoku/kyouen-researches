"""Round49 integrated fixed-MM CP-SAT model: enh2 + r47new + r48deep6.

New over tracked round48 newcuts_model.py: the six refined degree-8 sub-block
identities (cutsA/cutsB) recomputed with all incidence-weight assertions by
refined_cuts.py (copied verbatim from tracked w37-mm-deep-round48), and asserted
equal to the tracked refined_cuts_validation.json snapshot.

For each O6A pair pr in {(0,1),(2,5),(3,4)}:
  4*E[pr] + 2*sum_{j in EoBact_pr} x[j] + 2*sum_{j in H_pr} x[j]
           + 2*sum_{j in Z_pr} x[j] = 40 + 2*|P cap (A\\pr)|
and symmetrically for each O6B pair pr in {(6,9),(7,8),(10,11)}:
  4*E[pr] + 2*sum_{j in EoAact_pr} x[j] + 2*sum_{j in H_pr} x[j]
           + 2*sum_{j in Z'_pr} x[j] = 40 + 2*|P cap (B\\pr)|.

All constraints are exact linear equalities over the existing 372 booleans and
E[pr] auxiliary (which is itself sum of the six x lines of pair pr).  No extra
variables are introduced by r48deep6.
"""
import json, os, sys
from ortools.sat.python import cp_model

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import base_model as B
import newcuts_model as N
import refined_cuts as R

# The recomputed cut line sets must equal the tracked round48 validation snapshot.
_snap = json.load(open(os.path.join(HERE, 'refined_cuts_validation.json'), encoding='utf-8'))
assert R.cutsA == _snap['cutsA'] and R.cutsB == _snap['cutsB']
REFINED_CUTS = R.cutsA + R.cutsB
assert len(REFINED_CUTS) == 6
O6A, O6B = N.O6A, N.O6B
EoA_pairs, EoB_pairs = N.EoA_pairs, N.EoB_pairs
Z_SA, Z_SB = N.Z_SA, N.Z_SB


def refined_terms(cut):
    """(pr, block-other pairs, EoBact/EoAact lines, H lines, Z lines) for a cut."""
    pr = tuple(cut['pr'])
    blk = B.A if cut['block'] == 'A' else B.B
    others = sorted(set(blk) - set(pr))
    eo = sorted(j for js in cut['EoBact'].values() for j in js)
    return pr, others, eo, sorted(cut['H']), sorted(cut['Z'])


def build(P, fix_mm=None, cuts='enh2+r47new+r48deep6'):
    P = list(P); k = len(set(P))
    if cuts != 'enh2+r47new+r48deep6':
        return N.build(P, fix_mm=fix_mm, cuts=cuts)
    model, x, info = N.build(P, fix_mm=fix_mm, cuts='enh2+r47new')
    E = info['E']
    specs = []
    for cut in REFINED_CUTS:
        pr, others, eo, H, Z = refined_terms(cut)
        rhs = 40 + 2 * len(set(P) & set(others))
        lhs = 4 * E[pr]
        lhs = lhs + 2 * sum(x[j] for j in eo)
        lhs = lhs + 2 * sum(x[j] for j in H)
        lhs = lhs + 2 * sum(x[j] for j in Z)
        model.Add(lhs == rhs)
        specs.append(dict(block=cut['block'], pr=list(pr), others=others, eo=eo,
                          H=H, Z=Z, rhs=rhs))
    info.update(ncut=len(specs), refined_specs=specs,
                r48deep6='R-A/B six refined degree-8 sub-block identities')
    return model, x, info


TARGETS = B.TARGETS
make_solver = B.make_solver


if __name__ == '__main__':
    print('refined_cuts geometry + weight assertions PASS; snapshot equality PASS; 6 cuts')
    for s in [refined_terms(c) for c in REFINED_CUTS]:
        print('cut pr=%s block-others=%s |eo|=%d |H|=%d |Z|=%d' %
              (s[0], s[1], len(s[2]), len(s[3]), len(s[4])))
    for idx in sorted(TARGETS):
        P = TARGETS[idx]
        for mm in ([4, 6, 8, 10, 12, 14] if idx == 3 else [7, 9, 13]):
            m, x, info = build(P, fix_mm=mm)
            assert info['ncut'] == 6
            print('build idx=%d MM=%d constraints=%d vars=%d ncut=%d' %
                  (idx, mm, len(m.Proto().constraints), len(m.Proto().variables), info['ncut']))
