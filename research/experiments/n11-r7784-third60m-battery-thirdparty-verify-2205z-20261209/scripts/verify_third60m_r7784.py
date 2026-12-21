#!/usr/bin/env python3
"""Third-party verification of the r7784 third-60M escalation battery.

Fresh checker written by the 2026-12-09 ~22:00Z long-term-lane session
(scheduled task, no mount write access). It deliberately shares no code
with the battery script (third60m.sh) or with any published kit script;
it parses the pre-registration blob (commit 71cf1999, pushed BEFORE
launch) and re-derives every expectation from it, then checks the
battery outputs on the synced knowledge root against those forms.

Primary data provenance: the battery dir and the 11426 lane dir inside
the synced knowledge root are the mount session's own outputs, NOT
repo-published blobs (disclosed; the mount kit, when published, is the
cross-read target for the chain owner).

Verdicts are NOT consumed; r7784 remains adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only. 11x11 empty board UNKNOWN.
"""
import hashlib
import os
import re
import sys

KR = os.environ.get(
    "KYOUEN_KR",
    "/home/user/knowledge/kyouen-research",
)
LANE = os.path.join(KR, "_n11-187th-class11426-lane")
BAT = os.path.join(KR, "_n11-r7784-third60m-battery-20261209")
PREREG = os.environ.get(
    "PREREG", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "input", "prereg-71cf1999.md")
)
PREREG_BLOB_SHA1 = "dd9668f21eadd2c0eac3c703ca55f2a508b4169e"

ok_count = 0
bad_count = 0
lines = []


def check(cid, cond, detail):
    global ok_count, bad_count
    if cond:
        ok_count += 1
        lines.append(f"OK {cid} {detail}")
    else:
        bad_count += 1
        lines.append(f"BAD {cid} {detail}")


def sha256_file(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def read_text(path):
    with open(path, "r", encoding="utf-8", newline="") as f:
        return f.read()


def git_blob_sha1(path):
    with open(path, "rb") as f:
        data = f.read()
    return hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()


# --- S0: pre-registration blob is the pinned repo blob -------------------
check("S0.1", os.path.isfile(PREREG), f"prereg file present {PREREG}")
blob = git_blob_sha1(PREREG) if os.path.isfile(PREREG) else ""
check("S0.2", blob == PREREG_BLOB_SHA1, f"prereg git-blob sha1 {blob[:16]} == pin {PREREG_BLOB_SHA1[:16]}")
pre = read_text(PREREG) if os.path.isfile(PREREG) else ""

# --- parse the pre-registration ------------------------------------------
pin_re = re.compile(r"^- ([-\w.]+) ([0-9a-f]{64})$", re.M)
pins = dict(pin_re.findall(pre))
check("S1.0", len(pins) == 6, f"prereg baseline pins parsed: {len(pins)} (expect 6)")

m_gate = re.search(r"\*\*WIN\(1\) @([\d,]+)\*\* \(r7784\.done `1 (\d+) (\d+)`", pre)
gate_verdict, gate_nodes, gate_cap = (1, int(m_gate.group(2)), int(m_gate.group(3))) if m_gate else (None, None, None)
check("S1.1", m_gate is not None, f"prereg gate form parsed: verdict=1 nodes={gate_nodes} cap={gate_cap}")

m_third = re.search(r"records `0 (\d+) (\d+) indef`", pre)
third_nodes, third_cap = (int(m_third.group(1)), int(m_third.group(2))) if m_third else (None, None)
check("S1.2", m_third is not None, f"prereg third-indef form parsed: nodes={third_nodes} cap={third_cap}")

m_key = re.search(r"key (\d+):0, legal (\d+)", pre)
key, legal = (m_key.group(1), int(m_key.group(2))) if m_key else (None, None)
check("S1.3", m_key is not None, f"prereg key/legal parsed: {key}:{legal}")

m_cap = re.search(r"--cap=(\d+)", pre)
cap60 = int(m_cap.group(1)) if m_cap else None
check("S1.4", cap60 == 60000000, f"prereg battery cap parsed: {cap60}")

m_fleet = re.search(r"08ea958ff59c3234", pre)
fleet_pin = pins.get("third_impl.js") if m_fleet else None
check("S1.5", fleet_pin is not None and len(fleet_pin) == 64, f"prereg fleet engine pin parsed: {str(fleet_pin)[:16]}")

# --- S2: baseline pins re-hashed from the lane dir ------------------------
lane_files = {
    "third_impl.js": os.path.join(LANE, "third", "third_impl.js"),
    "probe-worklist.csv": os.path.join(LANE, "input", "probe-worklist.csv"),
    "r7784.done": os.path.join(LANE, "output", "r7784.done"),
    "r7784.third.done": os.path.join(LANE, "output", "r7784.third.done"),
    "r7784.third.A.15000000": os.path.join(LANE, "output", "r7784.third.A.15000000"),
    "r7784.third.A.30000000": os.path.join(LANE, "output", "r7784.third.A.30000000"),
}
for name, path in lane_files.items():
    want = pins.get(name)
    got = sha256_file(path) if os.path.isfile(path) else "<missing>"
    check(f"S2.{name}", got == want, f"lane pin {name} {got[:16]} (prereg {str(want)[:16]})")

# --- S3: battery engine == lane engine == prereg fleet pin ---------------
bat_engine = os.path.join(BAT, "third", "third_impl.js")
got_bat = sha256_file(bat_engine) if os.path.isfile(bat_engine) else "<missing>"
check("S3.1", got_bat == pins.get("third_impl.js"), f"battery engine == lane engine pin ({got_bat[:16]})")
check("S3.2", got_bat == fleet_pin, f"battery engine == prereg fleet pin ({got_bat[:16]})")

# --- S4: worklist uniqueness + row fields ---------------------------------
wl = read_text(lane_files["probe-worklist.csv"])
rows = [r for r in wl.splitlines() if r.split(",")[0] == "7784"]
occ = sum(1 for r in wl.splitlines() if r.split(",")[2] == key)
check("S4.1", len(rows) == 1, f"worklist row 7784 count {len(rows)} (expect 1)")
if rows:
    f = rows[0].split(",")
    check("S4.2", f[2] == key and f[3] == "0" and f[4] == str(legal), f"worklist row fields key/hi/legal {f[2]}:{f[3]}/{f[4]}")
    check("S4.3", f[5] == "11426", f"worklist serving_class {f[5]} (expect 11426)")
check("S4.4", occ == 1, f"worklist key occurrence count {occ} (expect 1, no dupkey partner)")

# --- S5: facts file row ---------------------------------------------------
facts = read_text(os.path.join(LANE, "input", "rows7781-7839-facts.txt"))
frow = [r for r in facts.splitlines() if r.startswith("7784,")]
check("S5.1", len(frow) == 1 and frow[0] == f"7784,{key}:0,{legal}", f"facts row 7784: {frow}")

# --- S6: lane gate / third markers ----------------------------------------
done = read_text(lane_files["r7784.done"]).strip()
check("S6.1", done == f"1 {gate_nodes} {gate_cap}", f"r7784.done {done!r} == prereg gate form")
tdone = read_text(lane_files["r7784.third.done"]).strip()
check("S6.2", tdone == f"0 {third_nodes} {third_cap} indef", f"r7784.third.done {tdone!r} == prereg third form")

# --- S7: lane third A-side cap runs (deterministic runlimit) --------------
a15 = read_text(lane_files["r7784.third.A.15000000"]).strip().split(",")
a30 = read_text(lane_files["r7784.third.A.30000000"]).strip().split(",")
check("S7.1", a15[0] == "third" and a15[1] == "7784" and a15[5] == "0" and a15[6] == "15000001" and a15[11] == "runlimit:cap",
      f"third A 15M runlimit form: f6={a15[5]} f7={a15[6]} f12={a15[11]}")
check("S7.2", a30[0] == "third" and a30[1] == "7784" and a30[5] == "0" and a30[6] == "30000001" and a30[11] == "runlimit:cap",
      f"third A 30M runlimit form: f6={a30[5]} f7={a30[6]} f12={a30[11]}")
check("S7.3", a15[9] == key and a30[9] == key and a15[10] == "0" and a30[10] == "0", "third A cap runs key/hi fields")
# B skipped per lane protocol on deterministic runlimit
check("S7.4", not os.path.exists(os.path.join(LANE, "output", "r7784.third.B.15000000"))
      and not os.path.exists(os.path.join(LANE, "output", "r7784.third.B.30000000")),
      "no r7784.third.B.* in lane dir (B skipped per protocol)")

# --- S8: battery 60M outputs vs pre-registered forms ----------------------
def fields(side):
    p = os.path.join(BAT, "output", f"r7784.third.{side}.60000000")
    return read_text(p).strip().split(",") if os.path.isfile(p) else None

A, B = fields("A"), fields("B")
check("S8.1", A is not None and B is not None, "battery A/B 60M outputs present")
if A and B:
    check("S8.2", A[0] == "third" and A[1] == "7784" and A[2] == "5" and A[3] == str(legal) and A[4] == str(legal),
          f"A header fields third,7784,5,{legal},{legal}")
    check("S8.3", A[9] == key and A[10] == "0", f"A key/hi {A[9]}:{A[10]}")
    check("S8.4", B[0] == "third" and B[1] == "7784" and B[2] == "5" and B[3] == str(legal) and B[4] == str(legal),
          f"B header fields third,7784,5,{legal},{legal}")
    check("S8.5", B[9] == key and B[10] == "0", f"B key/hi {B[9]}:{B[10]}")
    # decisive form: field6 == gate verdict, field7 <= cap, field12 clean
    check("S8.6", A[5] == str(gate_verdict), f"A field6 {A[5]} == gate verdict {gate_verdict}")
    check("S8.7", int(A[6]) <= cap60, f"A nodes {A[6]} <= cap {cap60}")
    check("S8.8", A[11] == "clean", f"A field12 {A[11]}")
    check("S8.9", B[5] == str(gate_verdict), f"B field6 {B[5]} == gate verdict {gate_verdict}")
    check("S8.10", int(B[6]) <= cap60, f"B nodes {B[6]} <= cap {cap60}")
    check("S8.11", B[11] == "clean", f"B field12 {B[11]}")
    check("S8.12", A[5] != "0" or A[6] != str(cap60 + 1), "decisive form, not the indef form")
    # A/B pair-identical on fields 1-8,10- (field 9 = wall may differ)
    fa = [f for i, f in enumerate(A) if i not in (8,)]
    fb = [f for i, f in enumerate(B) if i not in (8,)]
    check("S8.13", fa == fb, "A/B pair-identical on fields 1-8,10- (wall excluded)")
    check("S8.14", A[8] != B[8], f"A/B wall differs (A {A[8]} vs B {B[8]}) as independent runs")
    # escalation monotonicity: 15M runlimit < 30M runlimit < 60M decisive
    check("S8.15", int(a15[6]) < int(a30[6]) < int(A[6]) and int(A[6]) > third_cap,
          f"node monotonicity {a15[6]} < {a30[6]} < {A[6]} (> 30M cap, explains the runlimit)")
    check("S8.16", a15[12] == a30[12] == A[12] == B[12] and a15[12].startswith("quads="),
          f"quads constant across all four runs ({A[12]})")

# --- S9: .err files benign ------------------------------------------------
for side in ("A", "B"):
    p = os.path.join(BAT, "output", f"r7784.third.{side}.60000000.err")
    body = read_text(p) if os.path.isfile(p) else ""
    benign = all(("UNDICI" in ln or "trace-warnings" in ln or ln.strip() == "") for ln in body.splitlines())
    check(f"S9.{side}", benign, f"{side}.err benign ({len(body)} bytes, UNDICI warning only)")

# --- S10: battery log consistency -----------------------------------------
blog = read_text(os.path.join(BAT, "output", "third60m.log"))
check("S10.1", "THIRD60M_START" in blog and f"third={fleet_pin[:16]}" in blog, "log THIRD60M_START engine pin")
if A and B:
    check("S10.2", f"r7784 A done: {','.join(A[:12])}" in blog,
          "log A done line == raw A fields 1-12")
    check("S10.3", f"r7784 B done: {','.join(B[:12])}" in blog, "log B done line == raw B fields 1-12")
    check("S10.4", f"r7784 third pair node-identical (fields 1-8,10-): {A[5]},{A[6]}" in blog,
          "log pair-identical line")
    check("S10.5", "r7784 PAIR_VERDICT identical" in blog, "log PAIR_VERDICT identical")
check("S10.6", "THIRD60M_ALL_COMPLETE" in blog, "log THIRD60M_ALL_COMPLETE")

# --- S11: lane log r7784 lines ---------------------------------------------
llog = read_text(os.path.join(LANE, "output", "lane11426.log"))
check("S11.1", f"START r7784 key={key}:0 legal={legal}" in llog, "lane log r7784 START line")
check("S11.2", "r7784 15M 4/4 INDET -> 30M escalation" in llog, "lane log r7784 15M INDET escalation")
check("S11.3", f"r7784 30M 4/4 node-exact result={gate_verdict} nodes={gate_nodes}" in llog, "lane log r7784 30M node-exact")
check("S11.4", "r7784 third INDET at 30M" in llog, "lane log r7784 third INDET at 30M")
check("S11.5", "LANE11426_START" in llog and f"third={fleet_pin[:16]}" in llog, "lane log LANE11426_START engine pin")

# --- summary ---------------------------------------------------------------
lines.append(f"SUMMARY THIRD60M_R7784_VERIFY_OK={ok_count} BAD={bad_count}")
out = "\n".join(lines) + "\n"
sys.stdout.write(out)
with open(os.environ.get("OUTFILE", "/dev/null"), "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
sys.exit(0 if bad_count == 0 else 1)
