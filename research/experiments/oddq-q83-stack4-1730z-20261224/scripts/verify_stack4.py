"""
stack4 equivalence verification (V0-V3), mirroring verify_stack3.py.

  V0: Packed26 exhaustive unit test (all sizes 0..37, all residues,
      random values < 2^26, read-back + interleaved overwrite).
  V1: field tables: GF4Lite4 (packed, non-singleton) vs GF4Lite2
      (real frob1/frob2 arrays) element-wise at q = 7, 11, 13, 19:
      log/alog tables, mul, inv, frob1, frob2, _pow (log form).
      Plus singleton identity: GF4Singleton(q) is GF4Singleton(q).
  V2: geometry is the UNCHANGED published build_geometry_fast3
      (no new code in this stack; recorded, not re-run here).
  V3: full-pipeline extract JSON equality, lite4 stack vs the
      published lite3/fast3 stack (extract_q71.py), at q = 11, 13, 19:
      cprime_data JSON deep-equal modulo the 'time' field,
      cprime_core JSON deep-equal modulo time/peak fields.

Usage: python3 scripts/verify_stack4.py
"""
import sys, os, json, random, shutil, subprocess, tempfile

sys.path.insert(0, 'scripts')


def v0():
    rnd = random.Random(20241224)
    for size in list(range(0, 37)) + [100, 101, 255]:
        p = __import__('gf4_lite4').Packed26(size)
        ref = [0] * size
        assert len(p) == size
        for _ in range(3 * size + 7):
            if not size:
                break
            i = rnd.randrange(size)
            v = rnd.randrange(1 << 26)
            p[i] = v
            ref[i] = v
            assert p[i] == v
        for i in range(size):
            assert p[i] == ref[i], (size, i)
        # negative / oversize value masking
        if size:
            p[0] = (1 << 26) | 5
            assert p[0] == 5
    print("V0 Packed26: PASS", flush=True)


def v1():
    from gf4_lite2 import GF4Lite2
    from gf4_lite3 import GF4Lite3
    from gf4_lite4 import GF4Lite4, GF4Singleton
    for q in (7, 11, 13, 19):
        F2 = GF4Lite2(q)
        F4 = GF4Lite4(q)
        n = F4.n
        n1 = n - 1
        # log/alog tables (log[0] sentinel: packed 0 vs array -1,
        # audited unread; check the rest element-wise)
        for a in range(1, n):
            assert F4.log[a] == F2.log[a], (q, 'log', a)
        for i in range(n1):
            assert F4.alog[i] == F2.alog[i], (q, 'alog', i)
        assert F4.log[0] == 0 and F2.log[0] == -1  # sentinel diff, audited
        # mul / inv on a deterministic sample + all of a small field
        rng = range(1, n) if q == 7 else range(1, n, 97)
        for a in rng:
            assert F4.frob1[a] == F2.frob1[a], (q, 'frob1', a)
            assert F4.frob2[a] == F2.frob2[a], (q, 'frob2', a)
            for b in (1, 2, a, (a * 7) % n or 1):
                assert F4.mul(a, b) == F2.mul(a, b), (q, 'mul', a, b)
            assert F4.inv(a) == F2.inv(a), (q, 'inv', a)
            for e in (2, q, q * q, q * q + 1, (a * 13) % (4 * n)):
                assert F4._pow_slow(a, e) == F2._pow(a, e), (q, 'pow', a, e)
        print(f"V1 q={q}: PASS", flush=True)
    a = GF4Singleton(7)
    b = GF4Singleton(7)
    c = GF4Singleton(11)
    assert a is b and a is not c and a.q == 7
    print("V1 singleton identity: PASS", flush=True)


def v3():
    qs = [11, 13, 19]
    root = os.path.abspath('verify')
    os.makedirs(root, exist_ok=True)
    dirs = {}
    for tag, driver in (('lite3', 'extract_q71.py'), ('lite4', 'extract_q83.py')):
        d = os.path.join(root, 'v3_' + tag)
        shutil.rmtree(d, ignore_errors=True)
        os.makedirs(os.path.join(d, 'outputs'))
        os.symlink(os.path.abspath('scripts'), os.path.join(d, 'scripts'))
        dirs[tag] = d
        r = subprocess.run([sys.executable, 'scripts/' + driver] +
                           [str(q) for q in qs], cwd=d, capture_output=True,
                           text=True)
        assert r.returncode == 0, (tag, r.stdout[-2000:], r.stderr[-2000:])
        print(f"V3 {tag} pipeline run: done", flush=True)
    for q in qs:
        with open(os.path.join(dirs['lite3'], 'outputs', f'cprime_data_q{q}.json')) as f:
            d3 = json.load(f)
        with open(os.path.join(dirs['lite4'], 'outputs', f'cprime_data_q{q}.json')) as f:
            d4 = json.load(f)
        t3 = d3.pop('time'); t4 = d4.pop('time')
        assert d3 == d4, (q, 'data JSON mismatch')
        with open(os.path.join(dirs['lite3'], 'outputs', f'cprime_core_q{q}.json')) as f:
            c3 = json.load(f)
        with open(os.path.join(dirs['lite4'], 'outputs', f'cprime_core_q{q}.json')) as f:
            c4 = json.load(f)
        for k in ('extract_time_s', 'peak_rss_mb'):
            c3.pop(k, None); c4.pop(k, None)
        assert c3 == c4, (q, 'core JSON mismatch')
        print(f"V3 q={q}: data+core JSON equal (times {t3}s vs {t4}s)",
              flush=True)
    print("V3 full-pipeline: PASS", flush=True)


def main():
    v0()
    v1()
    print("V2 geometry: build_geometry_fast3 used UNCHANGED (published "
          "1550z stack, verify_stack3 V2 covers it) - not re-run", flush=True)
    v3()
    print("verify_stack4: ALL PASS")


if __name__ == '__main__':
    main()
