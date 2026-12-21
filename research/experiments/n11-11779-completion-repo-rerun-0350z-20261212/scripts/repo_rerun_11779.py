#!/usr/bin/env python3
"""repo_rerun_11779.py -- repo-only reproduction of the published class-11779
completion kit (commit 182e16e4,
research/experiments/n11-11779-lane-completion-0330z-20261212).

Purpose: prove the published completion kit is SELF-CONTAINED for independent
verification. Everything is re-derived from published kit files only:

  R1  the lane-output gather (721 files, sha256 ce769fc6...) is unpacked into a
      temp reconstruction; the reconstruction is re-gathered and byte-compared
      with the published gather (round-trip byte-exactness);
  R2  rows7899-7957-facts.txt (a lane-input file NOT carried by the gather) is
      reconstructed from the published results CSV alone;
  R3  the published results CSV is re-derived FIELD-BY-FIELD for ALL 59 rows
      from the reconstructed raws (gate pp1-4 node-exactness, .done, third A/B
      pair-identity, .third.done) -- an independent third re-implementation of
      the assembler measurement, over the full row set (the obligations script
      covers only the 6 dup rows);
  R4  the two published verification scripts are re-run against the
      reconstruction with ONLY the hardcoded LANE path constant adapted (one
      exact string replacement, asserted to occur exactly once); each is run
      twice and both outputs are byte-compared with the published verify logs.

The only input not carried inside this rerun kit is the 224KB gather itself,
read from the completion kit and pinned by sha256 (same convention as the
11426 third-party kit's optional external input).

Deterministic, pure stdlib, no network. Exit 0 iff every stage is clean.
"""
import csv
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT = os.path.join(BASE, "input")
PUBSCRIPTS = os.path.join(BASE, "scripts", "published")
PUBVERIFY = os.path.join(BASE, "verify-published")
OUT = os.path.join(BASE, "output")

GATHER = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    "research", "experiments", "n11-11779-lane-completion-0330z-20261212",
    "input", "lane-output-gather-11779.txt")
GATHER_SHA = "ce769fc67aef7e053b1dedcb163e4ada9a3e5321f481bcfe7b99e7788e16b9be"

PIN = {
    "input/obligations-prereg-11779.csv":
        "9ecbedf6faaa720f0ad4c50a6f6f7fb2d1a659775383cf91bdb2e383ae505626",
    "input/queue-drain-expectations.corrected.csv":
        "ff447325b7e0f1e7e6e281156b75cbf01fa7f02e5e28f7a348fdd74e138d5628",
    "input/stage4-11779-census-expectations.txt":
        "376822970877d94340c932356314ae64960a5b0de5b3c88258ef99314d6ec1a3",
    "input/results-gate-11779.published.csv":
        "962e58c9e1a883fcb9d8ea21cb1e409f87e0ea32a97ca0d22eb07205f074a240",
    "scripts/published/obligations_lane_side.py":
        "d306befc557fcf6f7e3b2ab329cb7acd89287cf45c69299d89aa13d262df128a",
    "scripts/published/final_11779_census_owner.py":
        "728228c549e2b2cad732d5df18a6cc92e9e54f6d145acaf2abb5f491c33d5653",
    "verify-published/obligations-run1.log":
        "d71f7d9cd961d1ee1924722c581cb95b0d15c4d9b0d4ca398af0b8b3d5a2662f",
    "verify-published/obligations-run2.log":
        "d71f7d9cd961d1ee1924722c581cb95b0d15c4d9b0d4ca398af0b8b3d5a2662f",
    "verify-published/census-run1.log":
        "98e4fb2f6d6a8ae27a8fe662219709b2ccf8afd9ec93dd43cb1b8c26268aacff",
    "verify-published/census-run2.log":
        "98e4fb2f6d6a8ae27a8fe662219709b2ccf8afd9ec93dd43cb1b8c26268aacff",
}

ROWS = list(range(7899, 7958))
LANE_CONST = 'LANE = "/home/user/knowledge/kyouen-research/_n11-188th-class11779-lane"'

OK = 0
BAD = 0
LINES = []


def rec(ok, label, detail=""):
    global OK, BAD
    if ok:
        OK += 1
        LINES.append("OK   %s | %s" % (label, detail))
    else:
        BAD += 1
        LINES.append("BAD  %s | %s" % (label, detail))


def sha_file(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


# ---------- R0: pin verification of every file this kit carries ----------
for rel, pin in sorted(PIN.items()):
    p = os.path.join(BASE, rel)
    if not os.path.exists(p):
        rec(False, "R0.pin %s present" % rel)
    else:
        h = sha_file(p)
        rec(h == pin, "R0.pin %s" % rel, "MATCH" if h == pin else h[:16])

# gather pin
if not os.path.exists(GATHER):
    rec(False, "R0.gather present", GATHER)
else:
    h = sha_file(GATHER)
    rec(h == GATHER_SHA, "R0.gather sha256 pin", h[:16])

# ---------- R1: unpack gather, round-trip ----------
TMP = tempfile.mkdtemp(prefix="r11779-")
RECON = os.path.join(TMP, "lane")
RECON_OUT = os.path.join(RECON, "output")
RECON_IN = os.path.join(RECON, "input")
os.makedirs(RECON_OUT)
os.makedirs(RECON_IN)

data = open(GATHER, "rb").read()
i = 0
names = []
while i < len(data):
    j = data.index(b"\n", i)
    header = data[i:j]
    if not header.startswith(b"==> "):
        rec(False, "R1.gather header at %d" % i, repr(header[:40]))
        break
    name_b, size_b = header[4:].split(b" ")
    name = name_b.decode()
    size = int(size_b)
    content = data[j + 1:j + 1 + size]
    if len(content) != size:
        rec(False, "R1.gather truncated file", name)
        break
    with open(os.path.join(RECON_OUT, name), "wb") as f:
        f.write(content)
    names.append((name, content))
    i = j + 1 + size

rec(len(names) == 721, "R1.gather unpacks 721 files", "got %d" % len(names))
regather = b"".join(b"==> " + n.encode() + b" " + str(len(c)).encode() + b"\n" + c for n, c in names)
rec(regather == data, "R1.gather round-trip byte-exact",
    "%d bytes rebuilt vs %d" % (len(regather), len(data)))

# ---------- R2: reconstruct facts from the published results CSV ----------
pub_rows = {}
with open(os.path.join(INPUT, "results-gate-11779.published.csv")) as f:
    for row in csv.DictReader(f):
        pub_rows[int(row["row"])] = row
rec(sorted(pub_rows) == ROWS, "R2.published results CSV covers rows 7899-7957",
    "got %d rows" % len(pub_rows))

facts_path = os.path.join(RECON_IN, "rows7899-7957-facts.txt")
with open(facts_path, "w") as f:
    for r in ROWS:
        f.write("%d,%s,%s\n" % (r, pub_rows[r]["key"], pub_rows[r]["legal"]))
rec(os.path.exists(facts_path), "R2.facts reconstructed from published results CSV",
    "59 lines")

# ---------- R3: re-derive the results CSV for ALL 59 rows from raws ----------
def gate_sig(row, cap):
    sigs = []
    for k in range(1, 5):
        p = os.path.join(RECON_OUT, "r%d.%d.pp%d.out" % (row, cap, k))
        if not os.path.exists(p):
            return None, "missing pp%d" % k
        with open(p, errors="replace") as fh:
            for ln in fh:
                if ln.startswith("replay,"):
                    q = ln.strip().split(",")
                    sigs.append((int(q[3]), int(q[5]), int(q[6]), int(q[7]),
                                 q[9], q[10]))
                    break
            else:
                return None, "no replay line in pp%d" % k
    if len(set(sigs)) != 1:
        return None, "gate pp not node-exact: %s" % sorted(set(sigs))
    return sigs[0], None


def third_sig(row, cap, side):
    p = os.path.join(RECON_OUT, "r%d.third.%s.%d" % (row, side, cap))
    if not os.path.exists(p):
        return None, "missing third %s" % side
    with open(p, errors="replace") as fh:
        for ln in fh:
            if ln.startswith("third,"):
                q = ln.strip().split(",")
                return {"result": int(q[5]), "nodes": int(q[6]),
                        "key_lo": q[9], "key_hi": q[10], "line": ln.strip()}, None
    return None, "no third line (%s)" % side


rederived = []
r3_bad = 0
for r in ROWS:
    pub = pub_rows[r]
    cap = int(pub["cap"])
    g, err = gate_sig(r, cap)
    if g is None:
        rec(False, "R3.r%d gate" % r, err)
        r3_bad += 1
        continue
    legal, bud, res, nodes, klo, khi = g
    ta, err = third_sig(r, int(pub["third_cap"]), "A")
    tb, errb = third_sig(r, int(pub["third_cap"]), "B")
    if ta is None or tb is None:
        rec(False, "R3.r%d third" % r, err or errb)
        r3_bad += 1
        continue
    pair = (ta["line"].split(",")[0:8] + ta["line"].split(",")[9:] ==
            tb["line"].split(",")[0:8] + tb["line"].split(",")[9:])
    d = open(os.path.join(RECON_OUT, "r%d.done" % r)).read().split()
    td = open(os.path.join(RECON_OUT, "r%d.third.done" % r)).read().split()
    derived = {
        "row": r, "key": "%s:%s" % (klo, khi), "legal": legal, "cap": bud,
        "verdict": res, "nodes": nodes,
        "third_verdict": ta["result"], "third_nodes": ta["nodes"],
        "third_cap": int(pub["third_cap"]),
        "third_pair": "identical" if pair else "differ",
    }
    rederived.append(derived)
    checks = [
        ("key", derived["key"] == pub["key"]),
        ("legal", derived["legal"] == int(pub["legal"])),
        ("cap", derived["cap"] == cap),
        ("verdict", derived["verdict"] == int(pub["verdict"])),
        ("nodes", derived["nodes"] == int(pub["nodes"])),
        ("third_verdict", derived["third_verdict"] == int(pub["third_verdict"])),
        ("third_nodes", derived["third_nodes"] == int(pub["third_nodes"])),
        ("third_pair", derived["third_pair"] == pub["third_pair"]),
        ("third key == gate key", "%s:%s" % (ta["key_lo"], ta["key_hi"]) == pub["key"]),
        (".done", (int(d[0]), int(d[1]), int(d[2])) == (res, nodes, cap)),
        (".third.done", (int(td[0]), int(td[1]), int(td[2])) ==
         (ta["result"], ta["nodes"], int(pub["third_cap"])) and td[3] == "pair-identical"),
    ]
    bad_fields = [n for n, okc in checks if not okc]
    if bad_fields:
        r3_bad += 1
        rec(False, "R3.r%d field match" % r, ",".join(bad_fields))
rec(r3_bad == 0 and len(rederived) == 59,
    "R3.results CSV re-derived 59/59 from raws, all fields match",
    "bad=%d derived=%d" % (r3_bad, len(rederived)))

with open(os.path.join(OUT, "results-rederivation-11779.csv"), "w") as f:
    f.write("row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair\n")
    for d in rederived:
        f.write("%d,%s,%d,%d,%d,%d,%d,%d,%d,%s\n" % (
            d["row"], d["key"], d["legal"], d["cap"], d["verdict"], d["nodes"],
            d["third_verdict"], d["third_nodes"], d["third_cap"], d["third_pair"]))

# ---------- R4: re-run the published scripts against the reconstruction ----------
for rel in ("obligations-prereg-11779.csv",
            "queue-drain-expectations.corrected.csv",
            "stage4-11779-census-expectations.txt"):
    shutil.copy(os.path.join(INPUT, rel), os.path.join(RECON_IN, rel))

ADAPT = os.path.join(TMP, "adapted")
os.makedirs(ADAPT)


def adapt_script(src, dst):
    text = open(src).read()
    rec(text.count(LANE_CONST) == 1, "R4.adapt single LANE constant in %s" % os.path.basename(src),
        "count=%d" % text.count(LANE_CONST))
    text = text.replace(LANE_CONST, 'LANE = %r' % RECON)
    with open(dst, "w") as f:
        f.write(text)


def run_script(path, cwd=None):
    p = subprocess.run([sys.executable, path], capture_output=True, text=True, cwd=cwd)
    return p.stdout, p.returncode


# census script: BASE = dirname(dirname(script)), needs input/ next to it
census_dir = os.path.join(TMP, "censuskit")
os.makedirs(os.path.join(census_dir, "scripts"))
os.makedirs(os.path.join(census_dir, "input"))
for rel in ("obligations-prereg-11779.csv",
            "queue-drain-expectations.corrected.csv",
            "stage4-11779-census-expectations.txt"):
    shutil.copy(os.path.join(INPUT, rel), os.path.join(census_dir, "input", rel))
adapt_script(os.path.join(PUBSCRIPTS, "final_11779_census_owner.py"),
             os.path.join(census_dir, "scripts", "final_11779_census_owner.py"))

# obligations script: LANE points at the reconstruction (default OBLIG_CSV inside it)
obl_dir = os.path.join(TMP, "oblkit")
os.makedirs(os.path.join(obl_dir, "scripts"))
adapt_script(os.path.join(PUBSCRIPTS, "obligations_lane_side.py"),
             os.path.join(obl_dir, "scripts", "obligations_lane_side.py"))

pub_oblig1 = open(os.path.join(PUBVERIFY, "obligations-run1.log")).read()
pub_census1 = open(os.path.join(PUBVERIFY, "census-run1.log")).read()

obl1, rc1 = run_script(os.path.join(obl_dir, "scripts", "obligations_lane_side.py"))
obl2, rc2 = run_script(os.path.join(obl_dir, "scripts", "obligations_lane_side.py"))
cen1, rc3 = run_script(os.path.join(census_dir, "scripts", "final_11779_census_owner.py"))
cen2, rc4 = run_script(os.path.join(census_dir, "scripts", "final_11779_census_owner.py"))

with open(os.path.join(OUT, "obligations-rerun1.log"), "w") as f:
    f.write(obl1)
with open(os.path.join(OUT, "obligations-rerun2.log"), "w") as f:
    f.write(obl2)
with open(os.path.join(OUT, "census-rerun1.log"), "w") as f:
    f.write(cen1)
with open(os.path.join(OUT, "census-rerun2.log"), "w") as f:
    f.write(cen2)

rec(rc1 == 0 and rc2 == 0, "R4.obligations rerun exit 0 (x2)", "rc=%d,%d" % (rc1, rc2))
rec(obl1 == obl2, "R4.obligations rerun deterministic (run1==run2)")
rec(obl1 == pub_oblig1, "R4.obligations rerun == published obligations-run1.log (byte-exact)",
    "%d vs %d chars" % (len(obl1), len(pub_oblig1)))
rec(rc3 == 0 and rc4 == 0, "R4.census rerun exit 0 (x2)", "rc=%d,%d" % (rc3, rc4))
rec(cen1 == cen2, "R4.census rerun deterministic (run1==run2)")
rec(cen1 == pub_census1, "R4.census rerun == published census-run1.log (byte-exact)",
    "%d vs %d chars" % (len(cen1), len(pub_census1)))

shutil.rmtree(TMP)

print("\n".join(LINES))
print("REPO_RERUN_11779_OK=%d BAD=%d" % (OK, BAD))
sys.exit(0 if BAD == 0 else 1)
