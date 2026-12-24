"""verify_stack3: lite3/fast3 stack equivalence vs the published 0830z stack.

V1 (field): GF4Lite3 log/alog identical to GF4Lite2; lazy frob1/frob2
    element-wise identical to the GF4Lite2 tables, full range,
    q in {7, 11, 13, 19}; mul/inv identical on a random sample.
V2 (geometry): build_geometry_fast3 deep-equals build_geometry_fast2 at
    q in {7, 11, 13}: point_list, point_reps, point_orbit, sig_point,
    line_list (same lists in the same order), point_lines, line_orbit,
    sig_line.
V3 (pipeline): full extract (cprime_data.extract + cprime_core.analyze)
    run in subprocesses with the OLD stack (extract_q59.py: lite2+fast2
    +lowmem) and the NEW stack (extract_q71.py: lite3+fast3+lowmem) at
    q in {11, 13, 19}; cprime_data_q{q}.json must be deep-equal except
    the 'time' key, cprime_core_q{q}.json except extract_time_s /
    peak_rss_mb.

Run from /home/user/work:  python3 verify/verify_stack3.py
"""
import sys, os, json, random, subprocess

sys.path.insert(0, 'scripts')
results = {}


def check(name, ok, detail=""):
    results[name] = ok
    print(f"{name}: {'PASS' if ok else 'FAIL'} {detail}", flush=True)


# ---------------- V1: field ----------------
from gf4_lite2 import GF4Lite2
from gf4_lite3 import GF4Lite3

v1 = True
for q in (7, 11, 13, 19):
    F2 = GF4Lite2(q)
    F3 = GF4Lite3(q)
    n = F2.n
    ok = (F2.log.tolist() == F3.log.tolist() and
          F2.alog.tolist() == F3.alog.tolist() and
          F2.gen == F3.gen and F2.f == F3.f)
    if ok:
        bad = 0
        for a in range(n):
            if F2.frob1[a] != F3.frob1[a] or F2.frob2[a] != F3.frob2[a]:
                bad += 1
        ok = bad == 0
    if ok:
        rnd = random.Random(1234 + q)
        for _ in range(200):
            a = rnd.randrange(1, n); b = rnd.randrange(1, n)
            if (F2.mul(a, b) != F3.mul(a, b) or F2.inv(a) != F3.inv(a) or
                    F2._pow(a, q * q + 1) != F3._pow(a, q * q + 1)):
                ok = False
                break
    v1 = v1 and ok
    print(f"  V1 q={q}: {'ok' if ok else 'MISMATCH'}", flush=True)
    del F2, F3
check("V1_field_lite3", v1)

# ---------------- V2: geometry ----------------
from gf4_lite3 import install_lite3
install_lite3()
import build_geometry_fast2
import build_geometry_fast3

v2 = True
for q in (7, 11, 13):
    G2 = build_geometry_fast2.build_geometry_fast2(q, verbose=False)
    G3 = build_geometry_fast3.build_geometry_fast3(q, verbose=False)
    ok = (G2['P'] == G3['P'] and G2['L'] == G3['L'] and
          G2['point_list'] == G3['point_list'] and
          G2['point_reps'] == G3['point_reps'] and
          G2['point_orbit'] == G3['point_orbit'] and
          G2['sig_point'] == G3['sig_point'] and
          G2['line_orbit'] == G3['line_orbit'] and
          G2['sig_line'] == G3['sig_line'])
    if ok:
        for li in range(G2['L']):
            if G2['line_list'][li] != G3['line_list'][li]:
                ok = False; break
    if ok:
        for p in range(G2['P']):
            if G2['point_lines'][p] != G3['point_lines'][p]:
                ok = False; break
    v2 = v2 and ok
    print(f"  V2 q={q}: {'ok' if ok else 'MISMATCH'}", flush=True)
    del G2, G3
check("V2_geometry_fast3", v2)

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

r_old = subprocess.run([sys.executable, 'scripts/extract_q59.py', '11', '13', '19'],
                        cwd='run_old', capture_output=True, text=True, timeout=1800)
print(r_old.stdout[-2000:], flush=True)
print("OLD rc:", r_old.returncode, flush=True)
r_new = subprocess.run([sys.executable, 'scripts/extract_q71.py', '11', '13', '19'],
                       cwd='run_new', capture_output=True, text=True, timeout=1800)
print(r_new.stdout[-2000:], flush=True)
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

_out = os.path.join('outputs' if os.path.isdir('outputs') else 'verify',
                   'verify_stack3.json')
json.dump(results, open(_out, 'w'), indent=1)
print("ALL PASS" if all(results.values()) else "SOME FAIL", flush=True)
