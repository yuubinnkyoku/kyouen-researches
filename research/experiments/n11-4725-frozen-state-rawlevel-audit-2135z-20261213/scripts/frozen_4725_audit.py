#!/usr/bin/env python3
"""Third-party raw-level audit of the frozen class-4725 lane state (175th lane).

The 4725 lane driver died some time after 14:17Z (mount snapshot boundary);
its deadline (16:24:22Z) passed with no completion kit published. This
script audits the FROZEN mount state read-only:

- 15 done rows r2332..r2346: gate 4-pass batteries (node-exact), third
  A/B pairs (node-identical, wallS excluded), .done/.third.done markers,
  two-impl agreement, facts/input/key/legal consistency;
- k18cal calibration vs the standard pin;
- lane log per-row consistency;
- cross-kit: r2340/r2341 lane30m raws + input csvs == the published
  watcher-kit MANIFEST pins (n11-4725-60m-esc-watcher-1325z-20261213);
- r2347 partial state and the stale 13:29Z consolidate artifacts
  documented as observations.

No writes to the lane dir. No verdict consumption; WIN/LOSS adjudication
is chain-owner only. 11x11 empty board UNKNOWN.
"""
import hashlib
import os
import re
import sys

LANE = "/home/user/knowledge/kyouen-research/_n11-175th-class4725-lane"
OUT = os.path.join(LANE, "output")
INP = os.path.join(LANE, "input")
LOG = os.path.join(OUT, "lane4725.log")

ROWS = list(range(2332, 2347))  # done rows in the frozen state

# published watcher-kit pins (n11-4725-60m-esc-watcher-1325z-20261213 MANIFEST)
WATCHER_PINS = {
    "r2340.input.csv": "0e39f7f47537149c015d205e59877cd9ad98d1210c41cc098f70b2fb48f05c22",
    "r2340.15000000.pp1.out": "c247048b713336606ec7f5a1586a07b3808681fbc70c2822c3b2c68fc650f0de",
    "r2340.15000000.pp2.out": "0f56132630e57550328a88344ac23cd1f854530024882d0711c4bc37544aa0ab",
    "r2340.15000000.pp3.out": "57004aa1da6ef3a046a8acba081cb6a3a94486b5e5418a633748a14d83bd64b0",
    "r2340.15000000.pp4.out": "3e5c972d73edc669a70fc7facd6466bb97711c8c7525b87fd6edb3cc8dbd8c62",
    "r2340.30000000.pp1.out": "6bd18fd631da1d28074720e18a44108a508fc8619e30795d3eb3503ce750b7a6",
    "r2340.30000000.pp2.out": "9fae80d510245df0520d69e1311b68b539f915ae7345d8020171ec86b242509d",
    "r2340.30000000.pp3.out": "f0b98744897cdf7a58fd34666db11e17205194effa98c7de050db2c671793b82",
    "r2340.30000000.pp4.out": "9fae80d510245df0520d69e1311b68b539f915ae7345d8020171ec86b242509d",
    "r2340.done": "5e15aead3fbc2fedc3ba45b16ad4d7728f9ea2fce58faf165314cde721d40e47",
    "r2340.third.A.15000000": "666185001283b2d8a927b32ad3610acd0642f8980105ac4ff9032e333f4fa387",
    "r2340.third.A.30000000": "8e581a14834d217ff2b8a3c6a682f8b54a33f43af1dea18cd89ee5130362e0ec",
    "r2340.third.done": "e77bc591f4353cabf5625c485f9aa68615a6fd6ae6e1c9dd9ad6b84263c74104",
    "r2341.input.csv": "0a818aa5f092c0b82308ea75136011530f4b4179bca9bf00909bc00153a9e4d7",
    "r2341.15000000.pp1.out": "908379101fd58763d16ff733cb9ce457822a76c3248bd4639f21f48fb9b1fdbc",
    "r2341.15000000.pp2.out": "908379101fd58763d16ff733cb9ce457822a76c3248bd4639f21f48fb9b1fdbc",
    "r2341.15000000.pp3.out": "ec987dc65ca844719c7690ebf07e92666331541d5eca197aa504b1634e616bc9",
    "r2341.15000000.pp4.out": "ee13452703626a9e135d4bbbac31a1795ffbdceadf51b4c56ab14a8ab44c1e33",
    "r2341.30000000.pp1.out": "8bcf3ce8e9ab2a831f7f680031da44351b366ed5adf06b0049f7c54e5943c249",
    "r2341.30000000.pp2.out": "ebfc9d4565daa0b712778af18c9789c19b040afd8346a70934490279154d501a",
    "r2341.30000000.pp3.out": "27182b26d5e0029b3e96acc7d753bd47260cf736eac10147bc1b8ce4f71028f5",
    "r2341.30000000.pp4.out": "1ef0d886d315a8b04a529d42435f82a7bbf235ad93994412712106e4ea9b708b",
    "r2341.done": "5e15aead3fbc2fedc3ba45b16ad4d7728f9ea2fce58faf165314cde721d40e47",
    "r2341.third.A.15000000": "f564e2321238e1b686f005afff367a9297f6bbd425064885b9f15f9967976d6c",
    "r2341.third.A.30000000": "f83a3939caa73106a46881192f7a876b99b5213c7df5e882222b50c0cf5e2372",
    "r2341.third.done": "e77bc591f4353cabf5625c485f9aa68615a6fd6ae6e1c9dd9ad6b84263c74104",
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
    for ln in read(os.path.join(INP, "rows2332-2387-facts.txt")).splitlines():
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

    # ---- r2347 partial state ----
    p2347 = os.path.join(OUT, "r2347.15000000.pp1.out")
    check("r2347 pp1.out present", os.path.exists(p2347))
    if os.path.exists(p2347):
        pr = parse_replay(p2347)
        check("r2347 pp1.out complete", pr is not None,
              "" if pr else "no replay_done")
        check("r2347 no .done (in progress)",
              not os.path.exists(os.path.join(OUT, "r2347.done")))
        key7, legal7 = facts[2347]
        if pr:
            lo7, hi7 = key7.split(":")
            check("r2347 pp1 key/legal", pr[4] == lo7 and pr[5] == hi7 and pr[0] == legal7)

    # ---- stale consolidate artifacts (13:29Z snapshot) ----
    csv = read(os.path.join(OUT, "results-gate-4725.csv")).strip().splitlines()
    hdr = csv[0].split(",")
    check("stale CSV header", hdr[0] == "row" and "verdict" in hdr, str(hdr[:3]))
    csv_rows = {}
    for ln in csv[1:]:
        p = ln.split(",")
        csv_rows[int(p[0])] = p
    check("stale CSV 12 rows", len(csv_rows) == 12, str(len(csv_rows)))
    for r, p in sorted(csv_rows.items()):
        rt = f"r{r}"
        dtxt = read(os.path.join(OUT, f"{rt}.done")).split()
        ttxt = read(os.path.join(OUT, f"{rt}.third.done")).split()
        if p[4] == "None":
            # gate mid-measurement at the 13:29Z snapshot; frozen state supersedes
            check(f"stale CSV {rt} gate pending-at-snapshot superseded",
                  os.path.exists(os.path.join(OUT, f"{rt}.done")), "csv None gate")
        else:
            check(f"stale CSV {rt} gate", p[4] == dtxt[0] and p[5] == dtxt[1],
                  f"csv {p[4]},{p[5]} vs done {dtxt[0]},{dtxt[1]}")
        if p[6] == "None":
            if p[4] == "None":
                # whole row pending at snapshot; frozen third must exist
                check(f"stale CSV {rt} third pending-at-snapshot superseded",
                      os.path.exists(os.path.join(OUT, f"{rt}.third.done")),
                      "csv None row")
            else:
                # INDET thirds are recorded as None in the CSV convention
                check(f"stale CSV {rt} third None == frozen INDET",
                      ttxt[0] == "0", f"third.done {ttxt[0]}")
        else:
            check(f"stale CSV {rt} third", p[6] == ttxt[0] and p[7] == ttxt[1],
                  f"csv {p[6]},{p[7]} vs third {ttxt[0]},{ttxt[1]}")
    vr = read(os.path.join(OUT, "verify-report-4725.txt"))
    check("stale verify-report measured=12", "measured=12" in vr)
    check("stale verify-report BAD r2343 mid-measurement",
          "BAD: r2343: 15M passes incomplete" in vr)
    d43 = read(os.path.join(OUT, "r2343.done")).split()
    check("r2343 done supersedes stale BAD", d43[0] == "2" and d43[1] == "14178373",
          " ".join(d43))

    # ---- summary ----
    lines.append(f"FROZEN4725_OK={ok_count} FROZEN4725_BAD={bad_count}")
    print("\n".join(lines))
    return 0 if bad_count == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
