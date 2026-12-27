import json,time
from pathlib import Path
from pysat.solvers import Cadical195
EXP=Path(__file__).resolve().parent
t0=time.time()
clauses=[]
with open(EXP/'full286.cnf') as f:
    for ln in f:
        if ln[0] in 'cp': continue
        clauses.append([int(x) for x in ln.split()[:-1]])
meta=json.loads((EXP/'full286_meta.json').read_text())
y0=set(meta['y0_residual_vars']); res=clauses[:20712]
y0block=[-v for v in sorted(y0)]
bi=[i for i,c in enumerate(clauses) if c==y0block]
assert len(bi)==1 and bi[0]>=20712
out={}
# A residual-only with assumptions equal Y0; corrected semantic check
with Cadical195(use_timer=True) as s:
    for c in res: s.add_clause(c)
    tm=time.time(); r=s.solve(assumptions=[v if v in y0 else -v for v in range(1,373)]); dt=time.time()-tm
    m=s.get_model() if r else []
    ms=set(m)
    ok=all(any(l in ms for l in c) for c in res)
    out['A_residual_only_y0_assumptions']={'result':bool(r),'solve_s':round(dt,4),'y0_model_satisfies_all_residual':ok,'model_len':len(m),'stats':s.accum_stats()}
    print('A',out['A_residual_only_y0_assumptions'],flush=True)
# B full + Y0 assumptions -> UNSAT instantly
with Cadical195(use_timer=True) as s:
    for c in clauses: s.add_clause(c)
    tm=time.time(); r=s.solve(assumptions=[v if v in y0 else -v for v in range(1,373)]); dt=time.time()-tm
    out['B_full_with_y0_assumptions']={'result':bool(r),'solve_s':round(dt,4),'stats':s.accum_stats()}
    print('B',out['B_full_with_y0_assumptions'],flush=True)
# C residual-only with Y0 phase hint no assumptions -> SAT should recover Y0 or another known model
with Cadical195(use_timer=True) as s:
    for c in res: s.add_clause(c)
    s.set_phases([v if v in y0 else -v for v in range(1,373)])
    tm=time.time(); r=s.solve(); dt=time.time()-tm
    m=s.get_model() if r else []
    ms=set(m); sel=tuple(sorted(v for v in m if 1<=v<=372))
    out['C_residual_only_y0_phases']={'result':bool(r),'solve_s':round(dt,4),'n_selected':len(sel),'selected_is_y0':sel==tuple(sorted(y0)),'all_clauses_sat':all(any(l in ms for l in c) for c in res),'stats':s.accum_stats()}
    print('C',out['C_residual_only_y0_phases'],flush=True)
# D full formula with EXACTLY the one Y0 block removed, y0 phases -> should SAT with Y0
cl_d=[c for i,c in enumerate(clauses) if i!=bi[0]]
assert len(cl_d)==58007
with Cadical195(use_timer=True) as s:
    for c in cl_d: s.add_clause(c)
    s.set_phases([v if v in y0 else -v for v in range(1,373)])
    tm=time.time(); r=s.solve(); dt=time.time()-tm
    m=s.get_model() if r else []
    ms=set(m); sel=tuple(sorted(v for v in m if 1<=v<=372))
    out['D_full_minus_y0_block_y0_phases']={'result':bool(r),'solve_s':round(dt,4),'n_selected':len(sel),'model_is_y0':sel==tuple(sorted(y0)),'all_clauses_but_removed_sat':all(any(l in ms for l in c) for c in cl_d),'removed_block_satisfied_by_model':any(l in ms for l in y0block),'stats':s.accum_stats()}
    print('D',out['D_full_minus_y0_block_y0_phases'],flush=True)
out['elapsed_s']=round(time.time()-t0,3)
(EXP/'controls_result.json').write_text(json.dumps(out,indent=1))
