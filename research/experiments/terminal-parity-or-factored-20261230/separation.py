"""C5 join C7: certificate exists, but no clique marker has either orientation."""
import json
from itertools import combinations
from cotree import parse,solve
from verify import raw
def main():
    V=(1<<12)-1; A=(1<<5)-1;B=V^A
    e={(1<<j)|(1<<((j+1)%5)) for j in range(5)}
    e|={(1<<(5+j))|(1<<(5+(j+1)%7)) for j in range(7)}
    e|={(1<<i)|(1<<j) for i in range(5) for j in range(5,12)}
    F=raw(V,e);assert len(F)==12
    out=[]
    for b,want in [(0,B),(1,A)]:
        ok=[z for z in range(1<<12) if all((s.bit_count()%2)==(b^bool(z&s)) for s in F)]
        c=[z for z in ok if all((1<<i)|(1<<j) in e for i,j in combinations([v for v in range(12) if (1<<v)&z],2))]
        assert not c and want in ok and all(z&~want==0 for z in ok)
        assert solve(parse(V,e,7),V,b)==want
        out.append({'b':b,'largest':want,'valid_total':len(ok),'min_size':min(z.bit_count() for z in ok),'clique_valid':len(c)})
    print(json.dumps({'example':'C5 join C7','n':12,'edges':len(e),'terminals':sorted(F),'answers':out},indent=2))
if __name__=='__main__':main()
