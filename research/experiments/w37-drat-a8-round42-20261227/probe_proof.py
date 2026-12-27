import sys
sys.dont_write_bytecode = True
sys.path.insert(0, 'scratch/drat-a8-round42')
import encode
from pysat.solvers import Cadical195
for idx in (0, 1, 16, 56):
    cl, meta = encode.build_instance(8, idx, 'mtotalizer')
    s = Cadical195(bootstrap_with=cl, with_proof=True)
    r = s.solve()
    p = s.get_proof()
    print('idx', idx, 'r', r, 'nlines', len(p), 'last12', p[-12:])
    print('n add', sum(1 for x in p if not x.startswith('d ')), 'n del', sum(1 for x in p if x.startswith('d ')), 'zero additions', [i for i,x in enumerate(p) if x=='0'])
    s.delete()
