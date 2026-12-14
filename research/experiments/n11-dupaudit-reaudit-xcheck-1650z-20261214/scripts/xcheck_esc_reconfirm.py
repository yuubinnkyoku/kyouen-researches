#!/usr/bin/env python3
"""xcheck_esc_reconfirm.py -- third-party independent xcheck of the esc4725
battery lane re-confirmation kit (95139dee,
research/experiments/n11-esc4725-lane-reconfirm-1530z-20261214).

Independent reimplementation (zero import from esc_reconfirm.py):
  X0 transport sha256 of the 3 kit files vs MANIFEST (done by caller)
  X1 published verifier re-run (done by caller, 2x byte-identical)
  X2 ESC transcription table vs the esc4725 bank raws (esc.done / esc.gate,
     per-row, mount) -- the published verifier trusts the transcription;
     this xcheck re-reads the bank
  X3 esc bank gate 4-pass node-exactness per row (pp1..pp4 fields 4-8)
  X4 lane4725 raws re-parsed independently; all 29 checks re-derived
     (INDET/cap logic reimplemented)
  X5 lane third A/B pair identity for the 7 rows (fields 1-8,10-)
"""
import hashlib
import os
import re
import sys

KM = os.environ.get("XCHECK_KM", "/home/user/knowledge/kyouen-research")
LANE = os.path.join(KM, "_n11-175th-class4725-lane", "output")
ESC = os.path.join(KM, "_n11-4725-4137-residue-esc-0845z-20261214-bank", "esc4725")
ROWS = [2348, 2349, 2350, 2351, 2352, 2353, 2354]
CAP_ESC = 60000000

# transcription table from the published script (claims under test)
ESC_TABLE = {
    2348: (1, 40628988, 60000000, 1, 34048432),
    2349: (1, 21298718, 60000000, 1, 17645335),
    2350: (1, 53482469, 60000000, 1, 45536595),
    2351: (2, 3279600, 60000000, 2, 2905006),
    2352: (1, 13118150, 60000000, 1, 11205156),
    2353: (1, 15791476, 60000000, 1, 13439694),
    2354: (2, 3019966, 60000000, 2, 2682463),
}

checks = 0
bad = 0
out = []

def chk(cond, msg):
    global checks, bad
    checks += 1
    if not cond:
        bad += 1
        out.append(f"BAD {msg}")
    else:
        out.append(f"OK {msg}")

def read(p):
    with open(p) as f:
        return f.read()

def fields_of(path, prefix):
    for line in read(path).splitlines():
        if line.startswith(prefix):
            return line.split(",")
    raise ValueError(path)

for row in ROWS:
    et, en, ecap, eg, egn = ESC_TABLE[row]
    # X2: esc bank raws vs transcription
    ed = read(os.path.join(ESC, f"r{row}", f"r{row}.esc.done")).split()
    egate = read(os.path.join(ESC, f"r{row}", f"r{row}.esc.gate")).split()
    chk(int(ed[0]) == et and int(ed[1]) == en and int(ed[2]) == ecap,
        f"X2 r{row} esc.done {ed[0]}@{ed[1]} cap{ed[2]} == transcription {et}@{en} cap{ecap}")
    chk(int(egate[0]) == eg and int(egate[1]) == egn and int(egate[2]) == ecap,
        f"X2 r{row} esc.gate {egate[0]}@{egate[1]} == transcription {eg}@{egn}")
    m = re.search(r"gate (\d)/(\d+)", read(os.path.join(ESC, f"r{row}", f"r{row}.esc.done")))
    chk(m and int(m.group(1)) == eg and int(m.group(2)) == egn,
        f"X2 r{row} esc.done inline gate note agrees")
    # X3: esc bank gate 4-pass node-exactness
    passes = []
    for pp in (1, 2, 3, 4):
        fp = os.path.join(ESC, f"r{row}", f"r{row}.{CAP_ESC}.pp{pp}.out")
        f48 = fields_of(fp, "replay,")[3:8]
        passes.append(f48)
        chk(f48[2] == str(CAP_ESC), f"X3 r{row} esc pp{pp} budget {CAP_ESC}")
        chk(f48[3] in ("1", "2"), f"X3 r{row} esc pp{pp} decisive")
    chk(all(p == passes[0] for p in passes), f"X3 r{row} esc gate 4-pass node-exact")
    g = passes[0]
    chk(int(g[3]) == eg and int(g[4]) == egn, f"X3 r{row} esc gate raw == esc.gate {eg}@{egn}")
    # X4: lane raws, independent re-derivation
    lg = read(os.path.join(LANE, f"r{row}.done")).split()
    lres, lnodes, lcap = int(lg[0]), int(lg[1]), int(lg[2])
    lindef = "indef" in lg
    lt = read(os.path.join(LANE, f"r{row}.third.done")).split()
    tres, tnodes, tcap = int(lt[0]), int(lt[1]), int(lt[2])
    tpair = "pair-identical" in lt
    if lindef:
        chk(egn > lcap, f"X4 r{row} lane gate INDET@{lcap} consistent (esc {egn} > lane cap)")
    else:
        chk(lres == eg and lnodes == egn, f"X4 r{row} lane gate {lres}@{lnodes} == esc {eg}@{egn}")
    if (not tpair) and tres == 0:
        chk(en > tcap, f"X4 r{row} lane third INDET@{tcap} consistent (esc {en} > lane cap)")
    else:
        chk(tpair and tres == et and tnodes == en, f"X4 r{row} lane third {tres}@{tnodes} == esc {et}@{en}")
    if (not lindef) and lres in (1, 2) and tres in (1, 2):
        chk(lres == tres == et, f"X4 r{row} verdict {lres} agrees across lane gate/third + esc gate/third")
    # X5: lane third A/B pair identity (pair-identical rows); INDET rows have
    # only third.A (driver stops after an INDET A) -- verify that shape too
    ta_p = os.path.join(LANE, f"r{row}.third.A.{tcap}")
    tb_p = os.path.join(LANE, f"r{row}.third.B.{tcap}")
    if tpair:
        ta = fields_of(ta_p, "third,")
        tb = fields_of(tb_p, "third,")
        chk([f for i, f in enumerate(ta) if i != 8] == [f for i, f in enumerate(tb) if i != 8],
            f"X5 r{row} lane third A/B pair-identical (wallS excluded)")
    else:
        chk(os.path.isfile(ta_p) and not os.path.isfile(tb_p),
            f"X5 r{row} lane third INDET shape (A present, no B)")
        ta = fields_of(ta_p, "third,")
        chk(ta[5] == "0", f"X5 r{row} lane third.A INDET result 0 at cap {tcap}")

out.append("")
out.append(f"XCHECKESCRECONFIRM_OK checks={checks} BAD={bad}" if bad == 0 else f"XCHECKESCRECONFIRM_BAD checks={checks} BAD={bad}")
print("\n".join(out))
sys.exit(0 if bad == 0 else 1)
