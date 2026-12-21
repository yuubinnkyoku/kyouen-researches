#!/usr/bin/env python3
"""verify_tau_witness.py — guard センサスのρ=4証人（τ=4ブロック点）をPython
Fraction厳密述語で独立検証する。
各証人 (S, p) について:
  1. S安全・極大（verify_witness_exactと同一路線）
  2. pのブロッキング三つ組族 T = {Q\\{p} : Q禁止組, p∈Q, Q\\{p}⊆S}
  3. b=|T|、G=∩T、|G|=0
  4. τ(p) = Tの最小 hitting set サイズ（全rで厳密に全数探索）
主張: τ(p)=4 が float無しの厳密述語でも成り立つ。
用法: python3 verify_tau_witness.py <a> <b> <c> <dfs_output.json> <kind> <size>
"""
import itertools, json, sys
sys.path.insert(0, '/home/user/knowledge/kyouen-research/_s11c-20261209/scripts')
from check_quads_exact import forbidden_exact

a, b, c = map(int, sys.argv[1:4])
kind, size = sys.argv[5], sys.argv[6]
d = json.load(open(sys.argv[4]))
pts = [(x, y, z) for x in range(a) for y in range(b) for z in range(c)]
S = [tuple(p) for p in d['guard']['witnesses'][kind][size]['S']]
p = tuple(d['guard']['witnesses'][kind][size]['p'])
Sset = set(S)
assert p not in Sset and set(S) <= set(pts) and len(S) == len(Sset)

# safety + maximality
bad = [qq for qq in itertools.combinations(S, 4) if forbidden_exact(*qq)]
assert not bad, f'unsafe witness: {bad[:2]}'
unblocked = [q for q in pts if q not in Sset and not any(
    forbidden_exact(*sorted((q,) + T)) for T in itertools.combinations(S, 3))]
assert not unblocked, f'not maximal: {unblocked[:3]}'
print(f'safety PASS, maximality PASS (|S|={len(S)})')

# blocking triples for p
triples = []
for T in itertools.combinations(S, 3):
    if forbidden_exact(*sorted((p,) + T)):
        triples.append(T)
b = len(triples)
print(f'b = {b} blocking triples')
G = set(pts)
for T in triples: G &= set(T)
G &= Sset
print(f'G = {sorted(G)} (|G|={len(G)})')
assert len(G) == 0, 'expected G empty for tau>=2 point'

# exact hitting number
stones = sorted(set(itertools.chain.from_iterable(triples)))
L = len(stones)
tau = None
for r in range(1, L + 1):
    for C in itertools.combinations(stones, r):
        Cs = set(C)
        if all(Cs & set(T) for T in triples):
            tau = r
            break
    if tau: break
print(f'exact tau(p) = {tau}')
print('CLAIM tau==4:', 'PASS' if tau == 4 else 'FAIL')
sys.exit(0 if tau == 4 else 1)
