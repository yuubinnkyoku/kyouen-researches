import sys, os, json, collections
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import base_model as M
import newcuts_model as N
ev={j:pr for pr,js in M.E_var.items() for j in js}
mmv={j:ab for ab,j in M.MM_var.items()}
def typ(j):
    if j in M.pvar: return 'PAIR'
    if j in ev: return 'E'
    if j in mmv: return 'MM'
    if j in M.ZVars: return 'Z'
    if j in M.svars: return 'S'
    return '?'
V=json.load(open(os.path.join(HERE,'linecuts_validation.json')))
cuts=V['cuts']
print('n cuts',len(cuts),'keys',list(cuts[0].keys()))
P=[0,2,6]; fixed={}
for q in range(12): fixed[M.pvar[q]]=1 if q in P else 0
for j,(own,u,t) in M.sing_meta.items():
    if own in P: fixed[j]=0
print('initial fixed count',len(fixed),collections.Counter(typ(j) for j in fixed))
def resid(w): return {int(k):v for k,v in w.items() if int(k) not in fixed}
def lohi(w): return sum(v for k,v in w.items() if fixed.get(int(k),0)==0), sum(v for k,v in w.items() if fixed.get(int(k),0)==0 or fixed.get(int(k),1)==1)
# note: variables not yet fixed unknown. lower assumes unknown0; upper assumes unknown1.
# print cuts grouped with residual
for side in ['cutsA','cutsB']:
    print('===',side)
    for c in cuts:
        if c['side']!=side: continue
        w=c['w']; rw=resid(w)
        rhs=c['rhs']-sum(v*fixed[k] for k,v in ((int(k),v) for k,v in w.items()) if k in fixed)
        lo=sum(v for v in rw.values()); # unknown all 0 => lo? fixed contributions removed; residual min0
        hi=sum(rw.values())
        # actually residual = rhs; sum max=hi. if rhs==hi then all residual vars 1; if rhs==0 all0; else.
        # pattern residual by type
        tp=collections.Counter(typ(j) for j in rw)
        print(c['pr'],'E',c['Eline'],'rhs_res',rhs,'max',hi,'resvars',len(rw),dict(tp),'forced' if rhs in (0,hi) else '')
