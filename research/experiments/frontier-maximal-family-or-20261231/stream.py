"""Streaming frontier DP: endpoint unions conditioned on parity, no arc storage."""
from collections import defaultdict
from frontier import bits,flip,Budget

def schedule(n,E,order):
    V=(1<<n)-1;E=tuple(sorted(set(E)));o=list(bits(V)) if order is None else list(order)
    if len(o)!=n or set(o)!=set(bits(V)) or any(e<=0 or e&~V for e in E):raise ValueError
    last={v:-1 for v in o};end=[[] for v in o];pos={v:i for i,v in enumerate(o)}
    for e in E:
        i=max(pos[v] for v in bits(e));end[i].append(e)
        for v in bits(e):last[v]=max(last[v],i)
    P=F=0;steps=[]
    for i,v in enumerate(o):
        P|=v;new=sum(w for w in bits(P) if last[w]>i)
        steps.append((v,new,(F|v)&~new,end[i]));F=new
    return steps

def transition(A,B,v,new,forget,end,x):
    a=A|(v if x else 0);b=B
    for e in end:
        missing=e&~a
        if not missing:return None
        if missing&(missing-1)==0:b|=missing
    if forget&~(a|b):return None
    return a&new,b&new

def solve(n,E,order=None,limit=1000000):
    steps=schedule(n,E,order);root=(0,0);V=(1<<n)-1
    # state -> (parity existence mask, union of even prefixes, union of odd prefixes,
    #            exact path count). A missing parity uses union 0, not an empty witness.
    cur={root:(1,0,0,1)};work=0;peak=1;layer_sum=1
    for v,new,forget,end in steps:
        nxt={}
        for (A,B),(P,U0,U1,C) in cur.items():
            for x in (0,1):
                work+=1
                if work>limit:raise Budget('transition budget')
                q=transition(A,B,v,new,forget,end,x)
                if q is None:continue
                if x:
                    R=flip(P);a=U1|(v if P&2 else 0);b=U0|(v if P&1 else 0)
                else:R=P;a=U0;b=U1
                p,u0,u1,c=nxt.get(q,(0,0,0,0));nxt[q]=(p|R,u0|a,u1|b,c+C)
        cur=nxt;peak=max(peak,len(cur));layer_sum+=len(cur)
    P,U0,U1,C=cur[root];targets=[]
    for b,u in enumerate((U0,U1)):
        z=V&~u
        # Need only opposite-parity avoidance. Empty allowed prefix remains separate.
        if not P>>(1-b)&1:targets.append(z);continue
        states={root:1}
        for v,new,forget,end in steps:
            nxt=defaultdict(int)
            for (a,c),p in states.items():
                for x in ((0,) if v&z else (0,1)):
                    work+=1
                    if work>limit:raise Budget('transition budget')
                    q=transition(a,c,v,new,forget,end,x)
                    if q is not None:nxt[q]|=flip(p) if x else p
            states=nxt
            if not states:break
        targets.append(z if not states.get(root,0)>>(1-b)&1 else None)
    return {'targets':targets,'facets':C,'peak_states':peak,'layer_states':layer_sum,'attempts_all_passes':work}
