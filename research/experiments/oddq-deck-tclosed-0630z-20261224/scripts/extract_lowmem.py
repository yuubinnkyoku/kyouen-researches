"""q >= 47 E_q extraction with the low-memory GF4Lite field (0630z kit).

The 0400z kit could not extract E_q for q = 47, 53 (memcg OOM at
~1.03 GB RSS with the original list-based GF4 tables). This driver
installs GF4Lite (array tables, ~8x smaller) before importing the
model/census/extraction modules and then runs the UNCHANGED 0400z
pipeline:

    cprime_data.extract(q)          (byte-identical code path)
    cprime_core.analyze(D)         (det E, det C, dim ker B, ...)

with an RSS monitor thread recording the peak. Outputs:
    outputs/cprime_data_q{q}.json   (the extraction dict, 0400z format)
    outputs/cprime_core_q{q}.json   (the core analysis, 0400z format)

Usage: python3 scripts/extract_lowmem.py 47 [53 ...]
"""
import sys, json, time, threading
sys.path.insert(0, 'scripts')
import oddq_norm_model as ONM
from gf4_lite import install_lite
install_lite()   # must precede the cprime/census imports
import cprime_data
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
    while not _stop[0]:
        r = rss_mb()
        if r > _peak[0]:
            _peak[0] = r
        time.sleep(2)


def main():
    qs = [int(x) for x in sys.argv[1:]] or [47]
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
    _stop[0] = True
    print("ALL DONE", flush=True)


if __name__ == '__main__':
    main()
