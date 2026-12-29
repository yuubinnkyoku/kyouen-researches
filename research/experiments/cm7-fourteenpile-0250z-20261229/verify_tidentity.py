#!/usr/bin/env python3
"""Identity + signature saturation for the T (fourteen-pile) closed form.

Identity (engine semantics, pin 447f639d), at every (w,n,y) with R=y+w>=1:
  T_pred(w,n,y) == mex( {T_pred(w-1,n-1,y)} [n>=2]
                        u {S_pred(w-2,n,y+1)}
                        u {1 ^ T_pred(w,n,y-1)} [y>=1] )
where S_pred is the K3746 thirteen-pile closed form (proved). The onepile
child of (n,1^13) after removing a 1-pile is (n,1^12) at (R-1, z+1),
i.e. S_{w-2}(n, y+1).
Base: R=0 -> T_pred == 0 (checked separately).
"""
from Tmap import T_pred, T_path
from Smap import S_pred, S_path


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
                    if T_pred(w, n, y) != 0:
                        bad += 1
                        examples.append(("BASE", w, n, y, T_pred(w, n, y)))
                    continue
                total += 1
                pv, ppath = T_path(w, n, y)
                opts = set()
                spath = None
                if n >= 2:
                    sv, spath = T_path(w - 1, n - 1, y)
                    opts.add(sv)
                pv2, ppath2 = S_path(w - 2, n, y + 1)
                opts.add(pv2)
                zpath = None
                if y >= 1:
                    zv, zpath = T_path(w, n, y - 1)
                    opts.add(1 ^ zv)
                sig = (ppath, spath, ppath2, zpath, n % 2, w % 2, y % 2)
                sigset.add(sig)
                mv = mex(opts)
                if pv != mv:
                    bad += 1
                    if len(examples) < 12:
                        examples.append((w, n, y, pv, mv, opts))
    return total, bad, sigset, examples


if __name__ == "__main__":
    windows = [
        (10, -4, 30, 20),
        (14, -6, 36, 32),
        (18, -8, 42, 44),
        (22, -8, 70, 60),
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
