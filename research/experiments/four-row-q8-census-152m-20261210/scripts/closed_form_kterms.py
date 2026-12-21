#!/usr/bin/env python3
"""closed_form_kterms.py — GENERAL closed form of the tuple x mirror 2-share
offsets and K-term thresholds, for EVERY slope family (not just 9/1).

Normal form (K0317 foliation): a = A*L - (3B/g)*M, b = (A/g)*M - B*L,
c = (A/g)*M + B*L, d = A*L + (3B/g)*M with g = gcd(A,3), family equation
Q*M^2 - P*L^2 = 8. Pure algebra of the tuple x mirror pair gives the d2
candidates: rows 0/3 contribute +-(a+d) = +-2AL and +-(d-a) = +-2(3B/g)M;
rows 1/2 contribute +-(b+c) = +-2(A/g)M and +-(c-b) = +-2BL. If the four
center values {AL, (3B/g)M, (A/g)M, BL} are pairwise distinct, each signed
value occurs with multiplicity exactly 2, so the 2-share |d2| set is
EXACTLY {2AL, 2(3B/g)M, 2(A/g)M, 2BL} and the K-term thresholds are
S + {AL, (3B/g)M, (A/g)M, BL}  (S = max chord = d).

This script verifies the closed form against the machine pair tables of the
17-, 19-, and 20-type offset algebras for every family and member present
there (9/1 gens 1-7, 47/6, 53/12, 181273/40152), and checks pairwise
distinctness. It also re-derives each member's (L, M) from the tuple via
L = (c - b) / (2B), M = (b + c) / (2(A/g)) as an independent consistency
check of the normal form.
"""
import json

FAM_MEMBERS = {
    # name -> (A, B, g, tuple)
    'f2': (9, 1, 3, (35, 51, 63, 73)),
    'f3': (9, 1, 3, (1331, 1935, 2391, 2773)),
    'f4': (9, 1, 3, (50543, 73479, 90795, 105301)),
    'f5': (47, 6, 1, (445465, 715719, 908883, 1067653)),
    'f6': (53, 12, 1, (98119, 1096275, 1547259, 1893727)),
    'f7': (9, 1, 3, (1919303, 2790267, 3447819, 3998665)),
    'f8': (181273, 40152, 1, (5371183, 43796547, 61704339, 75476575)),
    'f9': (9, 1, 3, (72882971, 105956667, 130926327, 151843969)),
    'f10': (9, 1, 3, (2767633595, 4023563079, 4971752607, 5766072157)),
    'f11': (9, 1, 3, (105097193639, 152789440335, 188795672739, 218958897997)),
}

ok = True
for src in ['offset_algebra_17.json', 'offset_algebra_19.json',
            'offset_algebra_20.json']:
    rep = json.load(open(src))
    rb = rep['regime_building_blocks']
    for name, (A, B, g, (a, b, c, d)) in FAM_MEMBERS.items():
        if name not in rb:
            continue
        # independent (L, M) recovery from the tuple
        L = (c - b) // (2 * B)
        M = (b + c) // (2 * (A // g))
        assert (c - b) == 2 * B * L and (b + c) == 2 * (A // g) * M, \
            f"{name}: (L,M) recovery non-integral"
        # normal-form identities
        assert a == A * L - (3 * B // g) * M, f"{name}: identity a fails"
        assert d == A * L + (3 * B // g) * M, f"{name}: identity d fails"
        # predicted closed-form center set and thresholds
        pred = sorted({A * L, (3 * B // g) * M, (A // g) * M, B * L})
        assert len(pred) == 4, f"{name}: center values not pairwise distinct"
        S = max((a, b, c, d))
        machine = sorted(rb[name]['two_share_d_center'])
        thresh = sorted(S + x for x in pred)
        kterm = '2*[' + '+'.join(f'max(0,m-{t})' for t in thresh) + ']'
        match = machine == pred and rb[name]['K_term'] == kterm
        print(f"{src} {name}: closed-form d-set {pred} machine {machine} "
              f"K_term {'MATCH' if match else 'MISMATCH: ' + rb[name]['K_term']}")
        if not match:
            ok = False

print()
if ok:
    print("GENERAL CLOSED FORM CONFIRMED: for every family member in the")
    print("17/19/20-type catalogs, 2-share |d2| = {2AL, 2(3B/g)M, 2(A/g)M, 2BL}")
    print("and K-term thresholds = S + {AL, (3B/g)M, (A/g)M, BL} (S = max chord).")
    print("ALL CLOSED-FORM CHECKS PASS")
else:
    print("CLOSED-FORM CHECKS FAILED")
    raise SystemExit(1)
