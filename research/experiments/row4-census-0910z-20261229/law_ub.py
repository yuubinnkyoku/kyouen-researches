#!/usr/bin/env python3
"""law_ub.py - UB-region (k>=5, t<0, tau2>=0) P-band law (CONJECTURE),
derived from the s<=30 full census (20,960 comps) and stress-tested.

Form = P(tau) with
  tau = tau2 - 4*(k-4) + 2*m,   AS if tau < 0,
where tau2 = s-k-2n+4, and m is an effective count of 1s:
  m = min(ones, k-4)                                  (bulk)
  ones==0:        m = min(twos, k-6) - (k-6)          (2-shortage)
  twos==0, 1<=ones<=k-7: m = ones-1                   (no-2s shortage)
Exceptions:
  k=5 all-{1,2} table: (2^j,1^(5-j)) -> AS except j=4 -> P(0)
  k=5 family (n, n+tau2-2, 1,1,1), n>=4, tau2<=2 -> P(tau2)
  k=6 family (n, n, 1,1,1,1), n>=4, tau2==2 -> P(0)
  k=6 (2^4,1^2) -> AS
"""
def law_ub(X):
    s=sum(X); k=len(X); n=max(X)
    tau2=s-k-2*n+4
    ones=X.count(1); twos=X.count(2)
    if set(X)<={1,2}:
        j=X.count(2)
        if k==5: return ('P',0) if j==4 else ('AS',None)
        if k==6 and j==4: return ('AS',None)
    if k==5 and ones==3 and n>=4 and X[1]==n+tau2-2 and tau2<=2:
        return ('P',tau2)
    if k==6 and ones==4 and n>=4 and X[1]==n and tau2==2:
        return ('P',0)
    if ones==0:
        m=min(twos,k-6)-(k-6)
    elif twos==0 and ones<=k-7:
        m=ones-1
    else:
        m=min(ones,k-4)
    tau=tau2-4*(k-4)+2*m
    return ('P',tau) if tau>=0 else ('AS',None)
