"""Untimed count of operations, with an identical memo request trace across routes."""
import pathlib, sys
from collections import Counter
def solve(n,E,mode,route):
    full=(1<<n)-1
    pairs=[0]*n
    high=[[] for _ in range(n)]
    for e in E:
        for i in range(n):
            if e>>i&1:
                if e.bit_count()==2: pairs[i]|=e^(1<<i)
                else: high[i].append(e)
    memo={}; trace=[]; c=Counter()
    def update(t,A,b):
        i=b.bit_length()-1
        c['updates']+=1
        out=A&~(b|pairs[i])
        for e in high[i]:
            c['high_scans']+=1
            r=e&~t
            if r and not (r&(r-1)): out&=~r
        return out
    def visit(s,A,b):
        trace.append(s)
        if route==1 and b: A=update(s,A,b)
        if s in memo: return memo[s]
        if route==2 and b: A=update(s,A,b)
        m=(full^s) if route==0 else A
        won=0
        while m:
            d=m&-m; m^=d; t=s|d
            c['candidates']+=1
            if route==0:
                i=d.bit_length()-1
                if pairs[i]&s: continue
                bad=False
                for e in high[i]:
                    c['high_scans']+=1
                    if (t&e)==e: bad=True; break
                if bad: continue
            if not visit(t,A,d): won=1; break
        memo[s]=won
        return won
    if mode!=1: visit(0,full,0)
    if mode!=0:
        for i in range(n): visit(1<<i,full,1<<i)
    return c,trace,memo
def main():
    data=pathlib.Path(sys.argv[1]).read_text().splitlines()
    N=int(data.pop(0)); assert N==len(data)==27
    print("suite mode requests misses candidates(base,eager,lazy) high_scans(base,eager,lazy) updates(eager,lazy)")
    for suite in range(3):
        for mode in range(3):
            counts=[Counter() for _ in range(3)]; req=miss=0
            for line in data:
                k,n,m,*E=map(int,line.split())
                if k!=suite: continue
                assert m==len(E)
                trace=memo=None
                for r in range(3):
                    c,tr,mem=solve(n,E,mode,r)
                    if r==0: trace,memo=tr,mem; req+=len(tr); miss+=len(mem)
                    else: assert tr==trace and mem==memo
                    counts[r]+=c
            print(suite,mode,req,miss,*(c['candidates'] for c in counts),
                  *(c['high_scans'] for c in counts),*(c['updates'] for c in counts[1:]))
if __name__=='__main__': main()
