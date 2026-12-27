"""Raw ALLSAT enumeration of anchored-C4 residual solutions with PySAT."""
import sys, time, json, os, argparse, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from model import load, masks_from_tsv
import numpy as np
from pysat.solvers import Solver
from itertools import combinations
HERE = os.path.dirname(os.path.abspath(__file__))

def build_cnf(M):
    pm=M['pmask']; d=M['d']; N=M['N']; cnf=[]
    for p in range(400):
        js=[j for j in range(N) if pm[p,j]]; r=int(d[p])
        if not js: assert r==0; continue
        a=len(js)
        if r==0: cnf += [[-(j+1)] for j in js]; continue
        for sub in combinations(js,r+1): cnf.append([-(j+1) for j in sub])
        for sub in combinations(js,a-r+1): cnf.append([j+1 for j in sub])
    return cnf

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--solver',default='cadical195'); ap.add_argument('--out',default=os.path.join(HERE,'raw_models.txt'))
    ap.add_argument('--max-seconds',type=float,default=0); ap.add_argument('--max-models',type=int,default=0)
    ap.add_argument('--phases',default=''); ap.add_argument('--seed',type=int,default=0); ap.add_argument('--log',default=os.path.join(HERE,'raw_allsat.log'))
    args=ap.parse_args(); M=load(); N=M['N']; cand=M['candLine']; C4=M['C4']; pm=M['pmask']; d=M['d']
    cnf=build_cnf(M); s=Solver(name=args.solver,bootstrap_with=cnf)
    ph=[]
    if args.phases:
        for line in open(args.phases):
            tok=line.strip()
            if not tok: continue
            if len(tok)==100 and all(c in '0123456789abcdef' for c in tok): ph.append(int(tok,16))
            else:
                parts=tok.split('\t')
                if len(parts)>1: ph.append(int(parts[1],16))
    if ph:
        m=ph[-1]; s.set_phases([j+1 if (m>>cand[j])&1 else -(j+1) for j in range(N)]); 
    rng=np.random.default_rng(args.seed)
    if args.seed and not ph:
        s.set_phases([j+1 if rng.integers(2) else -(j+1) for j in range(N)])
    out=open(args.out,'a'); logf=open(args.log,'a')
    def log(m):
        print(m,flush=True); logf.write(m+'\n'); logf.flush()
    t0=time.time(); cnt=0; lastlog=0
    while True:
        if args.max_seconds and time.time()-t0>args.max_seconds: log(f'STOP time models={cnt} elapsed={time.time()-t0:.2f}'); break
        t=time.time(); ok=s.solve(); dt=time.time()-t
        if not ok: log(f'UNSAT models={cnt} elapsed={time.time()-t0:.2f} FINAL'); break
        model=s.get_model(); x=np.array([1 if model[j]>0 else 0 for j in range(N)],dtype=np.uint8)
        assert np.array_equal(pm@x,d)
        full=0
        for k in C4: full|=1<<k
        for j in range(N):
            if x[j]: full|=1<<cand[j]
        assert full.bit_count()==100
        out.write(f'{full:0100x}\n'); cnt+=1
        s.add_clause([-(j+1) if x[j] else j+1 for j in range(N)])
        if cnt<=10 or time.time()-t0-lastlog>=10:
            lastlog=time.time()-t0; log(f'models={cnt} elapsed={lastlog:.2f} last_solve={dt:.4f} rate={cnt/(time.time()-t0):.1f}/s')
        if args.max_models and cnt>=args.max_models:
            log(f'STOP maxmodels models={cnt} elapsed={time.time()-t0:.2f}'); break
    s.delete(); out.close()
    json.dump(dict(models=cnt,elapsed=round(time.time()-t0,3),solver=args.solver,phases=args.phases,seed=args.seed),open(os.path.join(HERE,'raw_partial.json'),'w'),indent=2)

if __name__=='__main__': main()
