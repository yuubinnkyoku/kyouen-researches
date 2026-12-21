import hashlib, json, re, shutil, subprocess, sys
from pathlib import Path
SRC = Path(".").resolve()
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def norm(rel, b):
    return b.replace(b"/bats/C/", b"/")
CANON = sorted((p.relative_to(SRC/"kitout"), norm(p.relative_to(SRC/"kitout"), p.read_bytes())) for p in (SRC/"kitout").rglob("*") if p.is_file())
results = []
def fresh(name):
    d = Path(f"bats/{name}")
    if d.exists(): shutil.rmtree(d)
    d.mkdir(parents=True)
    for item in ["kitbuild","results","pol","gate","gate_bin","s5_union_merge.py","make_adoption_twentythird_k02.py","head.cache"]:
        s = SRC/item
        (d/item).parent.mkdir(parents=True, exist_ok=True)
        if s.is_dir(): shutil.copytree(s, d/item)
        else: shutil.copy2(s, d/item)
    return d
def run_maker(d):
    r = subprocess.run([sys.executable, "make_adoption_twentythird_k02.py"], cwd=d,
                       capture_output=True, text=True, env={"PATH":"/usr/bin:/bin","GATE_BIN":str((d/"gate_bin").resolve())})
    return r.returncode, r.stdout, r.stderr
def case(name, expect_substr, must_rc1=True):
    d = fresh(name)
    # tamper applied by caller before run_maker via closure trick: we re-run here
    return d
def expect_fail(name, d, expect_substr):
    rc, out, err = run_maker(d)
    ok = rc == 1 and expect_substr in err
    results.append(ok)
    print(f"{name}: rc={rc} {'FAIL-CLOSED' if ok else 'NOT-CLOSED!!'} :: {err.strip()[:110]}")

ESC = "kitbuild/research/experiments/n11-twentythird-ladder-top-escalation-20261128"
GK  = "kitbuild/research/experiments/n11-twentythird-ladder-top-k02-win-cppgate-20261128"
TI  = "kitbuild/research/experiments/n11-twentythird-ladder-top-k02-thirdimpl-20261128"

# ---- no-repin 3/3 (tamper without MANIFEST repin -> G0) ----
d = fresh("N1"); p = d/ESC/"raws/at15m-k02-p2.raw"
p.write_text(p.read_text().replace("3036572","3036573"))
expect_fail("N1-replica-norepin", d, "kit MANIFEST mismatch: n11-twentythird-ladder-top-escalation-20261128/raws/at15m-k02-p2.raw")
d = fresh("N2"); p = d/GK/"output/raw/k02.p1.out"
p.write_text(p.read_text().replace("3036572","3036573"))
expect_fail("N2-gate-norepin", d, "kit MANIFEST mismatch: n11-twentythird-ladder-top-k02-win-cppgate-20261128/output/raw/k02.p1.out")
d = fresh("N3"); p = d/TI/"output/ti/k02.p2.txt"
p.write_text(p.read_text().replace("1974801","1974802"))
expect_fail("N3-ti-norepin", d, "kit MANIFEST mismatch: n11-twentythird-ladder-top-k02-thirdimpl-20261128/output/ti/k02.p2.txt")

def repin(man_path, rel, new_sha):
    lines = Path(man_path).read_text().splitlines()
    out = []
    for l in lines:
        sha_, rel_ = l.split(None, 1)
        if rel_.strip() == rel: out.append(new_sha + "  " + rel)
        else: out.append(l)
    Path(man_path).write_text("\n".join(out) + "\n")

# ---- T1 replica raw pair node tamper + MANIFEST repin -> G2 replica pair mismatch ----
d = fresh("T1"); p = d/ESC/"raws/at15m-k02-p2.raw"
p.write_text(p.read_text().replace("3036572","3036573"))
repin(d/ESC/"MANIFEST-sha256.txt", "raws/at15m-k02-p2.raw", sha(p))
expect_fail("T1-replica-pair", d, "replica pair mismatch k02")

# ---- T2 ti raw pair tamper + MANIFEST repin -> G2 third-impl pair mismatch ----
d = fresh("T2"); p = d/TI/"output/ti/k02.p2.txt"
p.write_text(p.read_text().replace("1974801","1974802"))
repin(d/TI/"MANIFEST-sha256.txt", "output/ti/k02.p2.txt", sha(p))
expect_fail("T2-ti-pair", d, "third-impl pair mismatch k02")

# ---- T3 published gate raw node tamper + MANIFEST repin -> G1 live != published ----
d = fresh("T3"); p = d/GK/"output/raw/k02.p1.out"
p.write_text(p.read_text().replace("3036572","3036573"))
repin(d/GK/"MANIFEST-sha256.txt", "output/raw/k02.p1.out", sha(p))
expect_fail("T3-livegate", d, "live gate raw != published raw k02")

# ---- T4 valid quarantine entry + QUAR_SHA repin -> G4 ----
d = fresh("T4"); q = d/"results/n11-s5-evidence-quarantine.json"
qj = json.loads(q.read_text())
entries = qj["entries"] if isinstance(qj, dict) and "entries" in qj else qj
entries.append({"key": [1152921573344149504, 68719476736], "active": True, "unsupported_verdict": 1, "source": "research/experiments/n11-twentythird-ladder-top-k02-adoption-20261128", "reason": "T4 battery synthetic quarantine entry"})
q.write_text(json.dumps(qj if isinstance(qj, dict) else entries, indent=1))
m = d/"make_adoption_twentythird_k02.py"
src = m.read_text().replace('QUAR_SHA = "81d231604d3a095c115135e05ca393d6be83e1aadde4f614d3b5a9cc67d17fe9"',
                            f'QUAR_SHA = "{sha(q)}"')
m.write_text(src)
expect_fail("T4-quarantine", d, "quarantined key k02")

# ---- T5 coherent freshness world (base extended with a LOSS row for k02) + pins repinned -> G3 ----
d = fresh("T5"); h = d/"head.cache"
t = h.read_text().rstrip("\n") + "\ns5verdict,1152921573344149504,68719476736,5,2,3036572\n"
h.write_text(t)
m = d/"make_adoption_twentythird_k02.py"
src = m.read_text().replace('BASE_SHA = "de640809a27f67572cb9390d7d2ab3721587ca07339e689120dca12cdc9e0eea"',
                            f'BASE_SHA = "{sha(h)}"').replace("BASE_ROWS, BASE_WIN, BASE_LOSS = 6908, 226, 6682",
                            "BASE_ROWS, BASE_WIN, BASE_LOSS = 6909, 226, 6683")
m.write_text(src)
expect_fail("T5-freshness", d, "freshness: k02 present in BASE")

# ---- clean control ----
d = fresh("C"); rc, out, err = run_maker(d)
okc = rc == 0 and "MAKER-PASS" in out
def norm(rel, b):
    if rel.as_posix().endswith("merge-audit-run%d.json"): pass
    return b.replace(b"/bats/C/", b"/")
got = sorted((p.relative_to(d/"kitout"), norm(p.relative_to(d/"kitout"), p.read_bytes())) for p in (d/"kitout").rglob("*") if p.is_file())
okb = got == CANON
results.append(okc and okb)
print("clean-control:", "PASS" if okc else "FAIL!!", "kitout byte-identical:", okb)
print("BATTERY:", "ALL 8 FAIL-CLOSED + CLEAN PASS" if all(results) else "PROBLEM", f"({sum(results)}/{len(results)})")
