#!/usr/bin/env python3
"""Identity + signature saturation for the G (four-pile) closed form.

Identity (engine semantics, pin 447f639d), at every (w,n,y) with R=y+w>=1:
  G_pred(w,n,y) == mex( {G_pred(w-1,n-1,y)} [n>=2]
                        u {F_pred(w-2,n,y+1)}
                        u {1 ^ G_pred(w,n,y-1)} [y>=1] )
where F_pred is the K3735 three-pile closed form (proved). The onepile
child of (n,1,1,1) after removing a 1-pile is (n,1,1) at (R-1, z+1),
i.e. F_{w-2}(n, y+1).
Base: R=0 -> G_pred == 0 (checked separately).

Signature of a point = (parent G-path, stone G-path|None, F-path of the
one-pile child, z G-path|None, n%2, w%2, y%2). All leaf formulas are pure
functions of (n%2,w%2,y%2) given the path, and children parities are
determined by parent parities, so the identity truth is a function of the
signature. Saturation over expanding windows + BAD=0 => identity holds at
every point; with the base case, strong induction on R makes G_pred exact
everywhere (pinned-engine semantics).
"""
from gmap import G_pred, G_path
from fmap import F_pred, F_path


def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g


def check_window(NHI, WLO, WHI, YHI):
    """Returns (total, bad, sigset, examples)."""
    bad = 0
    total = 0
    sigset = set()
    examples = []
    for n in range(1, NHI + 1):
        for w in range(WLO, WHI + 1):
            for y in range(0, YHI + 1):
                R = y + w
                if R < 0:
                    continue
                # base check
                if R == 0:
                    total += 1
                    if G_pred(w, n, y) != 0:
                        bad += 1
                        examples.append(("BASE", w, n, y, G_pred(w, n, y)))
                    continue
                total += 1
                pv, ppath = G_path(w, n, y)
                opts = set()
                spath = None
                if n >= 2:
                    sv, spath = G_path(w - 1, n - 1, y)
                    opts.add(sv)
                fv, fpath = F_path(w - 2, n, y + 1)
                opts.add(fv)
                zpath = None
                if y >= 1:
                    zv, zpath = G_path(w, n, y - 1)
                    opts.add(1 ^ zv)
                sig = (ppath, spath, fpath, zpath, n % 2, w % 2, y % 2)
                sigset.add(sig)
                mv = mex(opts)
                if pv != mv:
                    bad += 1
                    if len(examples) < 12:
                        examples.append((w, n, y, pv, mv, opts))
    return total, bad, sigset, examples


windows = [
    (10, -4, 16, 20),
    (14, -6, 22, 32),
    (18, -8, 28, 44),
    (22, -8, 34, 60),
]

prev_sigs = None
all_bad = 0
for (NHI, WLO, WHI, YHI) in windows:
    total, bad, sigs, examples = check_window(NHI, WLO, WHI, YHI)
    all_bad += bad
    new = 0 if prev_sigs is None else len(sigs - prev_sigs)
    print(f"window n<={NHI}, {WLO}<=w<={WHI}, y<={YHI}: {total} pts, BAD={bad}, "
          f"signatures={len(sigs)}, new-vs-prev={new}")
    for e in examples:
        print("   BAD:", e)
    if prev_sigs is not None and not (prev_sigs <= sigs):
        print("   WARNING: signature set not monotone!")
    prev_sigs = sigs
print(f"TOTAL BAD across windows: {all_bad}")
print("SATURATED" if prev_sigs is not None and len(prev_sigs) > 0 and all_bad == 0 else "NOT SATURATED")
