#!/usr/bin/env python3
"""Identity + signature saturation for the X (eighteen-pile) closed form.

Identity (engine semantics, pin 447f639d), at every (w,n,y) with R=y+w>=1:
  X_pred(w,n,y) == mex( {X_pred(w-1,n-1,y)} [n>=2]
                        u {W_pred(w-2,n,y+1)}
                        u {1 ^ X_pred(w,n,y-1)} [y>=1] )
where W_pred is the K3752 seventeen-pile closed form (proved). The onepile
child of (n,1^17) after removing a 1-pile is (n,1^16) at (R-1, z+1),
i.e. W_{w-2}(n, y+1).
Base: R=0 -> X_pred == 0 (checked separately).
"""
from Xmap import X_pred, X_path
from Wmap import W_pred, W_path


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
                total += 1
                if R == 0:
                    if X_pred(w, n, y) != 0:
                        bad += 1
                        examples.append(("BASE", w, n, y, X_pred(w, n, y)))
                    continue
                pv = X_pred(w, n, y)
                opts = set()
                ppath = spath = zpath = None
                if n >= 2:
                    cv, ppath = X_path(w - 1, n - 1, y)
                    opts.add(cv)
                sv, spath = W_path(w - 2, n, y + 1)
                opts.add(sv)
                if y >= 1:
                    zv, zpath = X_path(w, n, y - 1)
                    opts.add(1 ^ zv)
                sig = (ppath, spath, zpath, n % 2, w % 2, y % 2)
                sigset.add(sig)
                mv = mex(opts)
                if pv != mv:
                    bad += 1
                    if len(examples) < 12:
                        examples.append((w, n, y, pv, mv, opts))
    return total, bad, sigset, examples


if __name__ == "__main__":
    windows = [
        (10, -4, 36, 20),
        (14, -6, 42, 32),
        (18, -8, 48, 44),
        (22, -8, 78, 60),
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
        prev_sigs = sigs if prev_sigs is None else prev_sigs | sigs

    print(f"TOTAL BAD = {all_bad}")
    print(f"GRAND signature count = {len(prev_sigs)}")
