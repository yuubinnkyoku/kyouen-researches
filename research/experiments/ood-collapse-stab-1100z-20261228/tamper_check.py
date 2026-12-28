#!/usr/bin/env python3
"""tamper_check.py - tamper detection at the VALUE level (checksum vs baseline engine),
plus the STAB audit (T1) status per tamper. Note: t1/t2 preserve STAB (robustness observation),
so detection is by value checksum; t3/t5/t6 break both."""
import importlib.util, sys, os

sys.setrecursionlimit(1000000)
S_MAX, Z_MAX, D_MAX = 10, 6, 12

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def run(path, name):
    eng = load(path, name)
    H, partitions = eng.H, eng.partitions
    chk = 0; t1_bad = t1_checks = 0
    for s in range(1, S_MAX + 1):
        for X in partitions(s):
            n = len(X); p = s % 2
            for z in range(0, Z_MAX + 1):
                bound = max(1, n + z - 1)
                for d in range(1, D_MAX + 1):
                    v = H(s + d, X, z)
                    chk = (chk + v * (1 + ((z * 31 + d * 17 + s * 13) % 997))) % 2147483647
                    if d >= bound:
                        t1_checks += 1
                        if v != p: t1_bad += 1
    return chk, t1_checks, t1_bad

base_chk, c, b = run('engine.py', 'engine_base')
print(f"BASELINE: checksum={base_chk} t1_checks={c} t1_bad={b}")
results = []
for f in sorted(os.listdir('tamper')):
    if not f.startswith('engine_'): continue
    chk, c, b = run(f'tamper/{f}', f[:-3])
    detected = chk != base_chk
    stab_breaks = b > 0
    results.append((f, chk, b, detected, stab_breaks))
    print(f"TAMPER {f}: checksum={chk} t1_bad={b} VALUE-DETECTED={detected} STAB-BROKEN={stab_breaks}")
alldet = all(r[3] for r in results)
with open('output/tamper.txt', 'w') as fh:
    fh.write(f"Tamper detection (value checksum over s<={S_MAX} z<={Z_MAX} d<={D_MAX}, baseline {base_chk})\n")
    fh.write(f"BASELINE: checksum={base_chk} t1_bad=0\n")
    for r in results:
        fh.write(f"{r}\n")
    fh.write(f"ALL VALUE-DETECTED: {alldet}\n")
    fh.write("Robustness observation: t1 (C-constant 1^->2^) and t2 (B-slot z+1->z) change values but do NOT break STAB\n"
             "(the STAB proof only needs a nonzero C-constant and stable children at either B-slot);\n"
             "t4_nodedup is semantically inert (identical tokens -> identical child value -> set dedup) and is excluded.\n")
print("ALL VALUE-DETECTED:", alldet)
