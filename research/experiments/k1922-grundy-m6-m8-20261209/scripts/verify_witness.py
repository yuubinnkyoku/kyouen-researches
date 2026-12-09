#!/usr/bin/env python3
"""verify_witness.py — DFS証人（極大安全集合）をPython独立述語で直接検証。
安全: どの4点組も禁止でない。極大: 各空点pに禁止組Q（p∈Q, 他3点∈S）が存在。
述語呼び出しは列挙慣例（昇順ソート4点組）に合わせる（concyclic4の浮動小数点
引数順依存対策・詳細はverify_grundy.pyのdocstring）。
"""
import itertools, json, sys
sys.path.insert(0, '/home/user/knowledge/kyouen-research/_s11c-20261209/scripts')
from dim_maximal_dfs import forbidden_quad

box = tuple(map(int, sys.argv[1:4]))
S = [tuple(p) for p in json.loads(sys.argv[4])]
pts = [(x, y, z) for x in range(box[0]) for y in range(box[1]) for z in range(box[2])]
assert set(S) <= set(pts), 'point not in box'
assert len(S) == len(set(S)), 'duplicate points'

# safety
bad = []
for qq in itertools.combinations(S, 4):
    if forbidden_quad(*sorted(qq)):
        bad.append(qq)
print(f'safety: |S|={len(S)} forbidden-quads-in-S={len(bad)} ->', 'FAIL ' + str(bad[:3]) if bad else 'PASS')

# maximality
Sset = set(S)
unblocked = []
for p in pts:
    if p in Sset: continue
    blocked = False
    for T in itertools.combinations(S, 3):
        if forbidden_quad(*sorted((p,) + T)):
            blocked = True; break
    if not blocked: unblocked.append(p)
print(f'maximality: unblocked-empty-points={len(unblocked)} ->', 'FAIL ' + str(unblocked[:3]) if unblocked else 'PASS')
