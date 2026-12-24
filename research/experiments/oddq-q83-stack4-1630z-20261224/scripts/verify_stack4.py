"""verify_stack4: lite4/fast3 stack equivalence vs the published 1550z stack.

V1 (field): GF4Lite4 packed log/alog element-wise identical to GF4Lite3
    (full range, q in {7, 11, 13, 19}; index 0 of log is the audited
    exception: lite3 stores -1, lite4 stores the 26-bit all-ones pattern
    2^26-1, never read by any access path). gen/f identical; lazy
    frob1/frob2 element-wise identical, full range; mul/inv/_pow on a
    random sample. Singleton identity: GF4Lite4(q) is GF4Lite4(q).
V2 (geometry): build_geometry_fast3 deep-equals itself when built over
    the lite4 singleton field vs the lite3 field at q in {7, 11, 13}:
    point_list, point_reps, point_orbit, sig_point, line_list (same
    lists in the same order), point_lines, line_orbit, sig_line.
V3 (pipeline): full extract (cprime_data.extract + cprime_core.analyze)
    run in subprocesses with the PUBLISHED stack (extract_q71.py:
    lite3+fast3+lowmem, no singleton, no pack) and the NEW stack
    (extract_q83.py: lite4 singleton+pack, fast3+lowmem) at
    q in {11, 13, 19}; cprime_data_q{q}.json must be deep-equal except
    the 'time' key, cprime_core_q{q}.json except extract_time_s /
    peak_rss_mb.

Run from the working root:  python3 scripts/verify_stack4.py
"""
import sys, os, json, random, subprocess

sys.path.insert(0, 'scripts')
results = {}


def check(name, ok, detail=""):
    results[name] = ok
    print(f"{name}: {'PASS' if ok else 'FAIL'} {detail}", flush=True)


# ---------------- V1: field ----------------
from gf4_lite3 import GF4Lite3
from gf4_lite4 import GF4Lite4

# singleton identity
GF4Lite4.reset()
a = GF4Lite4(7)
b = GF4Lite4(7)
check("V1_singleton_identity", a is b)
GF4Lite4.reset()
del a, b

v1 = True
for q in (7, 11, 13, 19):
    F3 = GF4Lite3(q)
    F4 = GF4Lite4(q)
    n = F3.n
    ok = (F3.gen == F4.gen and F3.f == F4.f)
    if ok:
        log3 = F3.log.tolist()
        log4 = F4.log.tolist()
        # index 0: lite3 -1 (sentinel, never read) vs lite4 2^26-1
        ok = (log3[0] == -1 and log4[0] == (1 << 26) - 1 and
              log3[1:] == log4[1:])
        ok = ok and F3.alog.tolist() == F4.alog.tolist()
    if ok:
        bad = 0
        for x in range(n):
            if F3.frob1[x] != F4.frob1[x] or F3.frob2[x] != F4.frob2[x]:
                bad += 1
        ok = bad == 0
    if ok:
        rnd = random.Random(1234 + q)
        for _ in range(200):
            aa = rnd.randrange(1, n); bb = rnd.randrange(1, n)
            ee = rnd.randrange(0, 4 * n)
            if (F3.mul(aa, bb) != F4.mul(aa, bb) or
                    F3.inv(aa) != F4.inv(aa) or
                    F3._pow(aa, ee) != F4._pow(aa, ee)):
                ok = False
                break
    v1 = v1 and ok
    print(f"  V1 q={q}: {'ok' if ok else 'MISMATCH'}", flush=True)
    del F3
    GF4Lite4.reset()
check("V1_field_lite4", v1)

# ---------------- V2: geometry ----------------
import oddq_norm_model as ONM
from gf4_lite3 import install_lite3
from gf4_lite4 import install_lite4
import build_geometry_fast3

v2 = True
for q in (7, 11, 13):
    install_lite3()
    G3 = build_geometry_fast3.build_geometry_fast3(q, verbose=False)
    install_lite4()
    G4 = build_geometry_fast3.build_geometry_fast3(q, verbose=False)
    ok = (G3['P'] == G4['P'] and G3['L'] == G4['L'] and
          G3['point_list'] == G4['point_list'] and
          G3['point_reps'] == G4['point_reps'] and
          G3['point_orbit'] == G4['point_orbit'] and
          G3['sig_point'] == G4['sig_point'] and
          G3['line_orbit'] == G4['line_orbit'] and
          G3['sig_line'] == G4['sig_line'])
    if ok:
        for li in range(G3['L']):
            if G3['line_list'][li] != G4['line_list'][li]:
                ok = False; break
    if ok:
        for p in range(G3['P']):
            if G3['point_lines'][p] != G4['point_lines'][p]:
                ok = False; break
    if ok:
        # singleton really engaged in the lite4 build: extract's F0 and
        # build's F are one object
        ok = (G4['M']['F'] is GF4Lite4._instances.get(q))
    v2 = v2 and ok
    print(f"  V2 q={q}: {'ok' if ok else 'MISMATCH'}", flush=True)
    del G3, G4
    GF4Lite4.reset()
check("V2_geometry_lite4", v2)

# ---------------- V3: full pipeline (subprocesses) ----------------
for d in ('run_old', 'run_new'):
    os.makedirs(d, exist_ok=True)
    lp = os.path.join(d, 'scripts')
    if os.path.islink(lp):
        os.remove(lp)
    os.symlink(os.path.abspath('scripts'), lp)
    od = os.path.join(d, 'outputs')
    os.makedirs(od, exist_ok=True)
    for f in os.listdir(od):
        os.remove(os.path.join(od, f))

r_old = subprocess.run([sys.executable, 'scripts/extract_q71.py', '11', '13', '19'],
                        cwd='run_old', capture_output=True, text=True, timeout=1800)
print(r_old.stdout[-1500:], flush=True)
print("OLD rc:", r_old.returncode, flush=True)
r_new = subprocess.run([sys.executable, 'scripts/extract_q83.py', '11', '13', '19'],
                       cwd='run_new', capture_output=True, text=True, timeout=1800)
print(r_new.stdout[-1500:], flush=True)
print("NEW rc:", r_new.returncode, flush=True)

v3 = (r_old.returncode == 0 and r_new.returncode == 0)
if v3:
    for q in (11, 13, 19):
        with open(f'run_old/outputs/cprime_data_q{q}.json') as f:
            d_old = json.load(f)
        with open(f'run_new/outputs/cprime_data_q{q}.json') as f:
            d_new = json.load(f)
        d_old.pop('time', None); d_new.pop('time', None)
        ok = d_old == d_new
        with open(f'run_old/outputs/cprime_core_q{q}.json') as f:
            c_old = json.load(f)
        with open(f'run_new/outputs/cprime_core_q{q}.json') as f:
            c_new = json.load(f)
        for k in ('extract_time_s', 'peak_rss_mb'):
            c_old.pop(k, None); c_new.pop(k, None)
        ok = ok and c_old == c_new
        v3 = v3 and ok
        print(f"  V3 q={q}: {'ok' if ok else 'MISMATCH'}", flush=True)
check("V3_pipeline_extract", v3)

_out = os.path.join('outputs' if os.path.isdir('outputs') else '.',
                   'verify_stack4.json')
json.dump(results, open(_out, 'w'), indent=1)
print("ALL PASS" if all(results.values()) else "SOME FAIL", flush=True)
