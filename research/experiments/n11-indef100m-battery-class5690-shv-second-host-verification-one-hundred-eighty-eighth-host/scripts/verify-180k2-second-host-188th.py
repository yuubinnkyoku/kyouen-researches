#!/usr/bin/env python3
"""n11 188th host (nominal at build time): second-host verification of the
180th host kit that second-host-verified the 177th exploratory 100M battery
(class-5690 rows r1079/r1112/r1119).

Verified kit: research/experiments/
n11-indef100m-battery-class5690-second-host-verification-one-hundred-eightieth-host/
(self-described in its README as "180th host kit 3"; the directory name
carries no kit ordinal). That kit re-derived every verdict-relevant claim of
the 177th battery (n11-indef100m-battery-class5690-r1079-r1112-r1119-
one-hundred-seventy-seventh-host) from the published raw transcripts with an
independently written script (verify_177th_battery.py, gates G1-G8) and
cross-checked the upstream 175th battery records.

Layers of this driver (all offline; both mirrors and the upstream CSV are
supplied as arguments fetched fresh from live main by the running host):

  [0] own kit layout + own MANIFEST-sha256 intake + argument presence
      (fail-closed)
  [1] mirror-180k2 pins: sha256 (5 files) + git blob sha1 (5 files,
      recomputed locally with hashlib) + the mirror's own MANIFEST
      self-consistency (4 entries re-hashed)
  [2] mirror-177 pins: MANIFEST re-hash (27 files) + git blob sha1
      (27 files, recomputed locally)
  [3] unmodified 180th-driver reruns: the mirrored verify_177th_battery.py
      runs 3 times against a staged copy of the mirrored 177th kit;
      rc=0, byte-identical, md5 pinned; the published verify-report.txt
      equals the rerun stdout plus one trailing "rc=0" line (the 180th
      capture convention, documented and checked here)
  [4] independent re-derivation from the 177th raws with a parser written
      for this kit (not derived from verify_177th_battery.py): k18 pins,
      gate 4/4 node-exactness on replay fields 4-8 (wall_s excluded),
      third A/B node-identity on fields 1-8,10- (wall_s excluded), pinned
      node counts, row identities, two-implementation agreement, 30M
      consistency, EXPLORATORY line agreement, and the shipped
      re-derivation capture (output/rederivation-188.json) consistency
  [5] upstream 175th cross-check: results-gate-5690.csv records the three
      rows as INDET@30M with third=None, keys/legal matching the raws
  [6] epistemic state banner in the verified kit's README

This driver performs no network access and no game-theoretic measurement.
Verification-only: verdicts are NOT consumed; the standard 11x11 empty
board remains UNKNOWN.

Self tamper controls: run with --tamper=T1..T5 to apply one modification
before gating; each control must fail-closed with the measured gate set
and rc=1.
"""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
OWN_MANIFEST = KIT / "MANIFEST-sha256"
REVER = KIT / "output" / "rederivation-188.json"

M180_FILES = [
    "README.md",
    "MANIFEST-sha256",
    "verify_177th_battery.py",
    "verify-report.txt",
    "upstream-crosscheck.txt",
]

# pins re-derived on this host from live main (2026-12-07); sha256 of the
# exact bytes served by the connector, git blob sha1 recomputed with
# Python hashlib
M180_SHA256 = {
    "README.md": "451902b45484c057bf8490935bbfa13483bcb741dd58973b05741756ff162a3c",
    "MANIFEST-sha256": "db8dca005bfd115e2e2757df90f7f48fa1b17550eb395580bf8291fdd6c78350",
    "verify_177th_battery.py": "214eb8ccf65fa1c5d78a8f4c946077ef6c19a3984d6bc28b5249883c2770c8dc",
    "verify-report.txt": "9a460bdfee2a3b983f519a237375224774ba0e7d3d49c34d467319b5fe94e046",
    "upstream-crosscheck.txt": "ab10d3d4a47a497b1bdc8d142a2963201626b4967de290e381f87a7a9e4387fe",
}
M180_GITSHA1 = {
    "README.md": "d89cb2a9858c717e9be4ede6e5d6bbf11333f55a",
    "MANIFEST-sha256": "8277e93d08843e5c34111f30284ac7ef6d74f6bf",
    "verify_177th_battery.py": "51db6e9efd19bde833b97444f3aa1c29b4705c07",
    "verify-report.txt": "54011d6b25c63a71456ad6c571607bdfab11b6bb",
    "upstream-crosscheck.txt": "49bd7fe92e2b30a5234285d6b92d8dcda525e485",
}

# mirror-177 = the 27 published files of the 177th battery kit; sha256 pins
# come from that kit's own MANIFEST-sha256 (re-hashed here), git blob sha1s
# recomputed locally from the fetched bytes
M177_MANIFEST_ENTRIES = 27
M177_GITSHA1 = {
    "README.md": "ff70f375ab8c8e1b2ae18380b593db64a55fe6a2",
    "output/battery100m.log": "b930bb1d46cc42cb15ac8f6d35d48e65ed28dc56",
    "output/calibration/k18cal.pp1.out": "3b81297b7fc89c646449e05c5ed430aec201f7af",
    "output/calibration/k18cal.pp2.out": "cd5979599d721e79841912cb1b36d96a015ae5e9",
    "output/calibration/k18cal.third.txt": "66d6be2beb52b2a115ed40a2dc4dd30847a478e6",
    "output/gate/r1079.100000000.pp1.out": "c119315be42d501341bf8b8bc8c7d8eac40500db",
    "output/gate/r1079.100000000.pp2.out": "3936fb438114d78c5f2ad63f47915928238b91a9",
    "output/gate/r1079.100000000.pp3.out": "97a77b3b1916cb10584a0cee6f58914173f3a6ec",
    "output/gate/r1079.100000000.pp4.out": "c119315be42d501341bf8b8bc8c7d8eac40500db",
    "output/gate/r1112.100000000.pp1.out": "74d52e5e7b294b750b965ecd3045d34a63b5a669",
    "output/gate/r1112.100000000.pp2.out": "faaa989481eb8b4005359ab804daead453014c8d",
    "output/gate/r1112.100000000.pp3.out": "d01f3f83ed53259012f01c618ccea7a29932e631",
    "output/gate/r1112.100000000.pp4.out": "266ed02a09f52979358c5177463713443ebf34af",
    "output/gate/r1119.100000000.pp1.out": "c3864f40cb49311809d58940994e158b485d5233",
    "output/gate/r1119.100000000.pp2.out": "273a975a51d1e2e1f161cf0944a0610ac4529a45",
    "output/gate/r1119.100000000.pp3.out": "4a6adacf36d59a53845ca254794e40ce18df1bd4",
    "output/gate/r1119.100000000.pp4.out": "d3096e7ef81558313ed8e3c9944a067134933a65",
    "output/lane5690-exploratory-lines.txt": "9bbe48ff6cb40b6e5d200f928562937fd02979d8",
    "output/results.md": "b059d493bca575158deeb184e7d570dbab3b4053",
    "output/third/r1079.thirdx.100000000.A": "4c45b84f990f5a87e3b189bb99b6928a9d63ee2f",
    "output/third/r1079.thirdx.100000000.B": "cfebfb34851a7665257b7c10b0539f290474a816",
    "output/third/r1112.thirdx.100000000.A": "8e980e1f06f8c9b5cd9eea5470261a114e9fd7ee",
    "output/third/r1112.thirdx.100000000.B": "918947bf87e659696d2f02f218b7b0163dbca768",
    "output/third/r1119.thirdx.100000000.A": "0812c10a36ed6ae4c0f909d2a5d25409f788acf8",
    "output/third/r1119.thirdx.100000000.B": "b39ac397cc99a1544b7f5313209e54c64a9e5770",
    "scripts/battery100m5690.sh": "dd6c34ea2ae76b0332d3b0b03fae04dd3d49514c",
    "session-log.md": "2117bdf4ffc688a260376f1171d313eaad0850b0",
    "MANIFEST-sha256": "8941ef489490d1d02d2119711a966ac2b3d7a7c6",
}

# 180th-driver rerun pins (measured on this host before this driver was
# finalized; the 3 reruns inside gate [3] must reproduce them exactly)
DRIVER_MD5 = "04848d654f62703f8bf106137c9fd325"
DRIVER_STDOUT_BYTES = 119

# independent re-derivation expected values (from the 177th published raws;
# every value re-derived here, none trusted from prose)
K18_GATE_FIELDS = ["88", "0", "15000000", "2", "2794769"]
K18_THIRD_PREFIX = "third,k18cal,5,88,88,2,3206199,1825665"
ROWS = {
    "1079": dict(lo="1189513251579232260", hi="2", legal="95",
                 gate_nodes="38396204", third_nodes="45704905"),
    "1112": dict(lo="1189513251579232256", hi="18", legal="89",
                 gate_nodes="31866257", third_nodes="38062933"),
    "1119": dict(lo="1188950301625810952", hi="130", legal="95",
                 gate_nodes="34012801", third_nodes="40873188"),
}
REVER_CHECKS = 41
REVER_CHECKS_DIGEST = "fdb90e816bd66b033df62db6a357a0e1ff191383c7ea59511b4f256da787e788"

failures = []


def check(label, ok, detail=""):
    line = f"[{label}] {'PASS' if ok else 'FAIL'}" + (f"  {detail}" if detail else "")
    print(line)
    if not ok:
        failures.append(label)
    return ok


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def md5_bytes(b):
    return hashlib.md5(b).hexdigest()


def git_blob_sha1(b):
    h = hashlib.sha1()
    h.update(b"blob %d\x00" % len(b))
    h.update(b)
    return h.hexdigest()


def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"))


def replay_fields(text):
    for line in text.splitlines():
        if line.startswith("replay,"):
            return line.split(",")
    return None


def third_fields(text):
    for line in text.splitlines():
        if line.startswith("third,"):
            return line.split(",")
    return None


def main():
    tamper = None
    args = []
    for a in sys.argv[1:]:
        if a.startswith("--tamper"):
            tamper = a.split("=", 1)[1] if "=" in a else a
        else:
            args.append(a)
    if len(args) != 3:
        print("[0.0 arguments] FAIL  expected <mirror-180k2-dir> <mirror-177-dir> <results-gate-5690.csv>")
        return 1
    m180_dir, m177_dir, csv_path = (Path(p) for p in args)

    # ---- [0] own kit layout + manifest intake + argument presence
    check("0.1 own kit layout (driver at scripts/, re-derivation capture at output/)",
          REVER.is_file() and (KIT / "scripts").is_dir() and OWN_MANIFEST.is_file())
    manifest_ok = True
    manifest_detail = []
    if OWN_MANIFEST.is_file():
        for line in OWN_MANIFEST.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            expected_sha, _, rel = line.partition("  ")
            target = KIT / rel
            if not target.is_file():
                manifest_ok = False
                manifest_detail.append(f"missing {rel}")
                continue
            if sha256_bytes(target.read_bytes()) != expected_sha:
                manifest_ok = False
                manifest_detail.append(f"sha mismatch {rel}")
    else:
        manifest_ok = False
        manifest_detail.append("no manifest")
    check("0.2 own MANIFEST-sha256 intake (all listed files exact)", manifest_ok,
          " ".join(manifest_detail) if manifest_detail else "all entries exact")

    present180 = {f: (m180_dir / f).is_file() for f in M180_FILES}
    ok180 = all(present180.values()) and len(present180) == len(M180_FILES)
    check("0.3 mirror-180k2 dir argument with all 5 kit files present", ok180,
          "" if ok180 else f"missing {[k for k, v in present180.items() if not v]}")

    m177_files = sorted(M177_GITSHA1)
    present177 = {f: (m177_dir / f).is_file() for f in m177_files}
    if tamper == "T4":
        present177.pop("session-log.md", None)
    ok177 = all(present177.values()) and len(present177) == len(m177_files)
    check("0.4 mirror-177 dir argument with all 28 files present (27 manifest entries + the manifest itself)", ok177,
          "" if ok177 else f"missing {[k for k, v in present177.items() if not v]}")

    okcsv = csv_path.is_file()
    check("0.5 upstream results-gate-5690.csv argument present", okcsv,
          "" if okcsv else f"not found: {csv_path}")
    if not (ok180 and ok177 and okcsv):
        print("summary: fail-closed before gating (arguments incomplete)")
        return 1

    b180 = {f: (m180_dir / f).read_bytes() for f in M180_FILES}
    b177 = {f: (m177_dir / f).read_bytes() for f in m177_files}

    # in-memory self tamper controls
    if tamper == "T1":
        b180["README.md"] = b180["README.md"] + b"x"
    elif tamper == "T2":
        b180["verify-report.txt"] = b180["verify-report.txt"] + b"x"

    # ---- [1] mirror-180k2 pins
    s_ok = sum(1 for f in M180_FILES if sha256_bytes(b180[f]) == M180_SHA256[f])
    check("1.1 mirror-180k2 sha256 pins (5 files)", s_ok == 5, f"{s_ok}/5")
    g_ok = sum(1 for f in M180_FILES if git_blob_sha1(b180[f]) == M180_GITSHA1[f])
    check("1.2 mirror-180k2 git blob sha1 pins (5 files, locally recomputed)", g_ok == 5, f"{g_ok}/5")
    mm_ok = True
    mm_detail = []
    for line in b180["MANIFEST-sha256"].decode().splitlines():
        line = line.strip()
        if not line:
            continue
        h, _, rel = line.partition("  ")
        if rel not in b180:
            mm_ok = False
            mm_detail.append(f"lists unknown file {rel}")
            continue
        if sha256_bytes(b180[rel]) != h:
            mm_ok = False
            mm_detail.append(f"sha mismatch {rel}")
    check("1.3 mirror-180k2 MANIFEST self-consistency (its 4 entries re-hash)",
          mm_ok, " ".join(mm_detail) if mm_detail else "4/4 exact")

    # ---- [2] mirror-177 pins
    man = b177["MANIFEST-sha256"].decode()
    mh_ok = 0
    mh_bad = []
    listed = []
    for line in man.splitlines():
        line = line.strip()
        if not line:
            continue
        h, _, rel = line.partition("  ")
        listed.append(rel)
        if rel in b177 and sha256_bytes(b177[rel]) == h:
            mh_ok += 1
        else:
            mh_bad.append(rel)
    check("2.1 mirror-177 MANIFEST re-hash (27 entries)",
          mh_ok == M177_MANIFEST_ENTRIES and len(listed) == M177_MANIFEST_ENTRIES and not mh_bad,
          f"{mh_ok}/{M177_MANIFEST_ENTRIES} exact" + (f" bad={mh_bad}" if mh_bad else ""))
    g_ok = sum(1 for f in m177_files if git_blob_sha1(b177[f]) == M177_GITSHA1[f])
    check("2.2 mirror-177 git blob sha1 pins (28 files incl. the manifest, locally recomputed)",
          g_ok == 28, f"{g_ok}/28")

    # ---- [3] unmodified 180th-driver reruns (staged published/ layout)
    tmp = Path(tempfile.mkdtemp(prefix="shv188-"))
    staged_csv = csv_path
    csv_text = None
    try:
        (tmp / "verify_177th_battery.py").write_bytes(b180["verify_177th_battery.py"])
        pub = tmp / "published"
        pub.mkdir()
        for f, b in b177.items():
            dest = pub / f
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(b)
        if tamper == "T4":
            (pub / "session-log.md").unlink()
        if tamper == "T5":
            staged = tmp / "csv-tampered.csv"
            text = csv_path.read_text()
            old = "1079,1189513251579232260:2,95,30000000,0,30000000,None,None,None,None"
            new = "1079,1189513251579232260:2,95,30000000,1,30000000,None,None,None,None"
            if old not in text:
                print("[5.1 upstream 175th cross-check] FAIL  T5 anchor line not found")
                failures.append("5.1")
            staged.write_text(text.replace(old, new))
            staged_csv = staged
        csv_text = staged_csv.read_text(errors="replace")
        outs = []
        rcs = []
        for _ in range(3):
            p = subprocess.run([sys.executable, str(tmp / "verify_177th_battery.py")],
                              capture_output=True, text=True)
            rcs.append(p.returncode)
            outs.append(p.stdout)
        check("3.1 180th-driver reruns: 3 runs rc=0", rcs == [0, 0, 0], f"rcs={rcs}")
        ident = outs[0] == outs[1] == outs[2]
        m = md5_bytes(outs[0].encode())
        check("3.2 180th-driver reruns: byte-identical, md5 pin, stdout size pin",
              ident and m == DRIVER_MD5 and len(outs[0].encode()) == DRIVER_STDOUT_BYTES,
              f"md5={m} bytes={len(outs[0].encode())}")
        report = b180["verify-report.txt"]
        expect = outs[0].encode() + b"rc=0\n"
        check("3.3 published verify-report.txt == rerun stdout + trailing 'rc=0' line (capture convention)",
              report == expect,
              f"report={len(report)}B expect={len(expect)}B")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    # ---- [4] independent re-derivation from the 177th raws
    t = lambda p: b177[p].decode(errors="replace")
    c1 = replay_fields(t("output/calibration/k18cal.pp1.out"))
    c2 = replay_fields(t("output/calibration/k18cal.pp2.out"))
    check("4.1 k18 gate replay fields 4-8 identical on both passes and pinned",
          c1 is not None and c1[3:8] == K18_GATE_FIELDS and c1[3:8] == c2[3:8],
          f"{c1[3:8] if c1 else None}")
    kt = third_fields(t("output/calibration/k18cal.third.txt"))
    check("4.2 k18 third prefix fields 1-8 pinned",
          kt is not None and ",".join(kt[:8]) == K18_THIRD_PREFIX,
          ",".join(kt[:8]) if kt else "None")

    gate_ok = True
    gate_detail = []
    third_ok = True
    third_detail = []
    ident_ok = True
    ident_detail = []
    agree_ok = True
    over30 = True
    for row, info in ROWS.items():
        passes = [replay_fields(t(f"output/gate/r{row}.100000000.pp{i}.out")) for i in range(1, 5)]
        if any(p is None for p in passes):
            gate_ok = False
            gate_detail.append(f"r{row} missing replay line")
            continue
        f48 = [p[3:8] for p in passes]
        if len(set(map(tuple, f48))) != 1:
            gate_ok = False
            gate_detail.append(f"r{row} not 4/4 node-exact")
        p0 = passes[0]
        if not (p0[5] == "100000000" and p0[6] == "2" and p0[7] == info["gate_nodes"]):
            gate_ok = False
            gate_detail.append(f"r{row} gate {p0[5:8]}")
        if not (p0[9] == info["lo"] and p0[10] == info["hi"] and p0[3] == info["legal"]):
            ident_ok = False
            ident_detail.append(f"r{row} gate identity {p0[9:11]}/{p0[3]}")
        if not int(p0[7]) > 30000000:
            over30 = False
        A = third_fields(t(f"output/third/r{row}.thirdx.100000000.A"))
        B = third_fields(t(f"output/third/r{row}.thirdx.100000000.B"))
        if A is None or B is None:
            third_ok = False
            third_detail.append(f"r{row} missing third line")
            continue
        if not (A[:8] == B[:8] and A[9:] == B[9:]):
            third_ok = False
            third_detail.append(f"r{row} A/B not node-identical")
        if not (A[5] == "2" and A[6] == info["third_nodes"]):
            third_ok = False
            third_detail.append(f"r{row} third {A[5:8]}")
        if not (A[9] == info["lo"] and A[10] == info["hi"] and A[3] == info["legal"] and A[4] == info["legal"]):
            ident_ok = False
            ident_detail.append(f"r{row} third identity {A[9:11]}/{A[3]}")
        if not int(A[6]) > 30000000:
            over30 = False
        if not (p0[6] == A[5] == "2"):
            agree_ok = False
    check("4.3 gate 4/4 node-exact on replay fields 4-8 (wall_s excluded), budget/result/nodes pinned (3 rows)",
          gate_ok, " ".join(gate_detail) if gate_detail else "3/3 rows exact")
    check("4.4 gate row identities (key_lo:key_hi, legal) pinned (3 rows)", ident_ok,
          " ".join(ident_detail) if ident_detail else "3/3 rows exact")
    check("4.5 third A/B node-identical on fields 1-8,10- (wall_s excluded), result/nodes pinned (3 rows)",
          third_ok, " ".join(third_detail) if third_detail else "3/3 rows exact")
    check("4.6 third row identities (key_lo:key_hi, legal on both sides) pinned (3 rows)", ident_ok,
          " ".join(ident_detail) if ident_detail else "3/3 rows exact")
    check("4.7 two-implementation agreement (gate result == third result == 2, 3 rows)", agree_ok)
    check("4.8 30M consistency (all 6 resolving node counts strictly exceed 30000000)", over30)

    expl = t("output/lane5690-exploratory-lines.txt")
    expl_ok = True
    for row, info in ROWS.items():
        gline = f"[{info['legal']},0,100000000,2,{info['gate_nodes']}]"
        tline = f"[2,{info['third_nodes']}]"
        if not (f"EXPLORATORY r{row} 100M 4/4 node-exact {gline}" in expl
                and f"EXPLORATORY r{row} thirdx pair node-identical cap=100000000 {tline}" in expl):
            expl_ok = False
    check("4.9 lane EXPLORATORY lines carry the same results/nodes as the raws (3 rows)", expl_ok)

    rever_ok = False
    rever_detail = "no capture"
    try:
        rever = json.loads(REVER.read_bytes())
        if tamper == "T3":
            rever["checks"][0]["ok"] = not rever["checks"][0]["ok"]
        n = len(rever.get("checks", []))
        bad = rever.get("summary", {}).get("bad")
        allok = all(c.get("ok") for c in rever.get("checks", []))
        dig = sha256_bytes(canon(rever.get("checks", [])).encode())
        rever_ok = (n == REVER_CHECKS and bad == 0 and allok
                    and dig == REVER_CHECKS_DIGEST)
        rever_detail = f"checks={n} bad={bad} digest={dig[:16]}..."
    except Exception as e:
        rever_detail = f"parse error: {e}"
    check("4.10 shipped re-derivation capture consistent (41 checks, bad=0, all ok, canonical digest pinned)",
          rever_ok, rever_detail)

    # ---- [5] upstream 175th cross-check
    if csv_text is None:
        csv_text = csv_path.read_text(errors="replace")
    up_ok = True
    up_detail = []
    for row, info in ROWS.items():
        recs = [l.split(",") for l in csv_text.splitlines() if l.startswith(row + ",")]
        if len(recs) != 1:
            up_ok = False
            up_detail.append(f"r{row} {len(recs)} records")
            continue
        r = recs[0]
        if not (r[1] == f"{info['lo']}:{info['hi']}" and r[2] == info["legal"]
                and r[3] == "30000000" and r[4] == "0" and r[5] == "30000000"
                and r[6] == "None" and r[7] == "None"):
            up_ok = False
            up_detail.append(f"r{row} {r[1:8]}")
    check("5.1 upstream 175th records: INDET@30M, nodes=30M, third=None, key/legal match (3 rows)",
          up_ok, " ".join(up_detail) if up_detail else "3/3 rows exact")

    # ---- [6] epistemic state
    readme180 = b180["README.md"].decode(errors="replace")
    check("6.1 verified kit README carries the epistemic-state banner (UNKNOWN, no verdict consumed)",
          "UNKNOWN" in readme180 and "adoption-pending" in readme180)

    print()
    print("summary:", "ALL GATES PASS" if not failures else f"{len(failures)} GATE FAILURES: {failures}")
    print()
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and")
    print("all closure classes remain UNKNOWN at every point of this")
    print("kit. Second-host verification only: no verdict consumed, no")
    print("measurement made; nodes/wall_s figures in the verified kits'")
    print("raws are df-pn bookkeeping owned by their respective lanes.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
