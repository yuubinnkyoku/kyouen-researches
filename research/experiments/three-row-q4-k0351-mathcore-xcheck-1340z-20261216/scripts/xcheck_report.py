#!/usr/bin/env python3
# X1/X2 third-party xcheck of the K0351 mathcore audit kit (published 061115cc).
# X1: rerun all 7 modes 3x in an independent container; byte-compare vs published
#     outputs (ms fields excluded for sweep modes, per the kit's own determinism
#     certificate convention).
# X2: re-derive the canonical comparison vs published q34_exact_threshold.json
#     (m=24..31) and the witness pin/coord layers.
import hashlib, json, re, sys

def md5(b): return hashlib.md5(b).hexdigest()
def sha256(b): return hashlib.sha256(b).hexdigest()

checks = []
def check(name, ok, detail=""):
    checks.append({"check": name, "pass": bool(ok), "detail": detail})

def strip_ms(text):
    return re.sub(r',\"ms\":[0-9]+', '', text)

base = "/home/user/work/k0351x"
pub = base + "/output"
runs = [base + f"/xcheck/run{i}" for i in (1, 2, 3)]

# ---------- X0 (fetch integrity, recorded at fetch time) ----------
# (13 manifest sha256 matches verified separately; re-verify here from disk)
man = {}
for line in open(base + "/output/sha256_manifest.txt"):
    h, p = line.split()
    man[p] = h
for p, h in man.items():
    actual = sha256(open(base + "/" + p, "rb").read())
    check(f"X0.manifest.{p}", actual == h, f"{actual}")

# ---------- X1: mode-by-mode ----------
det = {
    "selftest": "eee3517e42e8544fa5ddc214b497dfc6",
    "witnesses": "bfb45725264d32f1ff0a46776dd2a3cd",
    "completion": "a5d47e1bb68f598895468f2804e0196d",
    "cross": "48dc9d8ba886d710f8eb42863c71aab9",
    "py_witness": "133f4db24b81d7c445391a58c8309d58",
}
pubmap = {
    "selftest": ("selftest.txt", "selftest.txt", False),
    "witnesses": ("witnesses.jsonl", "witnesses.jsonl", False),
    "completion": ("completion_9_15.jsonl", "completion.jsonl", False),
    "cross": ("cross_9_23_300.log", "cross.log", False),
    "py_witness": ("py_witness_independent.jsonl", "py_witness.jsonl", False),
    "sweep_4_8": ("sweep_4_8.jsonl", "sweep_4_8.jsonl", True),
    "sweep_9_31": ("sweep_9_31.jsonl", "sweep_9_31.jsonl", True),
}
for mode, (pubfile, runfile, strip) in pubmap.items():
    pub_bytes = open(f"{pub}/{pubfile}", "rb").read()
    pub_cmp = strip_ms(pub_bytes.decode()).encode() if strip else pub_bytes
    for i, r in enumerate(runs, 1):
        rb = open(f"{r}/{runfile}", "rb").read()
        rc = strip_ms(rb.decode()).encode() if strip else rb
        check(f"X1.{mode}.run{i}_vs_published", rc == pub_cmp,
              f"run md5={md5(rc)} pub md5={md5(pub_cmp)}")
    # determinism-record md5 agreement for non-sweep modes
    if mode in det:
        for i, r in enumerate(runs, 1):
            rb = open(f"{r}/{runfile}", "rb").read()
            check(f"X1.{mode}.run{i}_determinism_md5", md5(rb) == det[mode], md5(rb))
    # 3-run mutual identity
    bodies = []
    for r in runs:
        rb = open(f"{r}/{runfile}", "rb").read()
        bodies.append(strip_ms(rb.decode()).encode() if strip else rb)
    check(f"X1.{mode}.runs_mutually_identical", bodies[0] == bodies[1] == bodies[2], md5(bodies[0]))

# published sweep body hash reproduction attempt (kit determinism: df1326f2... for 9_31)
for mode, pubfile, claimed in (("sweep_9_31", "sweep_9_31.jsonl", "df1326f295e0f4e72d52ac42cfa81d37"),):
    pub_bytes = open(f"{pub}/{pubfile}", "rb").read()
    check(f"X1.{mode}.published_msstripped_md5_reproduces_determinism_record",
          md5(strip_ms(pub_bytes.decode()).encode()) == claimed,
          md5(strip_ms(pub_bytes.decode()).encode()))

# ---------- X2: canonical comparison ----------
canon = json.load(open(base + "/canon/q34_exact_threshold.json"))
kit_sweep = {}
for line in open(pub + "/sweep_9_31.jsonl"):
    j = json.loads(line)
    if 24 <= j["m"] <= 31:
        kit_sweep[(j["m"], j["L"])] = j
quot = {}
for line in open(base + "/followup/quotient_24_31.jsonl"):
    j = json.loads(line)
    quot[j["m"]] = j
for m in range(24, 32):
    case = next(c for c in canon["cases"] if c["m"] == m)
    from math import comb
    check(f"X2.m{m}.three_sets", case["three_sets"] == comb(m, 3), str(case["three_sets"]))
    check(f"X2.m{m}.cover_exists_00", case["cover_exists"] == [0, 0], str(case["cover_exists"]))
    k0 = kit_sweep[(m, 0)]["pass2"]; k1 = kit_sweep[(m, 1)]["pass2"]
    check(f"X2.m{m}.cand0_eq_kitL0pass2", case["candidates"][0] == k0, f"canon {case['candidates'][0]} kit {k0}")
    check(f"X2.m{m}.cand1_times2_eq_kitL1pass2", case["candidates"][1] * 2 == k1, f"canon*2 {case['candidates'][1]*2} kit {k1}")
    q = quot[m]
    check(f"X2.m{m}.cand1_eq_quotient_orbits", case["candidates"][1] == q["below"], f"canon {case['candidates'][1]} orbits {q['below']}")
    check(f"X2.m{m}.quotient_pointwise_invariant", q["pointwiseInvariant"] and q["halved"], str(q["nonInvariant"]))

# kit witnesses summary
last = None
for line in open(pub + "/witnesses.jsonl"):
    last = json.loads(line)
check("X2.witnesses_summary_21_0", last.get("summary") == {"pass": 21, "bad": 0}, json.dumps(last.get("summary")))
lastpy = None
for line in open(pub + "/py_witness_independent.jsonl"):
    lastpy = json.loads(line)
s = lastpy.get("summary") or lastpy
check("X2.py_witness_summary_pass", ("pass" in s and s["pass"] == 21) or s.get("all_pass") is True, json.dumps(s)[:120])

n_pass = sum(1 for c in checks if c["pass"]); n_bad = len(checks) - n_pass
out = {"xcheck": "K0351MATHCORE_XCHECK", "verdict": "XCHECKOK" if n_bad == 0 else "XCHECKBAD",
       "pass": n_pass, "bad": n_bad, "checks": checks}
print(json.dumps(out, indent=1))
open(base + "/xcheck/xcheck_report.json", "w").write(json.dumps(out, indent=1) + "\n")
