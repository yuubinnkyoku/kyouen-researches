from pysat.solvers import Cadical195,Cadical300
from pathlib import Path
EXP=Path(__file__).resolve().parent
cnf=[[1,2],[-1,2],[1,-2],[-1,-2]]
(EXP/'tiny.cnf').write_text('p cnf 2 4\n'+'\n'.join(' '.join(map(str,c))+' 0' for c in cnf)+'\n')
for C in [Cadical195,Cadical300]:
    with C(with_proof=True) as s:
        for c in cnf: assert s.add_clause(c) is not False
        r=s.solve(); p=s.get_proof() if r is False else None
        data='\n'.join(p)+'\n'
        (EXP/(C.__name__+'_tiny.drat')).write_text(data)
        print(C.__name__,r,type(p),len(p),repr(data[:80]))
