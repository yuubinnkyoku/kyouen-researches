"""Pre-flight for the y=11 C1d incorporation (same procedure as y=10 part2).

Validates the transcribed published fixed-z slice anchors (A8u/A9u/A10u/
A15u/A16u/A17u, parametric (x,y,r) forms, extracted verbatim from the
published y=10 verifier verify_y10_universal.py into anchor_block_y10.txt)
against BOTH raw engines (H_ordered, H_canonical) on the y=11 rows, plus
cand11 agreement, over the box: z0 in {8,9,10,15,16,17}, x=11..45,
R=0..x+z0+30. Expected: 15,015 points, mismatch 0 (engines and cand11).

Run after publishing, from the experiment dir:
  python3 preflight_c1d.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from verify_y11_universal import H_ordered, H_canonical, cand11

anchor_src = Path(__file__).with_name('anchor_block_y10.txt').read_text()
ns = {}
exec(anchor_src, ns)
A8u, A9u, A10u = ns['A8u'], ns['A9u'], ns['A10u']
A15u, A16u, A17u = ns['A15u'], ns['A16u'], ns['A17u']

n = bad_eng = bad_cand = 0
first = None
for z0, fn in ((8, A8u), (9, A9u), (10, A10u), (15, A15u), (16, A16u), (17, A17u)):
    for x in range(11, 46):
        for R in range(0, x + z0 + 31):
            n += 1
            a = fn(x, 11, R)
            ho = H_ordered(R, (x, 11), z0)
            hc = H_canonical(R, (x, 11), z0)
            ca = cand11(z0, x, R)
            if a != ho or a != hc:
                bad_eng += 1
                if first is None:
                    first = ('engine', z0, x, R, a, ho, hc)
            if a != ca:
                bad_cand += 1
                if first is None:
                    first = ('cand', z0, x, R, a, ca)
print('points:', n)
print('engine mismatches:', bad_eng)
print('cand11 mismatches:', bad_cand)
print('first violation:', first)
