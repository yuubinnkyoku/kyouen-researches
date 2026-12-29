#!/usr/bin/env python3
"""law_mine.py - Row_3 master classification law, INDEPENDENT implementation
written from the theorem statement in the 0915z kit docstring only.

THEOREM (Row_3 master classification, universal claim under test):
For every composition X (s>=1), sigma = s mod 2, t = 2*max(X) - B(X):

  k=1 (X=(n)):   n>=4: P(n)  [=P(t)]
                 (1,): [1,1,0,2,1,...]
                 (2,): [0,0,2,0,...]
                 (3,): [0,2,0,2,1,...]
  k=2 (X=(a,b), a>=b, t=a-b-1):
                 t>=3: P(t)
                 t==2: [2, 1-sig, 2, sig, sig, ...]
                 t==1: [sig, 2, sig, sig, ...]
                 t<=0, X!=(1,1): all-sigma
                 (1,1): [0, 2, 0, 0, ...]
  k>=3, X!=(1,1,1): P(t+2)   [P(tau<0) := all-sigma]
  (1,1,1): P(1)

P(tau,sig,.): tau<0 -> constant sig; tau>=0 -> (1-sig) for y<tau, 2 at y=tau,
sig for y>tau.
"""

def B(X):
    return sum(X) + len(X) - 1

def law_row3(X, ymax):
    s = sum(X); sig = s % 2; k = len(X); t = 2 * max(X) - B(X)
    def P(tau, n):
        if tau < 0:
            return [sig] * n
        return [(1 - sig) if y < tau else (2 if y == tau else sig) for y in range(n)]
    if k == 1:
        n = X[0]
        if n >= 4:
            return P(n, ymax + 1)
        if n == 1:
            w = [1, 1, 0, 2]
            return (w + [1] * ymax)[:ymax + 1]
        if n == 2:
            w = [0, 0, 2]
            return (w + [0] * ymax)[:ymax + 1]
        if n == 3:
            w = [0, 2, 0, 2]
            return (w + [1] * ymax)[:ymax + 1]
    if k == 2:
        a, b = X
        tt = a - b - 1
        if tt >= 3:
            return P(tt, ymax + 1)
        if tt == 2:
            w = [2, 1 - sig, 2]
            return (w + [sig] * ymax)[:ymax + 1]
        if tt == 1:
            w = [sig, 2]
            return (w + [sig] * ymax)[:ymax + 1]
        if X == (1, 1):
            w = [0, 2]
            return (w + [0] * ymax)[:ymax + 1]
        return [sig] * (ymax + 1)
    if X == (1, 1, 1):
        return P(1, ymax + 1)
    return P(t + 2, ymax + 1)
