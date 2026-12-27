#!/usr/bin/env python3
"""Run one PySAT solver on one CNF with timer interrupt; save result and validate SAT model."""
import sys, json, time, threading, random, hashlib, traceback
from pathlib import Path
H=Path(__file__).resolve().parent
RES=H/'results'
def main():
    tag,name,cnfname,seed,phase,limit=sys.argv[1:7]
    seed=int(seed); limit=float(limit)
    from pysat.formula import CNF
    from pysat.solvers import Solver
    HERE=H/'out'
    cnf=CNF(from_file=str(HERE/cnfname))
    meta=json.loads((H/'cnf_hardened_meta.json').read_text())
    U=meta['U']; anchors=meta['anchors']
    t0=time.time()
    out=dict(tag=tag,solver=name,cnf=cnfname,seed=seed,phase=phase,time_limit=limit,started=time.strftime('%Y-%m-%d %H:%M:%S'))
    try:
        s=Solver(name=name,bootstrap_with=cnf.clauses,use_timer=True)
        cfg={}
        try:
            s.configure({'seed':seed})
            cfg['seed']='ok'
        except Exception as e:
            cfg['seed']=str(e)[:80]
        # random phases for original vars if requested
        try:
            if phase=='pos': s.set_phases([v for v in range(1,341)])
            elif phase=='neg': s.set_phases([-v for v in range(1,341)])
            elif phase.startswith('rand'):
                rng=random.Random(seed*7919+int(phase[4:] or '0'))
                s.set_phases([v if rng.random()<0.5 else -v for v in range(1,341)])
        except Exception as e:
            cfg['phase_err']=str(e)[:80]
        cfg['phase']=phase
        out['config']=cfg
        timer=threading.Timer(limit,s.interrupt); timer.daemon=True; timer.start()
        res=s.solve_limited(expect_interrupt=True)
        timer.cancel()
        elapsed=time.time()-t0
        out['elapsed_s']=round(elapsed,3)
        try: out['stats']=s.get_stats()
        except Exception as e: out['stats_err']=str(e)[:100]
        if res is True:
            model=s.get_model()
            out['status']='SAT'
            pos=set(v for v in model if v>0)
            xl=[v for v in range(1,341) if v in pos]
            full=sorted(set(anchors+[U[v-1] for v in xl]))
            out['x_count']=len(xl)
            import validate
            vr=validate.validate(full)
            out['validation']=vr
            if vr['valid']:
                out['status']='SAT_VALID'
                (H/f'CANDIDATE_{tag}.json').write_text(json.dumps(dict(tag=tag,solver=name,cnf=cnfname,validation=vr),indent=1)+'\n')
            else:
                out['status']='SAT_INVALID'
            out['model_raw']=model[:341]
        elif res is False:
            out['status']='UNSAT'
        else:
            out['status']='TIMEOUT_OR_UNKNOWN'
        try: s.delete()
        except Exception: pass
    except Exception as e:
        out['status']='ERROR'; out['error']=repr(e); out['traceback']=traceback.format_exc()[-2000:]
        out['elapsed_s']=round(time.time()-t0,3)
    (RES/f'{tag}.json').write_text(json.dumps(out,indent=1)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('validation','model_raw','traceback')}),flush=True)
if __name__=='__main__': main()
