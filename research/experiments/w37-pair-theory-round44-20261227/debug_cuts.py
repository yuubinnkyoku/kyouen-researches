import sys, os
sys.path.insert(0,'scratch/pair-theory-round44')
import cuts_cpsat as C
P=[0,1]
ROOT=os.path.abspath('.')
m=None
f=open(os.path.join(ROOT,'research/experiments/w37-known-anchor-census-round41-20261227/generated_raw_masks.tsv'))
for line in f:
    if line.startswith('#') or not line.strip(): continue
    lab,hx=line.rstrip().split('\t'); mm=int(hx,16); PP=tuple(q for q in range(12) if (mm>>C.cand[C.pvar[q]])&1)
    if PP==tuple(P): m=mm; break
x={j:(m>>C.cand[j])&1 for j in range(372)}
print('selected',sum(x.values()))
S={q:sum(x[j] for j,(own,u,t) in C.sing_meta.items() if t==q) for q in range(12)}
E={pr:x[j] for pr,j in C.E_var.items()}
MM={ab:x[j] for ab,j in C.MM_var.items()}
Z=sum(x[j] for j in C.ZVars)
print('S',S,'sum',sum(S.values()))
print('E',E)
print('MM selected',[(k,v) for k,v in MM.items() if v])
print('Z',Z,'neutral total',len([j for j in C.nvars if x[j]]),'Msum',sum(MM.values()),'Esum',sum(E.values()))
kA=len(set(P)&C.A); kB=len(set(P)&C.B); k=len(P)
EA=sum(v for pr,v in E.items() if pr[0]<6); EB=sum(v for pr,v in E.items() if pr[0]>=6); MMs=sum(MM.values())
print('EA',EA,'EB',EB,'MM',MMs,'Z',Z,'kA',kA,'kB',kB)
print('glob1',EA+MMs,30-3*kA+kB)
print('glob2',EB+MMs,30-3*kB+kA)
print('glob3',Z+EA+EB+MMs,72+k)
# per q equations check
for q in range(12):
    if q in C.A: others=C.YA if q in C.XA else C.XA; Mp=[tuple(sorted((q,r))) for r in (C.XA if q in C.XA else C.YA) if r!=q]
    else: others=C.YB if q in C.XB else C.XB; Mp=[tuple(sorted((q,r))) for r in (C.XB if q in C.XB else C.YB) if r!=q]
    N=sum(E[tuple(sorted((q,r)))] for r in others)
    if q in C.A:
        N+=sum(MM[(a,b)] for a in Mp for b in C.Mpairs if b[0]>=6)
    else:
        N+=sum(MM[(a,b)] for b in Mp for a in C.Mpairs if a[0]<6)
    lhs=6*(1 if q in P else 0)+S[q]+N
    print('q',q,'x',1 if q in P else 0,'S',S[q],'N',N,'lhs',lhs,'expected12')
for blk,X,Y in [('A',C.XA,C.YA),('B',C.XB,C.YB)]:
    if blk=='A':
        MMXX=sum(MM[(a,b)] for a in sorted(C.M) if a[0] in X for b in C.Mpairs if b[0]>=6)
        MMYY=sum(MM[(a,b)] for a in sorted(C.M) if a[0] in Y for b in C.Mpairs if b[0]>=6)
    else:
        MMXX=sum(MM[(a,b)] for b in sorted(C.M) if b[0] in X for a in C.Mpairs if a[0]<6)
        MMYY=sum(MM[(a,b)] for b in sorted(C.M) if b[0] in Y for a in C.Mpairs if a[0]<6)
    Eb=sum(v for pr,v in E.items() if pr[0] in (X|Y))
    SX=sum(S[q] for q in X); SY=sum(S[q] for q in Y)
    xa=len(set(P)&X); ya=len(set(P)&Y)
    print(blk,'SX',SX,'SY',SY,'Eb',Eb,'MMXX',MMXX,'MMYY',MMYY,'xa',xa,'ya',ya,'Xlhs/rhs',SX+Eb+2*MMXX,36-6*xa,'Ylhs/rhs',SY+Eb+2*MMYY,36-6*ya)
print('parity EA',EA%2,'EB',EB%2,'Z',Z%2,'MM',MMs%2,'k',k%2)
