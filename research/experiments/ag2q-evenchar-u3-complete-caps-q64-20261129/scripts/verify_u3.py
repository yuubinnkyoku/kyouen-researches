import json, sys
# Independent verifier for u>=3 complete-cap witnesses in AG(2, 2^e).
# Different structure from the generator: full pair enumeration of secant lines,
# no line-key precomputation, no shared code with greedy_u.js.
def mul(a, b, q, modulus):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a & q: a ^= modulus
    return r

def verify(e, modulus, points):
    q = 1 << e
    S = [tuple(p) for p in points]
    n = len(S)
    assert len(set(S)) == n and all(0 <= x < q and 0 <= y < q for x, y in S)
    # inverse table
    inv = [0] * q
    for a in range(1, q):
        for b in range(1, q):
            if mul(a, b, q, modulus) == 1:
                inv[a] = b; break
    def line_through(p1, p2):
        x1, y1 = p1; x2, y2 = p2
        if x1 == x2: return ('v', x1)
        m = mul(y2 ^ y1, inv[x2 ^ x1], q, modulus)
        b = y1 ^ mul(m, x1, q, modulus)
        return ('s', m, b)
    def line_points(key):
        if key[0] == 'v':
            x = key[1]
            return {(x, y) for y in range(q)}
        _, m, b = key
        pts = set()
        for x in range(q):
            pts.add((x, b ^ mul(m, x, q, modulus)))
        return pts
    Sset = set(S)
    secant_lines = set()
    for i in range(n):
        for j in range(i + 1, n):
            key = line_through(S[i], S[j])
            lp = line_points(key)
            # cap check: no third point of S on this line
            if len(lp & Sset) > 2:
                return {'cap': False}
            secant_lines.add(key)
    # u: directions not determined by any secant
    dirset = set()
    for key in secant_lines:
        if key[0] == 'v': dirset.add('inf')
        else: dirset.add(key[1])
    u = (q + 1) - len(dirset)
    # completeness: every point not in S lies on at least one secant line
    covered = set()
    for key in secant_lines:
        covered |= line_points(key)
    complete = all(p in covered for p in ((x, y) for x in range(q) for y in range(q)) if p not in Sset)
    return {'cap': True, 'u': u, 'complete': complete, 'size': n, 'undetermined': sorted(
        (('inf' if d == 'inf' else d) for d in (['inf'] + list(range(q))) if d not in dirset), key=str)}

data = json.load(open('out/witness_u3.json'))
e, modulus, q = data['e'], data['modulus'], data['q']
results = []
for w in data['witnesses']:
    r = verify(e, modulus, w['points'])
    r['claimed_u'] = w['u']
    results.append(r)
print(json.dumps({'e': e, 'q': q, 'modulus': modulus, 'results': results}, indent=1))
ok = all(r['cap'] and r['complete'] and r['u'] == r['claimed_u'] and r['u'] >= 3 for r in results)
print('VERIFY:', 'PASS' if ok else 'FAIL')
