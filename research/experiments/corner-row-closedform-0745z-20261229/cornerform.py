"""cornerform.py - the corner-row closed form P(t, sigma, y).

Theorem (candidate): for every composition X with s(X) >= 1,
  Row_1(X, y) = H(y + B(X) - 1, X, y) = P(t, sigma, y)  for all y >= 0,
where t = 2*max(X) - B(X), sigma = s mod 2, B = s + k - 1:
  t < 0        : P = sigma                        (row all-sigma)
  t >= 0       : P = 1-sigma for y < t; 2 at y = t; sigma for y > t.
"""

def P(t, sig, y):
    if t < 0:
        return sig
    if y < t:
        return 1 - sig
    if y == t:
        return 2
    return sig

def Pshift(sig, d):
    """Claim in delta = y - t coordinates (t >= 0): d < 0 -> 1-sig, 0 -> 2, > 0 -> sig."""
    if d < 0:
        return 1 - sig
    if d == 0:
        return 2
    return sig

def f(d, sig_c, delta):
    """Value of a sharp child with surplus t_c - t = d at parent offset delta = y - t:
    child 2-position is at delta = d."""
    if delta < d:
        return 1 - sig_c
    if delta == d:
        return 2
    return sig_c
