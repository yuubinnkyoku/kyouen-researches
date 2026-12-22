# Third wall for the e41 publication: the D-form (Unicode d-notation) is
# generated from the machine-generated n=41 equation (multiset route,
# gen_dform(41)), then MECHANICALLY INVERTED (Unicode parsed back to
# ASCII) and compared with the source expression TOKEN BY TOKEN.  Exact
# token-sequence equality proves the published D-form is a faithful
# rendering of the machine-generated equation (no transcription drift in
# either direction).
# New for n=41: TWO-CHAR letter with a prime beyond ET' (EU', position
# 40 -- the TWENTIETH two-char letter derivative with a prime), TWO-CHAR
# letter with a SECOND derivative beyond ES'' (ET'', position 39),
# TWO-CHAR letter with a THIRD derivative beyond ER3rd (ES3rd, position
# 38), the new derivative columns ER4th (37), EQ5th (36), EP6th (35),
# EO7th (34), EN8th (33), EM9th (32), EL10th (31), EK11th (30), EJ12th
# (29), EI13th (28), EH14th (27), EG15th (26), EF16th (25), EE17th
# (24), ED18th (23), EC19th (22), EB20th (21) -- the SECOND two-char
# letter with a TWENTIETH derivative, extending the record chain EC12th
# -> ... -> EA20th -> EB20th to an ELEVENTH column (NOT a 2p point: the
# EB TRUE TOP EB21st is first alive at n=42=2p), SECOND-appearance
# columns ET' (multiset (2)), ES'' ((1,2)), ER3rd ((1,1,2)), EQ4th
# ((1,1,1,2)), EP5th ((1^4,2)), EO6th ((1^5,2)), EN7th ((1^6,2)),
# EM8th ((1^7,2)), EL9th ((1^8,2)), EK10th ((1^9,2)), EJ11th
# ((1^10,2)), EI12th ((1^11,2)), EH13th ((1^12,2)), EG14th ((1^13,2)),
# EF15th ((1^14,2)), EE16th ((1^15,2)), ED17th ((1^16,2)), EC18th
# ((1^17,2)), EB19th ((1^18,2)), THIRD-appearance columns ES' (3),
# ER'' ((1,3),(2,2)), EQ3rd ((1,1,3),(1,2,2)), EP4th, EO5th, FOURTH
# and higher appearance columns (ER' (4), EQ'' ((1,4),(2,3)), EQ' (5),
# EP'' ((1,5),(2,4),(3,3)), EP' (6), EO'' ...), EA20th SECOND
# appearance (multiset (1^19,2) -- the ELEVENTH NON-first-alive
# consumption of a TRUE TOP letter: the EA TRUE TOP, first alive at
# n=40=2p, re-consumed one order up), EA19th THIRD appearance
# ((1^18,3)), E19th FOURTH appearance (3 multisets (1^18,4),(1^17,2,3),
# (1^16,2^3) -- the TENTH NON-first-alive TRUE TOP consumption; E20th
# does NOT exist, E deg 19, the 2p rule exact), E18th FIFTH appearance
# (5 multisets (1^17,5),(1^16,2,4),(1^16,3,3),(1^15,2^2,3),(1^14,2^4)),
# E17th SIXTH appearance (7 multisets), J18th SIXTH
# appearance (7 multisets -- the J TRUE TOP first alive at n=36=2p
# consumed again), Z(17th) EIGHTH appearance (15 multisets), Y(16th)
# TENTH (30), X(15th) TWELFTH (56), W(14th) FOURTEENTH (101), V(13th)
# SIXTEENTH (134 -> 174), U(12th) EIGHTEENTH (285), T(11th) TWENTIETH
# (445), S(10th) TWENTY-SECOND (653), R(9th) TWENTY-FOURTH (887), Q(8th)
# TWENTY-SIXTH (1090), P(7th) TWENTY-EIGHTH (1175), N(6th) THIRTIETH
# (1057), bare EV (position 41, two-char naming 22nd application --
# EA..EV), d-exponent up to 20 (d1^20 in the EB20th first-alive term),
# D-index up to 39 (d39 = -e40), denominator up to 20! =
# 2432902008176640000.
# The n=40 regression (published dform byte-exact, sha256-pinned in the
# e40/e41 kit MANIFESTs) runs in section (0) below; here the n=41
# roundtrip is the wall.
import hashlib
import os
import re

_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'e41fortyfirst.py'),
    '/home/user/work/dbg_dform41/e41fortyfirst.py',
    'e41fortyfirst.py',
]
SRC = None
for _p in _CANDS:
    if os.path.exists(_p):
        SRC = open(_p).read()
        break
assert SRC is not None, 'e41fortyfirst.py not found'
src = SRC.replace('if __name__ == "__main__":\n    main()', '')
src = src.replace("if __name__ == '__main__':\n    main()", '')
ns = {}
exec(src, ns)

# ---- section (0): n=40 regression (published dform byte-exact) ----
_E39_FINAL_CANDS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 'dform-e40-final.txt'),
    '/home/user/work/dbg_dform41/dform-e40-final.txt',
    'dform-e40-final.txt',
]
e40_final = None
for _p in _E39_FINAL_CANDS:
    if os.path.exists(_p):
        e40_final = open(_p, encoding='utf-8').read()
        break
reg40_ok = None
if e40_final is not None:
    regen40 = ns['gen_dform_unicode'](40) + '\n'
    reg40_ok = (regen40 == e40_final)
    h = hashlib.sha256(e40_final.encode('utf-8')).hexdigest()
    print(f'n=40 regression: regenerated vs published dform-e40-final.txt:'
          f' {"BYTE-EXACT" if reg40_ok else "MISMATCH"}'
          f' (sha256 {h[:16]}..., published MANIFEST pin'
          f' 399c495a...)')
else:
    print('n=40 regression: dform-e40-final.txt not found -- SKIPPED'
          ' (regression wall unavailable, roundtrip below still runs)')

# ---- source items (ASCII, multiset route) ----
expr = ns['gen_dform'](41)
body = [b.strip().lstrip('+').strip() for b in expr.split('\n') if b.strip()]
items = [it for it in body if it]
assert items[0].startswith('Hc0 * D39'), items[0][:40]
assert items[-1] == 'EV0', items[-1]
assert any(it.startswith('EUc0 * D1') for it in items), 'EU-prime item missing'  # EU first derivative FIRST ALIVE
assert any(it.startswith('ETcc0 * (D1 ** 2 / 2)') for it in items), 'ET-2nd item missing'  # ET second derivative FIRST ALIVE
assert any(it.startswith('ETc0 * D2') for it in items), 'ET-prime item missing'  # ET first derivative second appearance
assert any(it.startswith('ESccc0 * (D1 ** 3 / 6)') for it in items), 'ES-3rd item missing'  # ES third derivative FIRST ALIVE
assert any(it.startswith('EScc0 * (D1 * D2)') for it in items), 'ES-2nd item missing'  # ES second derivative second appearance
assert any(it.startswith('ESc0 * D3') for it in items), 'ES-prime item missing'  # ES first derivative third appearance
assert any(it.startswith('ERcccc0 * (D1 ** 4 / 24)') for it in items), 'ER-4th item missing'  # ER fourth derivative FIRST ALIVE
assert any(it.startswith('ERccc0 * (D1 ** 2 * D2 / 2)') for it in items), 'ER-3rd item missing'  # ER third derivative second appearance
assert any(it.startswith('ERcc0 * (D1 * D3 + D2 ** 2 / 2)') for it in items), 'ER-2nd item missing'  # ER second derivative third appearance
assert any(it.startswith('ERc0 * D4') for it in items), 'ER-prime item missing'  # ER first derivative fourth appearance
assert any(it.startswith('EQccccc0 * (D1 ** 5 / 120)') for it in items), 'EQ-5th item missing'  # EQ fifth derivative FIRST ALIVE
assert any(it.startswith('EQcccc0 * (D1 ** 3 * D2 / 6)') for it in items), 'EQ-4th item missing'  # EQ fourth derivative second appearance
assert any(it.startswith('EQccc0 * (D1 ** 2 * D3 / 2 + D1 * D2 ** 2 / 2)') for it in items), 'EQ-3rd item missing'  # EQ third derivative third appearance
assert any(it.startswith('EQcc0 * (D1 * D4 + D2 * D3)') for it in items), 'EQ-2nd item missing'  # EQ second derivative fourth appearance
assert any(it.startswith('EQc0 * D5') for it in items), 'EQ-prime item missing'  # EQ first derivative fifth appearance
assert any(it.startswith('EPcccccc0 * (D1 ** 6 / 720)') for it in items), 'EP-6th item missing'  # EP sixth derivative FIRST ALIVE
assert any(it.startswith('EPccccc0 * (D1 ** 4 * D2 / 24)') for it in items), 'EP-5th item missing'  # EP fifth derivative second appearance
assert any(it.startswith('EPcccc0 * (D1 ** 3 * D3 / 6 + D1 ** 2 * D2 ** 2 / 4)') for it in items), 'EP-4th item missing'  # EP fourth derivative third appearance
assert any(it.startswith('EPccc0 * (D1 ** 2 * D4 / 2 + D1 * D2 * D3 + D2 ** 3 / 6)') for it in items), 'EP-3rd item missing'  # EP third derivative fourth appearance
assert any(it.startswith('EPcc0 * (D1 * D5 + D2 * D4 + D3 ** 2 / 2)') for it in items), 'EP-2nd item missing'  # EP second derivative fifth appearance
assert any(it.startswith('EPc0 * D6') for it in items), 'EP-prime item missing'  # EP first derivative sixth appearance
assert any(it.startswith('EOccccccc0 * (D1 ** 7 / 5040)') for it in items), 'EO-7th item missing'  # EO seventh derivative FIRST ALIVE
assert any(it.startswith('EOcccccc0 * (D1 ** 5 * D2 / 120)') for it in items), 'EO-6th item missing'  # EO sixth derivative second appearance
assert any(it.startswith('EOccccc0 * (D1 ** 4 * D3 / 24 + D1 ** 3 * D2 ** 2 / 12)') for it in items), 'EO-5th item missing'  # EO fifth derivative third appearance
assert any(it.startswith('EOcccc0 * (D1 ** 3 * D4 / 6 + D1 ** 2 * D2 * D3 / 2 + D1 * D2 ** 3 / 6)') for it in items), 'EO-4th item missing'  # EO fourth derivative fourth appearance
assert any(it.startswith('EOccc0 * (D1 ** 2 * D5 / 2 + D1 * D2 * D4 + D1 * D3 ** 2 / 2 + D2 ** 2 * D3 / 2)') for it in items), 'EO-3rd item missing'  # EO third derivative fifth appearance
assert any(it.startswith('EOcc0 * (D1 * D6 + D2 * D5 + D3 * D4)') for it in items), 'EO-2nd item missing'  # EO second derivative sixth appearance
assert any(it.startswith('EOc0 * D7') for it in items), 'EO-prime item missing'  # EO first derivative seventh appearance
assert any(it.startswith('ENcccccccc0 * (D1 ** 8 / 40320)') for it in items), 'EN-8th item missing'  # EN eighth derivative FIRST ALIVE
assert any(it.startswith('ENccccccc0 * (D1 ** 6 * D2 / 720)') for it in items), 'EN-7th item missing'  # EN seventh derivative second appearance
assert any(it.startswith('ENcccccc0 * (D1 ** 5 * D3 / 120 + D1 ** 4 * D2 ** 2 / 48)') for it in items), 'EN-6th item missing'  # EN sixth derivative third appearance
assert any(it.startswith('ENccccc0 * (D1 ** 4 * D4 / 24 + D1 ** 3 * D2 * D3 / 6 + D1 ** 2 * D2 ** 3 / 12)') for it in items), 'EN-5th item missing'  # EN fifth derivative fourth appearance
assert any(it.startswith('ENcccc0 * (D1 ** 3 * D5 / 6 + D1 ** 2 * D2 * D4 / 2 + D1 ** 2 * D3 ** 2 / 4 + D1 * D2 ** 2 * D3 / 2 + D2 ** 4 / 24)') for it in items), 'EN-4th item missing'  # EN fourth derivative fifth appearance
assert any(it.startswith('ENccc0 * (D1 ** 2 * D6 / 2 + D1 * D2 * D5 + D1 * D3 * D4 + D2 ** 2 * D4 / 2 + D2 * D3 ** 2 / 2)') for it in items), 'EN-3rd item missing'  # EN third derivative sixth appearance
assert any(it.startswith('ENcc0 * (D1 * D7 + D2 * D6 + D3 * D5 + D4 ** 2 / 2)') for it in items), 'EN-2nd item missing'  # EN second derivative seventh appearance
assert any(it.startswith('ENc0 * D8') for it in items), 'EN-prime item missing'  # EN first derivative eighth appearance
assert any(it.startswith('EMccccccccc0 * (D1 ** 9 / 362880)') for it in items), 'EM-9th item missing'
assert any(it.startswith('EMcccccccc0 * (D1 ** 7 * D2 / 5040)') for it in items), 'EM-8th item missing'
assert any(it.startswith('EMccccccc0 * (D1 ** 6 * D3 / 720 + D1 ** 5 * D2 ** 2 / 240)') for it in items), 'EM-7th item missing'
assert any(it.startswith('EMcccccc0 * (D1 ** 5 * D4 / 120 + D1 ** 4 * D2 * D3 / 24 + D1 ** 3 * D2 ** 3 / 36)') for it in items), 'EM-6th item missing'
assert any(it.startswith('EMccccc0 * (D1 ** 4 * D5 / 24 + D1 ** 3 * D2 * D4 / 6 + D1 ** 3 * D3 ** 2 / 12 + D1 ** 2 * D2 ** 2 * D3 / 4 + D1 * D2 ** 4 / 24)') for it in items), 'EM-5th item missing'
assert any(it.startswith('EMcc0 * (D1 * D8 + D2 * D7 + D3 * D6 + D4 * D5)') for it in items), 'EM-2nd item missing'
assert any(it.startswith('EMc0 * D9') for it in items), 'EM-prime item missing'
assert any(it.startswith('ELcccccccccc0 * (D1 ** 10 / 3628800)') for it in items), 'EL-10th item missing'
assert any(it.startswith('ELccccccccc0 * (D1 ** 8 * D2 / 40320)') for it in items), 'EL-9th item missing'
assert any(it.startswith('ELcccccccc0 * (D1 ** 7 * D3 / 5040 + D1 ** 6 * D2 ** 2 / 1440)') for it in items), 'EL-8th item missing'
assert any(it.startswith('ELccccccc0 * (D1 ** 6 * D4 / 720 + D1 ** 5 * D2 * D3 / 120 + D1 ** 4 * D2 ** 3 / 144)') for it in items), 'EL-7th item missing'
assert any(it.startswith('ELcccccc0 * (D1 ** 5 * D5 / 120 + D1 ** 4 * D2 * D4 / 24 + D1 ** 4 * D3 ** 2 / 48 + D1 ** 3 * D2 ** 2 * D3 / 12 + D1 ** 2 * D2 ** 4 / 48)') for it in items), 'EL-6th item missing'
assert any(it.startswith('ELcc0 * (D1 * D9 + D2 * D8 + D3 * D7 + D4 * D6 + D5 ** 2 / 2)') for it in items), 'EL-2nd item missing'
assert any(it.startswith('ELc0 * D10') for it in items), 'EL-prime item missing'
assert any(it.startswith('EKccccccccccc0 * (D1 ** 11 / 39916800)') for it in items), 'EK-11th item missing'
assert any(it.startswith('EKcccccccccc0 * (D1 ** 9 * D2 / 362880)') for it in items), 'EK-10th item missing'
assert any(it.startswith('EKccccccccc0 * (D1 ** 8 * D3 / 40320 + D1 ** 7 * D2 ** 2 / 10080)') for it in items), 'EK-9th item missing'
assert any(it.startswith('EKcccccccc0 * (D1 ** 7 * D4 / 5040 + D1 ** 6 * D2 * D3 / 720 + D1 ** 5 * D2 ** 3 / 720)') for it in items), 'EK-8th item missing'
assert any(it.startswith('EKccccccc0 * (D1 ** 6 * D5 / 720 + D1 ** 5 * D2 * D4 / 120 + D1 ** 5 * D3 ** 2 / 240 + D1 ** 4 * D2 ** 2 * D3 / 48 + D1 ** 3 * D2 ** 4 / 144)') for it in items), 'EK-7th item missing'
assert any(it.startswith('EKcc0 * (D1 * D10 + D2 * D9 + D3 * D8 + D4 * D7 + D5 * D6)') for it in items), 'EK-2nd item missing'
assert any(it.startswith('EKc0 * D11') for it in items), 'EK-prime item missing'
assert any(it.startswith('EJcccccccccccc0 * (D1 ** 12 / 479001600)') for it in items), 'EJ-12th item missing'
assert any(it.startswith('EJccccccccccc0 * (D1 ** 10 * D2 / 3628800)') for it in items), 'EJ-11th item missing'
assert any(it.startswith('EJcccccccccc0 * (D1 ** 9 * D3 / 362880 + D1 ** 8 * D2 ** 2 / 80640)') for it in items), 'EJ-10th item missing'
assert any(it.startswith('EJccccccccc0 * (D1 ** 8 * D4 / 40320 + D1 ** 7 * D2 * D3 / 5040 + D1 ** 6 * D2 ** 3 / 4320)') for it in items), 'EJ-9th item missing'
assert any(it.startswith('EJcccccccc0 * (D1 ** 7 * D5 / 5040 + D1 ** 6 * D2 * D4 / 720 + D1 ** 6 * D3 ** 2 / 1440 + D1 ** 5 * D2 ** 2 * D3 / 240 + D1 ** 4 * D2 ** 4 / 576)') for it in items), 'EJ-8th item missing'
assert any(it.startswith('EJc0 * D12') for it in items), 'EJ-prime item missing'
assert any(it.startswith('EIccccccccccccc0 * (D1 ** 13 / 6227020800)') for it in items), 'EI-13th item missing'
assert any(it.startswith('EIcccccccccccc0 * (D1 ** 11 * D2 / 39916800)') for it in items), 'EI-12th item missing'
assert any(it.startswith('EIccccccccccc0 * (D1 ** 10 * D3 / 3628800 + D1 ** 9 * D2 ** 2 / 725760)') for it in items), 'EI-11th item missing'
assert any(it.startswith('EIcccccccccc0 * (D1 ** 9 * D4 / 362880 + D1 ** 8 * D2 * D3 / 40320 + D1 ** 7 * D2 ** 3 / 30240)') for it in items), 'EI-10th item missing'
assert any(it.startswith('EIccccccccc0 * (D1 ** 8 * D5 / 40320 + D1 ** 7 * D2 * D4 / 5040 + D1 ** 7 * D3 ** 2 / 10080 + D1 ** 6 * D2 ** 2 * D3 / 1440 + D1 ** 5 * D2 ** 4 / 2880)') for it in items), 'EI-9th item missing'
assert any(it.startswith('EIc0 * D13') for it in items), 'EI-prime item missing'
assert any(it.startswith('EHcccccccccccccc0 * (D1 ** 14 / 87178291200)') for it in items), 'EH-14th item missing'
assert any(it.startswith('EHccccccccccccc0 * (D1 ** 12 * D2 / 479001600)') for it in items), 'EH-13th item missing'
assert any(it.startswith('EHcccccccccccc0 * (D1 ** 11 * D3 / 39916800 + D1 ** 10 * D2 ** 2 / 7257600)') for it in items), 'EH-12th item missing'
assert any(it.startswith('EHccccccccccc0 * (D1 ** 10 * D4 / 3628800 + D1 ** 9 * D2 * D3 / 362880 + D1 ** 8 * D2 ** 3 / 241920)') for it in items), 'EH-11th item missing'
assert any(it.startswith('EHcccccccccc0 * (D1 ** 9 * D5 / 362880 + D1 ** 8 * D2 * D4 / 40320 + D1 ** 8 * D3 ** 2 / 80640 + D1 ** 7 * D2 ** 2 * D3 / 10080 + D1 ** 6 * D2 ** 4 / 17280)') for it in items), 'EH-10th item missing'
assert any(it.startswith('EHc0 * D14') for it in items), 'EH-prime item missing'
assert any(it.startswith('EGccccccccccccccc0 * (D1 ** 15 / 1307674368000)') for it in items), 'EG-15th item missing'
assert any(it.startswith('EGcccccccccccccc0 * (D1 ** 13 * D2 / 6227020800)') for it in items), 'EG-14th item missing'
assert any(it.startswith('EGccccccccccccc0 * (D1 ** 12 * D3 / 479001600 + D1 ** 11 * D2 ** 2 / 79833600)') for it in items), 'EG-13th item missing'
assert any(it.startswith('EGcccccccccccc0 * (D1 ** 11 * D4 / 39916800 + D1 ** 10 * D2 * D3 / 3628800 + D1 ** 9 * D2 ** 3 / 2177280)') for it in items), 'EG-12th item missing'
assert any(it.startswith('EGccccccccccc0 * (D1 ** 10 * D5 / 3628800 + D1 ** 9 * D2 * D4 / 362880 + D1 ** 9 * D3 ** 2 / 725760 + D1 ** 8 * D2 ** 2 * D3 / 80640 + D1 ** 7 * D2 ** 4 / 120960)') for it in items), 'EG-11th item missing'
assert any(it.startswith('EGc0 * D15') for it in items), 'EG-prime item missing'
assert any(it.startswith('EFcccccccccccccccc0 * (D1 ** 16 / 20922789888000)') for it in items), 'EF-16th item missing'
assert any(it.startswith('EFccccccccccccccc0 * (D1 ** 14 * D2 / 87178291200)') for it in items), 'EF-15th item missing'
assert any(it.startswith('EFcccccccccccccc0 * (D1 ** 13 * D3 / 6227020800 + D1 ** 12 * D2 ** 2 / 958003200)') for it in items), 'EF-14th item missing'
assert any(it.startswith('EFccccccccccccc0 * (D1 ** 12 * D4 / 479001600 + D1 ** 11 * D2 * D3 / 39916800 + D1 ** 10 * D2 ** 3 / 21772800)') for it in items), 'EF-13th item missing'
assert any(it.startswith('EFcccccccccccc0 * (D1 ** 11 * D5 / 39916800 + D1 ** 10 * D2 * D4 / 3628800 + D1 ** 10 * D3 ** 2 / 7257600 + D1 ** 9 * D2 ** 2 * D3 / 725760 + D1 ** 8 * D2 ** 4 / 967680)') for it in items), 'EF-12th item missing'
assert any(it.startswith('EFc0 * D16') for it in items), 'EF-prime item missing'
assert any(it.startswith('EEccccccccccccccccc0 * (D1 ** 17 / 355687428096000)') for it in items), 'EE-17th item missing'
assert any(it.startswith('EEcccccccccccccccc0 * (D1 ** 15 * D2 / 1307674368000)') for it in items), 'EE-16th item missing'
assert any(it.startswith('EEccccccccccccccc0 * (D1 ** 14 * D3 / 87178291200 + D1 ** 13 * D2 ** 2 / 12454041600)') for it in items), 'EE-15th item missing'
assert any(it.startswith('EEcccccccccccccc0 * (D1 ** 13 * D4 / 6227020800 + D1 ** 12 * D2 * D3 / 479001600 + D1 ** 11 * D2 ** 3 / 239500800)') for it in items), 'EE-14th item missing'
assert any(it.startswith('EEccccccccccccc0 * (D1 ** 12 * D5 / 479001600 + D1 ** 11 * D2 * D4 / 39916800 + D1 ** 11 * D3 ** 2 / 79833600 + D1 ** 10 * D2 ** 2 * D3 / 7257600 + D1 ** 9 * D2 ** 4 / 8709120)') for it in items), 'EE-13th item missing'
assert any(it.startswith('EEc0 * D17') for it in items), 'EE-prime item missing'
assert any(it.startswith('EDcccccccccccccccccc0 * (D1 ** 18 / 6402373705728000)') for it in items), 'ED-18th item missing'
assert any(it.startswith('EDccccccccccccccccc0 * (D1 ** 16 * D2 / 20922789888000)') for it in items), 'ED-17th item missing'
assert any(it.startswith('EDcccccccccccccccc0 * (D1 ** 15 * D3 / 1307674368000 + D1 ** 14 * D2 ** 2 / 174356582400)') for it in items), 'ED-16th item missing'
assert any(it.startswith('EDccccccccccccccc0 * (D1 ** 14 * D4 / 87178291200 + D1 ** 13 * D2 * D3 / 6227020800 + D1 ** 12 * D2 ** 3 / 2874009600)') for it in items), 'ED-15th item missing'
assert any(it.startswith('EDcccccccccccccc0 * (D1 ** 13 * D5 / 6227020800 + D1 ** 12 * D2 * D4 / 479001600 + D1 ** 12 * D3 ** 2 / 958003200 + D1 ** 11 * D2 ** 2 * D3 / 79833600 + D1 ** 10 * D2 ** 4 / 87091200)') for it in items), 'ED-14th item missing'
assert any(it.startswith('EDc0 * D18') for it in items), 'ED-prime item missing'
assert any(it.startswith('ECccccccccccccccccccc0 * (D1 ** 19 / 121645100408832000)') for it in items), 'EC-19th item missing'
assert any(it.startswith('ECcccccccccccccccccc0 * (D1 ** 17 * D2 / 355687428096000)') for it in items), 'EC-18th item missing'
assert any(it.startswith('ECccccccccccccccccc0 * (D1 ** 16 * D3 / 20922789888000 + D1 ** 15 * D2 ** 2 / 2615348736000)') for it in items), 'EC-17th item missing'
assert any(it.startswith('ECcccccccccccccccc0 * (D1 ** 15 * D4 / 1307674368000 + D1 ** 14 * D2 * D3 / 87178291200 + D1 ** 13 * D2 ** 3 / 37362124800)') for it in items), 'EC-16th item missing'
assert any(it.startswith('ECccccccccccccccc0 * (D1 ** 14 * D5 / 87178291200 + D1 ** 13 * D2 * D4 / 6227020800 + D1 ** 13 * D3 ** 2 / 12454041600 + D1 ** 12 * D2 ** 2 * D3 / 958003200 + D1 ** 11 * D2 ** 4 / 958003200)') for it in items), 'EC-15th item missing'
assert any(it.startswith('ECc0 * D19') for it in items), 'EC-prime item missing'
assert any(it.startswith('EBcccccccccccccccccccc0 * (D1 ** 20 / 2432902008176640000)') for it in items), 'EB-20th item missing'
assert any(it.startswith('EBccccccccccccccccccc0 * (D1 ** 18 * D2 / 6402373705728000)') for it in items), 'EB-19th item missing'
assert any(it.startswith('EBcccccccccccccccccc0 * (D1 ** 17 * D3 / 355687428096000 + D1 ** 16 * D2 ** 2 / 41845579776000)') for it in items), 'EB-18th item missing'
assert any(it.startswith('EBccccccccccccccccc0 * (D1 ** 16 * D4 / 20922789888000 + D1 ** 15 * D2 * D3 / 1307674368000 + D1 ** 14 * D2 ** 3 / 523069747200)') for it in items), 'EB-17th item missing'
assert any(it.startswith('EBcccccccccccccccc0 * (D1 ** 15 * D5 / 1307674368000 + D1 ** 14 * D2 * D4 / 87178291200 + D1 ** 14 * D3 ** 2 / 174356582400 + D1 ** 13 * D2 ** 2 * D3 / 12454041600 + D1 ** 12 * D2 ** 4 / 11496038400)') for it in items), 'EB-16th item missing'
assert any(it.startswith('EBc0 * D20') for it in items), 'EB-prime item missing'
assert any(it.startswith('EAcccccccccccccccccccc0 * (D1 ** 19 * D2 / 121645100408832000)') for it in items), 'EA-20th item missing'
assert any(it.startswith('EAccccccccccccccccccc0 * (D1 ** 18 * D3 / 6402373705728000 + D1 ** 17 * D2 ** 2 / 711374856192000)') for it in items), 'EA-19th item missing'
assert any(it.startswith('EAcccccccccccccccccc0 * (D1 ** 17 * D4 / 355687428096000 + D1 ** 16 * D2 * D3 / 20922789888000 + D1 ** 15 * D2 ** 3 / 7846046208000)') for it in items), 'EA-18th item missing'
assert any(it.startswith('EAccccccccccccccccc0 * (D1 ** 16 * D5 / 20922789888000 + D1 ** 15 * D2 * D4 / 1307674368000 + D1 ** 15 * D3 ** 2 / 2615348736000 + D1 ** 14 * D2 ** 2 * D3 / 174356582400 + D1 ** 13 * D2 ** 4 / 149448499200)') for it in items), 'EA-17th item missing'
assert any(it.startswith('EAc0 * D21') for it in items), 'EA-prime item missing'
assert any(it.startswith('Eccccccccccccccccccc0 * (D1 ** 18 * D4 / 6402373705728000 + D1 ** 17 * D2 * D3 / 355687428096000 + D1 ** 16 * D2 ** 3 / 125536739328000)') for it in items), 'E-19th item missing'  # E 19th FOURTH time (TRUE TOP consumed again)
assert any(it.startswith('Ecccccccccccccccccc0 * (D1 ** 17 * D5 / 355687428096000 + D1 ** 16 * D2 * D4 / 20922789888000 + D1 ** 16 * D3 ** 2 / 41845579776000 + D1 ** 15 * D2 ** 2 * D3 / 2615348736000 + D1 ** 14 * D2 ** 4 / 2092278988800)') for it in items), 'E-18th item missing'  # E 18th FIFTH time
assert any(it.startswith('Eccccccccccccccccc0 * (D1 ** 16 * D6 / 20922789888000') for it in items), 'E-17th item missing'  # E 17th SIXTH time (7 multisets, first-term pin)
assert any(it.startswith('Ec0 * D22') for it in items), 'E-prime item missing'
assert any(it.startswith('Jcccccccccccccccccc0 * (D1 ** 17 * D6 / 355687428096000') for it in items), 'J-18th item missing'  # J 18th SIXTH time (TRUE TOP consumed again, 7 multisets)
assert any(it.startswith('Jc0 * D23') for it in items), 'J-prime item missing'
assert any(it.startswith('Zccccccccccccccccc0 * (D1 ** 16 * D8 / 20922789888000') for it in items), 'Z-17th item missing'  # Z true-top column
assert any(it.startswith('Ycccccccccccccccc0 * (D1 ** 15 * D10 / 1307674368000') for it in items), 'Y-16th item missing'  # Y true-top column
assert any(it.startswith('Xccccccccccccccc0 * (D1 ** 14 * D12 / 87178291200') for it in items), 'X-15th item missing'  # X true-top column
assert any(it.startswith('Wcccccccccccccc0 * (D1 ** 13 * D14 / 6227020800') for it in items), 'W-14th item missing'  # W true-top column
assert any(it.startswith('Vccccccccccccc0') for it in items), 'V-13th item missing'
assert any(it.startswith('Ucccccccccccc0') for it in items), 'U-12th item missing'
assert any(it.startswith('Tccccccccccc0') for it in items), 'T-11th item missing'
# ---- Unicode D-form (published rendering) ----
dform = ns['gen_dform_unicode'](41)
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2084\u2080', lines[0]

SUB = ns['SUB']
SUP = ns['SUP']
RSUB = {v: k for k, v in SUB.items()}
RSUP = {v: k for k, v in SUP.items()}
DISP2PR = {'\u2032': 1, '\u2033': 2, '\u2034': 3, '\u2057': 4}

# ---- Unicode -> ASCII inversion (independent parse of the display) ----
def parse_const(tok):
    # letters = leading [A-Z]+ (1 or 2 chars); then primes or ^(n)
    m = re.match(r'^([A-Z]+)', tok)
    letters = m.group(1)
    rest = tok[len(letters):]
    if not rest:
        return letters + '0'
    if rest[0] == '\u207d':
        r = int(''.join(RSUP[c] for c in rest[1:rest.index('\u207e')]))
    else:
        r = sum(DISP2PR[c] for c in rest)
    return letters + 'c' * r + '0'

def read_sub(s, i):
    out = ''
    while i < len(s) and s[i] in RSUB:
        out += RSUB[s[i]]
        i += 1
    return out, i

def read_sup(s, i):
    out = ''
    while i < len(s) and s[i] in RSUP:
        out += RSUP[s[i]]
        i += 1
    return out, i

def dprod_ascii(s, i):
    """parse one product of d-factors starting at i; return (ascii, i)."""
    factors = []
    while i < len(s) and s[i] == 'd':
        i += 1
        subn_, i = read_sub(s, i)
        supn, i = read_sup(s, i)
        if supn:
            factors.append(f'D{subn_} ** {supn}')
        else:
            factors.append(f'D{subn_}')
    asc = ' * '.join(factors)
    if i < len(s) and s[i] == '/':
        i += 1
        den = ''
        while i < len(s) and s[i].isdigit():
            den += s[i]
            i += 1
        asc += ' / ' + den
    return asc, i

def invert_line(line):
    line = line.lstrip('+')
    # const = letters (+ primes / ^(n)), then d-expr, '(' group, or end
    m = re.match(r'^([A-Z]+)', line)
    assert m, line
    j = len(m.group(1))
    letters = m.group(1)
    if j < len(line) and line[j] == '\u207d':
        k = line.index('\u207e', j)
        cn = letters + 'c' * int(''.join(RSUP[c] for c in line[j + 1:k])) + '0'
        i = k + 1
    else:
        r = 0
        while j < len(line) and line[j] in DISP2PR:
            r += DISP2PR[line[j]]
            j += 1
        cn = letters + 'c' * r + '0'
        i = j
    if i >= len(line):
        return cn
    if line[i] == '(':
        inner = line[i + 1:line.rindex(')')]
        prods = []
        k = 0
        while k < len(inner):
            if inner[k] == '+':
                k += 1
                continue
            p, k = dprod_ascii(inner, k)
            prods.append(p)
        return f'{cn} * (' + ' + '.join(prods) + ')'
    assert line[i] == 'd', (line, i)
    asc, i2 = dprod_ascii(line, i)
    assert i2 == len(line), (line, i2)
    return f'{cn} * {asc}'

inverted_items = [invert_line(l) for l in lines[1:]]
# ---- token comparison ----
def tokenize(s):
    s = s.replace('(', ' ( ').replace(')', ' ) ')
    return s.split()

tok_src = tokenize(' '.join(items))
tok_inv = tokenize(' '.join(inverted_items))
n = len(tok_src)
match = tok_src == tok_inv
print(f'source tokens: {n}   inverted tokens: {len(tok_inv)}')
if match:
    print(f'TOKEN-SEQUENCE EXACT MATCH: {n} tokens')
else:
    for k in range(min(n, len(tok_inv))):
        if tok_src[k] != tok_inv[k]:
            print(f'first mismatch at {k}: {tok_src[k]!r} vs {tok_inv[k]!r}')
            break
    print('DBG-DFORM41:', 'PASS' if match else 'FAIL')
    raise SystemExit(1)

# spot-check the new n=41 display features survived the roundtrip
flat = ' '.join(inverted_items)
for feat, desc in [
    ('EUc0 * D1',
     "EU'(c0) first alive at d1 (the TWENTIETH two-char letter derivative WITH a prime, beyond ET')"),
    ('ETcc0 * (D1 ** 2 / 2)',
     "ET''(c0) first alive at d1^2/2 (the 17th two-char letter with a SECOND derivative, beyond ES'')"),
    ('ETc0 * D2',
     "ET'(c0) SECOND appearance with the multiset (2)"),
    ('ESccc0 * (D1 ** 3 / 6)',
     'ES 3rd derivative first alive (two-char letter with a THIRD derivative, beyond ER3rd)'),
    ('EScc0 * (D1 * D2)',
     "ES''(c0) SECOND appearance with the multiset (1,2)"),
    ('ESc0 * D3',
     "ES'(c0) THIRD appearance, multiset (3)"),
    ('ERcccc0 * (D1 ** 4 / 24)',
     'ER 4th derivative first alive (two-char letter with a FOURTH derivative, beyond EQ4th)'),
    ('ERccc0 * (D1 ** 2 * D2 / 2)',
     'ER 3rd derivative SECOND appearance with the multiset (1,1,2)'),
    ('ERcc0 * (D1 * D3 + D2 ** 2 / 2)',
     "ER''(c0) THIRD appearance with the multisets (1,3),(2,2)"),
    ('ERc0 * D4',
     "ER'(c0) FOURTH appearance, multiset (4)"),
    ('EQccccc0 * (D1 ** 5 / 120)',
     'EQ 5th derivative first alive (two-char letter with a FIFTH derivative, beyond EP5th)'),
    ('EQcccc0 * (D1 ** 3 * D2 / 6)',
     'EQ 4th derivative SECOND appearance with the multiset (1,1,1,2)'),
    ('EQccc0 * (D1 ** 2 * D3 / 2 + D1 * D2 ** 2 / 2)',
     'EQ 3rd derivative THIRD appearance with the multisets (1,1,3),(1,2,2)'),
    ('EQcc0 * (D1 * D4 + D2 * D3)',
     "EQ''(c0) FOURTH appearance with the multisets (1,4),(2,3)"),
    ('EQc0 * D5',
     "EQ'(c0) FIFTH appearance, multiset (5)"),
    ('EPcccccc0 * (D1 ** 6 / 720)',
     'EP 6th derivative first alive (two-char letter with a SIXTH derivative, beyond EO6th)'),
    ('EPccccc0 * (D1 ** 4 * D2 / 24)',
     'EP 5th derivative SECOND appearance with the multiset (1,1,1,1,2)'),
    ('EPcccc0 * (D1 ** 3 * D3 / 6 + D1 ** 2 * D2 ** 2 / 4)',
     'EP 4th derivative THIRD appearance with the multisets (1,1,1,3),(1,1,2,2)'),
    ('EPccc0 * (D1 ** 2 * D4 / 2 + D1 * D2 * D3 + D2 ** 3 / 6)',
     'EP 3rd derivative FOURTH appearance with the multisets (1,1,4),(1,2,3),(2,2,2)'),
    ('EPcc0 * (D1 * D5 + D2 * D4 + D3 ** 2 / 2)',
     "EP''(c0) FIFTH appearance with the multisets (1,5),(2,4),(3,3)"),
    ('EPc0 * D6',
     "EP'(c0) SIXTH appearance, multiset (6)"),
    ('EOccccccc0 * (D1 ** 7 / 5040)',
     'EO 7th derivative first alive (two-char letter with a SEVENTH derivative, beyond EN7th)'),
    ('EOcccccc0 * (D1 ** 5 * D2 / 120)',
     'EO 6th derivative SECOND appearance with the multiset (1^5,2)'),
    ('ENcccccccc0 * (D1 ** 8 / 40320)',
     'EN 8th derivative first alive (two-char letter with an EIGHTH derivative, beyond EM8th)'),
    ('ENccccccc0 * (D1 ** 6 * D2 / 720)',
     'EN 7th derivative SECOND appearance with the multiset (1^6,2)'),
    ('EMccccccccc0 * (D1 ** 9 / 362880)',
     'EM 9th derivative first alive (two-char letter with a NINTH derivative, beyond EL9th)'),
    ('EMcccccccc0 * (D1 ** 7 * D2 / 5040)',
     'EM 8th derivative SECOND appearance with the multiset (1^7,2)'),
    ('ELcccccccccc0 * (D1 ** 10 / 3628800)',
     'EL 10th derivative first alive (two-char letter with a TENTH derivative, beyond EK10th)'),
    ('ELccccccccc0 * (D1 ** 8 * D2 / 40320)',
     'EL 9th derivative SECOND appearance with the multiset (1^8,2)'),
    ('EKccccccccccc0 * (D1 ** 11 / 39916800)',
     'EK 11th derivative first alive (two-char letter with an ELEVENTH derivative, beyond EJ11th)'),
    ('EKcccccccccc0 * (D1 ** 9 * D2 / 362880)',
     'EK 10th derivative SECOND appearance with the multiset (1^9,2)'),
    ('EJcccccccccccc0 * (D1 ** 12 / 479001600)',
     'EJ 12th derivative first alive (two-char letter with a TWELFTH derivative, beyond EI12th)'),
    ('EJccccccccccc0 * (D1 ** 10 * D2 / 3628800)',
     'EJ 11th derivative SECOND appearance with the multiset (1^10,2)'),
    ('EIccccccccccccc0 * (D1 ** 13 / 6227020800)',
     'EI 13th derivative first alive (two-char letter with a THIRTEENTH derivative, beyond EH13th)'),
    ('EIcccccccccccc0 * (D1 ** 11 * D2 / 39916800)',
     'EI 12th derivative SECOND appearance with the multiset (1^11,2)'),
    ('EHcccccccccccccc0 * (D1 ** 14 / 87178291200)',
     'EH 14th derivative first alive (two-char letter with a FOURTEENTH derivative, beyond EG14th)'),
    ('EHccccccccccccc0 * (D1 ** 12 * D2 / 479001600)',
     'EH 13th derivative SECOND appearance with the multiset (1^12,2)'),
    ('EGccccccccccccccc0 * (D1 ** 15 / 1307674368000)',
     'EG 15th derivative first alive (two-char letter with a FIFTEENTH derivative, beyond EF15th)'),
    ('EGcccccccccccccc0 * (D1 ** 13 * D2 / 6227020800)',
     'EG 14th derivative SECOND appearance with the multiset (1^13,2)'),
    ('EFcccccccccccccccc0 * (D1 ** 16 / 20922789888000)',
     'EF 16th derivative first alive (the ELEVENTH two-char letter with a SIXTEENTH derivative)'),
    ('EFccccccccccccccc0 * (D1 ** 14 * D2 / 87178291200)',
     'EF 15th derivative SECOND appearance with the multiset (1^14,2)'),
    ('EEccccccccccccccccc0 * (D1 ** 17 / 355687428096000)',
     'EE 17th derivative first alive (the TENTH two-char letter with a SEVENTEENTH derivative)'),
    ('EEcccccccccccccccc0 * (D1 ** 15 * D2 / 1307674368000)',
     'EE 16th derivative SECOND appearance with the multiset (1^15,2)'),
    ('EDcccccccccccccccccc0 * (D1 ** 18 / 6402373705728000)',
     'ED 18th derivative first alive (the NINTH two-char letter with an EIGHTEENTH derivative)'),
    ('EDccccccccccccccccc0 * (D1 ** 16 * D2 / 20922789888000)',
     'ED 17th derivative SECOND appearance with the multiset (1^16,2)'),
    ('ECccccccccccccccccccc0 * (D1 ** 19 / 121645100408832000)',
     'EC 19th derivative first alive (the EIGHTH two-char letter with a NINETEENTH derivative)'),
    ('ECcccccccccccccccccc0 * (D1 ** 17 * D2 / 355687428096000)',
     'EC 18th derivative SECOND appearance with the multiset (1^17,2)'),
    ('EBcccccccccccccccccccc0 * (D1 ** 20 / 2432902008176640000)',
     'EB 20th derivative FIRST ALIVE (superscript-paren display, denominator 20!; the SECOND two-char letter with a TWENTIETH derivative, extending the record chain EC12th -> ... -> EA20th -> EB20th to an ELEVENTH column; NOT a 2p point -- the EB TRUE TOP EB21st is first alive at n=42=2p)'),
    ('EBccccccccccccccccccc0 * (D1 ** 18 * D2 / 6402373705728000)',
     'EB 19th derivative SECOND appearance with the multiset (1^18,2)'),
    ('EAcccccccccccccccccccc0 * (D1 ** 19 * D2 / 121645100408832000)',
     'EA 20th derivative SECOND appearance with the multiset (1^19,2) -- the ELEVENTH NON-first-alive consumption of a TRUE TOP letter (the EA TRUE TOP first alive at n=40=2p, re-consumed one order up)'),
    ('EAccccccccccccccccccc0 * (D1 ** 18 * D3 / 6402373705728000 + D1 ** 17 * D2 ** 2 / 711374856192000)',
     'EA 19th derivative THIRD appearance with the multiset (1^18,3)'),
    ('Eccccccccccccccccccc0 * (D1 ** 18 * D4 / 6402373705728000',
     'E 19th derivative FOURTH appearance with the multiset (1^18,4) -- the TENTH NON-first-alive consumption of a TRUE TOP letter (the E TRUE TOP, deg 19, first alive at n=38=2p, consumed again); E20th does NOT exist, the 2p rule exact'),
    ('D1 ** 17 * D2 * D3 / 355687428096000',
     'E 19th derivative SECOND multiset (1^17,2,3)'),
    ('D1 ** 16 * D2 ** 3 / 125536739328000',
     'E 19th derivative THIRD multiset (1^16,2^3)'),
    ('Ecccccccccccccccccc0 * (D1 ** 17 * D5 / 355687428096000',
     'E 18th derivative FIFTH appearance with the multiset (1^17,5)'),
    ('D1 ** 16 * D2 * D4 / 20922789888000',
     'E 18th derivative SECOND multiset (1^16,2,4)'),
    ('D1 ** 16 * D3 ** 2 / 41845579776000',
     'E 18th derivative THIRD multiset (1^16,3,3)'),
    ('Eccccccccccccccccc0 * (D1 ** 16 * D6 / 20922789888000',
     'E 17th derivative SIXTH appearance with the multiset (1^12,2^5)'),
    ('D1 ** 15 * D2 * D5 / 1307674368000',
     'E 17th derivative SECOND multiset (1^13,2^3,3)'),
    ('Jcccccccccccccccccc0 * (D1 ** 17 * D6 / 355687428096000',
     'J 18th derivative SIXTH appearance with the multiset (1^17,6) -- a non-first-alive consumption of the J TRUE TOP (first alive at n=36=2p)'),
    ('D1 ** 16 * D2 * D5 / 20922789888000',
     'J 18th derivative SECOND multiset (1^16,2,5)'),
    ('Zccccccccccccccccc0 * (D1 ** 16 * D8 / 20922789888000',
     'Z 17th derivative EIGHTH appearance with the multiset (1^16,8)'),
    ('Ycccccccccccccccc0 * (D1 ** 15 * D10 / 1307674368000',
     'Y 16th derivative TENTH appearance with the multiset (1^15,10)'),
    ('Xccccccccccccccc0 * (D1 ** 14 * D12 / 87178291200',
     'X 15th derivative TWELFTH appearance with the multiset (1^14,12)'),
    ('Wcccccccccccccc0 * (D1 ** 13 * D14 / 6227020800',
     'W 14th derivative FOURTEENTH appearance with the multiset (1^13,14)'),
    ('Ucccccccccccc0',
     'U 12th derivative (EIGHTEENTH appearance, 285 multisets -- the machine is authoritative; TRUE TOP of U first alive at n=24=2p)'),
    ('Tccccccccccc0',
     'T 11th derivative (TWENTIETH appearance, 445 multisets; TRUE top of T, first alive at n=22=2p)'),
    ('EV0',
     'EV(c0) bare two-char letter (position 41, two-char naming 22nd application -- EA..EV)'),
    ('D1 ** 20',
     'd1^20 exponent-20 multiset (the EB20th first-alive term)'),
    ('D39',
     'D-index 39 (d39 = -e40, deepest d in the n=41 equation)'),
    ('2432902008176640000',
     'denominator 20! (the EB20th first-alive term)'),
]:
    ok = feat in flat
    print(f'  feature {feat!r:28s} ({desc}): {"OK" if ok else "MISSING"}')
    match = match and ok

# ---- programmatic multiset-count wall (top letters, machine counts) ----
def item_of(prefix):
    for it in inverted_items:
        if it.startswith(prefix):
            return it
    return None

def nprod(item):
    if '(' not in item:
        return 1
    inner = item[item.index('(') + 1:item.rindex(')')]
    return inner.count('+') + 1

for prefix, cnt, desc in [
    ('Zccccccccccccccccc0', 15, 'Z17th EIGHTH appearance'),
    ('Ycccccccccccccccc0', 30, 'Y16th TENTH appearance'),
    ('Xccccccccccccccc0', 56, 'X15th TWELFTH appearance'),
    ('Wcccccccccccccc0', 101, 'W14th FOURTEENTH appearance'),
    ('Vccccccccccccc0', 174, 'V13th SIXTEENTH appearance'),
    ('Ucccccccccccc0', 285, 'U12th EIGHTEENTH appearance'),
    ('Tccccccccccc0', 445, 'T11th TWENTIETH appearance'),
    ('Scccccccccc0', 653, 'S10th TWENTY-SECOND appearance'),
    ('Rccccccccc0', 887, 'R9th TWENTY-FOURTH appearance'),
    ('Qcccccccc0', 1090, 'Q8th TWENTY-SIXTH appearance'),
    ('Pccccccc0', 1175, 'P7th TWENTY-EIGHTH appearance'),
    ('Ncccccc0', 1057, 'N6th THIRTIETH appearance'),
    ('Jcccccccccccccccccc0', 7, 'J18th SIXTH appearance'),
    ('Eccccccccccccccccccc0', 3, 'E19th FOURTH appearance'),
    ('Ecccccccccccccccccc0', 5, 'E18th FIFTH appearance'),
    ('Eccccccccccccccccc0', 7, 'E17th SIXTH appearance'),
    ('EAcccccccccccccccccccc0', 1, 'EA20th SECOND appearance'),
    ('EBcccccccccccccccccccc0', 1, 'EB20th FIRST appearance'),
]:
    it = item_of(prefix)
    got = nprod(it) if it else -1
    ok = got == cnt
    print(f'  multiset count {prefix}: {got} (expect {cnt}, {desc}):'
          f' {"OK" if ok else "FAIL"}')
    match = match and ok

if reg40_ok is False:
    print('DBG-DFORM41: FAIL (n=40 regression MISMATCH)')
    raise SystemExit(1)
print('DBG-DFORM41:', 'PASS' if match else 'FAIL')
if not match:
    raise SystemExit(1)

outpath = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'dform-e41-final.txt')
open(outpath, 'w', encoding='utf-8').write(dform + '\n')
print('dform-e41-final.txt written,', len(lines), 'lines')
