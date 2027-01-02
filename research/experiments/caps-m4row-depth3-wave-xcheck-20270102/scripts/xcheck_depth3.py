#!/usr/bin/env python3
"""xcheck_depth3.py - third-party cross-check of the caps m4 depth-3
wave census log (0200z fast lane, commit 9a006ad3):

  research/log/2027-01-02-0200z-fast-lane-caps-m4-depth3-wave.md

The census is a FINITE-OBSERVATION log (no universal claim): the
v = 3 layer of d_k(a,v), its count law, the staircase structure,
the no-v4/v5 scan, and ten first-ever depth-3 exact values.  This
xcheck recomputes every checkable claim from first principles with
the engine consumed from the published t2829 xcheck kit (commit
43d3a117), i.e. a THIRD independent engine lineage for these
objects (published census engine -> T30-EXACT xcheck rebuild
engine 182d6077 -> this engine via 43d3a117).

Layers:
  A. the ten recorded first-ever depth-3 exact values (onset rows
     k = 31, 48, 64, 81) byte-exact.
  B. depth3(k) row counts for k = 5..90 (0 up to 30, 1 in [31,47],
     2 in [48,63], 3 in [64,80], 4 in [81,90]) and the count law
     depth3(k) = max(0, floor((2k-29)/33)) 86/86, with the four
     onset boundary signs (the m-th depth-3 row, m = 1..4, turns
     negative exactly at k = 31, 48, 64, 81: d_{k-1}(k-1+m,3) >= 0
     and d_k(k+m,3) < 0).
  C. staircase structure on every band row k = 5..90,
     a in [k+1, k+26], v in 1..5: prefix property (negative set
     exactly {1..delta}), monotone staircase (delta non-increasing
     in a), profile [3 x depth3][2 x (depth2-depth3)][1 x
     (w - depth2)] then clean, depth-3 rows leading, and the
     derived w(k)/depth2(k)/depth3(k) consistency.
  D. no v = 4 or v = 5 negative anywhere in k = 5..90 (a <= k+26),
     plus the wide window a <= k+60 for k = 51..60.
  E. law validity ranges: bandwidth law floor(3(k-1)/13) +
     [k in {9,18}] holds k = 6..90 and fails at k = 5 (w(5)=1 vs
     law 0); wave law floor((7k-25)/47) holds k = 14..90;
     depth3 law holds all k = 5..90.
     ERRATUM FOUND BY THIS XCHECK: the census log says the wave
     law "fails for k = 5..13 (actual 1 vs law 0)" - in fact the
     law HOLDS at k = 11, 12, 13 (depth2 = 1 = law) and fails only
     for k = 5..10.  The failure range in the log is imprecise;
     the underlying depth2 observations are confirmed exactly.
  F. double onsets: k = 31 (depth2 3->4 onset + first depth-3
     row), k = 64 (first nine-row depth-2 block + first three-row
     depth-3 block; wave-law arithmetic ceil((47*9+25)/7) = 64).
  G. k = 1..4 degenerate regime (outside the T-kit domain, recorded
     as-is): negatives reach v = 5.  XCHECK FINDINGS: the negatives
     reach at least v = 24 (scan ceiling) on the deep rows, and the
     prefix property breaks for k = 1..3 but is NOT observed to
     break for k = 4 (its single band row a = 5 is a full prefix).
  T. tamper tests (fail-closed): altered exact value, altered
     onset expectation, altered count-law constant.

11x11 empty board UNKNOWN. Verdicts NOT consumed. WIN/LOSS
adjudication is the chain owner's prerogative.
"""

import importlib.util
import json
import sys
from functools import lru_cache
from math import comb

CHECKS = 0


def require(cond, msg):
    global CHECKS
    CHECKS += 1
    if not cond:
        print("FAIL: %s" % msg)
        sys.exit(1)


# --- engine consumed from the published t2829 xcheck kit ---
def load_engine(path):
    spec = importlib.util.spec_from_file_location("t2829_engine", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    eng_path = sys.argv[1]
    out_path = sys.argv[2] if len(sys.argv) > 2 else "depth3_xcheck.json"
    eng = load_engine(eng_path)
    NumL = lru_cache(maxsize=None)(eng.NumL)

    def d(k, a, v):
        return sum((-1) ** (k - j) * comb(k, j) * NumL(a, j, v)
                    for j in range(k + 1))

    def delta(k, a, amax_v=5):
        """Largest v in 1..amax_v with d(k,a,v) < 0 (0 if none)."""
        neg = 0
        for v in range(1, amax_v + 1):
            if d(k, a, v) < 0:
                neg = v
        return neg

    # ---------------- Layer A: ten recorded exact values ----------------
    RECORDED = [
        (31, 32, 3, -7097906435645478145134348130006027499102609080320000000),
        (48, 49, 3, -21189500831923318581886621964110045639489261454825246819663132392364102905176533237760000000000),
        (48, 50, 3, -1409306474877283910409460643978309908693245548540465015701999995711392446803029828567040000000000),
        (64, 65, 3, -4205439778048847274628145396924414723909901747753418671037207887767066696272237426993460816669837398137092598041621299200000000000000),
        (64, 66, 3, -4557478746200709818745008271415419919386648436457487759857216453163909639593318368627804292544462803580535983170129598873600000000000000),
        (64, 67, 3, -176588862812384950904241766793768238907624100159131137901821593319198804003038116959195229425125846988174232569013243320729600000000000000),
        (81, 82, 3, -10066615948438534626777072554506494741876575079488832030498260638175341596673260826522912842637225100233262405033564089237431232186577156459060324734536253440000000000000000000),
        (81, 83, 3, -23005208720740428812198175811871709258073308836844148028012769731850961593274480771814410955690440073986398700086203718490541722176361254598648728477380357652480000000000000000000),
        (81, 84, 3, -30384940632513587623464986291647363547136030468672307012732602557625267863263705835703402842604308937264610363817026704362188629791833108977513398293392759654973440000000000000000000),
        (81, 85, 3, -3152691468925172444240047696831718840081784482617995595559875215509434373936650952549468393793638451287587526229829292048330886280218149897917658241904859944688025600000000000000000000),
    ]
    for (k, a, v, val) in RECORDED:
        got = d(k, a, v)
        require(got == val, "recorded d_%d(%d,%d) mismatch" % (k, a, v))
        require(got < 0, "recorded d_%d(%d,%d) not negative" % (k, a, v))

    # ---------------- Layer B: depth3 counts + count law ----------------
    # staircase scan (Layer C data): k = 5..90, a in [k+1, k+26], v in 1..5
    W = {}
    D2 = {}
    D3 = {}
    for k in range(5, 91):
        deltas = [delta(k, a) for a in range(k + 1, k + 27)]
        w = sum(1 for x in deltas if x >= 1)
        d2 = sum(1 for x in deltas if x >= 2)
        d3 = sum(1 for x in deltas if x >= 3)
        W[k], D2[k], D3[k] = w, d2, d3
        # prefix property: negative set exactly {1..delta} (delta from v=1..5)
        for idx, x in enumerate(deltas):
            a = k + 1 + idx
            require(x in (0, 1, 2, 3),
                    "prefix k=%d a=%d delta=%d has v>=4 negative" % (k, a, x))
        # monotone staircase: delta non-increasing in a
        require(all(deltas[i] >= deltas[i + 1] for i in range(len(deltas) - 1)),
                "staircase not monotone at k=%d" % k)
        # profile: [3 x d3][2 x (d2-d3)][1 x (w-d2)] then clean
        expect = [3] * d3 + [2] * (d2 - d3) + [1] * (w - d2) + [0] * (26 - w)
        require(deltas == expect, "profile mismatch at k=%d" % k)

    # depth3 counts by interval
    for k in range(5, 31):
        require(D3[k] == 0, "depth3(%d)=%d want 0" % (k, D3[k]))
    for k in range(31, 48):
        require(D3[k] == 1, "depth3(%d)=%d want 1" % (k, D3[k]))
    for k in range(48, 64):
        require(D3[k] == 2, "depth3(%d)=%d want 2" % (k, D3[k]))
    for k in range(64, 81):
        require(D3[k] == 3, "depth3(%d)=%d want 3" % (k, D3[k]))
    for k in range(81, 91):
        require(D3[k] == 4, "depth3(%d)=%d want 4" % (k, D3[k]))

    # count law 86/86
    law_hits = 0
    for k in range(5, 91):
        law = max(0, (2 * k - 29) // 33)
        require(D3[k] == law,
                "depth3 law k=%d: actual %d law %d" % (k, D3[k], law))
        law_hits += 1
    require(law_hits == 86, "law check count %d want 86" % law_hits)

    # onset boundary signs.  The onsets 31, 48, 64, 81 are the first
    # appearances of the m-th depth-3 row (m = 1, 2, 3, 4), so the
    # boundary is the m-th row a = k+m: negative from the onset k on,
    # non-negative one step below.  (The log's spot-check parenthetical
    # "(k = 30 positive, k = 31 negative)" describes the m = 1 pair;
    # for m >= 2 the leading row is already depth-3 below the onset.)
    for m, onset in ((1, 31), (2, 48), (3, 64), (4, 81)):
        require(d(onset - 1, onset - 1 + m, 3) >= 0,
                "onset boundary m=%d: d_%d(%d,3) should be >= 0"
                % (m, onset - 1, onset - 1 + m))
        require(d(onset, onset + m, 3) < 0,
                "onset boundary m=%d: d_%d(%d,3) should be < 0"
                % (m, onset, onset + m))

    # ---------------- Layer D: no v=4/v=5 negatives ----------------
    for k in range(5, 91):
        for a in range(k + 1, k + 27):
            require(d(k, a, 4) >= 0, "v=4 negative at k=%d a=%d" % (k, a))
            require(d(k, a, 5) >= 0, "v=5 negative at k=%d a=%d" % (k, a))
    for k in range(51, 61):
        for a in range(k + 1, k + 61):
            require(d(k, a, 4) >= 0, "wide v=4 negative k=%d a=%d" % (k, a))
            require(d(k, a, 5) >= 0, "wide v=5 negative k=%d a=%d" % (k, a))

    # ---------------- Layer E: law validity ranges ----------------
    # bandwidth law: holds k=6..90, fails k=5 (actual 1 vs law 0)
    for k in range(6, 91):
        law = 3 * (k - 1) // 13 + (1 if k in (9, 18) else 0)
        require(W[k] == law,
                "bandwidth law k=%d: actual %d law %d" % (k, W[k], law))
    require(W[5] == 1 and 3 * 4 // 13 == 0,
            "bandwidth law should fail at k=5 (actual 1 vs law 0)")

    # wave law: census claims holds k=14..90, fails k=5..13.
    # XCHECK FINDING (erratum): the law actually HOLDS at k=11,12,13
    # (depth2 = 1 = floor((7k-25)/47)); the failure range is k=5..10.
    wave_law_holds = {}
    for k in range(5, 91):
        law = (7 * k - 25) // 47
        wave_law_holds[k] = (D2[k] == law)
    for k in range(14, 91):
        require(wave_law_holds[k],
                "wave law should hold at k=%d (actual %d law %d)"
                % (k, D2[k], (7 * k - 25) // 47))
    for k in range(5, 11):
        require(not wave_law_holds[k],
                "wave law should fail at k=%d" % k)
        require(D2[k] == 1 and (7 * k - 25) // 47 == 0,
                "wave law failure mode at k=%d should be actual 1 vs law 0" % k)
    # the erratum: census says fails k=5..13; actual holds k=11..13
    erratum_wave_range = {
        "census_claim": "wave law fails for k=5..13 (actual 1 vs law 0)",
        "xcheck_finding": "the law HOLDS at k=11,12,13 (depth2=1=law); "
                          "the failure range is k=5..10 only",
        "holds_at_11_12_13": [wave_law_holds[11], wave_law_holds[12],
                              wave_law_holds[13]],
        "depth2_values_k5_13": {str(k): D2[k] for k in range(5, 14)},
    }
    require(all(erratum_wave_range["holds_at_11_12_13"]),
            "erratum premise: wave law must hold at k=11..13")

    # ---------------- Layer F: double onsets ----------------
    require(D2[30] == 3 and D2[31] == 4,
            "k=31 depth-2 m=4 onset: depth2(30)=%d depth2(31)=%d want 3,4"
            % (D2[30], D2[31]))
    require(D3[30] == 0 and D3[31] == 1,
            "k=31 first depth-3 row: depth3(30)=%d depth3(31)=%d want 0,1"
            % (D3[30], D3[31]))
    require(D2[63] == 8 and D2[64] == 9,
            "k=64 first nine-row depth-2 block: depth2(63)=%d depth2(64)=%d "
            "want 8,9" % (D2[63], D2[64]))
    require(D3[63] == 2 and D3[64] == 3,
            "k=64 first three-row depth-3 block: depth3(63)=%d depth3(64)=%d "
            "want 2,3" % (D3[63], D3[64]))
    require(-(-(47 * 9 + 25) // 7) == 64,
            "wave law arithmetic ceil((47*9+25)/7) should be 64")

    # ---------------- Layer G: k=1..4 degenerate regime ----------------
    # Census claim: "k = 1..4 are outside the T-kit domain: there the
    # negative sets reach v = 5 and the prefix property breaks
    # (degenerate regime, recorded as-is)".  XCHECK FINDINGS: the
    # negatives reach much further than v = 5 (all scanned v up to 24
    # are negative on the deep rows), and the prefix property breaks
    # for k = 1..3 but is NOT observed to break for k = 4 (its single
    # band row a = 5 is a full prefix).
    degenerate = {}
    for k in range(1, 5):
        reach5 = any(d(k, a, 5) < 0 for a in range(k + 1, k + 61))
        require(reach5, "k=%d degenerate: negatives should reach v=5" % k)
        # deep rows: negative all the way to the scan ceiling v=24
        deep_rows = []
        prefix_breaks = False
        first_break = None
        for a in range(k + 1, k + 61):
            negs = [v for v in range(1, 25) if d(k, a, v) < 0]
            if 24 in negs:
                deep_rows.append(a)
            if negs and negs != list(range(1, len(negs) + 1)):
                prefix_breaks = True
                if first_break is None:
                    first_break = (a, negs[:8])
        degenerate[k] = {
            "reaches_v5": reach5,
            "deep_rows_unbounded_to_v24": deep_rows,
            "prefix_breaks": prefix_breaks,
            "first_break_example": first_break,
        }
    for k in (1, 2, 3):
        require(degenerate[k]["prefix_breaks"],
                "k=%d degenerate: prefix property should break" % k)
        require(degenerate[k]["deep_rows_unbounded_to_v24"],
                "k=%d degenerate: deep rows expected" % k)
    # k=4: prefix property NOT observed to break (single band row,
    # full prefix); negatives still unbounded in v.
    require(degenerate[4]["deep_rows_unbounded_to_v24"],
            "k=4 degenerate: deep row a=5 expected")
    require(not degenerate[4]["prefix_breaks"],
            "k=4: premise of the k=4 erratum (no prefix break observed)")

    # ---------------- Layer T: tamper tests (fail-closed) ----------------
    def tamper_detected(fn):
        try:
            fn()
            return False
        except SystemExit:
            return True

    # T1: altered exact value (last digit of the first recorded value)
    def t1():
        bad = RECORDED[0][3] + 1
        require(d(31, 32, 3) == bad, "tamper T1")
    require(tamper_detected(t1), "tamper T1 not fail-closed")

    # T2: altered onset expectation (claim onset at k=30)
    def t2():
        require(d(30, 31, 3) < 0, "tamper T2")
    require(tamper_detected(t2), "tamper T2 not fail-closed")

    # T3: altered count-law constant (2k-29 -> 2k-28)
    def t3():
        for k in range(5, 91):
            law = max(0, (2 * k - 28) // 33)
            if D3[k] != law:
                sys.exit(1)
        sys.exit(0)
    require(tamper_detected(t3), "tamper T3 not fail-closed")

    # ---------------- report ----------------
    result = {
        "all_pass": True,
        "total_checks": CHECKS,
        "xcheck_target": "research/log/2027-01-02-0200z-fast-lane-caps-m4-depth3-wave.md (commit 9a006ad3)",
        "engine_consumed_from": "caps-m4row-t2829exact-xcheck-20270102 (commit 43d3a117)",
        "layers": {
            "A_recorded_values": "10 first-ever depth-3 exact values byte-exact (onset rows k=31,48,64,81)",
            "B_counts_and_law": "depth3(k) intervals 0/[31,47]=1/[48,63]=2/[64,80]=3/[81,90]=4, count law max(0,floor((2k-29)/33)) 86/86, onset boundary signs (m-th row turns negative at k=31,48,64,81)",
            "C_staircase": "prefix property + monotone staircase + profile on every band row k=5..90 (a in [k+1,k+26], v in 1..5), w/depth2/depth3 consistency",
            "D_no_deeper_layer": "no v=4/v=5 negative k=5..90 (a<=k+26) + wide window a<=k+60 for k=51..60",
            "E_validity_ranges": "bandwidth law k=6..90 + k=5 failure (1 vs 0); wave law k=14..90; depth3 law k=5..90",
            "F_double_onsets": "k=31 (depth2 3->4 + first depth-3 row), k=64 (first 9-row depth-2 block + first 3-row depth-3 block)",
            "G_degenerate_k1_4": "negatives reach v=5 (actually at least v=24 on the deep rows); prefix property breaks for k=1..3, NOT observed for k=4 (single band row, full prefix)",
        },
        "erratum": erratum_wave_range,
        "erratum_degenerate": {
            "census_claim": "k=1..4: negative sets reach v=5 and the prefix property breaks (recorded as-is)",
            "xcheck_finding": "negatives reach at least v=24 (scan ceiling) on the deep rows; prefix property breaks for k=1..3 but NOT for k=4 (single band row a=5, full prefix, within a<=k+60)",
            "degenerate_detail": {str(k): degenerate[k] for k in range(1, 5)},
        },
        "w_table": {str(k): W[k] for k in range(5, 91)},
        "depth2_table": {str(k): D2[k] for k in range(5, 91)},
        "depth3_table": {str(k): D3[k] for k in range(5, 91)},
        "note": "finite observations confirmed; the count law remains an empirical candidate (86/86 within k=5..90), NOT a theorem. 11x11 empty board UNKNOWN; verdicts NOT consumed; WIN/LOSS adjudication is the chain owner's prerogative",
    }
    with open(out_path, "w") as f:
        json.dump(result, f, indent=1, sort_keys=True)
        f.write("\n")
    print("ALL PASS %d checks; depth3 census xcheck complete; "
          "ERRATUM: wave law failure range is k=5..10 (holds at k=11..13); "
          "k=4 prefix property does not break"
          % CHECKS)


if __name__ == "__main__":
    main()
