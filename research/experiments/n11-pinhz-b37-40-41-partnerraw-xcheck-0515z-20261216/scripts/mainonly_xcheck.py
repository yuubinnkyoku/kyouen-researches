#!/usr/bin/env python3
"""mainonly_xcheck.py — partner-raw re-derivation xcheck of pin-horizon
b37/b40/b41 kits (n11-pinhz-b37-40-41-partnerraw-xcheck kit, 2026-12-16).

Fourth independent verification layer. The 0419z kit verified the
b37/b40/b41 chain against mount lane raws; the 0453z main-only kit
re-verified everything from main but took partner ledgers from the
drivers' own pinned values. THIS kit closes the remaining gap: it
re-derives the partner gate/third ledgers from the partner battery
host kits' raw-gate-passes.txt.part{1,2}of2 and raw-third.txt
published on main, and matches them node-for-node against the far-row
kit outputs — a partner-side evidence path that needs neither the
mount nor trust in the drivers' pinned constants.

Independently re-verifies, using ONLY files published on main:

  M  MANIFEST-sha256 of the three kits (full) and of the four partner
     battery host kits (subset: every present file must match its
     MANIFEST entry).
  B  Internal kit checks: output inventory, zero-byte .err, gate 4/4
     node-exact on replay fields 4-8, third A/B pair node-identical on
     fields 1-8,10- (wallS excluded), .done/.gate/.third.done agreement,
     input.csv printf form, worklist-line consistency, driver sha256
     pins, measure.log shape (marker line counts, fleet pins, claim sha
     prefixes, monotonic timestamps), absence of findings markers.
  X  Claim checks: research/log claim docs byte-identical to the
     claim-commit copies fetched at the pinned claim commits (evidence/
     claims), claim-before-measure (pinned committer date < driver
     START), claim sha prefix in the START line.
  C  Partner re-derivation (the new layer): partner gate 4/4 and third
     A/B ledgers re-derived from the partner battery host kits' raw
     files on main and matched node-for-node against the far-row kit
     outputs (b41: both the 15M INDET and 30M decisive gate batteries;
     partner third INDEF disclosures at the lane caps).

This checker shares no code with the published verify_pinhz{37,40,41}.py,
the 0419z xcheck scripts, or the 0453z mainonly_xcheck.py. All expected
values here are pinned constants re-derived from the claim documents'
pinned ledgers.

Usage: python3 mainonly_xcheck.py <repo-root>
  <repo-root> must contain research/experiments/<kits and host kits> and
  research/log/<claim docs>. The claim-commit evidence copies are read
  from this kit's evidence/claims/ (relative to this script:
  ../evidence/claims/).

Epistemic status: result=1/2 values are per-row df-pn gate results at the
pinned caps, NOT board verdicts. No verdicts are consumed; no win/loss
claims are made. The 11x11 empty board remains UNKNOWN.
"""

import hashlib
import os
import re
import sys

EMPTY_SHA = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
FLEET_BIN = "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb"
FLEET_THIRD = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"

EXP = "research/experiments"
LOG = "research/log"

KITS = {
    "b37": {
        "dir": EXP + "/n11-pinhorizon37-crosscap-0321z-20261216",
        "driver": "scripts/measure_pinhz37r.sh",
        "driver_sha": "29b6155aee96fec710d87621dacda43aba1f63a28af4afcd805d209db1991a14",
        "start_marker": "PINHZ37_START",
        "start_ts": "2026-12-16T03:21:39Z",
        "gate_cap": "15000000",
        "third_cap": "30000000",
        "rows": {
            "r8793": {
                "key": ("1153202979583823872", "16384"), "legal": "88",
                "gate48": "88,0,15000000,1,14248170",
                "third38": "5,88,88,1,16791979,9277993",
                "third_tail": "1153202979583823872,16384,clean,quads=95670,ttOverwrites=12597675,memoPower=22",
            },
            "r43784": {
                "key": ("1155173304957403136", "1081344"), "legal": "80",
                "gate48": "80,0,15000000,1,14413212",
                "third38": "5,80,80,1,17100117,9628484",
                "third_tail": "1155173304957403136,1081344,clean,quads=95670,ttOverwrites=12905813,memoPower=22",
            },
        },
        "log_counts": [
            ("PINHZ37_START", 1), ("PINHZ37R_START", 1), ("PINHZ37R_DONE", 1),
            ("START r8793", 1), ("r8793 SKIP (done)", 1), ("START r43784", 2),
            ("GATE_PARTNER_MATCH", 2), ("THIRD_PARTNER_MATCH", 2),
            ("r8793 15M 4/4 node-exact", 1), ("r43784 15M 4/4 node-exact", 1),
            ("r8793 third pair node-identical", 1),
            ("r43784 third pair node-identical", 1),
        ],
        "claims": ["b37-orig", "b37-reclaim"],
    },
    "b40": {
        "dir": EXP + "/n11-pinhorizon40-crosscap-0338z-20261216",
        "driver": "scripts/measure_pinhz40.sh",
        "driver_sha": "38b8579d2eb9d89eff4475215fccadbf678b550cadf4fb2c94ba1a52b8aa6670",
        "start_marker": "PINHZ40_START",
        "start_ts": "2026-12-16T03:37:52Z",
        "gate_cap": "15000000",
        "third_cap": "30000000",
        "rows": {
            "r27534": {
                "key": ("1155314076268625920", "128"), "legal": "83",
                "gate48": "83,0,15000000,1,14993767",
                "third38": "5,83,83,1,17828670,9942182",
                "third_tail": "1155314076268625920,128,clean,quads=95670,ttOverwrites=13634366,memoPower=22",
            },
            "r39955": {
                "key": ("1155314076268625920", "128"), "legal": "83",
                "gate48": "83,0,15000000,1,14993767",
                "third38": "5,83,83,1,17828670,9942182",
                "third_tail": "1155314076268625920,128,clean,quads=95670,ttOverwrites=13634366,memoPower=22",
            },
        },
        "log_counts": [
            ("PINHZ40_START", 1), ("PINHZ40_DONE", 1),
            ("START r27534", 1), ("START r39955", 1),
            ("GATE_PARTNER_MATCH", 2), ("THIRD_PARTNER_MATCH", 2),
            ("r27534 15M 4/4 node-exact", 1), ("r39955 15M 4/4 node-exact", 1),
            ("r27534 third pair node-identical", 1),
            ("r39955 third pair node-identical", 1),
        ],
        "claims": ["b40"],
    },
    "b41": {
        "dir": EXP + "/n11-pinhorizon41-indefesc-0350z-20261216",
        "driver": "scripts/measure_pinhz41.sh",
        "driver_sha": "b2f08caf2555f3ae939ca79bd34f75c9d61115ea6351afd6d569ec4a22c0887a",
        "start_marker": "PINHZ41_START",
        "start_ts": "2026-12-16T03:52:13Z",
        "gate_cap": "15000000",
        "gate_cap2": "30000000",
        "third_cap": "40000000",
        "rows": {
            "r30015": {
                "key": ("1152921504875548672", "16"), "legal": "90",
                "gate48": "90,0,15000000,0,15000000",
                "gate48_cap2": "90,0,30000000,1,29074428",
                "third38": "5,90,90,1,34311625,18026428",
                "third_tail": "1152921504875548672,16,clean,quads=95670,ttOverwrites=30117321,memoPower=22",
            },
        },
        "esc_rows": {
            "r2026": {
                "key": ("1152921504875548672", "16"), "legal": "90",
                "third38": "5,90,90,1,34311625,18026428",
                "third_tail": "1152921504875548672,16,clean,quads=95670,ttOverwrites=30117321,memoPower=22",
            },
        },
        "log_counts": [
            ("PINHZ41_START", 1), ("PINHZ41_DONE", 1),
            ("ESC_START r2026 third.A cap=40000000", 1),
            ("PARTNER_THIRD_RESOLVED", 1), ("CROSS_IMPL_AGREE", 1),
            ("GATE_START r30015 cap=15000000 pass=", 4),
            ("GATE_START r30015 cap=30000000 pass=", 4),
            ("THIRD_START r30015 cap=40000000 side=A", 1),
            ("THIRD_START r30015 cap=40000000 side=B", 1),
            ("GATE_PARTNER_MATCH", 2), ("THIRD_PARTNER_MATCH", 1),
            ("r30015 cap=15000000 4/4 node-exact", 1),
            ("r30015 cap=30000000 4/4 node-exact", 1),
            ("r30015 third pair node-identical", 1),
            ("r2026 third pair node-identical", 1),
        ],
        "claims": ["b41"],
    },
}

PARTNERS = {
    "r1632": {
        "host": EXP + "/n11-class16008-segment-1616-1670-battery-two-hundred-thirty-eighth-host",
        "gate_caps": {"15000000": "88,0,15000000,1,14248170"},
        "third": {
            ("15000000", "A"): ("5,88,88,0,15000001,8272946",
                                "1153202979583823872,16384,runlimit:cap,quads=95670,ttOverwrites=10805687,memoPower=22"),
            ("30000000", "A"): ("5,88,88,1,16791979,9277993",
                                "1153202979583823872,16384,clean,quads=95670,ttOverwrites=12597675,memoPower=22"),
            ("30000000", "B"): ("5,88,88,1,16791979,9277993",
                                "1153202979583823872,16384,clean,quads=95670,ttOverwrites=12597675,memoPower=22"),
        },
    },
    "r1033": {
        "host": EXP + "/n11-class30565-segment-1022-1074-battery-two-hundred-twentieth-host",
        "gate_caps": {"15000000": "80,0,15000000,1,14413212"},
        "third": {
            ("15000000", "A"): ("5,80,80,0,15000001,8447882",
                                "1155173304957403136,1081344,runlimit:cap,quads=95670,ttOverwrites=10805687,memoPower=22"),
            ("30000000", "A"): ("5,80,80,1,17100117,9628484",
                                "1155173304957403136,1081344,clean,quads=95670,ttOverwrites=12905813,memoPower=22"),
            ("30000000", "B"): ("5,80,80,1,17100117,9628484",
                                "1155173304957403136,1081344,clean,quads=95670,ttOverwrites=12905813,memoPower=22"),
        },
    },
    "r1768": {
        "host": EXP + "/n11-class6040-segment-1726-1780-battery-two-hundred-twenty-third-host",
        "gate_caps": {"15000000": "83,0,15000000,1,14993767"},
        "third": {
            ("15000000", "A"): ("5,83,83,0,15000001,8309563",
                                "1155314076268625920,128,runlimit:cap,quads=95670,ttOverwrites=10805689,memoPower=22"),
            ("30000000", "A"): ("5,83,83,1,17828670,9942182",
                                "1155314076268625920,128,clean,quads=95670,ttOverwrites=13634366,memoPower=22"),
            ("30000000", "B"): ("5,83,83,1,17828670,9942182",
                                "1155314076268625920,128,clean,quads=95670,ttOverwrites=13634366,memoPower=22"),
        },
    },
    "r2026": {
        "host": EXP + "/n11-class22637-segment-2001-2055-battery-two-hundred-twenty-sixth-host",
        "gate_caps": {"15000000": "90,0,15000000,0,15000000",
                      "30000000": "90,0,30000000,1,29074428"},
        "third": {
            ("15000000", "A"): ("5,90,90,0,15000001,7935224",
                                "1152921504875548672,16,runlimit:cap,quads=95670,ttOverwrites=10805688,memoPower=22"),
            ("30000000", "A"): ("5,90,90,0,30000001,15761281",
                                "1152921504875548672,16,runlimit:cap,quads=95670,ttOverwrites=25805687,memoPower=22"),
        },
    },
}

CLAIMS = {
    "b37-orig": {
        "path": LOG + "/2026-12-16-n11-pinhorizon37-crosscap-claim-0321z.md",
        "sha": "005938452814863cf6bd87254d31be3d3623caf5",
        "date": "2026-12-16T03:21:13Z",
        "kit": "b37", "start_marker": "PINHZ37_START",
        "start_ts": "2026-12-16T03:21:39Z",
    },
    "b37-reclaim": {
        "path": LOG + "/2026-12-16-n11-pinhorizon37-crosscap-reclaim-claim-0344z.md",
        "sha": "8c5987ae069f897b8dea926c078d70acc6ba479e",
        "date": "2026-12-16T03:43:59Z",
        "kit": "b37", "start_marker": "PINHZ37R_START",
        "start_ts": "2026-12-16T03:44:12Z",
    },
    "b40": {
        "path": LOG + "/2026-12-16-n11-pinhorizon40-crosscap-claim-0338z.md",
        "sha": "07a523ff10cd0aab70403bdce58d640e169cb4bf",
        "date": "2026-12-16T03:37:23Z",
        "kit": "b40", "start_marker": "PINHZ40_START",
        "start_ts": "2026-12-16T03:37:52Z",
    },
    "b41": {
        "path": LOG + "/2026-12-16-n11-pinhorizon41-indefesc-claim-0350z.md",
        "sha": "715c1da281b48c8b834e1a1a0b129fc07a466d97",
        "date": "2026-12-16T03:51:47Z",
        "kit": "b41", "start_marker": "PINHZ41_START",
        "start_ts": "2026-12-16T03:52:13Z",
    },
}

# far row -> partner row (dup group membership as pinned in the claims)
FAR_TO_PARTNER = {
    ("b37", "r8793"): "r1632",
    ("b37", "r43784"): "r1033",
    ("b40", "r27534"): "r1768",
    ("b40", "r39955"): "r1768",
    ("b41", "r30015"): "r2026",
}

FINDINGS_MARKERS = ["CONFLICT", "MISMATCH", "HARD_ERROR", "NOT_NODE_EXACT",
                    "FINDINGS", "PAIR_MISMATCH"]


class Result:
    def __init__(self):
        self.lines = []
        self.passed = 0
        self.failed = 0

    def check(self, cid, desc, ok, detail=""):
        status = "PASS" if ok else "FAIL"
        if ok:
            self.passed += 1
        else:
            self.failed += 1
        line = "CHECK %-12s %-58s %s" % (cid, desc, status)
        if detail:
            line += " | " + detail
        self.lines.append(line)

    def note(self, text):
        self.lines.append("NOTE " + text)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def read_text(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def rel_files(root, subdir):
    out = []
    base = os.path.join(root, subdir)
    for dirpath, _dirnames, filenames in os.walk(base):
        for fn in filenames:
            full = os.path.join(dirpath, fn)
            out.append(os.path.relpath(full, base).replace(os.sep, "/"))
    return sorted(out)


def parse_manifest(root, kit_dir):
    entries = {}
    path = os.path.join(root, kit_dir, "MANIFEST-sha256")
    for line in read_text(path).splitlines():
        line = line.strip()
        if not line:
            continue
        sha, rel = line.split(None, 1)
        entries[rel.strip()] = sha
    return entries


def m0_manifest(res, root, kit_dir, label, full):
    entries = parse_manifest(root, kit_dir)
    bad = []
    missing = []
    for rel, sha in sorted(entries.items()):
        p = os.path.join(root, kit_dir, rel)
        if not os.path.exists(p):
            # 0-byte .err files fetch as schema errors; a missing file whose
            # pinned sha is the empty hash is satisfied by an empty local file
            # only if it exists. On a real checkout it exists.
            missing.append(rel)
            continue
        if sha256_file(p) != sha:
            bad.append(rel)
    if full:
        actual = set(rel_files(root, kit_dir)) - {"MANIFEST-sha256"}
        extra = sorted(actual - set(entries))
        missing += sorted(set(entries) - actual)
        ok = not bad and not missing and not extra
        res.check("M0." + label, "MANIFEST-sha256 full kit=%s" % kit_dir.split("/")[-1], ok,
                  "entries=%d bad=%d missing=%d extra=%d" % (len(entries), len(bad), len(missing), len(extra)))
    else:
        # subset mode: every file present under the host kit must match its
        # MANIFEST entry (host kits on main carry more files than staged here;
        # absent entries are expected and not an error)
        present = set(rel_files(root, kit_dir)) - {"MANIFEST-sha256"}
        unmatched = sorted(p for p in present if p not in entries)
        ok = not bad and not unmatched
        res.check("M0." + label, "MANIFEST-sha256 subset host=%s" % kit_dir.split("/")[-1], ok,
                  "present=%d bad=%d unmatched=%d manifest=%d" % (len(present), len(bad), len(unmatched), len(entries)))
    for rel in bad:
        res.note("M0 %s hash mismatch: %s" % (label, rel))


def parse_replay_out(path):
    """Return (fields48, key_lo, key_hi, n_replay_lines, n_done_lines)."""
    lines = [l for l in read_text(path).splitlines() if l.strip()]
    replays = [l for l in lines if l.startswith("replay,")]
    dones = [l for l in lines if l.startswith("# replay_done")]
    if len(replays) != 1:
        return None
    f = replays[0].split(",")
    # replay,order,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
    fields48 = ",".join(f[3:8])
    return fields48, f[9], f[10], len(replays), len(dones)


def parse_third_line(line):
    f = line.split(",")
    # third,row,stones,legal,legal,result,nodes,visited,wallS,key_lo,key_hi,clean,quads,ttO,memo
    fields_1_8_10 = f[0:8] + f[9:]          # pair identity (wallS excluded)
    fields_3_8_10 = f[2:8] + f[9:]          # partner compare (row excluded too)
    return f, fields_1_8_10, fields_3_8_10


def parse_measure_log(root, kit):
    return read_text(os.path.join(root, kit["dir"], "output", "measure.log"))


def ts_key(date_str, time_str):
    return date_str + "T" + time_str + "Z"


def b_checks(res, root, kid, kit):
    kdir = kit["dir"]
    label = kid

    # B1 output inventory
    entries = parse_manifest(root, kdir)
    out_entries = sorted(r[len("output/"):] for r in entries if r.startswith("output/"))
    actual = rel_files(root, kdir + "/output")
    ok = actual == out_entries
    res.check("B1." + label, "output inventory exact", ok,
              "manifest_output=%d actual=%d" % (len(out_entries), len(actual)))

    # B2 zero-byte .err
    errs = [r for r in actual if r.endswith(".err")]
    nonempty = [r for r in errs if os.path.getsize(os.path.join(root, kdir, "output", r)) != 0]
    res.check("B2." + label, "all .err files zero-byte", not nonempty and len(errs) > 0,
              "err=%d nonempty=%d" % (len(errs), len(nonempty)))

    # B3 gate 4/4 node-exact per row (b41: two caps)
    caps = [kit["gate_cap"]] + ([kit["gate_cap2"]] if "gate_cap2" in kit else [])
    for row, spec in sorted(kit["rows"].items()):
        for cap in caps:
            if "gate_cap2" in kit and cap == kit["gate_cap"] and "gate48" in spec:
                expect = spec["gate48"]
                suffix = ".gate.%s.fields4-8" % cap if len(caps) > 1 else ".gate.fields4-8"
            elif len(caps) > 1:
                expect = spec["gate48_cap2"]
                suffix = ".gate.%s.fields4-8" % cap
            else:
                expect = spec["gate48"]
                suffix = ".gate.fields4-8"
            f48s = []
            keyok = True
            for pp in range(1, 5):
                p = os.path.join(root, kdir, "output", "%s.%s.pp%d.out" % (row, cap, pp))
                parsed = parse_replay_out(p)
                if parsed is None:
                    keyok = False
                    break
                f48, klo, khi, nr, nd = parsed
                f48s.append(f48)
                if (klo, khi) != spec["key"] or nr != 1 or nd != 1:
                    keyok = False
            node_exact = len(set(f48s)) == 1 and keyok
            gate_file = os.path.join(root, kdir, "output", row + suffix)
            gf = read_text(gate_file).strip()
            res.check("B3.%s.%s.%s" % (label, row, cap), "gate 4/4 node-exact fields4-8 + key pin",
                      node_exact and gf == expect and f48s and f48s[0] == expect,
                      "distinct=%d/4 got=%s expect=%s" % (len(set(f48s)), f48s[0] if f48s else "NONE", expect))
            # .done agreement (b41 single .done covers the decisive cap)
            if len(caps) == 1 or cap == kit["gate_cap2"]:
                done_p = os.path.join(root, kdir, "output", row + ".done")
                toks = read_text(done_p).split()
                exp_result = expect.split(",")[3]
                exp_nodes = expect.split(",")[4]
                res.check("B3.%s.%s.done" % (label, row), ".done result/nodes/cap agreement",
                          toks == [exp_result, exp_nodes, cap],
                          "done=%s" % " ".join(toks))

    # B4 third A/B pair
    for row, spec in sorted(kit["rows"].items()):
        cap = kit["third_cap"]
        pa = os.path.join(root, kdir, "output", "%s.third.A.%s" % (row, cap))
        pb = os.path.join(root, kdir, "output", "%s.third.B.%s" % (row, cap))
        la, a18, a38 = parse_third_line(read_text(pa).strip())
        lb, b18, b38 = parse_third_line(read_text(pb).strip())
        ok_pair = a18 == b18
        ok_expect = a38 == spec["third38"].split(",") + spec["third_tail"].split(",") or \
                    ",".join(a38) == spec["third38"] + "," + spec["third_tail"]
        done_p = os.path.join(root, kdir, "output", row + ".third.done")
        dtoks = read_text(done_p).split()
        exp_nodes = spec["third38"].split(",")[4]
        exp_result = spec["third38"].split(",")[3]
        ok_done = dtoks == [exp_result, exp_nodes, cap, "pair-identical"]
        res.check("B4.%s.%s" % (label, row), "third A/B pair node-identical fields1-8,10- + pinned ledger",
                  ok_pair and ok_expect and ok_done,
                  "pair=%s ledger=%s done=%s" % (ok_pair, ok_expect, " ".join(dtoks)))

    # B4e escalated third rows (b41 r2026)
    for row, spec in sorted(kit.get("esc_rows", {}).items()):
        cap = kit["third_cap"]
        pa = os.path.join(root, kdir, "output", "%s.third.A.%s" % (row, cap))
        pb = os.path.join(root, kdir, "output", "%s.third.B.%s" % (row, cap))
        la, a18, a38 = parse_third_line(read_text(pa).strip())
        lb, b18, b38 = parse_third_line(read_text(pb).strip())
        ok_pair = a18 == b18
        ok_expect = ",".join(a38) == spec["third38"] + "," + spec["third_tail"]
        done_p = os.path.join(root, kdir, "output", row + ".third.esc.done")
        dtoks = read_text(done_p).split()
        exp_nodes = spec["third38"].split(",")[4]
        exp_result = spec["third38"].split(",")[3]
        ok_done = dtoks == [exp_result, exp_nodes, cap, "pair-identical"]
        res.check("B4e.%s.%s" % (label, row), "escalated third A/B pair + esc.done",
                  ok_pair and ok_expect and ok_done,
                  "pair=%s ledger=%s done=%s" % (ok_pair, ok_expect, " ".join(dtoks)))
        # cross-row identity with the far row third on fields 3-8,10-
        frow = "r30015"
        fpb = os.path.join(root, kdir, "output", "%s.third.B.%s" % (frow, cap))
        _f, _f18, f38 = parse_third_line(read_text(fpb).strip())
        res.check("B4e.%s.%s.xrow" % (label, row), "escalated third == far-row third fields3-8,10-",
                  a38 == f38, "identical" if a38 == f38 else "DIFFER")

    # B5 input.csv printf form
    for row, spec in sorted(kit["rows"].items()):
        p = os.path.join(root, kdir, "input", row + ".input.csv")
        expect = "target,0,5,%s,%s,%s,0,0,0,0,0\n" % (spec["key"][0], spec["key"][1], spec["legal"])
        got = read_text(p)
        res.check("B5.%s.%s" % (label, row), "input.csv printf form", got == expect,
                  "exact" if got == expect else "DIFFER")

    # B6 worklist-line consistency
    wl_rows = sorted(kit["rows"]) + sorted(kit.get("esc_rows", {}))
    for row in wl_rows:
        spec = kit["rows"].get(row) or kit["esc_rows"][row]
        p = os.path.join(root, kdir, "input", "worklist-lines-for-%s.txt" % row)
        f = read_text(p).strip().split(",")
        ok = f[0] == row[1:] and f[2] == spec["key"][0] and f[3] == spec["key"][1] and f[4] == spec["legal"]
        res.check("B6.%s.%s" % (label, row), "worklist-line row/key/legal consistency", ok,
                  ",".join(f[:5]))

    # B7 driver sha256 pin
    p = os.path.join(root, kdir, kit["driver"])
    got = sha256_file(p)
    res.check("B7." + label, "driver sha256 pin", got == kit["driver_sha"], got)

    # B8 measure.log shape
    log = parse_measure_log(root, kit)
    lines = log.splitlines()
    for marker, count in kit["log_counts"]:
        got = sum(1 for l in lines if marker in l)
        res.check("B8.%s.%s" % (label, re.sub(r"[^A-Za-z0-9]+", "_", marker)[:40]),
                  "measure.log count '%s'" % marker, got == count,
                  "got=%d expect=%d" % (got, count))
    start_lines = [l for l in lines if kit["start_marker"] in l and "START" in l.split()[1] if len(l.split()) > 1] if False else \
        [l for l in lines if (" " + kit["start_marker"] + " ") in l]
    ok_start = len(start_lines) == 1
    res.check("B8.%s.startline" % label, "single %s line" % kit["start_marker"], ok_start,
                  "lines=%d" % len(start_lines))
    if ok_start:
        sl = start_lines[0]
        ok_fleet = ("bin=" + FLEET_BIN[:16]) in sl and ("third=" + FLEET_THIRD[:16]) in sl
        res.check("B8.%s.fleet" % label, "fleet pins in START line", ok_fleet, "bin/third 16-hex prefixes")
    # monotonic timestamps
    ts = []
    cur_date = None
    for l in lines:
        m = re.match(r"^(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}:\d{2}) ", l)
        if m:
            cur_date = m.group(1)
            ts.append(ts_key(m.group(1), m.group(2)))
        else:
            m2 = re.match(r"^(\d{2}:\d{2}:\d{2}) ", l)
            if m2 and cur_date:
                ts.append(ts_key(cur_date, m2.group(1)))
    mono = all(ts[i] <= ts[i + 1] for i in range(len(ts) - 1))
    res.check("B8.%s.mono" % label, "measure.log timestamps monotonic", mono,
              "n=%d first=%s last=%s" % (len(ts), ts[0] if ts else "-", ts[-1] if ts else "-"))

    # B9 no findings markers
    hits = []
    for l in lines:
        for mk in FINDINGS_MARKERS:
            if mk in l:
                hits.append((mk, l))
    res.check("B9." + label, "no findings markers in measure.log", not hits,
              "hits=%d" % len(hits))


def x_checks(res, root, ev_dir):
    # X4 claim-meta pins
    meta_path = os.path.join(ev_dir, "claim-meta.tsv")
    meta_lines = read_text(meta_path).strip().splitlines()
    ok_meta = len(meta_lines) == len(CLAIMS)
    for l in meta_lines:
        f = l.split("\t")
        name = f[0]
        c = CLAIMS.get(name)
        if not c or f[1] != c["path"] or f[2] != c["sha"] or f[3] != c["date"] or f[4] != "true":
            ok_meta = False
    res.check("X4", "claim-meta.tsv pins match CLAIMS constants", ok_meta,
              "rows=%d" % len(meta_lines))

    for name, c in sorted(CLAIMS.items()):
        main_p = os.path.join(root, c["path"])
        ev_main = os.path.join(ev_dir, name + ".main.md")
        ev_commit = os.path.join(ev_dir, name + ".claimcommit.md")
        b_main = open(main_p, "rb").read()
        b_evmain = open(ev_main, "rb").read()
        b_evcommit = open(ev_commit, "rb").read()
        ok3 = b_main == b_evmain == b_evcommit
        res.check("X1." + name, "claim doc byte-identical main==evidence==claimcommit", ok3,
                  "len=%d" % len(b_main))

        # X2 claim-before-measure
        ok_cbm = c["date"] < c["start_ts"]
        res.check("X2." + name, "claim-before-measure committer<START", ok_cbm,
                  "%s < %s" % (c["date"], c["start_ts"]))

        # X3 claim sha prefix in the kit START line
        kit = KITS[c["kit"]]
        log = parse_measure_log(root, kit)
        sl = [l for l in log.splitlines() if (" " + c["start_marker"] + " ") in l]
        ok_sha = len(sl) == 1 and c["sha"][:8] in sl[0]
        res.check("X3." + name, "claim sha prefix in START line", ok_sha,
                  "prefix=%s" % c["sha"][:8])


def partner_gate_lines(root, host_dir, row, cap):
    lines = []
    for part in ("part1of2", "part2of2"):
        p = os.path.join(root, host_dir, "output", "raw-gate-passes.txt." + part)
        if not os.path.exists(p):
            continue
        for l in read_text(p).splitlines():
            f = l.split(",")
            if f[0] == row and f[1] == cap and f[3] == "replay":
                lines.append(f[4:])  # replay line fields
    return lines


def partner_third_lines(root, host_dir, row):
    out = {}
    p = os.path.join(root, host_dir, "output", "raw-third.txt")
    for l in read_text(p).splitlines():
        f = l.split(",")
        if f[0] == row and f[3] == "third":
            # r<row>,<cap>,<side>,third,...
            cap, side = f[1], f[2]
            rest = f[4:]  # third line fields minus prefix (row id already stripped)
            out[(cap, side)] = rest
    return out


def c_checks(res, root):
    for (kid, row), prow in sorted(FAR_TO_PARTNER.items()):
        kit = KITS[kid]
        spec = kit["rows"][row]
        part = PARTNERS[prow]

        # C1 partner gate 4/4 == kit gate fields4-8
        caps = [kit["gate_cap"]] + ([kit["gate_cap2"]] if "gate_cap2" in kit else [])
        for cap in caps:
            if len(caps) > 1:
                expect = spec["gate48"] if cap == kit["gate_cap"] else spec["gate48_cap2"]
            else:
                expect = spec["gate48"]
            glines = partner_gate_lines(root, part["host"], prow, cap)
            f48s = ["%s,%s,%s,%s,%s" % (g[2], g[3], g[4], g[5], g[6]) for g in glines]
            ok = len(f48s) == 4 and len(set(f48s)) == 1 and f48s[0] == expect
            res.check("C1.%s.%s.%s" % (kid, row, cap),
                      "partner %s gate 4/4 == kit fields4-8 (main-only path)" % prow, ok,
                      "n=%d got=%s" % (len(f48s), f48s[0] if f48s else "NONE"))

        # C2 partner third @ kit third_cap: A/B pair + == kit third fields3-8,10-
        cap = kit["third_cap"]
        tl = partner_third_lines(root, part["host"], prow)
        kit_third_p = os.path.join(root, kit["dir"], "output", "%s.third.B.%s" % (row, cap))
        _f, _a18, kit38 = parse_third_line(read_text(kit_third_p).strip())
        if (cap, "A") in tl and (cap, "B") in tl:
            a38 = tl[(cap, "A")]
            b38 = tl[(cap, "B")]
            # partner raw lines: r<row>,<cap>,<side>,third,<row>,stones,...
            # rest = f[4:] = [row, stones, legal, legal, result, nodes,
            #                 visited, wallS, key_lo, key_hi, clean, ...]
            # third-line fields 3-8,10- == rest[1:7] + rest[8:]
            a_f38 = a38[1:7] + a38[8:]
            b_f38 = b38[1:7] + b38[8:]
            ok = a_f38 == b_f38 == kit38
            res.check("C2.%s.%s" % (kid, row),
                      "partner %s third A/B == kit third fields3-8,10- (main-only path)" % prow,
                      ok, "identical" if ok else "DIFFER")
        else:
            # b41: partner third INDEF at both lane caps; kit escalated @40M.
            # Verify INDEF disclosures and the escalation cross-row identity.
            indef_ok = True
            for (pcap, side), fields in sorted(tl.items()):
                exp = part["third"][(pcap, side)]
                got38 = fields[1:7] + fields[8:]
                okv = got38 == exp[0].split(",") + exp[1].split(",")
                indef_ok = indef_ok and okv and fields[4] == "0" and "runlimit:cap" in fields
            res.check("C3.%s.%s" % (kid, row),
                      "partner %s third INDEF at lane caps (runlimit:cap, result=0)" % prow,
                      indef_ok, "caps=%s" % ",".join(sorted(set(k[0] for k in tl))))


def main():
    if len(sys.argv) != 2:
        sys.stderr.write("usage: mainonly_xcheck.py <repo-root>\n")
        return 2
    root = os.path.abspath(sys.argv[1])
    ev_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "evidence", "claims")
    ev_dir = os.path.normpath(ev_dir)

    res = Result()
    res.lines.append("mainonly_xcheck begin (path-independent output; root not embedded)")
    res.lines.append("scope: pin-horizon b37/b40/b41 main-only self-containment xcheck")
    res.lines.append("epistemic: result=1/2 are per-row df-pn gate results, NOT verdicts; 11x11 empty board UNKNOWN")

    # M0 kit manifests (full)
    for kid in ("b37", "b40", "b41"):
        m0_manifest(res, root, KITS[kid]["dir"], kid, full=True)
    # M0 partner host manifests (subset)
    for prow in sorted(PARTNERS):
        m0_manifest(res, root, PARTNERS[prow]["host"], prow, full=False)

    for kid in ("b37", "b40", "b41"):
        b_checks(res, root, kid, KITS[kid])
    x_checks(res, root, ev_dir)
    c_checks(res, root)

    res.lines.append("SUMMARY total=%d pass=%d fail=%d" % (res.passed + res.failed, res.passed, res.failed))
    res.lines.append("RESULT " + ("ALL_PASS" if res.failed == 0 else "FAILURES_PRESENT"))
    print("\n".join(res.lines))
    return 0 if res.failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
