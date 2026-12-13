#!/usr/bin/env python3
"""Third-party raw-level audit of the frozen class-4137 lane state (174th lane).

The 4137 lane driver died some time after 14:28Z (mount snapshot
boundary); its extended deadline (21:04Z) passed with no completion kit
published. This script audits the FROZEN mount state read-only:

- 36 done rows r2276..r2311: gate 4-pass batteries (node-exact), third
  A/B pairs (node-identical, wallS excluded), .done/.third.done markers,
  two-impl agreement, facts/input/key/legal consistency;
- k18cal calibration vs the standard pin;
- lane log per-row consistency (incl. the r2280 doublewrite restarts);
- cross-kit: r2288/r2289 lane30m raws + input csvs == the published
  watcher-kit MANIFEST pins (n11-4137-r2288-r2289-60m-esc-watcher-1002z);
- r2312 partial state (gate done, third A 15M runlimit, 30M escalation
  pending) and the 0829z quarantine artifact documented.

No writes to the lane dir. No verdict consumption; WIN/LOSS adjudication
is chain-owner only. 11x11 empty board UNKNOWN.
"""
import hashlib
import os
import re
import sys

LANE = "/home/user/knowledge/kyouen-research/_n11-174th-class4137-lane"
OUT = os.path.join(LANE, "output")
INP = os.path.join(LANE, "input")
LOG = os.path.join(OUT, "lane4137.log")

ROWS = list(range(2276, 2312))  # done rows in the frozen state

# published watcher-kit pins (n11-4137-r2288-r2289-60m-esc-watcher-1002z-20261213 MANIFEST)
WATCHER_PINS = {
    "r2288.input.csv": "bac992aa0d4bb4495278fd22bffc8b57518951d3ff92057bfd73b93e8edd82ad",
    "r2288.15000000.pp1.out": "ea3394a51aa79bc555d529c00d691c02341ca2993e73de6817987dc2a86cf3c5",
    "r2288.15000000.pp2.out": "ea3394a51aa79bc555d529c00d691c02341ca2993e73de6817987dc2a86cf3c5",
    "r2288.15000000.pp3.out": "ea3394a51aa79bc555d529c00d691c02341ca2993e73de6817987dc2a86cf3c5",
    "r2288.15000000.pp4.out": "ea3394a51aa79bc555d529c00d691c02341ca2993e73de6817987dc2a86cf3c5",
    "r2288.30000000.pp1.out": "a34fea482ca1b613d3a9980d6104d6fc5ba73891d8c711795cc3a473106baca3",
    "r2288.30000000.pp2.out": "a34fea482ca1b613d3a9980d6104d6fc5ba73891d8c711795cc3a473106baca3",
    "r2288.30000000.pp3.out": "04abe800f34ecf89fafdf33d1503523198950470d2b4a6567172c9460c60bda8",
    "r2288.30000000.pp4.out": "9ac5436025e2f9d44496340d56616f704a5089854990cd111700fb01914a55ea",
    "r2288.third.A.15000000": "af4e01a414d622e14e7d7dae99b5239dab231f24010b4bd4e1679212a0c459c4",
    "r2288.third.A.30000000": "ab25bbf5e67796711fc41d2a117cfbd30abb0ade03ee47a7ce37d2d589c5b101",
    "r2289.input.csv": "6cc03942a3b521bb9a998ed29866274b971369b366402088b1c9b38e10f07308",
    "r2289.15000000.pp1.out": "2b722bc2fda8ebbafff94147b93bad6e412484b0ab67559356d025fd9b353811",
    "r2289.15000000.pp2.out": "2b722bc2fda8ebbafff94147b93bad6e412484b0ab67559356d025fd9b353811",
    "r2289.15000000.pp3.out": "8d4968d8e2ee874343e53a0c82087c8735484f292e9cbbeae04e56af549aa7f4",
    "r2289.15000000.pp4.out": "28c878ca693272b55c6e3fd37aa26dcc9245d64cadeb948ffa98c0b5b4cdea98",
    "r2289.30000000.pp1.out": "db165a4adbcf34afa492fb3a73699080321abdf3bef0789f8574f876dfd92839",
    "r2289.30000000.pp2.out": "fd1c3ee16ce1a51b5a3749704652da661ead8748df08b1be64efa58a109850ec",
    "r2289.30000000.pp3.out": "db00157d5564f26332a79eb1ab0e6d1100c29db740bd798332d4a9ae211a1450",
    "r2289.30000000.pp4.out": "6f172f7564f1e03220e5f37150a9785cb9c7dc3ce34cd3b76a30c1c7bb55ecde",
    "r2289.third.A.15000000": "6caa57c25296d14e1e99c4fd6cdad347eeaa9a70c6a871fc330c8ed2077eeb64",
    "r2289.third.A.30000000": "921c72cb65953bd1c55a5ffdad7cedb4c0bb640dcd7f142c1fe9fc559a0e29e7",
}

# standard k18cal pin (matches the 20423 rawlevel closure kit's S5)
K18_GATE = ("88", 15000000, 2, 2794769)
K18_THIRD = (2, 3206199, "1825665", "clean")

ok_count = 0
bad_count = 0
lines = []


def check(name, cond, detail=""):
    global ok_count, bad_count
    if cond:
        ok_count += 1
        lines.append(f"OK {name}" + (f" {detail}" if detail else ""))
    else:
        bad_count += 1
        lines.append(f"BAD {name} {detail}")


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def read(path):
    with open(path, "r", errors="replace") as f:
        return f.read()


def parse_replay(path):
    """Return (legal, budget, result, nodes, key_lo, key_hi) or None."""
    try:
        txt = read(path)
    except FileNotFoundError:
        return None
    m = re.search(r"^replay,0,5,(\d+),(\d+),(\d+),(\d+),(\d+),[\d.]+,(\d+),(\d+)$",
                  txt, re.M)
    if not m or "# replay_done" not in txt:
        return None
    return (int(m.group(1)), int(m.group(3)), int(m.group(4)),
            int(m.group(5)), m.group(6), m.group(7))


def parse_third(path):
    """Return dict of third-line fields or None."""
    try:
        txt = read(path)
    except FileNotFoundError:
        return None
    m = re.search(r"^third,([^,]+),5,(\d+),(\d+),(\d+),(\d+),(\d+),([\d.]+),(\d+),(\d+),([^,]+),",
                  txt, re.M)
    if not m:
        return None
    return {
        "row": m.group(1), "legalA": m.group(2), "legalB": m.group(3),
        "result": int(m.group(4)), "nodes": int(m.group(5)),
        "ttHits": m.group(6), "wallS": m.group(7), "key_lo": m.group(8),
        "key_hi": m.group(9), "status": m.group(10),
    }


def main():
    # ---- S0: facts ----
    facts = {}
    for ln in read(os.path.join(INP, "rows2276-2331-facts.txt")).splitlines():
        parts = ln.strip().split(",")
        if len(parts) == 3 and parts[0].isdigit():
            facts[int(parts[0])] = (parts[1], int(parts[2]))
    check("S0 facts rows=56", len(facts) == 56, f"got {len(facts)}")

    # ---- per-row checks ----
    for r in ROWS:
        key, legal = facts[r]
        lo, hi = key.split(":")
        rt = f"r{r}"
        # input csv
        ipath = os.path.join(INP, f"{rt}.input.csv")
        itxt = read(ipath).strip().splitlines()
        target = itxt[0].split(",")
        check(f"{rt} input key", target[3] == lo and target[4] == hi,
              f"{target[3]}:{target[4]} vs {key}")
        check(f"{rt} input legal", int(target[5]) == legal)

        # gate passes per cap
        caps = sorted({int(m.group(1)) for f in os.listdir(OUT)
                       if (m := re.match(rf"{rt}\.(\d+)\.pp1\.out$", f))})
        check(f"{rt} gate caps nonempty", len(caps) >= 1, str(caps))
        sigs = {}
        for cap in caps:
            pass_sigs = []
            for i in range(1, 5):
                p = parse_replay(os.path.join(OUT, f"{rt}.{cap}.pp{i}.out"))
                check(f"{rt} pp{i}@{cap} parse", p is not None)
                if p is None:
                    continue
                check(f"{rt} pp{i}@{cap} legal", p[0] == legal, f"{p[0]} vs {legal}")
                check(f"{rt} pp{i}@{cap} budget", p[1] == cap)
                check(f"{rt} pp{i}@{cap} key", p[4] == lo and p[5] == hi)
                pass_sigs.append((p[2], p[3]))
            if len(pass_sigs) == 4:
                check(f"{rt} gate@{cap} 4/4 node-exact",
                      len(set(pass_sigs)) == 1, str(pass_sigs))
                sigs[cap] = pass_sigs[0]
        # escalation prefix: 15M INDET (nodes=cap) when 30M present
        if 30000000 in caps and 15000000 in sigs:
            check(f"{rt} 15M prefix INDET",
                  sigs[15000000] == (0, 15000000), str(sigs[15000000]))
        # .done vs final cap signature
        dtxt = read(os.path.join(OUT, f"{rt}.done")).split()
        check(f"{rt} done parse", len(dtxt) in (3, 4), str(dtxt))
        dres, dnodes, dcap = int(dtxt[0]), int(dtxt[1]), int(dtxt[2])
        if len(dtxt) == 4:
            check(f"{rt} done 4th token indef", dtxt[3] == "indef", dtxt[3])
        fcap = max(caps)
        check(f"{rt} done cap == final gate cap", dcap == fcap, f"{dcap} vs {fcap}")
        if dres == 0:
            check(f"{rt} done indef nodes==cap", dnodes == dcap, str(dnodes))
            check(f"{rt} final gate sig indef", sigs[fcap] == (0, fcap), str(sigs[fcap]))
        else:
            check(f"{rt} done == final pass sig", sigs[fcap] == (dres, dnodes),
                  f"{sigs[fcap]} vs {(dres, dnodes)}")

        # third stage
        ttxt = read(os.path.join(OUT, f"{rt}.third.done")).split()
        tres, tnodes, tcap = int(ttxt[0]), int(ttxt[1]), int(ttxt[2])
        tag = " ".join(ttxt[3:])
        if tres == 0:
            # INDET: A at 15M and 30M, both runlimit:cap; no B required
            for cap in (15000000, 30000000):
                a = parse_third(os.path.join(OUT, f"{rt}.third.A.{cap}"))
                check(f"{rt} thirdA@{cap} parse", a is not None)
                if a:
                    check(f"{rt} thirdA@{cap} indef", a["result"] == 0 and
                          a["status"] == "runlimit:cap" and a["nodes"] == cap + 1,
                          f"{a['result']},{a['nodes']},{a['status']}")
                    check(f"{rt} thirdA@{cap} key", a["key_lo"] == lo and a["key_hi"] == hi)
            check(f"{rt} third.done indef form",
                  tnodes == tcap + 1 and tag == "indef", f"{tnodes} {tcap} {tag}")
        else:
            a = parse_third(os.path.join(OUT, f"{rt}.third.A.{tcap}"))
            b = parse_third(os.path.join(OUT, f"{rt}.third.B.{tcap}"))
            check(f"{rt} thirdA@{tcap} parse", a is not None)
            check(f"{rt} thirdB@{tcap} parse", b is not None)
            if a and b:
                ia = (a["row"], a["legalA"], a["legalB"], a["result"], a["nodes"],
                      a["ttHits"], a["key_lo"], a["key_hi"], a["status"])
                ib = (b["row"], b["legalA"], b["legalB"], b["result"], b["nodes"],
                      b["ttHits"], b["key_lo"], b["key_hi"], b["status"])
                check(f"{rt} third pair node-identical (wallS excl.)", ia == ib,
                      f"{ia} vs {ib}")
                check(f"{rt} third.done == pair", (a["result"], a["nodes"]) == (tres, tnodes),
                      f"{(a['result'], a['nodes'])} vs {(tres, tnodes)}")
                check(f"{rt} third key", a["key_lo"] == lo and a["key_hi"] == hi)
                check(f"{rt} third legal", int(a["legalA"]) == legal and int(a["legalB"]) == legal)
                check(f"{rt} third status clean", a["status"] == "clean", a["status"])
                check(f"{rt} third.done tag", tag == "pair-identical", tag)
                # 15M third prefix (if third escalated) must be runlimit:cap
                if tcap == 30000000:
                    a15 = parse_third(os.path.join(OUT, f"{rt}.third.A.15000000"))
                    check(f"{rt} thirdA@15M prefix runlimit", a15 is not None and
                          a15["result"] == 0 and a15["status"] == "runlimit:cap",
                          "" if a15 is None else f"{a15['result']},{a15['status']}")
            # two-impl agreement
            if dres != 0:
                check(f"{rt} two-impl agree", dres == tres, f"gate={dres} third={tres}")

    # ---- k18cal ----
    for i in (1, 2):
        p = parse_replay(os.path.join(OUT, f"k18cal.pp{i}.out"))
        check(f"k18cal pp{i} parse", p is not None)
        if p:
            check(f"k18cal pp{i} standard pin",
                  (str(p[0]), p[1], p[2], p[3]) == K18_GATE, str(p))
    kt = parse_third(os.path.join(OUT, "k18cal.third.txt"))
    check("k18cal third parse", kt is not None)
    if kt:
        check("k18cal third standard pin",
              (kt["result"], kt["nodes"], kt["ttHits"], kt["status"]) == K18_THIRD,
              f"{kt['result']},{kt['nodes']},{kt['ttHits']},{kt['status']}")
    check("k18cal gate.ok", read(os.path.join(OUT, "k18cal.gate.ok")).strip() == "ok")

    # ---- lane log consistency ----
    log = read(LOG)
    for r in ROWS:
        rt = f"r{r}"
        key, legal = facts[r]
        starts = re.findall(rf"^(\S+) START {rt} key=(\S+) legal=(\d+)$", log, re.M)
        check(f"{rt} log START", len(starts) >= 1 and all(s[1] == key and s[2] == str(legal) for s in starts),
              str(starts[:2]))
        dtxt = read(os.path.join(OUT, f"{rt}.done")).split()
        dres, dnodes, dcap = int(dtxt[0]), int(dtxt[1]), int(dtxt[2])
        ttxt = read(os.path.join(OUT, f"{rt}.third.done")).split()
        tres, tnodes, tcap = int(ttxt[0]), int(ttxt[1]), int(ttxt[2])
        if dres == 0:
            gm = re.search(rf"^\S+ {rt} 30M 4/4 node-exact INDET \(gate-indef-30m\)$", log, re.M)
            check(f"{rt} log gate-indef-30m", gm is not None)
        else:
            gm = re.search(rf"^\S+ {rt} (15|30)M 4/4 node-exact result=(\d+) nodes=(\d+)$", log, re.M)
            check(f"{rt} log gate line", gm is not None and
                  int(gm.group(2)) == dres and int(gm.group(3)) == dnodes,
                  gm.group(0) if gm else "missing")
        if tres == 0:
            tm = re.search(rf"^\S+ {rt} third INDET at 30M$", log, re.M)
            check(f"{rt} log third INDET", tm is not None)
        else:
            tm = re.search(rf"^\S+ {rt} third pair node-identical cap=(\d+) result=(\d+) nodes=(\d+)$", log, re.M)
            check(f"{rt} log third line", tm is not None and
                  int(tm.group(1)) == tcap and int(tm.group(2)) == tres and
                  int(tm.group(3)) == tnodes, tm.group(0) if tm else "missing")

    # ---- cross-kit: watcher pins ----
    for fname, pin in sorted(WATCHER_PINS.items()):
        if "input" in fname:
            p = os.path.join(INP, fname)
        else:
            p = os.path.join(OUT, fname)
        try:
            got = sha256(p)
        except FileNotFoundError:
            got = None
        check(f"watcher-pin {fname}", got == pin, "" if got == pin else f"got {got}")

    # ---- r2312 partial state (gate done, third mid-escalation) ----
    p2312 = os.path.join(OUT, "r2312.15000000.pp1.out")
    check("r2312 pp1.out present", os.path.exists(p2312))
    d12 = read(os.path.join(OUT, "r2312.done")).split()
    check("r2312 done form", d12 == ["1", "13734851", "15000000"], " ".join(d12))
    sig12 = []
    for i in range(1, 5):
        p = parse_replay(os.path.join(OUT, f"r2312.15000000.pp{i}.out"))
        check(f"r2312 pp{i}@15M parse", p is not None)
        if p:
            sig12.append((p[2], p[3]))
    if len(sig12) == 4:
        check("r2312 gate 4/4 node-exact", len(set(sig12)) == 1 and
              sig12[0] == (1, 13734851), str(sig12))
    a12 = parse_third(os.path.join(OUT, "r2312.third.A.15000000"))
    check("r2312 thirdA@15M parse", a12 is not None)
    if a12:
        check("r2312 thirdA@15M runlimit (escalation to 30M pending)",
              a12["result"] == 0 and a12["status"] == "runlimit:cap" and
              a12["nodes"] == 15000001,
              f"{a12['result']},{a12['nodes']},{a12['status']}")
    check("r2312 no third.done (frozen mid-third)",
          not os.path.exists(os.path.join(OUT, "r2312.third.done")))
    check("r2312 no 30M third yet",
          not os.path.exists(os.path.join(OUT, "r2312.third.A.30000000")))

    # ---- quarantine artifact (0829z doublewrite incident) ----
    q = os.path.join(OUT, "quarantine", "r2280.30000000.pp2.out.doublewrite-0829z")
    check("quarantine doublewrite artifact present", os.path.exists(q))
    if os.path.exists(q):
        qtxt = read(q)
        check("quarantine artifact is headers-only partial",
              "# replay_done" not in qtxt and "replay," not in qtxt)
    live = parse_replay(os.path.join(OUT, "r2280.30000000.pp2.out"))
    check("live r2280 30M pp2 valid (not the doublewrite)", live is not None)

    # ---- relaunch artifacts ----
    check("nohup-relaunch-0822z.log present",
          os.path.exists(os.path.join(OUT, "nohup-relaunch-0822z.log")))
    check("log LANE4137_START header",
          "LANE4137_START" in read(LOG))
    r2280_starts = re.findall(r"^\S+ START r2280 key=(\S+) legal=(\d+)$", read(LOG), re.M)
    check("r2280 triple-START (doublewrite restarts) consistent",
          len(r2280_starts) == 3 and all(s[0] == "1729945206863696384:0" and s[1] == "94"
                                        for s in r2280_starts), str(r2280_starts))

    # ---- summary ----
    lines.append(f"FROZEN4137_OK={ok_count} FROZEN4137_BAD={bad_count}")
    print("\n".join(lines))
    return 0 if bad_count == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
