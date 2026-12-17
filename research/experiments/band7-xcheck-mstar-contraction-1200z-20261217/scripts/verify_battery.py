#!/usr/bin/env python3
"""1200z verification battery for the even-band minM walk.

W1: winner-type classification for the 7 even targets (published winG from the
    K2575 first-even table): |g|^2 == winM; winning class (reps = -g mod Q)
    ncut5 == first(Q); source u = ((gx+gy)/2, (gy-gx)/2), |u|^2 == winM/2;
    source class u mod L admissible; image closure check ((1+i)u' in the
    winning class for every rep u' of the source class); classification
    minM-image / M*-image / third-class-image / no-admissible-image.
    Also: min ncut5 over ALL classes of winM mod Q == first(Q) (winner is
    optimal at the witness M — completeness probe).
W2: for loophole sources 71 and 83: ncut5min(witnessM) == first (the
    published witness achieves first — M* semantics).
W3: brute-force ncut5 (itertools.combinations over C(m,5)) for every
    admissible class of the 14 new targets' minM vs the slab algorithm.
W4: doubling-minimality table for the 7 pairs + v2 audit of the 14 new minM.
Output: out-verify.json (deterministic).
"""
import json, sys
from math import isqrt, gcd
from itertools import combinations
sys.path.insert(0, '/home/user/work/minm-even7-1200z/scripts')
from wv2core import classes_of, class_points, _min_span5_exact, primitive, reps_of, v2

# published winners from the K2575 first-even table (winG, winM, first)
WINNERS = {
    130: ([-5951, 7251], 87991402, 124, 65),
    138: ([-1405, 7665], 60726250, 113, 69),
    142: ([-3193, 6601], 53768450, 85, 71),
    146: ([-5177, 5761], 59990450, 88, 73),
    154: ([-2441, 9833], 102646370, 130, 77),
    158: ([-3079, 6893], 56993690, 91, 79),
    166: ([-3257, 9679], 104291090, 106, 83),
}
NEW_TARGETS = [65, 69, 71, 73, 77, 79, 83, 130, 138, 142, 146, 154, 158, 166]
# published witnesses (M*) of the odd sources, from the published first table
WITNESS = {65: 38551193, 69: 30363125, 71: 28404025, 73: 29995225,
           77: 51323185, 79: 28496845, 83: 62538325}
FIRST = {65: 160, 69: 156, 71: 143, 73: 147, 77: 155, 79: 126, 83: 166}

st = json.load(open('out-scan.json'))
T = st['targets']
checks = []


def ck(name, ok, detail=None):
    checks.append({'name': name, 'ok': bool(ok), 'detail': detail})
    print(('PASS ' if ok else 'FAIL ') + name + (f'  {detail}' if detail else ''))


def ncut5_brute(pts):
    best = None
    for sub in combinations(range(len(pts)), 5):
        xs = [pts[i][0] for i in sub]; ys = [pts[i][1] for i in sub]
        c = max(max(xs) - min(xs), max(ys) - min(ys))
        if best is None or c < best:
            best = c
    return None if best is None else best + 1


def class_ncut5s(M, q0, reps=None):
    """dict rho -> (size, slab_ncut5, brute_ncut5) over admissible classes."""
    out = {}
    reps = reps or reps_of(M)
    for rho, rl in classes_of(M, q0, reps).items():
        if len(rl) >= 5 and primitive(rho, q0):
            pts = class_points(rl, q0)
            s = _min_span5_exact(pts)
            b = ncut5_brute(pts)
            assert (s is None and b is None) or s + 1 == b, (M, q0, rho, s, b)
            out[rho] = (len(rl), None if s is None else s + 1, b)
    return out


# ---- W1: winner-type classification ----
w1 = {}
for Q, (g, winM, first, L) in sorted(WINNERS.items()):
    gx, gy = g
    r = {'winG': g, 'winM': winM, 'first': first, 'source': L}
    ok_g = gx * gx + gy * gy == winM
    ck(f'W1/{Q}/|g|^2==winM', ok_g)
    reps = reps_of(winM)
    # winning class: reps congruent to -g mod Q
    target_rho = ((-gx) % Q, (-gy) % Q)
    wc = classes_of(winM, Q, reps).get(target_rho, [])
    r['winningClassSize'] = len(wc)
    ok_prim = wc and primitive(target_rho, Q)
    ck(f'W1/{Q}/winningClassAdmissible', bool(ok_prim) and len(wc) >= 5)
    wnc = None
    if wc:
        pts = class_points(wc, Q)
        wnc = _min_span5_exact(pts) + 1 if len(pts) >= 5 else None
    r['winningClassNcut5'] = wnc
    ck(f'W1/{Q}/winningClassNcut5==first', wnc == first, f'{wnc} vs {first}')
    # min over ALL classes of winM mod Q == first (winner optimal at winM)
    allc = class_ncut5s(winM, Q, reps)
    mn = min(v[1] for v in allc.values()) if allc else None
    r['minNcut5OverAllClassesOfWinM'] = mn
    ck(f'W1/{Q}/winnerOptimalAtWinM', mn == first, f'{mn} vs {first}')
    # source decomposition. (1+i)u = g exactly, so the winning class of winM
    # mod Q is the image of the class of -u mod L (u' = -u + L t maps to
    # (1+i)u' = -g + L(t_x-t_y, t_x+t_y), splitting into the two classes
    # -g and -g+(L,L) mod 2L by the parity of t_x = t_y mod 2 — the K2557
    # doubling-image split).
    srcM = winM // 2
    u = ((gx + gy) // 2, (gy - gx) // 2)
    ok_u = u[0] * u[0] + u[1] * u[1] == srcM and winM % 2 == 0
    ck(f'W1/{Q}/|u|^2==winM/2', ok_u, f'u={u} srcM={srcM}')
    ck(f'W1/{Q}/onePlusIuEqualsG', (u[0] - u[1], u[0] + u[1]) == (gx, gy))
    sreps = reps_of(srcM)
    srho = ((-u[0]) % L, (-u[1]) % L)
    sc = classes_of(srcM, L, sreps).get(srho, [])
    r['srcM'] = srcM
    r['srcRho'] = list(srho)
    r['srcClassSize'] = len(sc)
    ok_sc = len(sc) >= 5 and primitive(srho, L)
    ck(f'W1/{Q}/sourceClassAdmissible', ok_sc, f'rho={srho} size={len(sc)}')
    snc = None
    if ok_sc:
        pts = class_points(sc, L)
        snc = _min_span5_exact(pts) + 1 if len(pts) >= 5 else None
    r['srcClassNcut5'] = snc
    # image closure: every rep of the source class maps into the 2-class
    # split {target_rho, target_rho+(L,L)}, and the winning class is exactly
    # the image of the parity-compatible subset (same size)
    if ok_sc:
        alt = ((target_rho[0] + L) % Q, (target_rho[1] + L) % Q)
        ok_img = all(((ux - uy) % Q, (ux + uy) % Q) in (target_rho, alt)
                     for (ux, uy) in sc)
        n_img_win = sum(1 for (ux, uy) in sc
                        if ((ux - uy) % Q, (ux + uy) % Q) == target_rho)
        ck(f'W1/{Q}/imageClosure', ok_img,
           f'2-class split ok; winning-class image size {n_img_win} vs class size {len(wc)}')
        ck(f'W1/{Q}/imageSizeMatches', n_img_win == len(wc))
        r['imageClosure'] = ok_img
        r['imageWinSize'] = n_img_win
    # classification
    minM_L = T[str(L)]['firstAdmissible']
    witM_L = WITNESS[L]
    if not ok_sc:
        ctype = 'no-admissible-image'
    elif srcM == minM_L:
        ctype = 'minM-image'
    elif srcM == witM_L:
        ctype = 'M*-image'
    else:
        ctype = 'third-class-image'
    r['winnerType'] = ctype
    r['srcIsMinM'] = srcM == minM_L
    r['srcIsWitnessM'] = srcM == witM_L
    r['srcClassEqualsFirst'] = (snc == FIRST[L]) if snc is not None else None
    # doubling minimality
    minM_Q = T[str(Q)]['firstAdmissible']
    r['doublingMinimality'] = minM_Q == 2 * minM_L
    r['twoMinML'] = 2 * minM_L
    ck(f'W1/{Q}/winnerType', True, f'{ctype} srcNcut5={snc} first(L)={FIRST[L]}')
    w1[str(Q)] = r

# ---- W2: loophole sources' witnesses achieve first ----
w2 = {}
for L in [71, 83]:
    wit = WITNESS[L]
    allc = class_ncut5s(wit, L)
    mn = min(v[1] for v in allc.values())
    w2[str(L)] = {'witnessM': wit, 'ncut5minAtWitness': mn, 'first': FIRST[L],
                  'numAdmissibleClasses': len(allc)}
    ck(f'W2/{L}/witnessAchievesFirst', mn == FIRST[L], f'{mn} vs {FIRST[L]}')

# ---- W3: brute-force ncut5 for all admissible classes of the 14 new minM ----
w3 = {}
for q0 in NEW_TARGETS:
    M = T[str(q0)]['firstAdmissible']
    allc = class_ncut5s(M, q0)
    slab = T[str(q0)]['admissibleClasses']
    slab_map = {tuple(c['rho']): c['ncut5'] for c in slab}
    ok = set(slab_map) == set(allc) and all(slab_map[r] == allc[r][1] for r in slab_map)
    brute_min = min(v[2] for v in allc.values())
    ck(f'W3/{q0}/bruteforceMatch', ok and brute_min == T[str(q0)]['ncut5min'],
       f'{len(allc)} classes bruteMin={brute_min}')
    w3[str(q0)] = {'minM': M, 'classes': len(allc), 'bruteMin': brute_min}

# ---- W4: v2 audit + doubling-minimality table ----
w4 = {}
for q0 in NEW_TARGETS:
    w4[str(q0)] = {'minM': T[str(q0)]['firstAdmissible'], 'v2': T[str(q0)]['v2']}
dm = {str(Q): w1[str(Q)]['doublingMinimality'] for Q in WINNERS}

out = {'checks': checks, 'allPass': all(c['ok'] for c in checks),
       'w1_winnerClassification': w1, 'w2_witnessAchieves': w2,
       'w3_bruteforce': w3, 'w4_v2': w4, 'doublingMinimality': dm}
json.dump(out, open('out-verify.json', 'w'), indent=1, sort_keys=True)
print('ALL PASS' if out['allPass'] else 'FAILURES PRESENT')
