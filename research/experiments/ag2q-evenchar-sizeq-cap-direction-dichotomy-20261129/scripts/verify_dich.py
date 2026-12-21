#!/usr/bin/env python3
"""Independent verifier for the size-q cap direction dichotomy study.
Deliberately independent implementation of the JS engine:
  - GF(2^e) arithmetic: digit-wise carry-less multiply + polynomial reduction
    (the JS engine uses precomputed multiplication tables).
  - q=4 census: pure brute force over all 2^16 subsets (no DFS, no incremental state).
  - witness checks: cap / complete / u recomputed from scratch with set logic.
  - projective checks: homogeneous 3x3 determinants over GF(q), line census.
"""
import json, sys, itertools

POLYS = {2:0x7, 3:0xB, 4:0x13, 5:0x25, 6:0x43, 7:0x89}

def gf_mul(a,b,e):
    r=0
    while b:
        if b&1: r^=a
        b>>=1; a<<=1
        if (a>>e)&1: a^=POLYS[e]
    return r

class GF:
    def __init__(self,e):
        self.e=e; self.q=1<<e
        q=self.q
        self.inv=[0]*q
        for a in range(1,q):
            for b in range(1,q):
                if gf_mul(a,b,e)==1: self.inv[a]=b; break
    def mul(self,a,b): return gf_mul(a,b,self.e)
    def div(self,a,b):
        assert b!=0
        return self.mul(a,self.inv[b])

def xy(p,q): return (p%q, p//q)
def pid(x,y,q): return y*q+x

class Eng:
    def __init__(self,e):
        self.e=e; self.gf=GF(e); self.q=1<<e; self.N=self.q*self.q
        self.pts=[xy(p,self.q) for p in range(self.N)]
    def dir(self,p,s):
        q=self.q; (x1,y1)=self.pts[p]; (x2,y2)=self.pts[s]
        dx=x1^x2; dy=y1^y2
        if dx==0: return 0
        return 1+self.gf.div(dy,dx)
    def is_cap(self,pts):
        n=len(pts)
        for i in range(n):
            for j in range(i+1,n):
                for l in range(j+1,n):
                    if self.dir(pts[i],pts[j])==self.dir(pts[i],pts[l]): return False
        return True
    def secant_lines(self,pts):
        """set of frozenset point-ids of all secant lines"""
        q=self.q; gf=self.gf; lines=set()
        for a,b in itertools.combinations(pts,2):
            (x1,y1)=self.pts[a]; (x2,y2)=self.pts[b]
            dx=x1^x2; dy=y1^y2
            ln=set()
            if dx==0:
                ln={pid(x1,y,q) for y in range(q)}
            else:
                for t in range(q):
                    ln.add(pid(x1^gf.mul(t,dx), y1^gf.mul(t,dy), q))
            lines.add(frozenset(ln))
        return lines
    def is_complete(self,pts):
        S=set(pts); cov=set()
        for ln in self.secant_lines(pts): cov|=ln
        return all(p in cov for p in range(self.N) if p not in S)
    def u_of(self,pts):
        q=self.q; d=set()
        for a,b in itertools.combinations(pts,2): d.add(self.dir(a,b))
        return (q+1)-len(d)
    def und_dirs(self,pts):
        q=self.q; d=set()
        for a,b in itertools.combinations(pts,2): d.add(self.dir(a,b))
        return [x for x in range(q+1) if x not in d]
    # projective checks: homogeneous (X:Y:Z); affine (x,y)->(x:y:1); direction d at infinity:
    #  d==0 (vertical) -> (0:1:0);  d>=1 slope a=d-1 -> (1:a:0)
    def proj_pt(self,pid_):
        (x,y)=self.pts[pid_]; return (x,y,1)
    def inf_pt(self,d):
        if d==0: return (0,1,0)
        return (1,d-1,0)
    def det3(self,rows):
        gf=self.gf
        (a,b,c),(d,e,f),(g,h,i)=rows
        return gf.mul(a, gf.mul(e,i)^gf.mul(f,h)) ^ gf.mul(b, gf.mul(d,i)^gf.mul(f,g)) ^ gf.mul(c, gf.mul(d,h)^gf.mul(e,g))
    def collinear(self,r1,r2,r3):
        return self.det3((r1,r2,r3))==0
    def sbar_is_arc(self,pts,dirs):
        """S_bar = pts + the two infinity points of dirs; check no 3 collinear"""
        homo=[self.proj_pt(p) for p in pts]+[self.inf_pt(d) for d in dirs]
        n=len(homo)
        assert n==self.q+2
        for i,j,l in itertools.combinations(range(n),3):
            if self.collinear(homo[i],homo[j],homo[l]): return False
        return True
    def sbar_line_census(self,pts,dirs):
        """full PG line census: every line must meet S_bar in 0 or 2 points.
           Lines parametrized: affine (a,b) slope-intercept y=ax+b, vertical x=c, and l_inf."""
        q=self.q; gf=self.gf
        Sbar=set(pts)
        inf=set()
        for d in dirs:
            # find pid at infinity is not affine; just track separately via direction classes
            pass
        # represent S_bar as: set of affine pids + set of direction ids at infinity
        infset=set(dirs)
        def meets(a,b):  # line y = a*x + b  (a in F_q, b in F_q)
            cnt=0
            for p in pts:
                (x,y)=self.pts[p]
                if y ^ gf.mul(a,x) == b: cnt+=1
            # infinity point of slope-a direction (1+a? ) direction id = 1+a
            if (1+a) in infset: cnt+=1
            return cnt
        def meets_v(c):  # vertical x=c, direction 0
            cnt=0
            for p in pts:
                (x,y)=self.pts[p]
                if x==c: cnt+=1
            if 0 in infset: cnt+=1
            return cnt
        bad=0
        for a in range(q):
            for b in range(q):
                m=meets(a,b)
                if m not in (0,2): bad+=1
        for c in range(q):
            m=meets_v(c)
            if m not in (0,2): bad+=1
        # line at infinity: meets S_bar in exactly the 2 infinity points
        if len(infset)!=2: bad+=1
        return bad

def census_q4():
    eng=Eng(2); q=4; N=16
    hist={0:0,1:0,2:0}; joint={(0,0):0,(0,1):0,(1,0):0,(1,1):0,(2,0):0,(2,1):0}
    per_k={}
    for r in range(1,7):
        per_k[r]=[0,0]
    total=0
    allpts=list(range(N))
    for mask in range(1,1<<N):
        pts=[p for p in allpts if mask>>p&1]
        k=len(pts)
        if not eng.is_cap(pts): continue
        total+=1; per_k[k][0]+=1
        comp=eng.is_complete(pts)
        if comp: per_k[k][1]+=1
        if k==q:
            u=eng.u_of(pts)
            hist[u]=hist.get(u,0)+1
            joint[(u,1 if comp else 0)]+=1
    return {'total_caps':total,'per_k':{k:tuple(v) for k,v in per_k.items()},
            'u_hist':hist,'joint':{k2:v for k2,v in joint.items() if v or True}}

def main():
    ok=True
    def check(name,cond,detail=''):
        nonlocal ok
        print(('PASS' if cond else 'FAIL'), name, detail)
        if not cond: ok=False
    # 1) independent q=4 census vs JS enum output
    c=census_q4()
    js=json.load(open('out/out_enum_q4.json'))
    check('q4 total caps', c['total_caps']==js['total_caps'], f"{c['total_caps']} vs {js['total_caps']}")
    pk_ok=all(c['per_k'][p['k']][0]==p['caps'] and c['per_k'][p['k']][1]==p['complete'] for p in js['per_k'])
    check('q4 per_k caps/complete', pk_ok)
    j=js['kq_joint']
    c00,c01,c10,c11,c20,c21=c['joint'][(0,0)],c['joint'][(0,1)],c['joint'][(1,0)],c['joint'][(1,1)],c['joint'][(2,0)],c['joint'][(2,1)]
    check('q4 joint (u,complete) u=0', j[0]==[c00,c01], f"py {[c00,c01]} vs js {j[0]}")
    check('q4 joint u=1 zero', j[1]==[0,0] and c10==0 and c11==0)
    check('q4 joint u=2', j[2]==[c20,c21], f"py {[c20,c21]} vs js {j[2]}")
    check('q4 u>=3 zero', all(x==0 for x in js['kq_u_hist'][3:]))
    # 2) witnesses from enum q4/q8
    e2=Eng(2); e3=Eng(3)
    for f,eng in [('out/out_enum_q4.json',e2),('out/out_enum_q8.json',e3)]:
        d=json.load(open(f))
        for w in d['u0_witnesses']:
            check(f+" u0 witness cap", eng.is_cap(w['pts']))
            check(f+" u0 witness u=0", eng.u_of(w['pts'])==0)
            check(f+" u0 witness incomplete", not eng.is_complete(w['pts']))
        for w in d['u2_witnesses']:
            check(f+" u2 witness cap", eng.is_cap(w['pts']))
            check(f+" u2 witness u=2", eng.u_of(w['pts'])==2)
            check(f+" u2 witness complete", eng.is_complete(w['pts']))
            dirs=d['u2_witness_undetermined_dirs']
            check(f+" u2 witness S_bar is (q+2)-arc", eng.sbar_is_arc(w['pts'],dirs))
            bad=eng.sbar_line_census(w['pts'],dirs)
            check(f+" u2 witness S_bar line census 0/2 only", bad==0, f"bad={bad}")
    # 3) sampled q16 witnesses
    e4=Eng(4)
    for f in ['out/out_sample_q16_s2.json','out/out_sample_q16_s7.json']:
        d=json.load(open(f))
        w0=d['witness_u0']
        if w0:
            check(f+" u0 witness cap", e4.is_cap(w0))
            check(f+" u0 witness u=0", e4.u_of(w0)==0)
            check(f+" u0 witness incomplete", not e4.is_complete(w0))
        w2=d['witness_u2']
        if w2:
            check(f+" u2 witness cap", e4.is_cap(w2))
            check(f+" u2 witness u=2", e4.u_of(w2)==2)
            check(f+" u2 witness complete", e4.is_complete(w2))
            check(f+" u2 witness S_bar is (q+2)-arc", e4.sbar_is_arc(w2,d['witness_u2_dirs']))
            bad=e4.sbar_line_census(w2,d['witness_u2_dirs'])
            check(f+" u2 witness S_bar line census 0/2 only", bad==0, f"bad={bad}")
    # 4) samax from-u2 witness (frozen complete cap) and from-u0 (basin statement)
    d=json.load(open('out/out_samax_q16_from_u2_s5.json'))
    check("samax-from-u2 best is cap", e4.is_cap(d['best']))
    check("samax-from-u2 best u<=2 (Thm A corroboration)", e4.u_of(d['best'])<=2, f"u={e4.u_of(d['best'])}")
    d=json.load(open('out/out_samax_q16_s5.json'))
    check("samax-from-u0 best is cap", e4.is_cap(d['best']))
    check("samax-from-u0 best u<=2", e4.u_of(d['best'])<=2, f"u={e4.u_of(d['best'])}")
    print('ALL:','PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)

if __name__=='__main__':
    main()
