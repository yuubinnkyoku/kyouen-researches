#!/usr/bin/env python3
"""Independent read-only in-flight preverify of the live class-14170
(178th lane) and class-14168 (177th lane) segments, snapshot 19:40Z
2026-12-08. Third-party corroboration: this session owns neither
lane (14170 claimed in 22706145, 14168 reclaimed in 5ed64288); the
drivers were alive and writing during the snapshot.

For every row with both r{N}.done and r{N}.third.done present, all
claims are re-derived from the lane raw transcripts on the
persistent knowledge mount (no lane assembler, no kit verifier):
  P1  fleet pins: worklist / k18 / third_impl.js / host_bin sha256
  P2  gate: 4/4 node-exact replay rows at the .done cap; .done match;
      15M->30M escalation rows carry a 4/4 INDET record at 15M
  P3  third: pair-identical rows have A/B node-identical (wallS
      excluded), clean, within cap, .third.done match, escalation
      chains carry runlimit:cap records at every intermediate cap;
      indef rows carry runlimit:cap at cap with no B side
  P4  two-impl agreement: third result == gate result on decisive
      rows (conflicts are BAD); gate-decisive + third-indef rows are
      flagged battery-needed, not BAD
  P5  key/legal: worklist row facts == gate replay key fields ==
      third raw facts
  P6  cross-lane pin obligations re-verified node-exact at raw level:
      14170 r5929 == 193rd-kit r1278 (gate 1 @6,295,954 @15M +
      third 1 @7,348,597, key 1152921504607895584:68719476738
      legal 92), 14168 r5871 == 193rd-kit r1275 (gate 1 @7,055,066
      @15M + third 1 @8,238,597, key 1152921504607895584:67108866
      legal 92). Reference lines fetched byte-exact from the
      published 193rd kit (commit 4eaf1622:
      raw-gate-passes.txt, raw-third.txt), pinned in
      ref-193rd-r1275-r1278.txt.
  P7  intra-segment duplicate-key scan among measured rows.

Verdict-neutral. Exit code 0 iff PREVERIFY_BAD=0 for both lanes.
Standard 11x11 empty board: UNKNOWN.
"""
import hashlib
import sys
from pathlib import Path

L14170 = Path("/home/user/knowledge/kyouen-research/_n11-178th-class14170-lane")
L14168 = Path("/home/user/knowledge/kyouen-research/_n11-177th-class14168-lane")
REF = Path("/home/user/scratchpv/ref-193rd-r1275-r1278.txt")

PIN_WORKLIST = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
PIN_K18 = "40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629"
PIN_THIRD = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"
PIN_HOSTBIN = "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb"

# 193rd-kit published values (raw-gate-passes.txt / raw-third.txt)
PIN_OBLIG = {
    ("14170", "5929"): dict(gate=("1", "6295954", "15000000"),
                            third=("1", "7348597"),
                            lo="1152921504607895584", hi="68719476738", legal="92",
                            peer="r1278"),
    ("14168", "5871"): dict(gate=("1", "7055066", "15000000"),
                            third=("1", "8238527"),
                            lo="1152921504607895584", hi="67108866", legal="92",
                            peer="r1275"),
}


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def worklist(lane):
    rows = {}
    for line in (lane / "input/probe-worklist.csv").read_text().splitlines():
        f = line.split(",")
        if f[0].isdigit():
            rows[f[0]] = f
    return rows


def gate_rows(lane, row, cap):
    out = []
    for i in (1, 2, 3, 4):
        p = lane / f"output/r{row}.{cap}.pp{i}.out"
        lines = [l.split(",") for l in p.read_text().splitlines() if l.startswith("replay,")]
        out.append(lines[-1])
    return out


def third_last(lane, row, side, cap):
    p = lane / f"output/r{row}.third.{side}.{cap}"
    return p.read_text().strip().split("\n")[-1].split(",")


def verify_lane(name, lane, wl):
    bad = []
    lines = [f"=== lane {name} ({lane}) ==="]

    # P1 pins
    pins = {
        "worklist": (sha256(lane / "input/probe-worklist.csv"), PIN_WORKLIST),
        "k18": (sha256(lane / "input/k18.input.csv"), PIN_K18),
        "third": (sha256(lane / "third/third_impl.js"), PIN_THIRD),
        "host_bin": (sha256(lane / "bin/host_bin"), PIN_HOSTBIN),
    }
    for k, (got, want) in pins.items():
        ok = got == want
        lines.append(f"P1-pin-{k}: {'PASS' if ok else 'FAIL'}")
        if not ok:
            bad.append(f"P1-{k}")

    # done rows
    done_rows = sorted(
        (p.name[1:-5] for p in (lane / "output").glob("*.done") if ".third." not in p.name),
        key=int,
    )
    n_complete = 0
    n_gate_only = 0
    w = l = i = 0
    two_impl_ok = 0
    battery_needed = []
    measured_keys = {}
    dupkeys = []

    for row in done_rows:
        gparts = (lane / f"output/r{row}.done").read_text().split()
        gres, gnodes, gcap = gparts[0], gparts[1], gparts[2]
        tpath = lane / f"output/r{row}.third.done"
        if not tpath.exists():
            n_gate_only += 1
            lines.append(f"r{row}: gate {gres} @{gnodes} @{gcap} - third PENDING (not BAD)")
            continue
        tparts = tpath.read_text().split()
        tres, tnodes, tcap, kind = tparts[0], tparts[1], tparts[2], tparts[3]
        n_complete += 1
        if gres == "1":
            w += 1
        elif gres == "2":
            l += 1
        else:
            i += 1

        # P2 gate
        try:
            g = gate_rows(lane, row, gcap)
            exact = [tuple(x[j] for j in (3, 4, 5, 6, 7, 9, 10)) for x in g]
            g_ok = (len(set(exact)) == 1 and g[0][6] == gres and g[0][7] == gnodes
                    and g[0][5] == gcap)
            esc_ok = True
            if gcap == "30000000":
                g15 = gate_rows(lane, row, "15000000")
                esc_ok = all(x[6] == "0" and x[7] == "15000000" and x[5] == "15000000"
                             for x in g15)
            if not (g_ok and esc_ok):
                bad.append(f"P2-r{row}")
                lines.append(f"r{row}: P2 FAIL gate")
                continue
        except Exception as e:
            bad.append(f"P2-r{row}:{e}")
            continue

        # P5 key/legal (gate side)
        wrow = wl.get(row)
        if wrow is None:
            bad.append(f"P5-r{row}-worklist-missing")
            continue
        lo, hi, legal = wrow[2], wrow[3], wrow[4]
        if not (g[0][9] == lo and g[0][10] == hi and g[0][3] == legal):
            bad.append(f"P5-r{row}-gate-key")
            continue
        if (lo, hi) in measured_keys:
            dupkeys.append((row, measured_keys[(lo, hi)]))
        else:
            measured_keys[(lo, hi)] = row

        # P3 third
        try:
            if kind == "pair-identical":
                a = third_last(lane, row, "A", tcap)
                b = third_last(lane, row, "B", tcap)
                diffs = [j for j in range(len(a)) if j != 8 and (j >= len(b) or a[j] != b[j])]
                chain_ok = True
                if tcap != gcap:
                    for c in range(int(gcap), int(tcap), 15000000):
                        ta_low = third_last(lane, row, "A", str(c))
                        chain_ok = chain_ok and ta_low[11] == "runlimit:cap"
                t_ok = (not diffs and a[5] == tres and a[6] == tnodes and a[11] == "clean"
                        and int(a[6]) < int(tcap) and chain_ok)
                if not t_ok:
                    bad.append(f"P3-r{row}")
                    continue
                # P5 third side
                if not (a[9] == lo and a[10] == hi and a[3] == legal and a[4] == legal):
                    bad.append(f"P5-r{row}-third-key")
                    continue
                # P4 two-impl
                if a[5] == gres:
                    two_impl_ok += 1
                else:
                    bad.append(f"P4-r{row}-CONFLICT gate {gres} vs third {a[5]}")
                    continue
                lines.append(f"r{row}: gate {gres} @{gnodes} @{gcap} 4/4 node-exact"
                             f" + third pair {tres} @{tnodes} @{tcap} clean - two-impl OK")
            elif kind == "indef":
                a = third_last(lane, row, "A", tcap)
                bpath = lane / f"output/r{row}.third.B.{tcap}"
                chain_ok = True
                if tcap != gcap:
                    for c in range(int(gcap), int(tcap), 15000000):
                        ta_low = third_last(lane, row, "A", str(c))
                        chain_ok = chain_ok and ta_low[11] == "runlimit:cap"
                t_ok = (tres == "0" and tnodes == str(int(tcap) + 1)
                        and a[5] == "0" and a[6] == str(int(tcap) + 1)
                        and a[11] == "runlimit:cap" and not bpath.exists() and chain_ok)
                if not t_ok:
                    bad.append(f"P3-r{row}-indef")
                    continue
                if not (a[9] == lo and a[10] == hi and a[3] == legal):
                    bad.append(f"P5-r{row}-third-key-indef")
                    continue
                if gres == "0":
                    bad.append(f"P4-r{row}-gate-indef-with-indef-third")
                    continue
                battery_needed.append(f"r{row} (gate {gres} @{gnodes} @{gcap}, third runlimit @{tcap})")
                lines.append(f"r{row}: gate {gres} @{gnodes} @{gcap} decisive + third "
                             f"runlimit:cap @{tcap} - battery-needed (not BAD)")
            else:
                bad.append(f"P3-r{row}-kind")
                continue
        except Exception as e:
            bad.append(f"P3-r{row}:{e}")
            continue

        # P6 pin obligations
        key = (name, row)
        if key in PIN_OBLIG:
            po = PIN_OBLIG[key]
            ok = (gres, gnodes, gcap) == po["gate"] and lo == po["lo"] and hi == po["hi"] \
                 and legal == po["legal"] and kind == "pair-identical" \
                 and (tres, tnodes) == po["third"]
            lines.append(f"P6-pin r{row} == 193rd-kit {po['peer']}: "
                         f"{'PASS node-exact (gate+third+key/legal)' if ok else 'FAIL'}")
            if not ok:
                bad.append(f"P6-r{row}")

    lines.append(f"summary: {n_complete} complete rows ({w} W / {l} L / {i} other), "
                 f"{n_gate_only} gate-only pending, two-impl agree {two_impl_ok}, "
                 f"battery-needed {len(battery_needed)} {battery_needed}, "
                 f"intra-dupkeys {dupkeys}")
    return lines, bad, dict(complete=n_complete, w=w, l=l, i=i,
                            gate_only=n_gate_only, two_impl=two_impl_ok,
                            battery=battery_needed, dupkeys=dupkeys)


def main():
    all_bad = []
    report = []
    stats = {}
    for name, lane in (("14170", L14170), ("14168", L14168)):
        wl = worklist(lane)
        lines, bad, st = verify_lane(name, lane, wl)
        all_bad += [f"{name}:{b}" for b in bad]
        report += lines + [""]
        stats[name] = st

    # P6 reference provenance
    ref = REF.read_text() if REF.exists() else "(reference file not present)"
    report.append("=== P6 reference (193rd kit, commit 4eaf1622, byte-exact fetched lines) ===")
    report.append(ref)
    report.append("")

    report.append(f"PREVERIFY_BAD={len(all_bad)}" + (f" {all_bad}" if all_bad else " (both lanes ALL PASS)"))
    report.append("Verdict-neutral: rows stay adoption-pending scratch; verdicts NOT consumed.")
    report.append("Standard 11x11 empty board: UNKNOWN")
    print("\n".join(report))
    sys.exit(0 if not all_bad else 1)


if __name__ == "__main__":
    main()
