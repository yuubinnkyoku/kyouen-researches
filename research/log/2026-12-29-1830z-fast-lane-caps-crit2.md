# Fast lane log: crit2 closed form — d=2 ladder vs Φ(3), d=3 champion rank formula, intruder thresholds (2026-12-29 18:30Z)

Lane: fast (CAPS counting-class). Follows K8051 (crit, d=2 ladder vs Φ(2), commit 3f3501f1) and K8052 (per-d champions, commit 0d0839da). Notation as in those kits: t=q−1, N=(q−1)(w−1), B_q(r) = floor((CAPS+Σ_D r_i)/d), Φ(d) = per-d champion value.

## crit2: the d=2 ladder measured against Φ(3)

For q≥4, w≥3, a∈[0,q−3], let L(a) = (a, q−2, (q−1)^{w−2}) (d=2 ladder) and

crit2(a) := B(L(a)) − Φ(3).

Closed form (algebraic identity; derivation: expand g_a = 2C(N−1,t)+aC(N−1,t−1)−2(w−2)+a and g_{q−2} = 2C(s2,t)+(q−2)C(s2,t−1)−2(w−2)+(q−2) with s2 = N+1+a−q, subtract 2Φ(3) = 4C(N−2,t)+2(q−2)C(N−2,t−1)−4(w−3)+2(q−2), collect via C(N−1,·)=C(N−2,·)+C(N−2,·−1), halve with floor):

crit2(a) = floor( [ (a−q+4)·C(N−2,t−1) + a·C(N−2,t−2) + a − q
                  + 2·C(s2,t) + (q−2)·C(s2,t−1)
                  − 2·C(N−2,t) − (q−2)·C(N−2,t−1) − 2 ] / 2 ).

Machine verification (grid q=4..12 × w=3..40 × all a∈[0,q−3]):
- closed form == direct B−Φ(3): 0 mismatches.
- crit2 strictly increasing in a: 0 violations.
- crit2(q−3) > 0 everywhere on the grid (consistent with K8052 H4: (q−3,q−2) is the unique d≥2 runner-up).

## d=3 champion rank formula (finite verification)

Claim: within all d≥2 profiles, rank of the d=3 champion (q−2,q−2,q−2,(q−1)^{w−3}) is

rank = 2 + #{a∈[0,q−3] : crit2(a) > 0}.

Evidence, two independent routes:
1. Full profile enumeration, all 42 races (w=3..8, q=4..10): rank formula matches; distribution rank 3 in 41 races, rank 4 in 1 race (w=3, q=10).
2. Decomposition check (extends far beyond the 42 races). The formula reduces to three per-(w,q) conditions: (i) Φ(d) strictly decreasing in d on d=2..dmax; (ii) among all d=2 profiles (r1,r2,(q−1)^{w−2}) with r1≤r2≤q−2, exactly the ladder forms (a,q−2) with crit2(a)>0 beat Φ(3); (iii) d=3 max is Φ(3) uniquely (K8052 H2) and d≥4 max is Φ(d)<Φ(3) by (i). Verified (i)+(ii) with 0 violations on: w=3..8 × q=4..30, w=3 × q=4..200, w=4..6 × q=4..100.

Grade: machine-verified finite statement (enumeration + per-race decomposition), NOT a universal proof. A universal proof needs: monotonicity of Φ(d) in d, and a "ladder-only" lemma for d=2 (no non-ladder d=2 profile beats Φ(3); the d=2 coordinate monotonicity machinery of K8052 H3 is the natural tool).

## Intruder thresholds (new observation)

m(w,q) := #{a∈[0,q−3] : crit2(a) > 0} counts ladder intruders strictly above the d=3 champion; rank = m+2. On the 42-race grid m=1 everywhere except (w=3,q=10). Extended exact scan (via the closed form):

- w=3: m steps up at q = 10 (m=2), 28 (m=3), 73 (m=4), 179 (m=5), 421 (m=6). The deepest new intruder a=q−3−j first appears at q = 10, 28, 73, 179, 421 for j=1..5 (ratios 2.80, 2.61, 2.45, 2.36). So the d=3 champion's rank is NOT bounded in q: rank 4 at q=10, rank 8 at q=500 (w=3).
- w=4: a=q−4 intruder from q=18; w=5: from q=31; w=6: from q=47. No a=q−5 intruder for w=4,5 up to q=600 (m stays ≤2 there in the scanned range).

Concrete witness (w=3, q=10): B(6,8,9) = 127,990 > Φ(3) = 125,848 (crit2(6) = 2,142) — the same race as the K8052 third-place counterexample; here we additionally see it is the first of an infinite threshold sequence, not an isolated accident.

## Fractal reading and next steps

K8051's crit(a) ranks the d=2 ladder against Φ(2); crit2(a) ranks the same ladder against Φ(3). The recursion suggests itself: crit_d(a) := B(a, (q−2)^{d−1}, (q−1)^{w−d}) − Φ(d+1) should rank the (d+1)-champion against the d-ladder, with its own threshold sequence in q. Candidates, in value order:

1. Universal proof of the crit2 closed form and its strict monotonicity in a (pure algebra; grid-clean).
2. Universal proof that Φ(d) is strictly decreasing in d (would leave only the ladder-only lemma for a full rank theorem).
3. Ladder-only lemma for d=2 via H3-style coordinate monotonicity.
4. Generalize to crit_d; identify the threshold sequence structure (w=3: 10, 28, 73, 179, 421, …) and its asymptotics.

## Reproduction (self-contained checkers, session-verified)

```python
# check_crit2.py — closed form, monotonicity, 42-race rank formula
from math import comb
from itertools import combinations_with_replacement
def C(n,k): return comb(n,k) if 0<=k<=n else 0
def caps_closed(p,q):
    t=q-1; k=sum(p)
    D=[r for r in p if r<=t-1]; h=sum(1 for r in p if r==t)
    return sum(2*C(k-ri,t)+ri*C(k-ri,t-1)-2*h for ri in D)
def b_value(p,q):
    D=[r for r in p if r<=q-2]
    return (caps_closed(p,q)+sum(D))//len(D)
def Phi(w,q,d):
    t=q-1; N=(q-1)*(w-1)
    return 2*C(N-d+1,t)+(q-2)*C(N-d+1,t-1)-2*(w-d)+(q-2)
def crit2_closed(a,w,q):
    t=q-1; N=(q-1)*(w-1); s2=N+1+a-q
    return (((a-q+4)*C(N-2,t-1)+a*C(N-2,t-2)+a-q
             +2*C(s2,t)+(q-2)*C(s2,t-1)
             -2*C(N-2,t)-(q-2)*C(N-2,t-1)-2)//2)
bad=[]; mono=[]
for q in range(4,13):
    for w in range(3,41):
        prev=None
        for a in range(0,q-2):
            p=tuple(sorted([a,q-2]+[q-1]*(w-2)))
            if b_value(p,q)-Phi(w,q,3)!=crit2_closed(a,w,q): bad.append((w,q,a))
            if prev is not None and crit2_closed(a,w,q)<=prev: mono.append((w,q,a))
            prev=crit2_closed(a,w,q)
print("closed-form mismatches:", len(bad), "monotonicity violations:", len(mono))
dist={}
for q in range(4,11):
    for w in range(3,9):
        t=q-1
        profs=[p for p in combinations_with_replacement(range(t+1),w) if p!=(t,)*w]
        d2=[p for p in profs if sum(1 for r in p if r<=q-2)>=2]
        vals=sorted(((b_value(p,q),p) for p in d2), key=lambda x:(-x[0],x[1]))
        d3=tuple(sorted([q-2]*3+[q-1]*(w-3)))
        rank=1+next(i for i,(v,p) in enumerate(vals) if p==d3)
        pred=2+sum(1 for a in range(0,q-2) if crit2_closed(a,w,q)>0)
        assert rank==pred, (w,q,rank,pred)
        dist[rank]=dist.get(rank,0)+1
print("42-race rank distribution:", dist)  # {3: 41, 4: 1}
```

```python
# check_rank_light.py — decomposition (i) Phi decreasing, (ii) ladder-only, wide grids
# (uses caps_closed/b_value/Phi from above)
def components(w,q):
    dmax=min(w,(q-1)*(w-2))
    phis=[Phi(w,q,d) for d in range(2,dmax+1)]
    mono=all(phis[i]>phis[i+1] for i in range(len(phis)-1))
    t=q-1; beat=[]
    for r1 in range(0,q-1):
        for r2 in range(r1,q-1):
            p=tuple(sorted([r1,r2]+[t]*(w-2)))
            if b_value(p,q)>Phi(w,q,3): beat.append((r1,r2))
    return mono, all(r2==q-2 for r1,r2 in beat)
# 0 violations on w=3..8 x q=4..30, w=3 x q=4..200, w=4..6 x q=4..100
```

Session note: race-count labels in the K8051/K8052 kits were corrected in the same commit (56→42, 63→49; loops and all gates unchanged, both verifiers re-run ALL GATES PASS; output JSONs byte-identical, MANIFESTs regenerated).
