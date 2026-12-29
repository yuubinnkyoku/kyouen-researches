#!/usr/bin/env python3
"""Identity + signature saturation for the J (six-pile) closed form.

Identity (engine semantics, pin 447f639d), at every (w,n,y) with R=y+w>=1:
  J_pred(w,n,y) == mex( {J_pred(w-1,n-1,y)} [n>=2]
                        u {I_pred(w-2,n,y+1)}
                        u {1 ^ J_pred(w,n,y-1)} [y>=1] )
where I_pred is the K3738 five-pile closed form (proved). The onepile
child of (n,1,1,1,1,1) after removing a 1-pile is (n,1,1,1,1) at (R-1, z+1),
i.e. I_{w-2}(n, y+1).
Base: R=0 -> J_pred == 0 (checked separately).
"""
from jmap import J_pred, J_path
from imap import I_pred, I_path


def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g


def check_window(NHI, WLO, WHI, YHI):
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
                if R == 0:
                    total += 1
                    if J_pred(w, n, y) != 0:
                        bad += 1
                        examples.append(("BASE", w, n, y, J_pred(w, n, y)))
                    continue
                total += 1
                pv, ppath = J_path(w, n, y)
                opts = set()
                spath = None
                if n >= 2:
                    sv, spath = J_path(w - 1, n - 1, y)
                    opts.add(sv)
                iv, ipath = I_path(w - 2, n, y + 1)
                opts.add(iv)
                zpath = None
                if y >= 1:
                    zv, zpath = J_path(w, n, y - 1)
                    opts.add(1 ^ zv)
                sig = (ppath, spath, ipath, zpath, n % 2, w % 2, y % 2)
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
    (22, -8, 38, 60),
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
