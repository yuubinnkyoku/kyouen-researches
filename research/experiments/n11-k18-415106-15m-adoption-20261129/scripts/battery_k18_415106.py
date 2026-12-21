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
    for item in ["kitbuild","results","pol","gate","gate_bin","make_adoption_k18_415106.py","head.cache"]:
        s = SRC/item
        (d/item).parent.mkdir(parents=True, exist_ok=True)
        if s.is_dir(): shutil.copytree(s, d/item)
        else: shutil.copy2(s, d/item)
    return d
def run_maker(d):
    r = subprocess.run([sys.executable, "make_adoption_k18_415106.py"], cwd=d,
                       capture_output=True, text=True, env={"PATH":"/usr/bin:/bin","GATE_BIN":str((d/"gate_bin").resolve())})
    return r.returncode, r.stdout, r.stderr
def expect_fail(name, d, expect_substr):
    rc, out, err = run_maker(d)
    ok = rc == 1 and expect_substr in err
    print(f"{name}: rc={rc} {'FAIL-CLOSED' if ok else 'NOT-CLOSED!!'} :: {err.strip()[:110]}")
    return ok

ESC = "kitbuild/research/experiments/n11-twentyfifth-remainder-k18-415106-15m-reescalation-20261129"

def repin(man_path, rel, new_sha):
    lines = Path(man_path).read_text().splitlines()
    out = []
    for l in lines:
        sha_, rel_ = l.split(None, 1)
        if rel_.strip() == rel: out.append(new_sha + "  " + rel)
        else: out.append(l)
    Path(man_path).write_text("\n".join(out) + "\n")

CASE = sys.argv[1] if len(sys.argv) > 1 else "ALL"
ok_all = True
def do(name, fn):
    global ok_all
    r = fn()
    ok_all = ok_all and r

if CASE in ("ALL", "N1"):
    def c():
        d = fresh("N1"); p = d/ESC/"raws/raws-at15m-k18-p2.raw"
        p.write_text(p.read_text().replace("2794769","3052694"))
        return expect_fail("N1-gatekit-raw-norepin", d, "kit MANIFEST mismatch: n11-twentyfifth-remainder-k18-415106-15m-reescalation-20261129/raws/raws-at15m-k18-p2.raw")
    do("N1", c)
if CASE in ("ALL", "N2"):
    def c():
        d = fresh("N2"); p = d/ESC/"raws/gate-at15m-k18-fresh-p1.out"
        p.write_text(p.read_text().replace("2794769","3052694"))
        return expect_fail("N2-gate-raw-norepin", d, "kit MANIFEST mismatch: n11-twentyfifth-remainder-k18-415106-15m-reescalation-20261129/raws/gate-at15m-k18-fresh-p1.out")
    do("N2", c)
if CASE in ("ALL", "N3"):
    def c():
        d = fresh("N3"); p = d/ESC/"batch-summary.json"
        p.write_text(p.read_text().replace("2794769","3052694"))
        return expect_fail("N3-batchsummary-norepin", d, "kit MANIFEST mismatch: n11-twentyfifth-remainder-k18-415106-15m-reescalation-20261129/batch-summary.json")
    do("N3", c)
if CASE in ("ALL", "T1"):
    def c():
        d = fresh("T1"); p = d/ESC/"raws/raws-at15m-k18-p2.raw"
        p.write_text(p.read_text().replace("2794769","3052694"))
        repin(d/ESC/"MANIFEST-sha256.txt", "raws/raws-at15m-k18-p2.raw", sha(p))
        return expect_fail("T1-kitraws-vs-gate-pair", d, "raws pair mismatch k18")
    do("T1", c)
if CASE in ("ALL", "T2"):
    def c():
        d = fresh("T2"); p = d/ESC/"raws/scratch-k18-at15m-disclosed-p1.raw"
        p.write_text(p.read_text().replace("2794769","3052694"))
        repin(d/ESC/"MANIFEST-sha256.txt", "raws/scratch-k18-at15m-disclosed-p1.raw", sha(p))
        return expect_fail("T2-scratchdisclosed", d, "scratch-disclosed sha k18")
    do("T2", c)
if CASE in ("ALL", "T3"):
    def c():
        d = fresh("T3"); p = d/ESC/"raws/gate-at15m-k18-fresh-p1.out"
        p.write_text(p.read_text().replace("2794769","3052694"))
        repin(d/ESC/"MANIFEST-sha256.txt", "raws/gate-at15m-k18-fresh-p1.out", sha(p))
        return expect_fail("T3-livegate", d, "live gate raw != published raw k18")
    do("T3", c)
if CASE in ("ALL", "T4"):
    def c():
        d = fresh("T4"); q = d/"results/n11-s5-evidence-quarantine.json"
        qj = json.loads(q.read_text())
        entries = qj["entries"] if isinstance(qj, dict) and "entries" in qj else qj
        entries.append({"key": [1152921504606848033, 268435456], "active": True, "unsupported_verdict": 2, "source": "research/experiments/n11-k18-415106-15m-adoption-20261129", "reason": "T4 battery synthetic quarantine entry (k18)"})
        q.write_text(json.dumps(qj if isinstance(qj, dict) else entries, indent=1))
        m = d/"make_adoption_k18_415106.py"
        src = m.read_text().replace('QUAR_SHA = "81d231604d3a095c115135e05ca393d6be83e1aadde4f614d3b5a9cc67d17fe9"',
                                f'QUAR_SHA = "{sha(q)}"')
        m.write_text(src)
        return expect_fail("T4-quarantine", d, "quarantined key k18")
    do("T4", c)
if CASE in ("ALL", "T5"):
    def c():
        d = fresh("T5"); h = d/"head.cache"
        t = h.read_text().rstrip("\n") + "\ns5verdict,1152921504606848033,268435456,5,2,2794769\n"
        h.write_text(t)
        # keep the G2b head-basis cross-check coherent with the synthetic 6926-row BASE
        b = d/ESC/"batch-summary.json"
        bt = b.read_text().replace('"rows": 6925,', '"rows": 6926,').replace('"loss": 6691,', '"loss": 6692,')
        assert bt != b.read_text()
        b.write_text(bt)
        repin(d/ESC/"MANIFEST-sha256.txt", "batch-summary.json", sha(b))
        m = d/"make_adoption_k18_415106.py"
        src = m.read_text().replace('BASE_SHA = "5d4106a5bce33894eb74399d7706a041271765690f240b83c184838606bfe509"',
                                f'BASE_SHA = "{sha(h)}"').replace("BASE_ROWS, BASE_WIN, BASE_LOSS = 6925, 234, 6691",
                                "BASE_ROWS, BASE_WIN, BASE_LOSS = 6926, 234, 6692")
        m.write_text(src)
        return expect_fail("T5-freshness", d, "freshness: k18 present in BASE")
    do("T5", c)
if CASE in ("ALL", "T6"):
    def c():
        d = fresh("T6"); p = d/ESC/"raws/ti-k18-fresh-p1.txt"
        p.write_text(p.read_text().replace("3206199","4434973"))
        repin(d/ESC/"MANIFEST-sha256.txt", "raws/ti-k18-fresh-p1.txt", sha(p))
        return expect_fail("T6-third-corroboration", d, "third fresh raws sha k18")
    do("T6", c)
if CASE in ("ALL", "C"):
    def c():
        d = fresh("C"); rc, out, err = run_maker(d)
        okc = rc == 0 and "MAKER-PASS" in out
        got = sorted((p.relative_to(d/"kitout"), norm(p.relative_to(d/"kitout"), p.read_bytes())) for p in (d/"kitout").rglob("*") if p.is_file())
        okb = got == CANON
        print("clean-control:", "PASS" if okc else "FAIL!!", "kitout byte-identical:", okb)
        return okc and okb
    do("C", c)
print("BATTERY CASE", CASE, ":", "PASS" if ok_all else "PROBLEM")
sys.exit(0 if ok_all else 1)
