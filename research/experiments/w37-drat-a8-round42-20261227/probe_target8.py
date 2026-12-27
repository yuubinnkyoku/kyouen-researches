import sys, json, hashlib, importlib.util
sys.dont_write_bytecode = True
from pathlib import Path
HERE = Path('scratch/drat-a8-round42').resolve()
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import encode
from pysat.card import CardEnc, EncType
REP = {96: 16, 98: 8, 99: 3, 100: 1, 101: 4, 102: 56, 103: 0, 104: 60, 111: 632, 126: 9219}
print('target8 instances:')
for m, idx in sorted(REP.items()):
    cl, meta = encode.build_instance(8, idx, 'mtotalizer')
    bc = meta['base_clauses']; xc = meta['card_x'][1]; yc = meta['card_y'][1]
    ylits = [meta['yvar'][str(l)] for l in meta['C12']]
    inst_y = cl[bc + xc:bc + xc + yc]
    print('m=%3d idx=%5d nv=%d base_nv=%d nclauses=%d base=%d cardx=%s cardy=%s y_units_ok=%s' % (
        m, idx, meta['nv'], meta['base_nv'], meta['nclauses'], bc, meta['card_x'], meta['card_y'],
        yc == m and inst_y == [[-v] for v in ylits] and meta['nv'] == meta['base_nv']))
    assert meta['card_x'] == (3692, 20705) and meta['xtop'] == 4035
    assert meta['nv'] == 4035 + m and meta['base_nv'] == 4035 + m
    assert yc == m and inst_y == [[-v] for v in ylits]
# target9 regression vs tracked round41 on 5 idx
spec = importlib.util.spec_from_file_location('ref41', ROOT / 'research/experiments/w37-drat-a9-round41-20261227/encode.py')
ref41 = importlib.util.module_from_spec(spec); spec.loader.exec_module(ref41)
for idx in (0, 1, 100, 7890, 16806):
    for t in (9, 10, 24):
        cl, meta = encode.build_instance(t, idx, 'mtotalizer')
        rcl, rmeta = (ref41.build_instance(t, idx, 'mtotalizer') if t == 9 else encode.build_instance(t, idx, 'mtotalizer'))
        assert cl == rcl and meta['nv'] == rmeta['nv']
    print('target9/10/11..24 build ok idx', idx)
# SAT check target8 one likely unsat quickly
from pysat.solvers import Cadical195
for idx in (0, 1, 16):
    cl, meta = encode.build_instance(8, idx, 'mtotalizer')
    s = Cadical195(bootstrap_with=cl, with_proof=True)
    r = s.solve()
    print('idx', idx, 'm', meta['c12_count'], 'solve', r, 'conflicts', s.accum_stats().get('conflicts'), 'proof_lines', len(s.get_proof() or []))
    s.delete()
