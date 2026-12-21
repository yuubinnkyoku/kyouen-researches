#!/usr/bin/env python3
"""verify_laneside.py -- independent third-party verification of the
class-20417 and class-20423 lane obligations (0900z session, 2026-12-12).

Usage:
  python3 scripts/verify_laneside.py 20417
  python3 scripts/verify_laneside.py 20423
  RAW_DIR=... python3 scripts/verify_laneside.py 20417   (self-contained mode)

Checks, node-exactly, the pinned obligation rows of the running lanes
against the pins registered by the staged READMEs, the 0535z prereg
groundwork kit (r1995/r1994 stale-README corrections), the 0700z
r6717/r6723 value-pin addendum (FW3/FW4), and the 0835z 19299
forward value-pin kit (OB-d, commit b65252c5):

class 20417 (rows 6840-6897, lane _n11-182nd-class20417-lane):
  OB-a r6849==r842  (16901):  gate 2 @6,115,460;   third 2 @7,010,880 pair-identical
  OB-b r6851==r1995 (16686):  gate 2 @4,159,179;   third 2 @4,778,031 pair-identical
  OB-c r6869==r6723 (18683):  gate 2 @4,719,242;   third 2 @5,449,443 pair-identical
  OB-d r6876==r6838 (19299):  gate 2 @5,873,953;   third 2 @6,805,505 pair-identical
  OB-e r6884==r912  (19749):  gate 2 @2,448,637;   third 2 @2,748,333 pair-identical
  record-only: r6894==r8248 (20418), r6896==r6951 (20423 mutual pair)

class 20423 (rows 6898-6955, lane _n11-183rd-class20423-lane):
  OB-a r6907==r835  (16901):  gate 2 @5,755,092;   third 2 @6,623,275 pair-identical
  OB-b r6909==r1994 (16686):  gate 2 @5,181,462;   third 2 @5,984,537 pair-identical
  OB-c r6927==r6717 (18683):  gate 2 @12,132,825;  third 2 @14,301,147 pair-identical
  OB-d r6936==r6837 (19299):  gate 2 @5,494,263;   third 2 @6,297,139 pair-identical
  OB-e r6942==r914  (19749):  gate 2 @2,731,189;   third 2 @3,078,646 pair-identical
  OB-f r6951==r6896 (20417): MUTUAL PAIR, record-only until both lanes land
  record-only: r6952==r8252 (20418)

Rules (per the lane protocol and prior laneside xcheck precedents):
  - gate node-exactness: replay fields 4-8 (legal,is_or,budget,result,nodes)
    across pp1..pp4 at the resolving cap; wall_s (field 9) EXCLUDED.
  - third pair identity: fields 1-8,10- of third.A vs third.B at the
    resolving cap (wall_s field 9 EXCLUDED); 'clean' flag required.
  - key/legal echo: facts file vs replay fields 10-11 and third fields 10-11.
  - PENDING (not BAD) for rows whose raws have not landed yet.
  - Read-only: this verifier never writes into the lane dir.

Modes:
  default        live mount (LANE20417_DIR / LANE20423_DIR envs override)
  RAW_DIR=...   self-contained: read primary raws from a kit input dir
                (same file names as the lane output dir). The worklist and
                facts file are mount-only (kit-excluded per the 0730z
                convention); their absence is a NOTE, not a BAD.
  --worklist    require the worklist sha256 check (BAD if absent).

Deterministic: no timestamps, no wall_s comparisons; run twice and diff.
Exit code: 0 iff BAD == 0.
"""
import hashlib
import os
import sys

WORKLIST_SHA256 = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"

MOUNT = "/home/user/knowledge/kyouen-research"

LANES = {
    "20417": {
        "dir": os.environ.get("LANE20417_DIR", MOUNT + "/_n11-182nd-class20417-lane"),
        "facts": "rows6840-6897-facts.txt",
        "obligations": [
            ("6849", "OB-a r6849==r842 (class 16901)", "6115460", "7010880",
             "1152921642045800448", "66112", "86"),
            ("6851", "OB-b r6851==r1995 (class 16686, 0535z stale-README correction pin)",
             "4159179", "4778031", "1154047541952643072", "66048", "92"),
            ("6869", "OB-c r6869==r6723 (class 18683, 0700z FW4 pin)",
             "4719242", "5449443", "1152921642046849024", "66048", "98"),
            ("6876", "OB-d r6876==r6838 (class 19299, 0835z forward pin b65252c5)",
             "5873953", "6805505", "1152921643119542272", "66048", "100"),
            ("6884", "OB-e r6884==r912 (class 19749)", "2448637", "2748333",
             "1152922741557428224", "66048", "84"),
        ],
        "record_only": [
            ("6894", "r6894==r8248 (class 20418, unmeasured partner)"),
            ("6896", "r6896==r6951 (class 20423 mutual pair, r1717 intra-block)"),
        ],
    },
    "20423": {
        "dir": os.environ.get("LANE20423_DIR", MOUNT + "/_n11-183rd-class20423-lane"),
        "facts": "rows6898-6955-facts.txt",
        "obligations": [
            ("6907", "OB-a r6907==r835 (class 16901)", "5755092", "6623275",
             "1155454779414020096", "131072", "90"),
            ("6909", "OB-b r6909==r1994 (class 16686, 0535z stale-README correction pin)",
             "5181462", "5984537", "1155173304437309440", "131328", "94"),
            ("6927", "OB-c r6927==r6717 (class 18683, 0700z FW3 pin)",
             "12132825", "14301147", "1152921642046849024", "67109376", "100"),
            ("6936", "OB-d r6936==r6837 (class 19299, 0835z forward pin b65252c5)",
             "5494263", "6297139", "1152921643119542272", "67109376", "98"),
            ("6942", "OB-e r6942==r914 (class 19749)", "2731189", "3078646",
             "1153062243168944128", "589824", "82"),
        ],
        "record_only": [
            ("6951", "OB-f r6951==r6896 (class 20417 MUTUAL PAIR, record-only until both land)"),
            ("6952", "r6952==r8252 (class 20418, unmeasured partner)"),
        ],
    },
}

ok = 0
bad = 0
pending = 0
lines = []


def out(s):
    lines.append(s)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_text(path):
    with open(path, "r", errors="replace") as f:
        return f.read()


def parse_replay(outdir, row, cap, pp):
    path = os.path.join(outdir, "r%s.%s.pp%d.out" % (row, cap, pp))
    if not os.path.exists(path):
        return None
    for ln in read_text(path).splitlines():
        if ln.startswith("replay,"):
            f = ln.split(",")
            # replay,id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
            if len(f) < 11 or f[0] != "replay":
                return None
            return (f[3], f[4], f[5], f[6], f[7], f[9], f[10])
    return None


def parse_third(outdir, row, cap, which):
    path = os.path.join(outdir, "r%s.third.%s.%s" % (row, which, cap))
    if not os.path.exists(path):
        return None
    ln = read_text(path).strip()
    f = ln.split(",")
    # 1=third 2=row 3=stones 4=legalA 5=legalB 6=result 7=nodes 8=counter2
    # 9=wallS 10=key_lo 11=key_hi 12=clean 13=quads 14=ttOverwrites 15=memoPower
    if len(f) < 12 or f[0] != "third":
        return None
    return f


def check_row(outdir, row, kind, gnodes_pin, tnodes_pin, klo, khi, legal):
    global ok, bad, pending
    pre = "ROW r%s (%s)" % (row, kind)
    done = os.path.join(outdir, "r%s.done" % row)
    tdone = os.path.join(outdir, "r%s.third.done" % row)
    if not (os.path.exists(done) and os.path.exists(tdone)):
        pending += 1
        out("PENDING %s -- lane raws not landed yet (no claim)" % pre)
        return
    dmark = read_text(done).split()
    tmark = read_text(tdone).split()
    if len(dmark) < 3:
        bad += 1
        out("BAD %s -- malformed .done marker [%s]" % (pre, " ".join(dmark)))
        return
    gres, gnodes, gcap = dmark[0], dmark[1], dmark[2]
    row_ok = True

    # ---- gate pin (all obligation pins are 15M-scoped; escalation = deviation) ----
    if (gres, gnodes, gcap) != ("2", gnodes_pin, "15000000"):
        bad += 1
        row_ok = False
        out("BAD %s -- gate pin MISMATCH: lane [%s %s %s] vs pin [2 %s 15000000]"
            % (pre, gres, gnodes, gcap, gnodes_pin))
    # ---- gate 4/4 node-exact at the resolving cap ----
    passes = []
    for pp in (1, 2, 3, 4):
        r = parse_replay(outdir, row, gcap, pp)
        if r is None:
            bad += 1
            row_ok = False
            out("BAD %s -- gate pp%d missing/unparsable at cap=%s" % (pre, pp, gcap))
        else:
            passes.append(r)
    if len(passes) == 4:
        f48 = [(p[0], p[1], p[2], p[3], p[4]) for p in passes]
        if len(set(f48)) != 1:
            bad += 1
            row_ok = False
            out("BAD %s -- gate NOT node-exact (fields 4-8 differ): %s" % (pre, f48))
        else:
            p0 = passes[0]
            if (p0[3], p0[4]) != (gres, gnodes):
                bad += 1
                row_ok = False
                out("BAD %s -- gate marker vs replay mismatch" % pre)
            if (p0[5], p0[6]) != (klo, khi):
                bad += 1
                row_ok = False
                out("BAD %s -- gate key echo MISMATCH: replay %s:%s vs facts %s:%s"
                    % (pre, p0[5], p0[6], klo, khi))
            if p0[0] != legal:
                bad += 1
                row_ok = False
                out("BAD %s -- gate legal echo MISMATCH: replay %s vs facts %s" % (pre, p0[0], legal))
            else:
                out("OK %s -- gate 4/4 node-exact @%s %s,%s,%s,%s,%s (wall_s excluded)"
                    % (pre, gcap, p0[0], p0[1], p0[2], p0[3], p0[4]))
    # ---- third pin + pair identity ----
    if len(tmark) >= 3:
        tres, tnodes, tcap = tmark[0], tmark[1], tmark[2]
        tpair = "pair-identical" if len(tmark) >= 4 and tmark[3] == "pair-identical" else "NO-PAIR-FLAG"
    else:
        bad += 1
        row_ok = False
        out("BAD %s -- malformed .third.done marker" % pre)
        tres = tnodes = tcap = None
    if tres is not None:
        if (tres, tnodes, tcap, tpair) != ("2", tnodes_pin, "15000000", "pair-identical"):
            bad += 1
            row_ok = False
            out("BAD %s -- third pin MISMATCH: lane [%s %s %s %s] vs pin [2 %s 15000000 pair-identical]"
                % (pre, tres, tnodes, tcap, tpair, tnodes_pin))
        A = parse_third(outdir, row, tcap, "A")
        B = parse_third(outdir, row, tcap, "B")
        if A is None or B is None:
            bad += 1
            row_ok = False
            out("BAD %s -- third A/B raw missing at cap=%s" % (pre, tcap))
        else:
            fa = [x for i, x in enumerate(A) if i != 8]  # fields 1-8,10- (skip wallS)
            fb = [x for i, x in enumerate(B) if i != 8]
            if fa != fb:
                bad += 1
                row_ok = False
                out("BAD %s -- third A/B NOT node-identical (fields 1-8,10-)" % pre)
            else:
                if (A[5], A[6]) != (tres, tnodes):
                    bad += 1
                    row_ok = False
                    out("BAD %s -- third marker vs raw mismatch" % pre)
                if (A[9], A[10]) != (klo, khi):
                    bad += 1
                    row_ok = False
                    out("BAD %s -- third key echo MISMATCH: %s:%s vs facts %s:%s"
                        % (pre, A[9], A[10], klo, khi))
                elif A[3] != legal or A[4] != legal:
                    bad += 1
                    row_ok = False
                    out("BAD %s -- third legal echo MISMATCH: %s/%s vs facts %s" % (pre, A[3], A[4], legal))
                elif A[11] != "clean":
                    bad += 1
                    row_ok = False
                    out("BAD %s -- third NOT clean: %s" % (pre, A[11]))
                else:
                    out("OK %s -- third A/B pair-identical @%s result=%s nodes=%s clean (wall_s excluded)"
                        % (pre, tcap, tres, tnodes))
    if row_ok:
        ok += 1


def record_row(outdir, row, kind):
    global pending
    done = os.path.join(outdir, "r%s.done" % row)
    tdone = os.path.join(outdir, "r%s.third.done" % row)
    if not (os.path.exists(done) and os.path.exists(tdone)):
        pending += 1
        out("PENDING ROW r%s (%s) -- not landed yet (record-only, no pin)" % (row, kind))
        return
    d = read_text(done).split()
    t = read_text(tdone).split()
    out("NOTE ROW r%s (%s) measured: gate [%s] third [%s] -- recorded for future pin registration, NOT judged"
        % (row, kind, " ".join(d), " ".join(t)))


def main():
    global ok, bad, pending
    lane_id = sys.argv[1] if len(sys.argv) > 1 else "20417"
    if lane_id not in LANES:
        sys.stderr.write("unknown lane id %s (use 20417 or 20423)\n" % lane_id)
        sys.exit(2)
    cfg = LANES[lane_id]
    lane = cfg["dir"]
    rawdir = os.environ.get("RAW_DIR")
    outdir = rawdir if rawdir else os.path.join(lane, "output")
    require_worklist = "--worklist" in sys.argv
    out("verify_laneside.py (third-party, 0900z session) lane=%s" % lane_id)
    out("mode: %s" % ("self-contained RAW_DIR=%s" % rawdir if rawdir else "live mount %s" % outdir))

    # k18 calibration marker (RAW_DIR kits carry lane-prefixed copies:
    # 20417.k18cal.gate.ok / 20423.k18cal.gate.ok)
    k = os.path.join(outdir, "k18cal.gate.ok")
    if not os.path.exists(k):
        k = os.path.join(outdir, "%s.k18cal.gate.ok" % lane_id)
    if os.path.exists(k) and read_text(k).strip() == "ok":
        out("OK k18cal gate marker present (lane-side calibration)")
    else:
        bad += 1
        out("BAD k18cal gate marker missing/not-ok")

    facts = {}
    fpath = os.path.join(lane, "input", cfg["facts"])
    if os.path.exists(fpath):
        for ln in read_text(fpath).splitlines():
            f = ln.strip().split(",")
            if len(f) == 3 and ":" in f[1]:
                parts = f[1].split(":")
                facts[f[0]] = (parts[0], parts[1], f[2])
        out("NOTE facts file: %d rows read" % len(facts))
    else:
        out("NOTE facts file absent (mount-only file, kit-excluded per the 0730z convention)")

    wl = os.path.join(lane, "input", "probe-worklist.csv")
    if os.path.exists(wl):
        s = sha256(wl)
        if s == WORKLIST_SHA256:
            out("OK pinned worklist sha256 %s" % s)
        else:
            bad += 1
            out("BAD worklist sha256 MISMATCH: %s" % s)
    elif require_worklist:
        bad += 1
        out("BAD worklist absent but --worklist required")
    else:
        out("NOTE worklist absent (mount-only, kit-excluded); not checked")

    for (row, kind, gnp, tnp, klo, khi, legal) in cfg["obligations"]:
        fct = facts.get(row)
        if fct and (fct[0], fct[1], fct[2]) != (klo, khi, legal):
            bad += 1
            out("BAD ROW r%s -- facts mismatch: %s vs pin %s:%s/%s" % (row, fct, klo, khi, legal))
            continue
        check_row(outdir, row, kind, gnp, tnp, klo, khi, legal)

    for (row, kind) in cfg["record_only"]:
        record_row(outdir, row, kind)

    # ---- cross-lane mutual pair r6896 (20417) == r6951 (20423): same key,
    #      both measured by their own lanes with the same pinned engines and
    #      caps -> the raw values MUST be node-identical across lanes. ----
    if lane_id == "20423" and not rawdir:
        other = os.path.join(LANES["20417"]["dir"], "output")
        d17 = os.path.join(other, "r6896.done")
        d23 = os.path.join(outdir, "r6951.done")
        if os.path.exists(d17) and os.path.exists(d23):
            m17 = read_text(d17).split()
            m23 = read_text(d23).split()
            if m17[:3] == m23[:3] and len(m17) >= 3:
                t17 = read_text(os.path.join(other, "r6896.third.done")).split()
                t23 = read_text(os.path.join(outdir, "r6951.third.done")).split()
                if t17[:3] == t23[:3] and t17[3:4] == ["pair-identical"] == t23[3:4]:
                    A17 = parse_third(other, "6896", t17[2], "A")
                    A23 = parse_third(outdir, "6951", t23[2], "A")
                    fa = [x for i, x in enumerate(A17) if i != 8]
                    fb = [x for i, x in enumerate(A23) if i != 8]
                    if fa == fb:
                        out("OK MUTUAL PAIR r6896==r6951 -- gate [%s] and third A raws node-identical across the two lanes (same key, same engines)"
                            % " ".join(m17[:3]))
                        ok += 1
                    else:
                        bad += 1
                        out("BAD MUTUAL PAIR r6896==r6951 -- third A raws DIFFER across lanes: %s vs %s" % (fa, fb))
                else:
                    bad += 1
                    out("BAD MUTUAL PAIR r6896==r6951 -- markers differ: 20417 [%s|%s] vs 20423 [%s|%s]"
                        % (" ".join(m17), " ".join(t17), " ".join(m23), " ".join(t23)))
            else:
                bad += 1
                out("BAD MUTUAL PAIR r6896==r6951 -- gate markers differ: 20417 [%s] vs 20423 [%s]"
                    % (" ".join(m17), " ".join(m23)))
        else:
            pending += 1
            out("PENDING MUTUAL PAIR r6896==r6951 -- both sides not landed yet")

    out("FINAL%sLANESIDE_OK=%d BAD=%d PENDING=%d" % (lane_id, ok, bad, pending))
    txt = "\n".join(lines) + "\n"
    sys.stdout.write(txt)
    sys.exit(0 if bad == 0 else 1)


if __name__ == "__main__":
    main()
