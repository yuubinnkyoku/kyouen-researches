#!/usr/bin/env python3
"""n11 190th host (nominal at build time): second-host verification of the
180th host kit 2 (the class-31600 third-60M re-run kit, r724 / r730).

Verified kit: research/experiments/
n11-class31600-third-60m-r724-r730-one-hundred-eightieth-host/
(15 files). That kit re-ran the pinned third_impl.js pair (A/B
independent runs) at the 60M cap on probe-worklist rows r724 / r730
(serving class 31600), closing the 163rd host's third-cap backlog
item with full two-implementation agreement (r724 third WIN(1) at
31,766,947 nodes agreeing with the gate WIN(1); r730 third LOSS(2)
at 31,233,637 nodes agreeing with the gate LOSS(2)).

Layers of this driver (all offline; the mirror is supplied as a
directory argument fetched fresh from live main by the running host):

  [0] own kit layout + own MANIFEST-sha256 intake + argument presence
      (fail-closed)
  [1] mirror-180k2 pins: sha256 (15 files, 14 from the mirror's own
      MANIFEST + the MANIFEST itself) + git blob sha1 (15 files,
      recomputed locally) + the mirror's own MANIFEST self-consistency
      (14 entries re-hashed)
  [2] unmodified 180th-driver reruns: the mirrored
      verify-third60m-180th.py runs 3 times against the mirror; rc=0,
      byte-identical, md5 pinned; the published verify-gates-output.txt
      equals the rerun stdout plus one trailing "rc=0" line (the
      capture convention pinned by the 188th/189th hosts)
  [3] independent re-derivation from the mirror raws with a parser
      written for this kit:
      3.1  the 4 third lines are well-formed (15 fields; quads=,
           ttOverwrites=, memoPower= tagged fields parse)
      3.2  A/B pair node-identity per row on fields 1-8,10- (wallS
           excluded)
      3.3  verdicts/nodes/status/budget: r724 result=1 nodes=31766947
           clean; r730 result=2 nodes=31233637 clean; both < 60M
      3.4  stronger pins than the published V1-V5: field 7 (proof
           counter), quads, ttOverwrites, memoPower pinned per row;
           wallS present and positive
      3.5  two-implementation agreement with the 150th-host battery
           gate constants (r724 WIN(1) 26474935 @30M; r730 LOSS(2)
           25735327 @30M)
      3.6  err sidecars: exactly the benign UNDICI-EHPA warning pair
           (pids 200/201/232/233), no other content -- stronger than
           the published V5 substring whitelist
      3.7  summary-document consistency: the published
           third-60m-summary.txt quotes exactly the 4 raw 60M lines
           (all fields incl. wallS) and its 30M reference lines match
           the gate constants -- the published driver never reads
           this file (see the kit README finding)
      3.8  structural check on the mirrored driver source: its FACTS
           result == gate_result for both rows, which machine-checkes
           the audit note that the published V4 is redundant with V3
           by construction (unreachable by data tamper alone)
  [4] epistemic state banner in the verified kit's README

This driver performs no network access and no game-theoretic
measurement. Verification-only: verdicts are NOT consumed; the
standard 11x11 empty board remains UNKNOWN.

Self tamper controls: run with --tamper=T1..T6 to apply one
modification to a staged copy of the mirror before gating; each
control must fail-closed (the published 180th driver and/or this
kit's gates reject the tampered input) with exactly the pinned
gate set -- the driver exits rc=0 in tamper mode only when the
measured failing set equals the pinned expectation, else rc=1.
T6 is the demonstration control: a nodes-tampered summary document
passes the published 180th driver rc=0 (the summary is not a
driver input) but fails this kit's sha pins (1.x) and
summary-consistency gate (3.7). T3/T4 additionally fire 3.5 and
3.7 (defense in depth: a verdict tamper cannot hide in the
summary either).
"""
import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
OWN_MANIFEST = KIT / "MANIFEST-sha256"

M180K2_FILES = [
    "MANIFEST-sha256",
    "README.md",
    "scripts/gen_manifest.py",
    "scripts/third_impl.js",
    "scripts/verify-third60m-180th.py",
    "output/r724.third.A.60000000",
    "output/r724.third.A.60000000.err",
    "output/r724.third.B.60000000",
    "output/r724.third.B.60000000.err",
    "output/r730.third.A.60000000",
    "output/r730.third.A.60000000.err",
    "output/r730.third.B.60000000",
    "output/r730.third.B.60000000.err",
    "output/third-60m-summary.txt",
    "output/verify-gates-output.txt",
]

# sha256 pins: 14 entries re-derived from the mirror's own MANIFEST-sha256
# (re-hashed here) + the MANIFEST file itself; generated programmatically
# from the fetched bytes (no hand transcription)
M180K2_SHA256 = {
    "MANIFEST-sha256": "dc551e98a492b3806c649d42a54ab7d0caf4853e1028fd94062cae3afdb9829b",
    "README.md": "a55bdcb21584b2c12a50835aabff96c927116b3fe5bee31025d20f87b40416eb",
    "scripts/gen_manifest.py": "0b321235479462aca55f7b8c37783ce72e337c725830e3b29074274b24d3dfb6",
    "scripts/third_impl.js": "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998",
    "scripts/verify-third60m-180th.py": "8d26de984aa7197042e0b9ad3a33fdc92ccea5faa57680190310acee0f038f95",
    "output/r724.third.A.60000000": "9466459835f59f71a6e4edc989b8049de3343bd19815fa2615858663f1477235",
    "output/r724.third.A.60000000.err": "f53519b385bfd13b024d074d87e01c71586f54edb5b0e612013a84c728483edb",
    "output/r724.third.B.60000000": "cb0c5b64fd31a87f0d948a9724dec816228cc61c285bfccff1c3e82084d4189b",
    "output/r724.third.B.60000000.err": "698b6250d2b47bb2f83209395822489fd180cc2cd0a63ae10d4adec72bbe01bf",
    "output/r730.third.A.60000000": "3db969a6f9055c847a44988af6fd102c764e4fee1a053f3b4f5d5fde67182f28",
    "output/r730.third.A.60000000.err": "d377a5045705846a48ba8721771b9523d44e51db1c7e28d1c0e1030b4e37877a",
    "output/r730.third.B.60000000": "1b5c94ec7da12bc262d8b45b1670b1321f27c1e290111d49e8ac0d89003d62e5",
    "output/r730.third.B.60000000.err": "8b3307941650701a6a366248cd6c7794a7ee89726b14978e88ad7e1ed5166bd0",
    "output/third-60m-summary.txt": "7576f505514fc8d483b00a545bf8221a1d3d3204ddc9cd71d421ad4cb0ffc08d",
    "output/verify-gates-output.txt": "6e4a3c18e20cd25116f1588a75dc13ad4ae9957ce10d0512969ad488fb19eaac",
}

# git blob sha1 pins (recomputed locally with Python hashlib from the
# connector-served bytes; cross-checked against the connector's per-file
# banners and the tree listing at fetch time)
M180K2_GITSHA1 = {
    "MANIFEST-sha256": "3d4603353c3592f59a7bc2461466a29397ed4b54",
    "README.md": "7d937d5f95a0aee6c418f54a176fdce6188b6833",
    "scripts/gen_manifest.py": "26cad6d208bb40e331910c99bcff8e2ec9ef3cac",
    "scripts/third_impl.js": "75fe206adf8fba5a37b4154b43ffaeb7d1bfc385",
    "scripts/verify-third60m-180th.py": "d393688b5b49b9380980bf6c8e071de614f29aeb",
    "output/r724.third.A.60000000": "900cf90752dce066a3f2167c64ac76d10a6520b6",
    "output/r724.third.A.60000000.err": "8d4b61fb1a470fd778870b8da241a59f3772e8ba",
    "output/r724.third.B.60000000": "777adcf13b2f9a19b36cbd1095c306f35a3081e1",
    "output/r724.third.B.60000000.err": "e1e74b9d980a3a85d8ca9f7bb1b2c34dd3ee84a7",
    "output/r730.third.A.60000000": "cd074d66b4c1ef9534b7dc7b1fd312281e5a497b",
    "output/r730.third.A.60000000.err": "93676aea3c8d6a9420d46fa5a0a8cde411158559",
    "output/r730.third.B.60000000": "366b477953eddc84da59550e1b30104084665e3f",
    "output/r730.third.B.60000000.err": "fce2ca829bcae4893f5a00870abb228d77cb2d94",
    "output/third-60m-summary.txt": "5e1fd894fbb731f560dd77556b73b69a33ed35b6",
    "output/verify-gates-output.txt": "44e617df2f4f9accb24fba19e1246da38838c840",
}

# 180th-driver rerun pins (pure stdout, before the capture-convention
# "rc=0" line): 4 lines, 364 bytes
RERUN_MD5 = "a8cc6838d9e167b3c04526675166f46f"
RERUN_BYTES = 364
CAPTURE_BYTES = 369

# re-derivation constants (from the published raws; this kit's own parser)
ROWS = {
    "724": dict(legal="93", lo="1170935903669977088", hi="32768",
                result="1", nodes="31766947", f7="16278021",
                quads="95670", ttOverwrites="27572643", memoPower="22",
                wallA="231.14", wallB="230.89", pidA="200", pidB="201",
                gate_result="1", gate_nodes="26474935",
                third30="third,724,5,93,93,0,30000001,15373442,85.62,1170935903669977088,32768,runlimit:cap,quads=95670,ttOverwrites=25805687,memoPower=22"),
    "730": dict(legal="94", lo="1152921505160495232", hi="32768",
                result="2", nodes="31233637", f7="15911160",
                quads="95670", ttOverwrites="27039333", memoPower="22",
                wallA="218.39", wallB="219.47", pidA="232", pidB="233",
                gate_result="2", gate_nodes="25735327",
                third30="third,730,5,94,94,0,30000001,15262677,87.37,1152921505160495232,32768,runlimit:cap,quads=95670,ttOverwrites=25805686,memoPower=22"),
}

ERR_LINE2 = "(Use `node --trace-warnings ...` to show where the warning was created)"

# tamper-control expectations (measured on this host before this kit was
# pinned; every control must fail-closed with exactly this set)
TAMPER_EXPECT = {
    "T1": {"1.1", "1.2", "1.3"},
    "T2": {"1.1", "1.2", "1.3", "2.3"},
    "T3": {"1.1", "1.2", "1.3", "2.1", "3.2", "3.3", "3.5", "3.7"},
    "T4": {"1.1", "1.2", "1.3", "2.1", "3.3", "3.5", "3.7"},
    "T5": {"1.1", "1.2", "1.3", "2.1", "3.6"},
    "T6": {"1.1", "1.2", "1.3", "3.7"},
}


def sha256_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def git_blob_sha1(p):
    d = Path(p).read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(d) + d).hexdigest()


class Gates:
    def __init__(self):
        self.results = []  # (id, ok, detail)

    def record(self, gid, ok, detail=""):
        self.results.append((gid, ok, detail))
        mark = "PASS" if ok else "FAIL"
        line = f"[{gid} {GATE_LABELS[gid]}] {mark}"
        if detail:
            line += f"  {detail}"
        print(line)

    def failing(self):
        return {gid for gid, ok, _ in self.results if not ok}

    def skipped(self):
        return {gid for gid, ok, _ in self.results if gid.endswith("SKIP")}


GATE_LABELS = {}


def label(gid, text):
    GATE_LABELS[gid] = text


for gid, text in [
    ("0.1", "own kit layout (driver at scripts/, capture at output/)"),
    ("0.2", "own MANIFEST-sha256 intake (all listed files exact)"),
    ("0.3", "mirror-180k2 dir argument with all 15 kit files present"),
    ("1.1", "mirror-180k2 sha256 pins (15 files)"),
    ("1.2", "mirror-180k2 git blob sha1 pins (15 files, locally recomputed)"),
    ("1.3", "mirror-180k2 MANIFEST self-consistency (14 entries re-hash)"),
    ("2.1", "180th-driver reruns: 3 runs rc=0"),
    ("2.2", "180th-driver reruns: byte-identical, md5 pin, stdout size pin"),
    ("2.3", "published verify-gates-output.txt == rerun stdout + trailing 'rc=0' line (capture convention)"),
    ("3.1", "raw structure: 4 third lines well-formed (15 fields, tagged fields parse)"),
    ("3.2", "A/B pair node-identity per row on fields 1-8,10- (wallS excluded)"),
    ("3.3", "verdicts/nodes/status/budget vs pinned constants"),
    ("3.4", "stronger pins: field 7, quads, ttOverwrites, memoPower per row; wallS positive"),
    ("3.5", "two-implementation agreement with the 150th-host gate constants"),
    ("3.6", "err sidecars: exact benign UNDICI-EHPA pair (pids 200/201/232/233), nothing else"),
    ("3.7", "summary document quotes exactly the 4 raw 60M lines; 30M reference lines match gate constants"),
    ("3.8", "mirrored driver source: FACTS result == gate_result for both rows (V4-redundancy note, machine-checked)"),
    ("4.1", "verified kit README carries the epistemic-state banner (UNKNOWN, no verdict consumed)"),
]:
    label(gid, text)


def parse_third(mir, rel):
    p = Path(mir) / "output" / rel
    line = p.read_text().strip()
    f_ = line.split(",")
    if len(f_) != 15 or f_[0] != "third":
        raise ValueError(f"malformed third line in {rel}: {line!r}")
    tagged = {}
    for t in f_[12:]:
        k, _, v = t.partition("=")
        if not _:
            raise ValueError(f"untagged trailing field in {rel}: {t!r}")
        tagged[k] = v
    if set(tagged) != {"quads", "ttOverwrites", "memoPower"}:
        raise ValueError(f"unexpected tagged fields in {rel}: {sorted(tagged)}")
    return f_, tagged


def run_180th_driver(mir):
    r = subprocess.run(
        [sys.executable, str(Path(mir) / "scripts" / "verify-third60m-180th.py"), str(mir)],
        capture_output=True, text=True)
    return r.returncode, r.stdout


def apply_tamper(mir_src, name):
    """Stage a copy of the mirror and apply one mutation; returns staged dir."""
    staged = Path(tempfile.mkdtemp(prefix="kit190-tamper-"))
    shutil.copytree(mir_src, staged, dirs_exist_ok=True)
    def w(rel, mutate):
        p = staged / rel
        data = p.read_text()
        new = mutate(data)
        assert new != data, f"{name}: no-op mutation on {rel}"
        p.write_text(new)
    if name == "T1":
        w("README.md", lambda d: d + "x")
    elif name == "T2":
        w("output/verify-gates-output.txt", lambda d: d + "x")
    elif name == "T3":
        w("output/r724.third.A.60000000", lambda d: d.replace(",1,31766947,", ",2,31766947,", 1))
    elif name == "T4":
        w("output/r724.third.A.60000000", lambda d: d.replace(",1,31766947,", ",2,31766947,", 1))
        w("output/r724.third.B.60000000", lambda d: d.replace(",1,31766947,", ",2,31766947,", 1))
    elif name == "T5":
        w("output/r730.third.A.60000000.err", lambda d: d + "Error: simulated tamper injection\n")
    elif name == "T6":
        w("output/third-60m-summary.txt", lambda d: d.replace("31766947", "31766948", 1))
    else:
        raise SystemExit(f"unknown tamper control {name}")
    return staged


def main():
    argv = [a for a in sys.argv[1:] if not a.startswith("--tamper=")]
    tamper = None
    for a in sys.argv[1:]:
        if a.startswith("--tamper="):
            tamper = a.split("=", 1)[1]
    g = Gates()

    # [0.1] own kit layout
    ok = (KIT / "scripts" / Path(__file__).name).exists() \
        and (KIT / "output" / "second-host-verification-190.txt").exists() \
        and (KIT / "README.md").exists() and (KIT / "session-log.md").exists()
    g.record("0.1", ok)

    # [0.2] own MANIFEST intake
    ok = OWN_MANIFEST.exists()
    n = 0
    if ok:
        for ln in OWN_MANIFEST.read_text().splitlines():
            h, _, rel = ln.partition("  ")
            p = KIT / rel
            if not p.exists() or sha256_file(p) != h:
                ok = False
                break
            n += 1
        ok = ok and n == 4
    g.record("0.2", ok, f"{n}/4 entries exact" if ok else "")

    # [0.3] mirror dir argument
    if not argv:
        print("usage: verify-180k2-second-host-190th.py <mirror-180k2-dir> [--tamper=T1..T6]")
        sys.exit(2)
    mir = Path(argv[0])
    if tamper:
        mir = apply_tamper(mir, tamper)
        print(f"(tamper control {tamper} applied to a staged copy)")
    missing = [f for f in M180K2_FILES if not (mir / f).exists()]
    g.record("0.3", not missing, f"missing={missing}" if missing else "all present")

    # [1.1] sha256 pins
    bad = [f for f in M180K2_FILES if sha256_file(mir / f) != M180K2_SHA256[f]]
    g.record("1.1", not bad, f"{len(M180K2_FILES) - len(bad)}/15" if not bad else f"bad={bad}")

    # [1.2] git blob sha1 pins
    bad = [f for f in M180K2_FILES if git_blob_sha1(mir / f) != M180K2_GITSHA1[f]]
    g.record("1.2", not bad, f"{len(M180K2_FILES) - len(bad)}/15" if not bad else f"bad={bad}")

    # [1.3] mirror MANIFEST self-consistency
    ok = True
    n = 0
    for ln in (mir / "MANIFEST-sha256").read_text().splitlines():
        h, _, rel = ln.partition("  ")
        if not (mir / rel).exists() or sha256_file(mir / rel) != h:
            ok = False
            break
        n += 1
    g.record("1.3", ok and n == 14, f"{n}/14 exact" if ok else "")

    # [2] 180th-driver reruns
    rcs, outs = [], []
    for _ in range(3):
        rc, out = run_180th_driver(mir)
        rcs.append(rc)
        outs.append(out)
    ok21 = all(rc == 0 for rc in rcs)
    g.record("2.1", ok21, f"rcs={rcs}")
    if ok21:
        identical = outs[0] == outs[1] == outs[2]
        md5 = hashlib.md5(outs[0].encode()).hexdigest()
        ok22 = identical and md5 == RERUN_MD5 and len(outs[0].encode()) == RERUN_BYTES
        g.record("2.2", ok22, f"md5={md5} bytes={len(outs[0].encode())}")
        if ok22:
            cap = (mir / "output" / "verify-gates-output.txt").read_bytes()
            expect = outs[0].encode() + b"rc=0\n"
            ok23 = cap == expect and len(cap) == CAPTURE_BYTES
            g.record("2.3", ok23, f"report={len(cap)}B expect={len(expect)}B")
        else:
            print("[2.3 ...] SKIP  (2.2 failed)")
    else:
        print("[2.2 ...] SKIP  (2.1 failed: driver rejected the input)")
        print("[2.3 ...] SKIP  (2.1 failed: driver rejected the input)")

    # [3] independent re-derivation
    try:
        parsed = {}
        for row in ROWS:
            for side in ("A", "B"):
                parsed[(row, side)] = parse_third(mir, f"r{row}.third.{side}.60000000")
        g.record("3.1", True, "4/4 well-formed")
    except Exception as e:
        g.record("3.1", False, str(e)[:120])
        parsed = {}

    if parsed:
        ok = True
        for row in ROWS:
            fa, _ = parsed[(row, "A")]
            fb, _ = parsed[(row, "B")]
            if ",".join(fa[1:8] + fa[9:]) != ",".join(fb[1:8] + fb[9:]):
                ok = False
        g.record("3.2", ok, "2/2 pairs node-identical" if ok else "pair mismatch")

        ok = True
        for row, c in ROWS.items():
            fa, _ = parsed[(row, "A")]
            if (fa[5] != c["result"] or fa[6] != c["nodes"] or fa[11] != "clean"
                    or int(fa[6]) >= 60_000_000):
                ok = False
        g.record("3.3", ok, "r724 1/31766947/clean, r730 2/31233637/clean, both <60M" if ok else "verdict/nodes/status mismatch")

        ok = True
        for row, c in ROWS.items():
            fa, ta = parsed[(row, "A")]
            fb, tb = parsed[(row, "B")]
            if (fa[7] != c["f7"] or ta["quads"] != c["quads"]
                    or ta["ttOverwrites"] != c["ttOverwrites"] or ta["memoPower"] != c["memoPower"]
                    or tb["quads"] != c["quads"] or tb["ttOverwrites"] != c["ttOverwrites"]
                    or tb["memoPower"] != c["memoPower"]
                    or not (float(fa[8]) > 0 and float(fb[8]) > 0)):
                ok = False
        g.record("3.4", ok, "f7/quads/ttOverwrites/memoPower pinned; wallS positive" if ok else "stronger-pin mismatch")

        ok = True
        for row, c in ROWS.items():
            fa, _ = parsed[(row, "A")]
            if fa[5] != c["gate_result"]:
                ok = False
        g.record("3.5", ok, "r724 WIN(1) 26474935 @30M; r730 LOSS(2) 25735327 @30M" if ok else "gate disagreement")

        ok = True
        for row, c in ROWS.items():
            for side in ("A", "B"):
                p = (mir / "output" / f"r{row}.third.{side}.60000000.err")
                lines = [ln for ln in p.read_text().splitlines() if ln.strip()]
                pid = c[f"pid{side}"]
                want = [f"(node:{pid}) [UNDICI-EHPA] Warning: EnvHttpProxyAgent is experimental, expect them to change at any time.",
                        ERR_LINE2]
                if lines != want:
                    ok = False
        g.record("3.6", ok, "4/4 sidecars exactly the benign warning pair" if ok else "sidecar content mismatch")

        # 3.7 summary consistency
        ok = True
        summ = (mir / "output" / "third-60m-summary.txt").read_text()
        for row, c in ROWS.items():
            for side, wall in (("A", c["wallA"]), ("B", c["wallB"])):
                raw_line = (mir / "output" / f"r{row}.third.{side}.60000000").read_text().strip()
                if raw_line not in summ:
                    ok = False
            if c["third30"] not in summ:
                ok = False
            if f"gate agreement {c['gate_result']} [{c['gate_nodes']} @30M]" not in \
                    (mir / "output" / "verify-gates-output.txt").read_text():
                ok = False
        g.record("3.7", ok, "4 raw 60M lines + 2 30M reference lines quoted exactly" if ok else "summary/raw disagreement")
    else:
        for gid in ("3.2", "3.3", "3.4", "3.5", "3.6", "3.7"):
            print(f"[{gid} {GATE_LABELS[gid]}] SKIP  (3.1 failed)")

    # [3.8] structural check on the mirrored driver source
    src = (mir / "scripts" / "verify-third60m-180th.py").read_text()
    results = re.findall(r'\bresult="(\d)"', src)
    gate_results = re.findall(r'\bgate_result="(\d)"', src)
    ok = (len(results) == 2 and len(gate_results) == 2
          and results[0] == gate_results[0] and results[1] == gate_results[1]
          and results == [ROWS["724"]["result"], ROWS["730"]["result"]])
    g.record("3.8", ok, "FACTS result == gate_result on both rows" if ok else "FACTS structure mismatch")

    # [4.1] epistemic banner in the verified kit README
    rd = (mir / "README.md").read_text()
    ok = ("UNKNOWN" in rd and "adoption-pending" in rd and "No verdict is consumed" in rd)
    g.record("4.1", ok)

    # summary
    failing = g.failing()
    print()
    if tamper:
        expect = TAMPER_EXPECT[tamper]
        if failing == expect:
            print(f"tamper control {tamper}: FAIL-CLOSED with exactly the expected gate set {sorted(expect)}")
            sys.exit(0)
        print(f"tamper control {tamper}: MISMATCH measured={sorted(failing)} expected={sorted(expect)}")
        sys.exit(1)
    if failing:
        print(f"gates FAILED: {sorted(failing)}")
        sys.exit(1)
    print("summary: ALL GATES PASS")
    print()
    print("epistemic state: standard 11x11 empty board, 19 central-reply")
    print("roots, two-stone root {60,27}, third move {100,108}, S2 and")
    print("all closure classes (31600 included) remain UNKNOWN at every")
    print("point of this kit. Second-host verification only: no verdict")
    print("consumed, no measurement made; nodes/wall_s figures in the")
    print("verified kit's raws are df-pn bookkeeping owned by its lane.")
    sys.exit(0)


if __name__ == "__main__":
    main()
