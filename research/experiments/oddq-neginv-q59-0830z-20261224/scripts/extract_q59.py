"""q >= 59 E_q extraction with the full low-memory stack (0830z fastlane).

The 0630z extract_lowmem.py (GF4Lite only) peaked at 817 MB at q = 53;
scaling to q = 59 (n = 12,117,361, P = L = 208,920) exceeds the ~1.09 GB
memcg on all three of: boxed-int log/alog construction lists (~440 MB
transient), frozenset line_set (~230 MB), and the duplicate pt2lines map
in structure() (~112 MB). This driver installs all three fixes BEFORE
importing the pipeline modules, then runs the UNCHANGED 0400z pipeline:

    cprime_data.extract(q)          (identical code path and output,
                                     verified by check_q59prep.py C2)
    cprime_core.analyze(D)          (det E, det C, dim ker B, ...)

Stack (each layer verified element-wise / deep-equal at small q):
  1. gf4_lite2.install_lite2()      -- GF4Lite2: log/alog built directly
                                       as array('i') (no boxed-int lists)
  2. oddq_norm_model_fast.build_geometry_fast
        := build_geometry_fast2.build_geometry_fast2
                                     -- tuple-keyed line_set, freed early
  3. oddq_census_q19.structure
        := oddq_census_lowmem.structure
                                     -- pt2lines := G['point_lines']

Outputs (0400z format):
    outputs/cprime_data_q{q}.json
    outputs/cprime_core_q{q}.json

Usage: python3 scripts/extract_q59.py 59 [61 ...]
"""
import sys, json, time, threading
sys.path.insert(0, 'scripts')
import oddq_norm_model as ONM
from gf4_lite2 import install_lite2
install_lite2()                     # (1) before any GF4-binding import
import oddq_norm_model_fast
import build_geometry_fast2
oddq_norm_model_fast.build_geometry_fast = build_geometry_fast2.build_geometry_fast2
import oddq_census_q19
import oddq_census_lowmem
oddq_census_q19.structure = oddq_census_lowmem.structure  # (3)
import cprime_data                  # binds lite2 field, fast2 geometry,
                                    # lowmem structure
from cprime_core import analyze as core_analyze


def rss_mb():
    try:
        with open('/proc/self/status') as f:
            for line in f:
                if line.startswith('VmRSS'):
                    return int(line.split()[1]) / 1024.0
    except Exception:
        pass
    return -1.0


_peak = [0.0]
_stop = [False]


def _monitor():
    last = -1
    while not _stop[0]:
        r = rss_mb()
        if r > _peak[0]:
            _peak[0] = r
        if r - last >= 50 or r < last - 50:
            print(f"  [mon] rss={r:.0f}MB peak={_peak[0]:.0f}MB "
                  f"({time.strftime('%H:%M:%S')})", flush=True)
            last = r
        time.sleep(2)


def main():
    qs = [int(x) for x in sys.argv[1:]] or [59]
    th = threading.Thread(target=_monitor, daemon=True)
    th.start()
    for q in qs:
        t0 = time.time()
        print(f"[{time.strftime('%H:%M:%S')}] q={q}: start extract "
              f"(rss={rss_mb():.0f}MB)", flush=True)
        D = cprime_data.extract(q, verbose=True)
        print(f"[{time.strftime('%H:%M:%S')}] q={q}: extract done "
              f"({time.time()-t0:.0f}s, rss={rss_mb():.0f}MB, "
              f"peak={_peak[0]:.0f}MB)", flush=True)
        with open(f'outputs/cprime_data_q{q}.json', 'w') as f:
            json.dump(D, f)
        r = core_analyze(D)
        r['extract_time_s'] = round(time.time() - t0, 1)
        r['peak_rss_mb'] = round(_peak[0])
        print(f"q={q}: detE={r['detE']} detC={r['detC']} v2={r['v2_detC']} "
              f"dimkerB={r['dim_ker_B']} CR2={r['CR2_det_ratio_2pow']} "
              f"CR3={r['CR3_dimker_eq_v2detC']} CR4={r['CR4_odd_parts_match']} "
              f"fac={r['factorization_detC']}", flush=True)
        with open(f'outputs/cprime_core_q{q}.json', 'w') as f:
            json.dump(r, f, indent=1)
        # NOTE: the q_zerosum_partitions.py full enumeration
        # (combinations(h, h/3) ~ 30M at h=30) is infeasible at q=59;
        # if dim ker B = 2 the canonical partition is recoverable
        # offline from ker_supports_P (see notes).
    _stop[0] = True
    print("ALL DONE", flush=True)


if __name__ == '__main__':
    main()
