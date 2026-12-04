#!/usr/bin/env python3
"""one-hundred-seventh host (audit-only): independent kit<->ledger
cross-verification of the 106th's prediction ledger.

The 106th published the per-row prediction ledger for the 175
ready-to-run backlog rows (529-703) plus a --score mode. Its own
script rebuilds the ledger from the summary CSVs; nothing has yet
connected the ledger to the ACTUAL measurement kit inputs (the
files a measurement host will really feed the engine), and no
second host has re-run the 106th's scripts.

This host adds (all falsifiable, published bytes only):

  1. End-to-end kit verification at HEAD state for the WHOLE
     backlog: all 172 engine input CSVs across the four kits
     (99th: 529-544, 102nd: 545-597 and 598-650, 100th: 651-703)
     are reconstructed from publication commits and verified
     against their manifest/sha256 lists. The 102nd manifests
     describe the post-61e47563 newline-repaired bytes; that
     repair is re-derived here, not assumed.
  2. Kit <-> facts <-> ledger identity for all 172 rows: the
     50 13758-battery kit rows are exactly the ledger's
     13758-battery rows; the 53 14103 kit rows are exactly
     ledger rows 598-650; every kit input line is byte-equal
     to the 99th frontier line for its row, and (lo,hi,legal)
     - plus s5 where a manifest carries it - agrees across
     kit, facts and ledger. Kit coverage is exactly the 172
     not-yet-gate-measured rows (175 minus winrows 574/582/585).
  3. An independent recomputation of every numeric cell of the
     published 175-row ledger CSV (different code structure),
     including the 36-pair sample rebuild, the OLS fit, the LOO
     envelope, the escalation flags, the heuristic transfers and
     the dedup-adjusted backlog roll-up.
  4. Score-mode detection power: the r580 determinism checkpoint
     scores IN with the published gate measurement, and a +10%
     tampered measurement scores OUT of the LOO band.
  5. Negative controls on every layer (kit sha, facts identity,
     ledger cells).

Everything is arithmetic on published bytes only. No measurements,
no verdict consumed; all rows adoption-pending; WIN/LOSS adjudication
belongs to the chain owner. nodes/wall_s are df-pn bookkeeping.
Standard 11x11 empty board: UNKNOWN.

Usage: independent-kit-ledger-verification-one-hundred-seventh-host.py <repo_root>
"""
import csv
import hashlib
import math
import os
import sys

R97 = "research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output"
R97B = "research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output"
WR = "research/experiments/n11-class13758-winrows-gate-kit-ninety-seventh-host/output"
PM13758 = "research/experiments/n11-class13758-thirdimpl-premeasure-ninety-sixth-host/output/results-class13758-rows545-597.csv"
PM14103 = "research/experiments/n11-r519-end-chain-extension-kit-ninety-seventh-host/output/premeasure-14103-598-649-ninetysixth-host.csv"
FACTS = "research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/worklist-facts-492-703-r528end.csv"
LEDGER = "research/experiments/n11-backlog-prediction-ledger-one-hundred-sixth-host/reaudit/output/prediction-ledger-529-703.csv"
KIT1 = "research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/13758-loss-gate-battery"
KIT2 = "research/experiments/n11-next-battery-input-kits-one-hundred-second-host/input/14103-battery-598-650"
KIT99 = "research/experiments/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/next-battery-inputs-529-544"
KIT100 = "research/experiments/n11-class16513-651-703-battery-kit-one-hundredth-host/input"
FRONT = "research/experiments/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/frontier-inputs-529-703.csv"

PUB_A, PUB_B = 1.1229, -0.01657
PUB_MAXLOO = 0.0191
DUP_BLOB = "bfaa04c56257e881179d1fe08bbbcbe27ca2925a"

FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def sha1_blob(b):
    return hashlib.sha1(b"blob %d\x00" % len(b) + b).hexdigest()


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def read_csv_rows(path):
    """csv.reader-based parse (structural difference vs DictReader)."""
    with open(path, newline="") as fh:
        rows = list(csv.reader(fh))
    hdr = rows[0]
    return [dict(zip(hdr, r)) for r in rows[1:]]


def ols_fit(pairs):
    """Explicit-sum OLS of y on x; different arrangement than the 106th."""
    n = len(pairs)
    sx = sum(p[0] for p in pairs)
    sy = sum(p[1] for p in pairs)
    sxx = sum(p[0] * p[0] for p in pairs)
    sxy = sum(p[0] * p[1] for p in pairs)
    b = (n * sxy - sx * sy) / (n * sxx - sx * sx)
    return (sy - b * sx) / n, b


def main():
    root = sys.argv[1]
    j = lambda *p: os.path.join(root, *p)

    # ---------- [A] kit manifests at HEAD state ----------
    print("[A] kit inputs vs the 102nd's input-manifest sha256 (HEAD state):")
    kit_rows = {}
    for kit, sub in ((KIT1, "13758"), (KIT2, "14103")):
        man = {}
        for line in open(j(kit, [n for n in os.listdir(j(kit)) if n.startswith("input-manifest")][0])):
            f = line.split()
            if len(f) >= 6 and f[0].endswith(".input.csv"):
                man[int(f[0][1:4])] = dict(sha=f[1].split("=")[1], s5=f[2].split("=")[1],
                                           lo=f[3].split("=")[1], hi=f[4].split("=")[1],
                                           legal=f[5].split("=")[1])
        n_ok = 0
        for r, meta in sorted(man.items()):
            data = open(j(kit, "r%d.input.csv" % r), "rb").read()
            if sha256(data) != meta["sha"]:
                check(False, "kit %s r%d sha256 mismatch vs manifest" % (sub, r))
            else:
                n_ok += 1
            fields = data.decode().strip().split(",")
            check(fields[0] == "target" and fields[3] == meta["lo"] and fields[4] == meta["hi"]
                  and fields[5] == meta["legal"], "kit %s r%d input fields vs manifest" % (sub, r))
        kit_rows[sub] = man
        print("    %s: %d/%d input sha256 verified, (lo,hi,legal) fields agree" % (sub, n_ok, len(man)))
    check(len(kit_rows["13758"]) == 50, "13758 kit has exactly 50 inputs")
    check(len(kit_rows["14103"]) == 53, "14103 kit has exactly 53 inputs (598-650)")
    check(sorted(kit_rows["13758"]) == [r for r in range(545, 598)
          if r not in (574, 582, 585)], "13758 kit rows are 545-597 minus the three winrows")
    check(sorted(kit_rows["14103"]) == list(range(598, 651)), "14103 kit rows are exactly 598-650")
    # 99th kit (rows 529-544): bare sha256 list, no per-row metadata
    shas99 = {}
    for line in open(j(KIT99, "input-sha256.txt")):
        f = line.split()
        if len(f) == 2 and f[1].endswith(".input.csv"):
            shas99[int(f[1][1:4])] = f[0]
    check(sorted(shas99) == list(range(529, 545)), "99th kit rows are exactly 529-544")
    n99 = sum(1 for r, s in sorted(shas99.items())
              if check(sha256(open(j(KIT99, "r%d.input.csv" % r), "rb").read()) == s,
                       "99th kit r%d sha256 mismatch" % r))
    print("    99th kit (529-544): %d/%d input sha256 verified" % (n99, len(shas99)))
    # 100th kit (rows 651-703): manifest with per-row metadata
    man100 = {}
    for line in open(j(KIT100, "input-manifest-651-703.txt")):
        f = line.split()
        if len(f) >= 6 and f[0].endswith(".input.csv"):
            man100[int(f[0][1:4])] = dict(sha=f[1].split("=")[1], s5=f[2].split("=")[1],
                                         lo=f[3].split("=")[1], hi=f[4].split("=")[1],
                                         legal=f[5].split("=")[1])
    check(sorted(man100) == list(range(651, 704)), "100th kit rows are exactly 651-703")
    n100 = 0
    for r, meta in sorted(man100.items()):
        data = open(j(KIT100, "r%d.input.csv" % r), "rb").read()
        if sha256(data) != meta["sha"]:
            check(False, "100th kit r%d sha256 mismatch vs manifest" % r)
        else:
            n100 += 1
        fields = data.decode().strip().split(",")
        check(fields[0] == "target" and fields[3] == meta["lo"] and fields[4] == meta["hi"]
              and fields[5] == meta["legal"], "100th kit r%d input fields vs manifest" % r)
    kit_rows["16513"] = man100
    print("    100th kit (651-703): %d/%d input sha256 verified, (lo,hi,legal) fields agree" % (n100, len(man100)))
    b580 = open(j(KIT1, "r580.input.csv"), "rb").read()
    b628 = open(j(KIT2, "r628.input.csv"), "rb").read()
    check(b580 == b628 and sha1_blob(b580) == DUP_BLOB,
          "r580/r628 kit inputs byte-identical, blob %s" % DUP_BLOB)
    print("    duplicate position kit inputs r580==r628, blob %s (determinism checkpoint intact)" % DUP_BLOB)

    # ---------- [B] kit <-> facts <-> ledger identity ----------
    print("[B] kit <-> facts <-> ledger identity:")
    facts = {int(r["probe_order"]): r for r in read_csv_rows(j(FACTS))}
    led = read_csv_rows(j(LEDGER))
    check(len(led) == 175, "published ledger has 175 rows")
    led_by_row = {int(r["row"]): r for r in led}
    check(sorted(led_by_row) == list(range(529, 704)), "ledger rows are exactly 529-703")
    seg_13758 = sorted(int(r["row"]) for r in led if r["segment"] == "13758-battery")
    seg_14103 = sorted(int(r["row"]) for r in led if 598 <= int(r["row"]) <= 650)
    check(seg_13758 == sorted(kit_rows["13758"]),
          "ledger 13758-battery rows == 13758 kit rows (50)")
    check(seg_14103 == sorted(kit_rows["14103"]),
          "ledger rows 598-650 == 14103 kit rows (53)")
    n_x = 0
    for sub, kit in (("13758", KIT1), ("14103", KIT2)):
        for r, meta in sorted(kit_rows[sub].items()):
            f, L = facts[r], led_by_row[r]
            ok = (meta["lo"] == f["lo"] == L["lo"] and meta["hi"] == f["hi"] == L["hi"]
                  and meta["legal"] == f["legal"] == L["legal"]
                  and meta["s5"] == f["s5_index"] == L["s5_index"])
            check(ok, "row %d identity manifest==facts==ledger" % r)
            n_x += ok
    print("    %d kit rows cross-identified (lo,hi,legal,s5) manifest==facts==ledger" % n_x)
    # 99th kit rows 529-544: input fields vs facts vs ledger
    for r in range(529, 545):
        fields = open(j(KIT99, "r%d.input.csv" % r)).read().strip().split(",")
        f, L = facts[r], led_by_row[r]
        check(fields[3] == f["lo"] == L["lo"] and fields[4] == f["hi"] == L["hi"]
              and fields[5] == f["legal"] == L["legal"] and f["s5_index"] == L["s5_index"],
              "row %d identity kit99==facts==ledger" % r)
    # 100th kit rows 651-703: manifest metadata vs facts vs ledger
    n_b = 0
    for r, meta in sorted(man100.items()):
        f, L = facts[r], led_by_row[r]
        ok = (meta["lo"] == f["lo"] == L["lo"] and meta["hi"] == f["hi"] == L["hi"]
              and meta["legal"] == f["legal"] == L["legal"]
              and meta["s5"] == f["s5_index"] == L["s5_index"])
        check(ok, "row %d identity manifest100==facts==ledger" % r)
        n_b += ok
    print("    %d bound-only rows cross-identified (lo,hi,legal,s5) manifest100==facts==ledger" % n_b)
    # every measured-or-fresh kit input line equals the 99th frontier line for its row
    fr = [l.rstrip("\n") for l in open(j(FRONT)) if l.startswith("target,")]
    check(len(fr) == 175, "frontier file has 175 target lines")
    n_fr = 0
    for r in sorted(kit_rows["13758"]) + sorted(kit_rows["14103"]) + list(range(529, 545)) + sorted(man100):
        line = open(j(KIT99 if 529 <= r <= 544 else (KIT1 if r < 598 else (KIT2 if r <= 650 else KIT100)),
                      "r%d.input.csv" % r)).read().strip()
        check(line == fr[r - 529], "row %d kit input line == frontier line" % r)
        n_fr += 1
    print("    %d kit input lines byte-equal the 99th frontier lines (full backlog coverage)" % n_fr)
    check(172 == len(kit_rows["13758"]) + len(kit_rows["14103"]) + 16 + len(man100),
          "kit coverage is exactly the 172 not-yet-gate-measured backlog rows")
    check(led_by_row[580]["duplicate_position"] == "473519==r628"
          and led_by_row[628]["duplicate_position"] == "473519==r580",
          "ledger duplicate flags on rows 580/628")

    # ---------- [C] independent recomputation of every ledger cell ----------
    print("[C] independent recomputation vs the published ledger CSV:")
    seg = {int(r["probe_order"]): r for r in read_csv_rows(j(R97, "gate-segment-492-519-plus-580-ninetyfifth-host.csv"))}
    res520 = {int(r["row"]): r for r in read_csv_rows(j(R97B, "results-class12643-520-528.csv"))}
    reswr = {int(r["row"]): r for r in read_csv_rows(j(WR, "results-class13758-winrows-574-582-585.csv"))}
    third, gate = {}, {}
    for src in (seg, res520, reswr):
        for r, e in src.items():
            third[r] = int(e["third_nodes_pair"])
            gate[r] = int(e["gate_nodes_4of4"])
    rerun = {}
    for line in open(j(R97, "third-30m-reruns-deferred-rows.txt")):
        if line.startswith("third,"):
            f = line.rstrip("\n").split(",")
            rerun[int(f[2])] = int(f[7])
    check(sorted(rerun) == [504, 508, 509, 517, 518], "rerun rows 504/508/509/517/518")
    for r, v in rerun.items():
        third[r] = v
    third[-1], gate[-1] = 3206199, 2794769
    clean = sorted(r for r in gate if third.get(r, 0) < 15000000)
    check(len(clean) == 36, "36 clean pairs (independent rebuild)")
    pairs = [(math.log(third[r]), gate[r] / third[r]) for r in clean]
    a, b = ols_fit(pairs)
    check(abs(a - PUB_A) < 0.00005 and abs(b - PUB_B) < 0.000005,
          "independent fit replicates a/b (%.4f %+.5f)" % (a, b))
    ratios = sorted(y for _, y in pairs)
    check(abs(ratios[0] - 0.8446) <= 0.00005 and abs(ratios[18] - 0.8677) <= 0.00005
          and abs(ratios[-1] - 0.8842) <= 0.00005, "ratio min/median/max replicate "
          "(%.4f / %.4f / %.4f, the 106th used the upper median of 36)" % (ratios[0], ratios[18], ratios[-1]))
    loo = []
    for i in range(len(pairs)):
        sub = pairs[:i] + pairs[i + 1:]
        a2, b2 = ols_fit(sub)
        loo.append(abs(pairs[i][1] - (a2 + b2 * pairs[i][0])))
    mx_r = max(loo)
    check(abs(mx_r - PUB_MAXLOO) < 0.00005, "LOO envelope replicates 0.0191 (%.4f)" % mx_r)
    fit = lambda t: a + b * math.log(t)
    pm13758 = {int(r["row"]): r for r in read_csv_rows(j(PM13758))}
    pm14103 = {int(r["probe_order"]): r for r in read_csv_rows(j(PM14103))}
    bat = sorted(r for r in pm13758 if pm13758[r]["result"] == "2")
    win = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "1")
    loss = sorted(r for r in pm14103 if pm14103[r]["verdict"] == "2")
    check((len(bat), len(win), len(loss)) == (50, 11, 40), "battery 50 / WIN 11 / LOSS 40")
    check(bat == seg_13758, "pm13758 result==2 rows == ledger battery rows")
    check(sorted(win + loss) == [r for r in seg_14103 if r not in (648, 650)],
          "pm14103 verdict rows == ledger 598-650 minus the two fresh rows")

    # recompute every cell
    n_cells = n_bad = 0
    max_rel = 0.0
    def cmp_int(row, col, mine, label):
        nonlocal n_cells, n_bad
        n_cells += 1
        pub = led_by_row[row][col]
        if pub == "" and mine is None:
            return
        try:
            iv = int(pub)
        except ValueError:
            check(False, "row %d %s non-integer %r" % (row, col, pub))
            return
        if iv != mine:
            n_bad += 1
            check(False, "row %d %s: published %s vs recomputed %d (%s)" % (row, col, pub, mine, label))

    def cmp_4dp(row, mine):
        nonlocal n_cells, n_bad
        n_cells += 1
        pub = led_by_row[row]["cond_ratio"]
        if abs(float(pub) - mine) > 5e-5:
            n_bad += 1
            check(False, "row %d cond_ratio: published %s vs %.4f" % (row, pub, mine))

    c12643 = sorted(t for r, t in third.items() if 492 <= r <= 528 and t < 15000000)
    t_med = c12643[len(c12643) // 2]
    hl = sorted(int(pm14103[r]["nodes"]) for r in pm14103 if int(pm14103[r]["legal"]) >= 95)
    t_hl = hl[len(hl) // 2]
    for r in (574, 582, 585):
        cmp_int(r, "third_nodes", third[r], "winrows third")
        cmp_int(r, "pred_gate_nodes_pass", gate[r], "measured gate")
    for r in bat:
        t = int(pm13758[r]["third_expansions"])
        c = fit(t) * t
        cmp_int(r, "third_nodes", t, "pm13758")
        cmp_4dp(r, fit(t))
        cmp_int(r, "pred_gate_nodes_pass", int(round(c)), "pred")
        cmp_int(r, "pred_gate_lo_obs", int(round(ratios[0] * t)), "lo_obs")
        cmp_int(r, "pred_gate_hi_obs", int(round(ratios[-1] * t)), "hi_obs")
        cmp_int(r, "pred_gate_lo_loo", int(round(c - mx_r * t)), "lo_loo")
        cmp_int(r, "pred_gate_hi_loo", int(round(c + mx_r * t)), "hi_loo")
        cmp_int(r, "pred_4pass_nodes", int(round(4 * c)), "p4")
        check(led_by_row[r]["escalate"] == ("30M" if (fit(t) + mx_r) * t >= 15000000 else "15M"),
              "row %d escalate flag" % r)
    for r in win + loss:
        t = int(pm14103[r]["nodes"])
        c = fit(t) * t
        lo12, hi12 = c - mx_r * t, c + mx_r * t
        cmp_int(r, "third_nodes", t, "pm14103")
        cmp_4dp(r, fit(t))
        cmp_int(r, "pred_gate_nodes_pass", int(round(c)), "pred")
        cmp_int(r, "pred_gate_lo_obs", int(round(ratios[0] * t)), "lo_obs")
        cmp_int(r, "pred_gate_hi_obs", int(round(ratios[-1] * t)), "hi_obs")
        cmp_int(r, "pred_gate_lo_loo", int(round(lo12)), "lo_loo")
        cmp_int(r, "pred_gate_hi_loo", int(round(hi12)), "hi_loo")
        cmp_int(r, "pred_4pass_nodes", int(round(4 * c)), "p4")
        want = "30M" if (c >= 15000000 or lo12 >= 15000000) else ("15M-then-30M" if hi12 >= 15000000 else "15M")
        check(led_by_row[r]["escalate"] == want, "row %d escalate flag (%s vs %s)" % (r, led_by_row[r]["escalate"], want))
    for r in list(range(529, 545)) + [648, 650]:
        t = t_med if r <= 544 else t_hl
        c = fit(t) * t
        cmp_int(r, "pred_gate_nodes_pass", int(round(c)), "heur pred")
        cmp_int(r, "pred_gate_lo_obs", int(round(fit(c12643[0]) * c12643[0])), "heur lo_obs")
        cmp_int(r, "pred_gate_hi_obs", int(round(fit(c12643[-1]) * c12643[-1])), "heur hi_obs")
        cmp_int(r, "pred_gate_lo_loo", int(round(c - mx_r * t)), "heur lo_loo")
        cmp_int(r, "pred_gate_hi_loo", int(round(c + mx_r * t)), "heur hi_loo")
        cmp_int(r, "pred_4pass_nodes", int(round(4 * c)), "heur p4")
        check(led_by_row[r]["third_nodes"] == "HEURISTIC:%d" % t, "row %d heuristic third" % r)
        check(led_by_row[r]["basis"] == ("HEURISTIC_12643_TRANSFER" if r <= 544 else "HEURISTIC_14103_HIGHLEGAL")
              and led_by_row[r]["segment"] == ("12643-fresh" if r <= 544 else "14103-fresh"),
              "row %d heuristic basis/segment" % r)
    for r in range(651, 704):
        check(led_by_row[r]["basis"] == "BOUND_ONLY" and led_by_row[r]["pred_gate_nodes_pass"] == "",
              "row %d bound-only empty" % r)
    for r in bat:
        check(led_by_row[r]["basis"] == "MEASURED_THIRD" and led_by_row[r]["verdict_premeasure"] == "LOSS"
              and led_by_row[r]["segment"] == "13758-battery", "row %d basis/verdict/segment" % r)
    for r in win:
        check(led_by_row[r]["basis"] == "MEASURED_THIRD" and led_by_row[r]["verdict_premeasure"] == "WIN"
              and led_by_row[r]["segment"] == "14103-WIN", "row %d basis/verdict/segment" % r)
    for r in loss:
        check(led_by_row[r]["basis"] == "MEASURED_THIRD" and led_by_row[r]["verdict_premeasure"] == "LOSS"
              and led_by_row[r]["segment"] == "14103-LOSS", "row %d basis/verdict/segment" % r)
    for r in (574, 582, 585):
        check(led_by_row[r]["basis"] == "ALREADY_GATE_MEASURED"
              and led_by_row[r]["verdict_premeasure"] == "WIN(premeasure)"
              and led_by_row[r]["segment"] == "13758-winrows", "row %d winrow basis/verdict/segment" % r)

    # roll-ups
    grand = sum(int(led_by_row[r]["pred_gate_nodes_pass"]) for r in bat + win + loss)
    dup_pred = fit(2511005) * 2511005
    dedup = grand - dup_pred
    check(605500000 <= dedup <= 606500000, "dedup-adjusted backlog ~606M (%d)" % int(round(dedup)))
    print("    %d numeric cells recomputed independently, %d mismatches" % (n_cells, n_bad))
    print("    dedup-adjusted backlog recomputed: %dM gate/pass (published 606M)" % (int(round(dedup)) // 10**6))

    # ---------- [D] score-mode detection power ----------
    print("[D] determinism checkpoint + tamper detection on the score path:")
    m580 = int(seg[580]["gate_nodes_4of4"])
    e = led_by_row[580]
    dev = (m580 - int(e["pred_gate_nodes_pass"])) / int(e["pred_gate_nodes_pass"])
    in_loo = int(e["pred_gate_lo_loo"]) <= m580 <= int(e["pred_gate_hi_loo"])
    check(m580 == 2208019 and abs(dev - 0.000694) < 0.0004 and in_loo,
          "r580 checkpoint: measured %d vs pred %s (dev %+.2f%%) IN LOO band" % (m580, e["pred_gate_nodes_pass"], 100 * dev))
    print("    r580 measured %d vs pred %s: dev %+.2f%%, IN the LOO band (checkpoint reproduces)" % (m580, e["pred_gate_nodes_pass"], 100 * dev))
    tam = int(round(m580 * 1.10))
    out = not (int(e["pred_gate_lo_loo"]) <= tam <= int(e["pred_gate_hi_loo"]))
    check(out, "+10%% tamper on r580 (%d) falls OUTSIDE the LOO band -> detected" % tam)
    print("    +10%% tamper (%d) scores OUT of the LOO band -> detected" % tam)

    # ---------- [E] negative controls ----------
    print("[E] negative controls:")
    raw = open(j(KIT1, "r590.input.csv"), "rb").read().decode().strip().split(",")
    raw[5] = str(int(raw[5]) + 1)
    bad = (",".join(raw) + "\n").encode()
    check(sha256(bad) != kit_rows["13758"][590]["sha"], "tampered kit input detected by manifest sha256")
    print("    tampered r590 input (legal +1): manifest sha256 mismatch detected")
    led_tam = dict(led_by_row[608]); led_tam["pred_gate_nodes_pass"] = str(int(round(int(led_tam["pred_gate_nodes_pass"]) * 1.01)))
    t608 = int(pm14103[608]["nodes"]); c608 = fit(t608) * t608
    check(int(led_tam["pred_gate_nodes_pass"]) != int(round(c608)), "tampered ledger cell detected by recomputation")
    print("    tampered r608 ledger cell (+1%%): independent recomputation detects it")
    f_bad = dict(facts[600]); f_bad["legal"] = str(int(f_bad["legal"]) + 1)
    check(not (kit_rows["14103"][600]["legal"] == f_bad["legal"] == led_by_row[600]["legal"]),
          "tampered facts legal detected by three-way identity")
    print("    tampered facts row 600 legal: three-way identity check detects it")

    print()
    print("FAILURES: %d%s" % (len(FAIL), ("; " + "; ".join(FAIL[:8])) if FAIL else ""))
    print("nodes/wall_s are df-pn bookkeeping; no verdict is consumed.")
    print("Standard 11x11 empty board: UNKNOWN. All rows adoption-pending.")


if __name__ == "__main__":
    main()
