#!/usr/bin/env python3
"""Exhaustive independent audit of the facet escape theorem on <=5 vertices.
Enumerates all antichains of subsets (including empty family), not only geometric complexes.
"""
import itertools,json
from functools import lru_cache
from math import comb, inf

def subsets(mask):
    x=mask
    while True:
        yield x
        if x==0: break
        x=(x-1)&mask

def antichains(candidates):
    yield ()
    for idx,a in enumerate(candidates):
        rest=[b for b in candidates[idx+1:] if a&b!=a and a&b!=b]
        for tail in antichains(rest): yield (a,)+tail

def verify(n):
    V=(1<<n)-1
    count=checks=finite=boundaries=0
    for facets in antichains(list(range(1<<n))):
        count+=1
        if not facets: continue
        # The safe family is the downward closure of the antichain.
        safe=set().union(*(set(subsets(f)) for f in facets))
        assert {x for x in safe if not any(x!=y and x&y==x for y in safe)}==set(facets)
        @lru_cache(None)
        def g(x):
            options={g(x|1<<p) for p in range(n) if not x>>p&1 and x|1<<p in safe}
            i=0
            while i in options: i+=1
            return i
        @lru_cache(None)
        def misere_win(x):
            options=[x|1<<p for p in range(n) if not x>>p&1 and x|1<<p in safe]
            return not options or any(not misere_win(y) for y in options)
        unique_counts=[0]*(n+1)
        for S in facets:
            ds=[]
            distances=[(S&~T).bit_count() for T in facets if T!=S]
            near=min(distances,default=inf)
            if near<inf: finite+=1
            for D in subsets(S):
                A=S^D
                options={p for p in range(n) if not A>>p&1 and A|1<<p in safe}
                outer={p for p in options if not S>>p&1}
                ext=[T for T in facets if A&T==A]
                escapes=bool(outer)
                assert escapes==(len(ext)>1)
                assert escapes==any(S&~T&~D==0 for T in facets if T!=S)
                if escapes:
                    ds.append(D.bit_count())
                    # An inclusion-minimal escape deletion is a two-branch residual game.
                    minimal=all(not any(A|1<<a|1<<p in safe for p in outer)
                                for a in range(n) if D>>a&1)
                    if minimal:
                        # No outside point can become legal by ADDING back a stone,
                        # so the check over outer is the full immediate-subset check.
                        boundaries+=1
                        outer_mask=sum(1<<p for p in outer)
                        free={A|E for E in subsets(D)}
                        ext={A|E for E in subsets(outer_mask) if A|E in safe}
                        assert {x for x in safe if A&x==A}==free|ext
                        child_values={g(A|1<<p) for p in outer}
                        ext_mex=0
                        while ext_mex in child_values: ext_mex+=1
                        internal=(D.bit_count()-1)%2
                        child_values.add(internal)
                        pred=0
                        while pred in child_values: pred+=1
                        assert g(A)==pred
                        assert (g(A)==ext_mex)==(internal!=ext_mex)
                        assert misere_win(A)==(D.bit_count()%2==0 or any(not misere_win(A|1<<p) for p in outer))
                        if len(outer)==1:
                            assert g(A)==(2 if D.bit_count()%2==0 else 1)

                if not escapes:
                    assert options=={p for p in range(n) if D>>p&1}
                    assert {x for x in safe if A&x==A}=={A|E for E in subsets(D)}
                    assert g(A)==D.bit_count()%2
                    assert misere_win(A)==(D.bit_count()%2==0)
                if D.bit_count()<near:
                    assert not escapes
                    unique_counts[A.bit_count()]+=1
                checks+=1
            assert min(ds,default=inf)==near
        for layer in range(n+1):
            assert unique_counts[layer]<=sum(x.bit_count()==layer for x in safe)
    return {'vertices':n,'antichains':count,'facet_deletion_checks':checks,'finite_rho_facets':finite,'minimal_escape_boundaries':boundaries}

if __name__=='__main__':
    rows=[verify(n) for n in range(6)]
    assert [r['antichains'] for r in rows]==[2,3,6,20,168,7581]
    print(json.dumps({'rows':rows,'status':'PASS'},indent=2))
