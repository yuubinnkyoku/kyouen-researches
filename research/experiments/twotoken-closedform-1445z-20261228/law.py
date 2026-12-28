def STv(m, d, z):
    """Single-token closed form (Theorem ST, K3643). Valid m>=1, m+d>=1, z>=0."""
    b = m % 2
    if d <= 0:
        n = m + d
        if z <= n - 1: return (n + z) % 2
        return 2 if n % 2 == 1 else 0
    if m < z: return b
    if m == z:
        P = (1 <= d <= z - 1) and (d - (z - 1)) % 2 == 0
        return 2 if P else b
    P = (1 <= d <= z - 1) and (d - (z - 1)) % 2 == 0
    return (1 ^ b) if P else b

def W(n, z, b):
    """Overstocked two-token: H(n,(a,b),z) for any a>=b>=1 with a+b>=n. Depends only on (n,z,b)."""
    k = min(z // 2, (n - 1) // 2)
    n2 = n - 2 * k; z2 = z - 2 * k
    if n2 == 1: return 1 if z2 == 0 else 2
    if n2 == 2: return z2 if z2 == 1 else 0
    if n2 % 2 == 1:
        m = (n2 - 1) // 2
        if b < m: return z2
        if b == m: return 2
        return 1 - z2
    m = n2 // 2
    if b < m: return 1 - z2
    return z2

def V(a, b, d, z):
    """Full two-token closed form conjecture. a>=b>=1, a+b+d>=1, z>=0."""
    if d >= 1:
        e = a - b; p = e % 2
        gen = p
        if d <= z and d % 2 == z % 2:
            if e == z + 1: gen = 2
            elif e > z + 1: gen = 1 - p
        elif d % 2 == (z + 1) % 2:
            t = z - 2 * d
            if e == t: gen = 2
            elif e < t: gen = 1 - p
        if a < z - d:
            s = a + b
            if s < z: return p
            if s == z:
                return 2 if d % 2 == (z + 1) % 2 else p
            return gen
        return gen
    # d <= 0: overstocked
    return W(a + b + d, z, b)
