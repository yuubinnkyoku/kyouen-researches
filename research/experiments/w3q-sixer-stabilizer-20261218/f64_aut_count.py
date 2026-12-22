"""|Aut_F64(66880)| by complete structured enumeration (K2971).

F64 class of 66880: [66880,66881,67144,67145,69968] (F64 closure component);
geometry 4545 points, 27 F64-lines, 45 F64-Eckardt points (5 per line).

Geometry is dumped by a C++ helper (f64_geom_dump.cpp; lines by packed 24-bit
4-point pair test, Eckardt = points on 3 lines).  The enumeration is the same
structured frame enumeration as f16_aut_count.py (T = S, no early exit):
  basis: 2 Eckardt on a line l1 + 2 Eckardt on a skew line l2;
  for each target tuple Q: r1=c1/c0, r2=c3/c2 from the 3-element coordinate
  sets of the remaining Eckardt points of the lines; c2 from the linear
  tangent-plane condition (degenerate branch: all 63 nonzero c2);
  sample 12 points filter, then exact polynomial identity F(Mx)=lambda F(x).

Writes output/f64_aut_count_66880.json.
"""
import json
import os
import struct
import subprocess
import sys
import time
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import census  # noqa: E402
import f64_base_change_geometry as G64  # noqa: E402

OUT = os.path.join(HERE, "output")
DATA = os.path.join(OUT, "_f64_aut_data.bin")
EXE = os.path.join(OUT, "f64_geom_dump.exe")
CPP = os.path.join(HERE, "f64_geom_dump.cpp")

ADD = G64.ADD
MUL = G64.MUL
PTS = G64.PTS
MONO = G64.MONO
SIZE = 64
INV = [0] + [next(b for b in range(1, SIZE) if MUL[a][b] == 1) for a in range(1, SIZE)]
REP = 66880


def sum2(xs):
    s = 0
    for x in xs:
        s = ADD[s][x]
    return s


def mat_inv(A):
    a = [list(row) + [1 if i == j else 0 for j in range(4)] for i, row in enumerate(A)]
    for col in range(4):
        piv = None
        for r in range(col, 4):
            if a[r][col]:
                piv = r
                break
        if piv is None:
            return None
        a[col], a[piv] = a[piv], a[col]
        iv = INV[a[col][col]]
        a[col] = [MUL[iv][x] for x in a[col]]
        for r in range(4):
            if r != col and a[r][col]:
                f = a[r][col]
                a[r] = [ADD[a[r][c]][MUL[f][a[col][c]]] for c in range(8)]
    return [row[4:] for row in a]


def poly_mul(p, q):
    r = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            e = (e1[0] + e2[0], e1[1] + e2[1], e1[2] + e2[2], e1[3] + e2[3])
            r[e] = ADD[r.get(e, 0)][MUL[c1][c2]]
    return {e: c for e, c in r.items() if c}


def transform_cubic(mask, M):
    lin = []
    for i in range(4):
        lin.append({tuple(1 if k == j else 0 for k in range(4)): M[i][j]
                    for j in range(4) if M[i][j]})
    out = {}
    for j, e in enumerate(MONO):
        if (mask >> j) & 1:
            p = {(0, 0, 0, 0): 1}
            for i in range(4):
                for _ in range(e[i]):
                    p = poly_mul(p, lin[i])
            for ee, c in p.items():
                out[ee] = ADD[out.get(ee, 0)][c]
    return {e: c for e, c in out.items() if c}


def proportional_ok(tr, Smask):
    ss = {MONO[j]: 1 for j in range(20) if (Smask >> j) & 1}
    lam = None
    for e in set(tr) | set(ss):
        a = tr.get(e, 0)
        b = ss.get(e, 0)
        if b == 0:
            if a:
                return None
        else:
            if a == 0:
                return None
            r = MUL[a][INV[b]]
            if lam is None:
                lam = r
            elif lam != r:
                return None
    return lam


def grad(c, p):
    out = []
    for i in range(4):
        s = 0
        for j, e in enumerate(MONO):
            if ((c >> j) & 1) and (e[i] & 1):
                v = 1
                for k in range(4):
                    for _ in range(e[k] - (1 if k == i else 0)):
                        v = MUL[v][p[k]]
                s = ADD[s][v]
        out.append(s)
    return tuple(out)


def dump_geometry():
    t0 = time.time()
    F = census.field(64)
    mul = bytearray(64 * 64)
    add = bytearray(64 * 64)
    for a in range(64):
        for b in range(64):
            mul[a * 64 + b] = F.mul(a, b)
            add[a * 64 + b] = F.add(a, b)
    mono = census.MONO
    with open(DATA, "wb") as fh:
        fh.write(struct.pack("<i", len(PTS)))
        fh.write(bytes(x for p in PTS for x in p))
        fh.write(bytes(x for e in mono for x in e))
        fh.write(bytes(mul))
        fh.write(bytes(add))
        fh.write(struct.pack("<i", 1))
        fh.write(struct.pack("<I", REP))
    subprocess.run(["g++", "-O2", "-std=c++17", "-o", EXE, CPP], check=True)
    print("compiled dump %.1fs" % (time.time() - t0), flush=True)
    proc = subprocess.run([EXE, DATA], check=True, stdout=subprocess.PIPE)
    print("dump ran %.1fs" % (time.time() - t0), flush=True)
    text = proc.stdout.decode()
    xpts = []
    lines = []
    eck = []
    for line in text.splitlines():
        p = line.split()
        if not p:
            continue
        if p[0] == "REP":
            assert int(p[1]) == REP and int(p[2]) == 4545 and int(p[3]) == 27, p
        elif p[0] == "XP":
            xpts.append(int(p[1]))
        elif p[0] == "LINE":
            lines.append(set(int(x) for x in p[1:]))
        elif p[0] == "ECK":
            eck = [int(x) for x in p[1:]]
    assert len(xpts) == 4545 and len(lines) == 27 and len(eck) == 45
    for l in lines:
        assert len(l) == 65 and sum(1 for p in l if p in set(eck)) == 5
    for f in (DATA, EXE):
        try:
            os.remove(f)
        except OSError:
            pass
    return {"xpts": xpts, "lines": lines, "eck": set(eck)}


def main():
    t0 = time.time()
    G = dump_geometry()
    xpts = G["xpts"]
    lines = G["lines"]
    eck = G["eck"]

    def coord_in_line(E0, E1, E2):
        v0 = PTS[E0]
        v1 = PTS[E1]
        v2 = PTS[E2]
        for t in range(SIZE):
            v = tuple(ADD[v0[k]][MUL[t][v1[k]]] for k in range(4))
            lam = None
            ok = True
            for k in range(4):
                if v[k] == 0:
                    if v2[k] != 0:
                        ok = False
                        break
                else:
                    if v2[k] == 0:
                        ok = False
                        break
                    r = MUL[v2[k]][INV[v[k]]]
                    if lam is None:
                        lam = r
                    elif lam != r:
                        ok = False
                        break
            if ok:
                return t
        return None

    pairs = []
    for li, l in enumerate(lines):
        es = sorted(p for p in l if p in eck)
        assert len(es) == 5
        for E0 in es:
            for E1 in es:
                if E0 == E1:
                    continue
                A = frozenset(coord_in_line(E0, E1, E2) for E2 in es
                              if E2 not in (E0, E1))
                assert len(A) == 3 and None not in A
                pairs.append((E0, E1, li, A))
    # ratio candidate multiplicity histogram
    rm = defaultdict(int)
    for i in range(len(pairs)):
        pass
    print("pairs", len(pairs), flush=True)

    def skew_lines(li):
        ls = lines[li]
        return [j for j in range(len(lines)) if j != li and not (lines[j] & ls)]

    l1 = 0
    P01 = [p for p in pairs if p[2] == l1][0]
    l2 = skew_lines(l1)[0]
    P23 = [p for p in pairs if p[2] == l2][0]
    P0, P1 = P01[0], P01[1]
    P2, P3 = P23[0], P23[1]
    A1S, A2S = P01[3], P23[3]
    basis = [PTS[P0], PTS[P1], PTS[P2], PTS[P3]]
    BS = [[basis[j][i] for j in range(4)] for i in range(4)]
    BSinv = mat_inv(BS)
    assert BSinv is not None
    gP0 = grad(REP, PTS[P0])
    TP0 = {q for q in xpts if sum2([MUL[gP0[k]][PTS[q][k]] for k in range(4)]) == 0}
    R = min(q for q in eck if q in TP0 and q not in lines[l1])
    cR = tuple(sum2([MUL[BSinv[i][j]][PTS[R][j]] for j in range(4)]) for i in range(4))
    gradG = {q: grad(REP, PTS[q]) for q in eck}
    skew = {i: skew_lines(i) for i in range(len(lines))}
    byline = defaultdict(list)
    for p in pairs:
        byline[p[2]].append(p)
    n = len(xpts)
    sample = [xpts[(i * 53) % n] for i in range(12)]
    csamp = [tuple(sum2([MUL[BSinv[i][j]][PTS[x][j]] for j in range(4)])
                   for i in range(4)) for x in sample]
    print("basis", [P0, P1, P2, P3], "R", R, "cR", cR, flush=True)

    def rcounts(Aset):
        return sum(1 for r in range(1, SIZE)
                   if {MUL[r][a] for a in Aset} == Aset)

    tested = 0
    hits = []
    hits_lam = defaultdict(int)
    t1 = time.time()
    for (Q0, Q1, l1T, A1T) in pairs:
        r1s = [r for r in range(1, SIZE)
               if {MUL[r][a] for a in A1S} == A1T]
        if not r1s:
            continue
        gQ0 = gradG[Q0]
        for l2T in skew[l1T]:
            for (Q2, Q3, _, A2T) in byline[l2T]:
                r2s = [r for r in range(1, SIZE)
                       if {MUL[r][a] for a in A2S} == A2T]
                if not r2s:
                    continue
                q0v = PTS[Q0]
                q2v = PTS[Q2]
                q3v = PTS[Q3]
                for r1 in r1s:
                    q1v = tuple(MUL[r1][v] for v in PTS[Q1])
                    for r2 in r2s:
                        a = tuple(ADD[MUL[cR[0]][q0v[k]]][MUL[cR[1]][q1v[k]]]
                                  for k in range(4))
                        b = tuple(ADD[MUL[cR[2]][q2v[k]]]
                                  [MUL[cR[3]][MUL[r2][q3v[k]]]]
                                  for k in range(4))
                        ga = sum2([MUL[gQ0[k]][a[k]] for k in range(4)])
                        gb = sum2([MUL[gQ0[k]][b[k]] for k in range(4)])
                        if gb != 0:
                            c2 = MUL[ga][INV[gb]]
                            c2list = [c2] if c2 != 0 else []
                        elif ga == 0:
                            c2list = list(range(1, SIZE))
                        else:
                            continue
                        for c2 in c2list:
                            tested += 1
                            cols = [q0v, q1v,
                                    tuple(MUL[c2][v] for v in q2v),
                                    tuple(MUL[MUL[c2][r2]][v] for v in q3v)]
                            ok = True
                            for c in csamp:
                                y = tuple(sum2([MUL[cols[k][i]][c[k]]
                                                for k in range(4)])
                                          for i in range(4))
                                if G64.Fval(REP, y) != 0:
                                    ok = False
                                    break
                            if not ok:
                                continue
                            M = [[sum2([MUL[cols[k][i]][BSinv[k][j]]
                                        for k in range(4)]) for j in range(4)]
                                 for i in range(4)]
                            tr = transform_cubic(REP, M)
                            lam = proportional_ok(tr, REP)
                            if lam is not None and lam != 0:
                                hits.append({"lambda": lam, "M": M,
                                             "Q": [Q0, Q1, Q2, Q3],
                                             "r1": r1, "r2": r2, "c2": c2})
                                hits_lam[lam] += 1
    dt = time.time() - t1
    out = {
        "rep": REP,
        "n_aut_f64": len(hits),
        "n_candidates_tested": tested,
        "seconds": round(time.time() - t0, 1),
        "seconds_loop": round(dt, 1),
        "lambdas": dict(sorted(hits_lam.items())),
        "basis": [P0, P1, P2, P3],
        "n_xpts": len(xpts),
        "all_hits": hits,
    }
    with open(os.path.join(OUT, "f64_aut_count_66880.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("rep", REP, "|Aut_F64| =", len(hits), " tested", tested,
          " time %.1fs" % (time.time() - t0))
    print(" lambdas:", dict(hits_lam))
    return out


if __name__ == "__main__":
    main()
